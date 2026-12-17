"""The portfolio's past course, loaded from an export of Scalable's CLI.

Home Assistant knows the portfolio from the day the integration was set up.
Scalable's MCP server, which the integration reads, has no history of the
portfolio's value; Scalable's own command line has: `sc broker chart
--timeframe max --json`. The user runs that on a computer of theirs and hands
the output to the action `scalable.import_history`, which writes it into the
long-term statistics of the sensors it belongs to - only for the time before
their own first figure, so nothing Home Assistant recorded is touched.

Scalable keeps a value per day for the long run, one every two hours for the
last month and one an hour for the last week. So the action takes several
exports at once - `max`, `1m` and `7d`, one after the other in one text -
and puts them together: the statistics keep one figure an hour, and each hour
gets the last value any of the exports has for it.

What the export holds, and where it goes:
- `valuation` is the sensor "total".
- `absolute_return` is counted from the start of the export's timeframe. Only
  with `max` is that the return since the first purchase, the sensor
  "change_since_buy"; with any other timeframe it is left out.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta
import json
from typing import Any

from homeassistant.components.recorder import get_instance
from homeassistant.components.recorder.models import (
    StatisticData,
    StatisticMeanType,
    StatisticMetaData,
)
from homeassistant.components.recorder.statistics import (
    async_import_statistics,
    get_metadata,
    statistics_during_period,
)
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ServiceValidationError
from homeassistant.helpers import entity_registry as er
from homeassistant.util import dt as dt_util

from .const import CONF_PORTFOLIO_ID, DOMAIN
from .coordinator import ScalableCoordinator

EURO = "EUR"
# The export's field, and the sensor it is the past of.
_VALUE = ("valuation", "total")
_RETURN = ("absolute_return", "change_since_buy")
_TIMEFRAME_SINCE_BUY = "max"


@dataclass(frozen=True)
class Chart:
    """What an export says, as far as the import needs it."""

    portfolio_id: str | None
    timeframe: str | None
    # Oldest first: the moment, and the export's fields at that moment.
    points: list[tuple[datetime, dict[str, float]]]


def _invalid(key: str, **placeholders: str) -> ServiceValidationError:
    return ServiceValidationError(
        translation_domain=DOMAIN,
        translation_key=key,
        translation_placeholders=placeholders or None,
    )


def _number(value: Any) -> float | None:
    """A figure of the export: a number, or a decimal written as text."""
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, str):
        try:
            return float(value)
        except ValueError:
            return None
    return None


def _documents(raw: Any) -> list[Any]:
    """The exports in what the action was given.

    Data is one export or a list of them. Text is one JSON document or
    several, one after the other - the output of the command run once per
    timeframe, as a file or as pasted - and may start with the mark Windows
    puts at the beginning of a file.
    """
    if isinstance(raw, list):
        return [item for part in raw for item in _documents(part)]
    if not isinstance(raw, str):
        return [raw]
    text = raw.lstrip("\ufeff \t\r\n")
    decoder = json.JSONDecoder()
    found: list[Any] = []
    while text:
        try:
            document, end = decoder.raw_decode(text)
        except ValueError as err:
            raise _invalid("import_not_chart") from err
        found.extend(_documents(document) if isinstance(document, list) else [document])
        text = text[end:].lstrip("\ufeff \t\r\n,")
    return found


def parse_charts(raw: Any) -> list[Chart]:
    """Read one export or several, pasted as text or given as data."""
    charts = [_chart(document) for document in _documents(raw)]
    if not charts:
        raise _invalid("import_not_chart")
    filled = [chart for chart in charts if chart.points]
    if not filled:
        raise _invalid("import_no_points")
    # The coarsest first: where two exports have a value for the same moment
    # - the day's close, as a rule - the finer one's is taken, so the hours
    # of a day stand in one line.
    return sorted(filled, key=_spacing, reverse=True)


def _spacing(chart: Chart) -> float:
    """The usual time between two values of an export, in seconds."""
    gaps = sorted(
        (later[0] - earlier[0]).total_seconds()
        for earlier, later in zip(chart.points, chart.points[1:])
    )
    return gaps[len(gaps) // 2] if gaps else 0.0


def _chart(raw: Any) -> Chart:
    """Read the output of one `sc broker chart --json`."""
    data = raw.get("data") if isinstance(raw, dict) else None
    result = data.get("result") if isinstance(data, dict) else None
    if not isinstance(result, dict) or not isinstance(result.get("data_points"), list):
        raise _invalid("import_not_chart")
    # A security's price chart has the same shape and is not the portfolio.
    if result.get("target") != "portfolio":
        raise _invalid("import_not_portfolio")

    points: dict[datetime, dict[str, float]] = {}
    for item in result["data_points"]:
        if not isinstance(item, dict):
            continue
        moment = dt_util.parse_datetime(str(item.get("timestamp_utc") or ""))
        value = _number(item.get(_VALUE[0]))
        if moment is None or value is None:
            continue
        figures = {_VALUE[0]: value}
        gain = _number(item.get(_RETURN[0]))
        if gain is not None:
            figures[_RETURN[0]] = gain
        points[dt_util.as_utc(moment)] = figures
    ordered = sorted(points.items())
    # A timeframe longer than the portfolio is old starts with days on which
    # there was nothing yet: those are not a value of zero.
    while ordered and ordered[0][1][_VALUE[0]] == 0:
        ordered.pop(0)
    portfolio_id = data.get("portfolio_id")
    timeframe = result.get("timeframe")
    return Chart(
        portfolio_id=str(portfolio_id) if portfolio_id else None,
        timeframe=str(timeframe) if timeframe else None,
        points=ordered,
    )


def _first_row(hass: HomeAssistant, statistic_id: str) -> dict[str, Any] | None:
    """The oldest hour the statistics hold of a sensor. Runs in the recorder's thread."""
    types = {"state", "sum"}
    months = statistics_during_period(
        hass, dt_util.utc_from_timestamp(0), None, {statistic_id}, "month", None, types
    ).get(statistic_id)
    if not months:
        return None
    start = dt_util.utc_from_timestamp(months[0]["start"])
    hours = statistics_during_period(
        hass, start, start + timedelta(days=32), {statistic_id}, "hour", None, types
    ).get(statistic_id)
    return hours[0] if hours else None


def _first_short_row(hass: HomeAssistant, statistic_id: str) -> dict[str, Any] | None:
    """The oldest five minutes the recorder still holds of a sensor.

    The recorder builds an hour from its five-minute rows, the sum included,
    and keeps those for some days. A sensor that is new has them before it
    has its first hour. Runs in the recorder's thread.
    """
    rows = statistics_during_period(
        hass,
        dt_util.utcnow() - timedelta(days=30),
        None,
        {statistic_id},
        "5minute",
        None,
        {"state", "sum"},
    ).get(statistic_id)
    return rows[0] if rows else None


def _metadata(hass: HomeAssistant, statistic_id: str) -> StatisticMetaData:
    """The sensor's own description of its statistics, or the one it will write."""
    known = get_metadata(hass, statistic_ids={statistic_id}).get(statistic_id)
    if known is not None:
        return known[1]
    return StatisticMetaData(
        source="recorder",
        statistic_id=statistic_id,
        name=None,
        unit_of_measurement=EURO,
        unit_class=None,
        has_sum=True,
        mean_type=StatisticMeanType.NONE,
    )


def hourly(
    series: list[tuple[datetime, float]], limit: datetime
) -> list[tuple[datetime, float]]:
    """One figure an hour, for the hours before the limit.

    A figure stands at the end of its hour, the way the statistics keep a
    sensor's state: the one of 22:00 belongs to the hour from 21:00. Where
    several fall into one hour - a finer export, or two exports that overlap -
    the last one is the hour's, and of two for the same moment the one that
    comes later in the series.
    """
    hours: dict[datetime, float] = {}
    for moment, value in sorted(series, key=lambda point: point[0]):
        start = (moment - timedelta(seconds=1)).replace(minute=0, second=0, microsecond=0)
        if start < limit:
            hours[start] = value
    return sorted(hours.items())


def _plan(
    hass: HomeAssistant,
    statistic_id: str,
    series: list[tuple[datetime, float]],
    current: float | None,
) -> tuple[StatisticMetaData, list[StatisticData]]:
    """The rows to write for one sensor. Runs in the recorder's thread.

    Only hours before the sensor's own first one are written, and never the
    running hour. The sum goes on to the sensor's own rows without a step: it
    changes as the state does. What it has to meet is the sensor's first
    hour; on a sensor too new to have one, its first five minutes, which the
    first hour will be built from; and before even those exist, the sum of
    nought the recorder starts a sensor with, at the state it has now.
    """
    first = _first_row(hass, statistic_id)
    limit = dt_util.utcnow().replace(minute=0, second=0, microsecond=0)
    anchor = first
    if first is not None:
        limit = min(limit, dt_util.utc_from_timestamp(first["start"]))
    else:
        anchor = _first_short_row(hass, statistic_id)
        if anchor is not None:
            begun = dt_util.utc_from_timestamp(anchor["start"])
            limit = min(limit, begun.replace(minute=0, second=0, microsecond=0))
    ordered = hourly(series, limit)
    if not ordered:
        return _metadata(hass, statistic_id), []
    if anchor is not None and anchor.get("state") is not None:
        base = (anchor.get("sum") or 0.0) - anchor["state"]
    elif current is not None:
        base = -current
    else:
        base = -ordered[0][1]
    rows = [
        StatisticData(start=start, state=value, sum=round(base + value, 6))
        for start, value in ordered
    ]
    return _metadata(hass, statistic_id), rows


async def async_import_history(
    hass: HomeAssistant, coordinator: ScalableCoordinator, raw: Any
) -> dict[str, Any]:
    """Write the exports into the statistics, and say what was written."""
    if "recorder" not in hass.config.components:
        raise _invalid("import_no_recorder")
    charts = parse_charts(raw)
    own = coordinator.config_entry.data.get(CONF_PORTFOLIO_ID)
    if own and any(chart.portfolio_id and chart.portfolio_id != own for chart in charts):
        raise _invalid("import_other_portfolio")

    registry = er.async_get(hass)
    recorder = get_instance(hass)
    written: list[dict[str, Any]] = []
    for field, key in (_VALUE, _RETURN):
        entity_id = registry.async_get_entity_id(
            "sensor", DOMAIN, f"{coordinator.unique_prefix}_{key}"
        )
        # The value from every export; the return only where it counts from
        # the first purchase.
        series = [
            (moment, figures[field])
            for chart in charts
            if field == _VALUE[0] or chart.timeframe == _TIMEFRAME_SINCE_BUY
            for moment, figures in chart.points
            if field in figures
        ]
        if entity_id is None or not series:
            continue
        state = hass.states.get(entity_id)
        metadata, rows = await recorder.async_add_executor_job(
            _plan, hass, entity_id, series, _number(state.state) if state else None
        )
        if rows:
            async_import_statistics(hass, metadata, rows)
        written.append(
            {
                "entity_id": entity_id,
                "imported": len(rows),
                "from": rows[0]["start"].isoformat() if rows else None,
                "to": rows[-1]["start"].isoformat() if rows else None,
            }
        )
    return {
        "entry_id": coordinator.config_entry.entry_id,
        "name": coordinator.entry_name,
        "timeframes": [chart.timeframe for chart in charts],
        "points": sum(len(chart.points) for chart in charts),
        "sensors": written,
    }
