"""The weekdays on which the exchanges stay shut.

Scalable trades on gettex, Xetra and the European Investor Exchange, and
says of none of them over its MCP server whether today is a trading day.
The `holidays` library keeps the calendar of Xetra, which the card takes
as the calendar of all three: to its charts such a day is a Sunday.
"""

from __future__ import annotations

from datetime import date
from typing import Any

from homeassistant.core import HomeAssistant

from .const import DOMAIN

MARKET = "XETR"
# The longest period of the card reaches ten years back.
YEARS_BACK = 10
_DATA = f"{DOMAIN}_closed_days"


def _closed_days(first: int, last: int) -> list[str]:
    """Read the calendar - in the executor, the library loads files."""
    import holidays  # noqa: PLC0415 - loads its market on first use

    days = holidays.financial_holidays(MARKET, years=range(first, last + 1))
    return sorted(day.isoformat() for day in days)


async def async_closed_days(hass: HomeAssistant) -> dict[str, Any]:
    """The closed days from ten years ago to the end of next year.

    Without the library, or with one that does not know the market, the
    list is empty and the card keeps to the calendar it carries itself.
    """
    last = date.today().year + 1
    kept = hass.data.get(_DATA)
    if kept is None or kept["to"] != last:
        first = last - 1 - YEARS_BACK
        try:
            days = await hass.async_add_executor_job(_closed_days, first, last)
        except Exception:  # noqa: BLE001 - any failure leaves the card its own calendar
            days = []
        kept = {"market": MARKET, "from": first, "to": last, "days": days}
        if days:
            hass.data[_DATA] = kept
    return kept
