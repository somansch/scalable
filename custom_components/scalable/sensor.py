"""Sensors, laid out the way Scalable's web app lays out a portfolio.

The portfolio's device carries the overview: total, balance, the change per
period, what is invested and what it has made, and a value per kind of
security. Every position is a device of its own with what its detail page
shows. The watchlist is one device with a price and a day's change per entry.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorEntityDescription,
    SensorStateClass,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import PERCENTAGE, EntityCategory
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers import device_registry as dr, entity_registry as er
from homeassistant.helpers.device_registry import DeviceEntryType, DeviceInfo
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback
from homeassistant.helpers.recorder import get_instance as get_recorder
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from homeassistant.util import slugify

from .const import CONF_REMOVE_STALE, DOMAIN
from .coordinator import (
    Alert,
    FixedTerm,
    Overnight,
    Portfolio,
    Position,
    Quote,
    ScalableCoordinator,
    WatchItem,
    Wealth,
)
from .groups import (
    GROUP_BROKER,
    GROUP_CREDIT,
    GROUP_FIXED,
    GROUP_OTHER,
    GROUP_OVERNIGHT,
    GROUP_WEALTH,
    async_carry_over_groups,
    device_word,
    async_group,
    async_place_device,
    type_key,
)

MANUFACTURER = "Scalable Capital"
# The ISO 4217 code, as a monetary sensor's unit is meant to be.
EURO = "EUR"

# Scalable's periods, under the names the attributes carry. TWO_DAYS is left out:
# the web app does not show it anywhere.
PERIODS = {
    "INTRADAY": "day",
    "ONE_WEEK": "week",
    "ONE_MONTH": "month",
    "THREE_MONTHS": "3_months",
    "SIX_MONTHS": "6_months",
    "YEAR_TO_DATE": "ytd",
    "ONE_YEAR": "year",
    "MAX": "max",
}
# The kinds of security there is a translated name for; any other kind Scalable
# reports gets a sensor too, under the name Scalable gives it.
KNOWN_TYPES = {"stock", "etf", "etc", "etn", "etp", "fund", "bond", "derivative", "crypto"}


def _round(value: float | None, digits: int = 2) -> float | None:
    return None if value is None else round(value, digits)


def _percent(fraction: float | None) -> float | None:
    return None if fraction is None else round(fraction * 100, 2)


def _changes(quote: Quote, scale: float = 1.0) -> dict[str, float | None]:
    """Every period's change: in percent, and in euros for `scale` units."""
    changes: dict[str, float | None] = {}
    for timeframe, name in PERIODS.items():
        performance = quote.performances.get(timeframe)
        changes[f"change_{name}"] = _round(
            performance.per_unit * scale
            if performance and performance.per_unit is not None
            else None
        )
        changes[f"change_{name}_pct"] = _percent(performance.fraction if performance else None)
    return changes


def _day_percent(quote: Quote) -> float | None:
    performance = quote.performances.get("INTRADAY")
    return _percent(performance.fraction if performance else None)


# --- The portfolio -----------------------------------------------------------------


def _invested(portfolio: Portfolio) -> float | None:
    known = [p.invested for p in portfolio.positions.values() if p.invested is not None]
    return round(sum(known), 2) if known else None


def _gain(portfolio: Portfolio) -> float | None:
    known = [p.gain for p in portfolio.positions.values() if p.gain is not None]
    return round(sum(known), 2) if known else None


def _gain_percent(portfolio: Portfolio) -> float | None:
    invested = sum(
        p.invested for p in portfolio.positions.values() if p.gain is not None and p.invested
    )
    gain = _gain(portfolio)
    return None if gain is None or not invested else round(gain / invested * 100, 2)


@dataclass(frozen=True, kw_only=True)
class PortfolioSensorDescription(SensorEntityDescription):
    """A figure of the whole portfolio."""

    value_fn: Callable[[Portfolio], float | None]
    attributes_fn: Callable[[Portfolio], dict[str, Any]] | None = None


def _money(
    key: str,
    value_fn: Callable[[Portfolio], float | None],
    attributes_fn: Callable[[Portfolio], dict[str, Any]] | None = None,
) -> PortfolioSensorDescription:
    return PortfolioSensorDescription(
        key=key,
        translation_key=key,
        device_class=SensorDeviceClass.MONETARY,
        state_class=SensorStateClass.TOTAL,
        native_unit_of_measurement=EURO,
        suggested_display_precision=2,
        value_fn=value_fn,
        attributes_fn=attributes_fn,
    )


def _return_of(timeframe: str) -> Callable[[Portfolio], float | None]:
    return lambda portfolio: portfolio.returns.get(timeframe)


PORTFOLIO_SENSORS: tuple[PortfolioSensorDescription, ...] = (
    _money("total", lambda p: p.total, lambda p: {"valuation_time": p.valuation_time}),
    _money(
        "cash",
        lambda p: p.cash,
        lambda p: {"buying_power": p.buying_power, "pending_buy_orders": p.pending_buy_orders},
    ),
    # What Scalable expects to hold back from the balance for the tax office.
    _money("estimated_taxes", lambda p: p.estimated_taxes),
    _money("securities", lambda p: p.securities),
    _money("crypto", lambda p: p.crypto),
    # The header's figure, per period of the web app's switch.
    _money("change_day", _return_of("INTRADAY")),
    _money("change_week", _return_of("ONE_WEEK")),
    _money("change_month", _return_of("ONE_MONTH")),
    _money("change_3_months", _return_of("THREE_MONTHS")),
    _money("change_6_months", _return_of("SIX_MONTHS")),
    _money("change_ytd", _return_of("YEAR_TO_DATE")),
    _money("change_year", _return_of("ONE_YEAR")),
    _money("change_since_buy", _return_of("MAX")),
    # Added up from the positions, the way their detail pages put it.
    _money(
        "invested",
        _invested,
        lambda p: {
            "positions_without_purchase_value": sorted(
                position.name for position in p.positions.values() if position.invested is None
            )
        },
    ),
    _money("return", _gain),
    PortfolioSensorDescription(
        key="return_pct",
        translation_key="return_pct",
        state_class=SensorStateClass.MEASUREMENT,
        native_unit_of_measurement=PERCENTAGE,
        suggested_display_precision=2,
        value_fn=_gain_percent,
    ),
)


def _portfolio_device_fields(coordinator: ScalableCoordinator) -> dict[str, Any]:
    """The portfolio's device as plain fields: a device info is a dataclass
    since Home Assistant 2026.12 and can no longer be unpacked."""
    return {
        "identifiers": {(DOMAIN, coordinator.data.portfolio_id)},
        "name": f"{coordinator.entry_name} Broker",
        "manufacturer": MANUFACTURER,
        "model": "Broker",
        "entry_type": DeviceEntryType.SERVICE,
        "configuration_url": "https://de.scalable.capital/broker",
    }


def _portfolio_device(coordinator: ScalableCoordinator) -> DeviceInfo:
    return DeviceInfo(**_portfolio_device_fields(coordinator))


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """The portfolio's sensors now; a position's, a kind's, a watchlist entry's as it turns up.

    Every device is filed under a group (see groups.py): the broker, the
    watchlist and the alerts under Broker, a position under its kind of
    security, the savings products and the credit line under their own.
    """
    coordinator: ScalableCoordinator = entry.runtime_data
    portfolio_id = coordinator.data.portfolio_id
    async_carry_over_groups(hass, entry)
    _async_carry_over_overnight(hass, entry, coordinator)
    broker = async_group(hass, entry, GROUP_BROKER)
    async_place_device(hass, entry, portfolio_id, broker)
    async_place_device(hass, entry, f"{portfolio_id}_watchlist", broker)
    async_place_device(hass, entry, f"{portfolio_id}_alerts", broker)
    # Positions and the watchlist hang off the portfolio's device, which a device
    # info can only name by its registry id - so the portfolio's is registered first.
    parent = dr.async_get(hass).async_get_or_create(
        config_entry_id=entry.entry_id,
        config_subentry_id=broker.subentry_id,
        **_portfolio_device_fields(coordinator),
    )

    async_add_entities(
        [
            *(PortfolioSensor(coordinator, description) for description in PORTFOLIO_SENSORS),
            LastUpdateSensor(coordinator),
        ],
        config_subentry_id=broker.subentry_id,
    )

    filed: dict[str, str] = {}
    watched: set[str] = set()
    alerts: set[str] = set()
    types: set[str] = set()
    savings: set[str] = set()

    @callback
    def _add_new() -> None:
        data = coordinator.data
        in_general: list[SensorEntity] = []
        in_group: dict[str, list[SensorEntity]] = {}
        for isin, position in data.positions.items():
            key = type_key(position.security_type)
            if key not in types:
                types.add(key)
                in_general.append(TypeValueSensor(coordinator, key, position.security_type))
            if filed.get(isin) == key:
                continue
            group = async_group(hass, entry, key, position.security_type)
            if isin in filed:
                # Scalable has named its kind only now, or names it differently.
                if key != GROUP_OTHER:
                    async_place_device(hass, entry, f"{portfolio_id}_{isin}", group)
                    filed[isin] = key
                continue
            filed[isin] = key
            async_place_device(hass, entry, f"{portfolio_id}_{isin}", group)
            async_add_entities(
                (cls(coordinator, parent.id, position) for cls in POSITION_SENSORS),
                config_subentry_id=group.subentry_id,
            )
        for isin, item in data.watchlist.items():
            if isin not in watched:
                watched.add(isin)
                in_general.extend(cls(coordinator, parent.id, item) for cls in WATCH_SENSORS)
        # The savings products, as they turn up: every overnight account and
        # every fixed-term account the first time it is listed.
        for account in data.overnights:
            key = f"overnight_{account.account_id}"
            if key in savings:
                continue
            savings.add(key)
            async_place_device(
                hass,
                entry,
                f"{portfolio_id}_overnight_{account.account_id}",
                async_group(hass, entry, GROUP_OVERNIGHT),
            )
            in_group.setdefault(GROUP_OVERNIGHT, []).extend(
                cls(coordinator, parent.id, account) for cls in OVERNIGHT_SENSORS
            )
        for account in data.fixed_terms:
            if account.account_id not in savings:
                savings.add(account.account_id)
                async_place_device(
                    hass,
                    entry,
                    f"{portfolio_id}_fixed_{account.account_id}",
                    async_group(hass, entry, GROUP_FIXED),
                )
                in_group.setdefault(GROUP_FIXED, []).extend(
                    cls(coordinator, parent.id, account) for cls in FIXED_TERM_SENSORS
                )
        for portfolio in data.wealth:
            key = f"wealth_{portfolio.portfolio_id}"
            if key in savings:
                continue
            savings.add(key)
            async_place_device(
                hass,
                entry,
                f"{portfolio_id}_wealth_{portfolio.portfolio_id}",
                async_group(hass, entry, GROUP_WEALTH),
            )
            in_group.setdefault(GROUP_WEALTH, []).extend(
                cls(coordinator, parent.id, portfolio) for cls in WEALTH_SENSORS
            )
        if data.credit_line and "credit" not in savings:
            savings.add("credit")
            async_place_device(
                hass, entry, f"{portfolio_id}_credit", async_group(hass, entry, GROUP_CREDIT)
            )
            in_group.setdefault(GROUP_CREDIT, []).extend(
                cls(coordinator, parent.id) for cls in CREDIT_SENSORS
            )
        if data.alerts and not alerts:
            in_general.append(ActiveAlertsSensor(coordinator, parent.id))
        for alert_id, alert in data.alerts.items():
            if alert_id not in alerts:
                alerts.add(alert_id)
                in_general.append(AlertSensor(coordinator, parent.id, alert))
        if in_general:
            async_add_entities(in_general, config_subentry_id=broker.subentry_id)
        for key, entities in in_group.items():
            async_add_entities(
                entities, config_subentry_id=async_group(hass, entry, key).subentry_id
            )

    @callback
    def _remove_stale() -> None:
        """Take out what Scalable no longer lists, where the options ask for it.

        A sold position goes with its device; a watchlist entry, a price alert
        and the value of a kind of security nobody holds any more go as
        entities, and the watchlist's and the alerts' device with the last of
        them. Read off the registries rather than off what this run has added,
        so that what an earlier run left behind goes as well. Whatever comes
        back - a position bought again - is added like a new one.

        What the recorder kept of them goes too: the states, through the
        recorder's own purge, and the long-term statistics, which a removed
        entity would otherwise leave behind for good - its statistic id is
        its entity id, so they are gathered here before the registries
        forget them.
        """
        data = coordinator.data
        prefix = coordinator.unique_prefix
        wanted = (
            {f"{prefix}_watch_{isin}_{cls._key}" for isin in data.watchlist for cls in WATCH_SENSORS}
            | {f"{prefix}_alert_{alert_id}" for alert_id in data.alerts}
            | {f"{prefix}_type_{type_key(p.security_type)}" for p in data.positions.values()}
        )
        entity_registry = er.async_get(hass)
        recorded: list[str] = []
        for entity in er.async_entries_for_config_entry(entity_registry, entry.entry_id):
            unique_id = entity.unique_id
            listed = unique_id.startswith(
                (f"{prefix}_watch_", f"{prefix}_alert_", f"{prefix}_type_")
            )
            if listed and unique_id not in wanted:
                recorded.append(entity.entity_id)
                entity_registry.async_remove(entity.entity_id)

        kept = {portfolio_id} | {f"{portfolio_id}_{isin}" for isin in data.positions}
        if data.watchlist:
            kept.add(f"{portfolio_id}_watchlist")
        if data.alerts:
            kept.add(f"{portfolio_id}_alerts")
        kept.update(f"{portfolio_id}_overnight_{a.account_id}" for a in data.overnights)
        kept.update(f"{portfolio_id}_fixed_{a.account_id}" for a in data.fixed_terms)
        kept.update(f"{portfolio_id}_wealth_{w.portfolio_id}" for w in data.wealth)
        if data.credit_line:
            kept.add(f"{portfolio_id}_credit")
        device_registry = dr.async_get(hass)
        for device in dr.async_entries_for_config_entry(device_registry, entry.entry_id):
            ours = {identifier for domain, identifier in device.identifiers if domain == DOMAIN}
            if ours and not ours & kept:
                recorded.extend(
                    e.entity_id
                    for e in er.async_entries_for_device(
                        entity_registry, device.id, include_disabled_entities=True
                    )
                )
                device_registry.async_remove_device(device.id)

        if recorded and "recorder" in hass.config.components:
            # Both are queued on the recorder's own thread; nothing here
            # waits for them. The statistics by id, the way the recorder's
            # own "clear statistics" does it; the states through the
            # service, which is the one public way to purge an entity.
            get_recorder(hass).async_clear_statistics(recorded)
            hass.async_create_task(
                hass.services.async_call(
                    "recorder", "purge_entities", {"entity_id": recorded}
                )
            )

        # So that whatever returns is added again rather than taken for known.
        for isin in [isin for isin in filed if isin not in data.positions]:
            del filed[isin]
        watched.intersection_update(data.watchlist)
        alerts.intersection_update(data.alerts)
        types.intersection_update(type_key(p.security_type) for p in data.positions.values())

    @callback
    def _update() -> None:
        if entry.options.get(CONF_REMOVE_STALE, False):
            _remove_stale()
        _add_new()

    _update()
    entry.async_on_unload(coordinator.async_add_listener(_update))


class _ScalableSensor(CoordinatorEntity[ScalableCoordinator], SensorEntity):
    _attr_has_entity_name = True

    def _monetary(self) -> None:
        self._attr_device_class = SensorDeviceClass.MONETARY
        self._attr_state_class = SensorStateClass.TOTAL
        self._attr_native_unit_of_measurement = EURO
        self._attr_suggested_display_precision = 2

    def _percentage(self) -> None:
        self._attr_state_class = SensorStateClass.MEASUREMENT
        self._attr_native_unit_of_measurement = PERCENTAGE
        self._attr_suggested_display_precision = 2


class PortfolioSensor(_ScalableSensor):
    """One figure of the whole portfolio."""

    entity_description: PortfolioSensorDescription

    def __init__(
        self, coordinator: ScalableCoordinator, description: PortfolioSensorDescription
    ) -> None:
        """Named after the portfolio."""
        super().__init__(coordinator)
        portfolio_id = coordinator.data.portfolio_id
        self.entity_description = description
        self._attr_unique_id = f"{coordinator.unique_prefix}_{description.key}"
        self._attr_device_info = _portfolio_device(coordinator)
        self.entity_id = f"sensor.{coordinator.prefix}_portfolio_{description.key}"

    @property
    def native_value(self) -> float | None:
        """The figure, as the last update found it."""
        return self.entity_description.value_fn(self.coordinator.data)

    @property
    def extra_state_attributes(self) -> dict[str, Any] | None:
        """What belongs beside the figure."""
        if (attributes_fn := self.entity_description.attributes_fn) is None:
            return None
        return attributes_fn(self.coordinator.data)


class LastUpdateSensor(_ScalableSensor):
    """When Scalable was last read successfully - a diagnostic on the Broker
    device, for an automation that wants to know how fresh the figures are.
    Not when Scalable last valued the portfolio: that is the total's own
    attribute, and on a Sunday it is two days old."""

    _attr_translation_key = "last_update"
    _attr_device_class = SensorDeviceClass.TIMESTAMP
    _attr_entity_category = EntityCategory.DIAGNOSTIC

    def __init__(self, coordinator: ScalableCoordinator) -> None:
        super().__init__(coordinator)
        self._attr_unique_id = f"{coordinator.unique_prefix}_last_update"
        self._attr_device_info = _portfolio_device(coordinator)
        self.entity_id = f"sensor.{coordinator.prefix}_last_update"

    @property
    def native_value(self):
        return self.coordinator.last_read


class TypeValueSensor(_ScalableSensor):
    """What the positions of one kind - stocks, ETFs, ... - are worth together."""

    def __init__(
        self, coordinator: ScalableCoordinator, key: str, security_type: str | None
    ) -> None:
        """One per kind of security the portfolio holds."""
        super().__init__(coordinator)
        portfolio_id = coordinator.data.portfolio_id
        self._key = key
        self._monetary()
        if key in KNOWN_TYPES or key == GROUP_OTHER:
            self._attr_translation_key = f"type_{key}"
        else:
            self._attr_name = security_type
        self._attr_unique_id = f"{coordinator.unique_prefix}_type_{key}"
        self._attr_device_info = _portfolio_device(coordinator)
        self.entity_id = f"sensor.{coordinator.prefix}_portfolio_type_{key}"

    def _positions(self) -> list[Position]:
        return [
            position
            for position in self.coordinator.data.positions.values()
            if type_key(position.security_type) == self._key
        ]

    @property
    def native_value(self) -> float | None:
        """The sum of their values - zero once the last one is sold."""
        return round(sum(position.value or 0 for position in self._positions()), 2)

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """How many, how much of the portfolio, and what they have made."""
        positions = self._positions()
        value = self.native_value or 0
        securities = self.coordinator.data.securities
        priced = [p for p in positions if p.gain is not None and p.invested]
        invested = sum(p.invested for p in priced)
        gain = sum(p.gain for p in priced)
        return {
            "positions": len(positions),
            "names": sorted(position.name for position in positions),
            "share_pct": round(value / securities * 100, 2) if securities else None,
            "invested": round(invested, 2) if priced else None,
            "return": round(gain, 2) if priced else None,
            "return_pct": round(gain / invested * 100, 2) if invested else None,
        }


# --- A position --------------------------------------------------------------------


class _PositionSensor(_ScalableSensor):
    """Something about one position - unavailable once it is sold."""

    _key: str

    def __init__(
        self, coordinator: ScalableCoordinator, parent_device_id: str, position: Position
    ) -> None:
        """One device per security, hanging off the portfolio's."""
        super().__init__(coordinator)
        portfolio_id = coordinator.data.portfolio_id
        self._isin = position.isin
        self._attr_translation_key = self._key
        self._attr_unique_id = f"{coordinator.unique_prefix}_{position.isin}_{self._key}"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, f"{portfolio_id}_{position.isin}")},
            name=position.name,
            manufacturer=MANUFACTURER,
            model=position.security_type,
            model_id=position.isin,
            via_device_id=parent_device_id,
            entry_type=DeviceEntryType.SERVICE,
        )
        self.entity_id = f"sensor.{coordinator.prefix}_{slugify(position.name)}_{self._key}"

    @property
    def position(self) -> Position | None:
        """This position in the last update - None once it has been sold."""
        return self.coordinator.data.positions.get(self._isin)

    @property
    def available(self) -> bool:
        """Only while the portfolio still holds it."""
        return super().available and self.position is not None

    def _value(self, position: Position) -> float | None:
        raise NotImplementedError

    def _attributes(self, position: Position) -> dict[str, Any] | None:
        return None

    @property
    def native_value(self) -> float | None:
        """This sensor's figure of the position."""
        return self._value(self.position) if self.position else None

    @property
    def extra_state_attributes(self) -> dict[str, Any] | None:
        """What belongs beside it."""
        return self._attributes(self.position) if self.position else None


class PositionValue(_PositionSensor):
    """What the position is worth - the figure under its name in the list."""

    _key = "value"

    def __init__(self, *args: Any) -> None:
        super().__init__(*args)
        self._monetary()

    def _value(self, position: Position) -> float | None:
        return position.value

    def _attributes(self, position: Position) -> dict[str, Any]:
        return {
            "isin": position.isin,
            "type": position.security_type,
            "quantity": position.quantity,
            # The purchase value again, for cards that draw a line from an attribute.
            "invested": position.invested,
            **_changes(position.quote, position.quantity),
        }


class PositionPrice(_PositionSensor):
    """The security's price."""

    _key = "price"

    def __init__(self, *args: Any) -> None:
        super().__init__(*args)
        self._monetary()

    def _value(self, position: Position) -> float | None:
        return _round(position.quote.price, 4)

    def _attributes(self, position: Position) -> dict[str, Any]:
        quote = position.quote
        return {
            "isin": position.isin,
            "bid": quote.bid,
            "ask": quote.ask,
            "price_time": quote.time,
            "outdated": quote.outdated,
            **_changes(quote),
        }


class PositionQuantity(_PositionSensor):
    """How many units."""

    _key = "quantity"
    _attr_state_class = SensorStateClass.MEASUREMENT

    def _value(self, position: Position) -> float | None:
        return position.quantity


class PositionChangeDay(_PositionSensor):
    """The percentage beside the price: the last trading day against the close before."""

    _key = "change_day"

    def __init__(self, *args: Any) -> None:
        super().__init__(*args)
        self._percentage()

    def _value(self, position: Position) -> float | None:
        return _day_percent(position.quote)


class PositionInvested(_PositionSensor):
    """What the units held cost - "bei Kauf"."""

    _key = "invested"

    def __init__(self, *args: Any) -> None:
        super().__init__(*args)
        self._monetary()

    def _value(self, position: Position) -> float | None:
        return position.invested

    def _attributes(self, position: Position) -> dict[str, Any]:
        return {"average_price": _round(position.average_price, 4)}


class PositionReturn(_PositionSensor):
    """Unrealised return since purchase, in euros."""

    _key = "return"

    def __init__(self, *args: Any) -> None:
        super().__init__(*args)
        self._monetary()

    def _value(self, position: Position) -> float | None:
        return position.gain


class PositionReturnPercent(_PositionSensor):
    """The same, in percent of what was paid."""

    _key = "return_pct"

    def __init__(self, *args: Any) -> None:
        super().__init__(*args)
        self._percentage()

    def _value(self, position: Position) -> float | None:
        return _percent(position.gain_fraction)


class PositionOpenOrders(_PositionSensor):
    """The small clock beside a position: orders that have not run yet."""

    _key = "open_orders"
    _attr_state_class = SensorStateClass.MEASUREMENT

    def _value(self, position: Position) -> float | None:
        return len(position.orders)

    def _attributes(self, position: Position) -> dict[str, Any]:
        return {
            "orders": [
                {
                    "side": order.side,
                    "quantity": order.quantity,
                    "limit": order.limit,
                    "stop": order.stop,
                    "status": order.status,
                }
                for order in position.orders
            ]
        }


POSITION_SENSORS: tuple[type[_PositionSensor], ...] = (
    PositionValue,
    PositionPrice,
    PositionQuantity,
    PositionChangeDay,
    PositionInvested,
    PositionReturn,
    PositionReturnPercent,
    PositionOpenOrders,
)


# --- The watchlist -----------------------------------------------------------------


class _WatchSensor(_ScalableSensor):
    """Something about one watchlist entry - unavailable once it is taken off."""

    _key: str

    def __init__(
        self, coordinator: ScalableCoordinator, parent_device_id: str, item: WatchItem
    ) -> None:
        """All entries share one device, the watchlist."""
        super().__init__(coordinator)
        portfolio_id = coordinator.data.portfolio_id
        self._isin = item.isin
        self._attr_translation_key = f"watch_{self._key}"
        self._attr_translation_placeholders = {"name": item.name}
        self._attr_unique_id = f"{coordinator.unique_prefix}_watch_{item.isin}_{self._key}"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, f"{portfolio_id}_watchlist")},
            name=f"{coordinator.entry_name} {device_word(coordinator.hass, 'watchlist')}",
            manufacturer=MANUFACTURER,
            model="Watchlist",
            via_device_id=parent_device_id,
            entry_type=DeviceEntryType.SERVICE,
        )
        self.entity_id = f"sensor.{coordinator.prefix}_watchlist_{slugify(item.name)}_{self._key}"

    @property
    def item(self) -> WatchItem | None:
        """This entry in the last update."""
        return self.coordinator.data.watchlist.get(self._isin)

    @property
    def available(self) -> bool:
        """Only while it is on the watchlist."""
        return super().available and self.item is not None


class WatchPrice(_WatchSensor):
    """The price in the watchlist's last column."""

    _key = "price"

    def __init__(self, *args: Any) -> None:
        super().__init__(*args)
        self._monetary()

    @property
    def native_value(self) -> float | None:
        """The mid price."""
        return _round(self.item.quote.price, 4) if self.item else None

    @property
    def extra_state_attributes(self) -> dict[str, Any] | None:
        """The quote around it, and how one unit moved per period."""
        if (item := self.item) is None:
            return None
        return {
            "isin": item.isin,
            "type": item.security_type,
            "bid": item.quote.bid,
            "ask": item.quote.ask,
            "price_time": item.quote.time,
            "outdated": item.quote.outdated,
            **_changes(item.quote),
        }


class WatchChangeDay(_WatchSensor):
    """The percentage in the watchlist."""

    _key = "change_day"

    def __init__(self, *args: Any) -> None:
        super().__init__(*args)
        self._percentage()

    @property
    def native_value(self) -> float | None:
        """The last trading day against the close before."""
        return _day_percent(self.item.quote) if self.item else None


WATCH_SENSORS: tuple[type[_WatchSensor], ...] = (WatchPrice, WatchChangeDay)


# --- The savings products ----------------------------------------------------------
#
# The overnight account and every fixed-term account are devices of their own,
# hanging off the portfolio's like the watchlist does. Their rates are
# fractions at Scalable and percentages here.


def _percent_of(fraction: float | None) -> float | None:
    return _round(fraction * 100, 4) if isinstance(fraction, (int, float)) else None


@callback
def _async_carry_over_overnight(
    hass: HomeAssistant, entry: ConfigEntry, coordinator: ScalableCoordinator
) -> None:
    """Up to 2.0.0 there was one overnight account, under ids without the
    account's own: the device "<portfolio>_overnight", the entities
    "<prefix>_overnight_<key>". Those carry over to the first account
    Scalable lists now - the only one an installation from then could have
    had - so the entities keep their ids and their history."""
    accounts = coordinator.data.overnights
    if not accounts:
        return
    first = accounts[0]
    portfolio_id = coordinator.data.portfolio_id
    device_registry = dr.async_get(hass)
    # Looked up among this entry's own devices: the registry's lookup by
    # identifier alone is on its way out, identifiers not being unique
    # across entries any more.
    legacy = (DOMAIN, f"{portfolio_id}_overnight")
    for device in dr.async_entries_for_config_entry(device_registry, entry.entry_id):
        if legacy in device.identifiers:
            device_registry.async_update_device(
                device.id, new_identifiers={(DOMAIN, f"{portfolio_id}_overnight_{first.account_id}")}
            )
            break
    entity_registry = er.async_get(hass)
    for cls in OVERNIGHT_SENSORS:
        old_id = f"{coordinator.unique_prefix}_overnight_{cls._key}"
        entity_id = entity_registry.async_get_entity_id("sensor", DOMAIN, old_id)
        if entity_id is None:
            continue
        entity_registry.async_update_entity(
            entity_id, new_unique_id=f"{coordinator.unique_prefix}_overnight_{first.account_id}_{cls._key}"
        )


class _OvernightSensor(_ScalableSensor):
    """Something about one overnight account - unavailable once it is gone."""

    _key: str

    def __init__(
        self, coordinator: ScalableCoordinator, parent_device_id: str, account: Overnight
    ) -> None:
        super().__init__(coordinator)
        portfolio_id = coordinator.data.portfolio_id
        self._account_id = account.account_id
        self._attr_translation_key = f"overnight_{self._key}"
        self._attr_unique_id = f"{coordinator.unique_prefix}_overnight_{account.account_id}_{self._key}"
        kind = f", {account.owner_kind}" if account.owner_kind and account.owner_kind != "personal" else ""
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, f"{portfolio_id}_overnight_{account.account_id}")},
            # Named the way Scalable's app names it - "Tagesgeld junior",
            # "Tagesgeld Anna" - like a position is named after its security.
            name=account.label or account.name,
            manufacturer=MANUFACTURER,
            model=f"Overnight savings{kind}",
            model_id=account.account_id,
            via_device_id=parent_device_id,
            entry_type=DeviceEntryType.SERVICE,
        )
        # The first account keeps the ids a single one had; a further one
        # is told apart by its name and the start of its id, like a
        # fixed-term account.
        first = coordinator.data.overnights[0].account_id == account.account_id
        self.entity_id = (
            f"sensor.{coordinator.prefix}_overnight_{self._key}"
            if first
            else f"sensor.{coordinator.prefix}_overnight_{slugify(account.name)}_{slugify(account.account_id)[:6]}_{self._key}"
        )

    @property
    def account(self) -> Overnight | None:
        return next(
            (item for item in self.coordinator.data.overnights if item.account_id == self._account_id),
            None,
        )

    @property
    def available(self) -> bool:
        return super().available and self.account is not None

    def _value(self, account: Overnight) -> float | None:
        raise NotImplementedError

    def _attributes(self, account: Overnight) -> dict[str, Any] | None:
        return None

    @property
    def native_value(self) -> float | None:
        return self._value(self.account) if self.account else None

    @property
    def extra_state_attributes(self) -> dict[str, Any] | None:
        return self._attributes(self.account) if self.account else None


class OvernightBalance(_OvernightSensor):
    """What is on the overnight account."""

    _key = "balance"

    def __init__(self, *args: Any) -> None:
        super().__init__(*args)
        self._monetary()

    def _value(self, account: Overnight) -> float | None:
        return account.balance

    def _attributes(self, account: Overnight) -> dict[str, Any]:
        return {
            "account_name": account.name,
            "owner_kind": account.owner_kind,
            "active": account.active,
            "interest_bearing": account.interest_bearing,
            "lifetime_interest": account.lifetime_interest,
        }


class OvernightInterestRate(_OvernightSensor):
    """The account's interest rate, in percent per year."""

    _key = "interest_rate"

    def __init__(self, *args: Any) -> None:
        super().__init__(*args)
        self._percentage()

    def _value(self, account: Overnight) -> float | None:
        return _percent_of(account.interest_rate)


class OvernightAccrued(_OvernightSensor):
    """Interest run up since the last payout."""

    _key = "accrued"

    def __init__(self, *args: Any) -> None:
        super().__init__(*args)
        self._monetary()

    def _value(self, account: Overnight) -> float | None:
        return account.accrued

    def _attributes(self, account: Overnight) -> dict[str, Any]:
        return {"lifetime_interest": account.lifetime_interest}


class OvernightNextPayout(_OvernightSensor):
    """What the next payout is expected to bring, and when."""

    _key = "next_payout"

    def __init__(self, *args: Any) -> None:
        super().__init__(*args)
        self._monetary()

    def _value(self, account: Overnight) -> float | None:
        return account.next_payout

    def _attributes(self, account: Overnight) -> dict[str, Any]:
        return {"next_payout_date": account.next_payout_date}


OVERNIGHT_SENSORS: tuple[type[_OvernightSensor], ...] = (
    OvernightBalance,
    OvernightInterestRate,
    OvernightAccrued,
    OvernightNextPayout,
)


class _FixedTermSensor(_ScalableSensor):
    """Something about one fixed-term account - unavailable once it is gone."""

    _key: str

    def __init__(
        self, coordinator: ScalableCoordinator, parent_device_id: str, account: FixedTerm
    ) -> None:
        super().__init__(coordinator)
        portfolio_id = coordinator.data.portfolio_id
        self._account_id = account.account_id
        self._attr_translation_key = f"fixed_term_{self._key}"
        self._attr_unique_id = f"{coordinator.unique_prefix}_fixed_{account.account_id}_{self._key}"
        term = f"{account.months} months" if account.months else "Fixed-term"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, f"{portfolio_id}_fixed_{account.account_id}")},
            name=f"{coordinator.entry_name} {account.name}",
            manufacturer=MANUFACTURER,
            model=f"Fixed-term, {term}" if account.months else term,
            model_id=account.account_id,
            via_device_id=parent_device_id,
            entry_type=DeviceEntryType.SERVICE,
        )
        self.entity_id = (
            f"sensor.{coordinator.prefix}_{slugify(account.name)}_{slugify(account.account_id)[:6]}_{self._key}"
        )

    @property
    def account(self) -> FixedTerm | None:
        return next(
            (item for item in self.coordinator.data.fixed_terms if item.account_id == self._account_id),
            None,
        )

    @property
    def available(self) -> bool:
        return super().available and self.account is not None

    def _value(self, account: FixedTerm) -> Any:
        raise NotImplementedError

    def _attributes(self, account: FixedTerm) -> dict[str, Any] | None:
        return None

    @property
    def native_value(self) -> Any:
        return self._value(self.account) if self.account else None

    @property
    def extra_state_attributes(self) -> dict[str, Any] | None:
        return self._attributes(self.account) if self.account else None


class FixedTermAmount(_FixedTermSensor):
    """What was put into the account."""

    _key = "amount"

    def __init__(self, *args: Any) -> None:
        super().__init__(*args)
        self._monetary()

    def _value(self, account: FixedTerm) -> float | None:
        return account.amount

    def _attributes(self, account: FixedTerm) -> dict[str, Any]:
        return {
            "account_name": account.name,
            "state": account.state,
            "months": account.months,
            "start": account.start,
            "maturity": account.maturity,
            "auto_renewal": account.auto_renewal,
            "estimated_payout": account.payout,
        }


class FixedTermInterestRate(_FixedTermSensor):
    """The nominal interest rate, in percent per year."""

    _key = "interest_rate"

    def __init__(self, *args: Any) -> None:
        super().__init__(*args)
        self._percentage()

    def _value(self, account: FixedTerm) -> float | None:
        return _percent_of(account.nominal_rate)

    def _attributes(self, account: FixedTerm) -> dict[str, Any]:
        return {"effective_rate": _percent_of(account.effective_rate)}


class FixedTermAccrued(_FixedTermSensor):
    """Gross interest run up so far."""

    _key = "accrued"

    def __init__(self, *args: Any) -> None:
        super().__init__(*args)
        self._monetary()
        self._attr_suggested_display_precision = 4

    def _value(self, account: FixedTerm) -> float | None:
        return account.accrued

    def _attributes(self, account: FixedTerm) -> dict[str, Any]:
        return {"estimated_payout": account.payout}


class FixedTermMaturity(_FixedTermSensor):
    """When the term ends."""

    _key = "maturity"
    _attr_device_class = SensorDeviceClass.TIMESTAMP

    def _value(self, account: FixedTerm) -> Any:
        return account.maturity

    def _attributes(self, account: FixedTerm) -> dict[str, Any]:
        return {"start": account.start, "months": account.months, "auto_renewal": account.auto_renewal}


class _CreditSensor(_ScalableSensor):
    """Something about the securities credit line - one device for it,
    unavailable once no line is set up any more."""

    _key: str

    def __init__(self, coordinator: ScalableCoordinator, parent_device_id: str) -> None:
        super().__init__(coordinator)
        portfolio_id = coordinator.data.portfolio_id
        self._attr_translation_key = f"credit_{self._key}"
        self._attr_unique_id = f"{coordinator.unique_prefix}_credit_{self._key}"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, f"{portfolio_id}_credit")},
            name=f"{coordinator.entry_name} {device_word(coordinator.hass, 'credit')}",
            manufacturer=MANUFACTURER,
            model="Credit",
            via_device_id=parent_device_id,
            entry_type=DeviceEntryType.SERVICE,
        )
        self.entity_id = f"sensor.{coordinator.prefix}_credit_{self._key}"
        self._monetary()

    @property
    def available(self) -> bool:
        return super().available and bool(self.coordinator.data.credit_line)

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        data = self.coordinator.data
        return {
            "credit_line": data.credit_line,
            "used": data.credit_used,
            "available": round((data.credit_line or 0) - (data.credit_used or 0), 2),
        }


class CreditUsed(_CreditSensor):
    """What is drawn on the credit line."""

    _key = "used"

    @property
    def native_value(self) -> float | None:
        return self.coordinator.data.credit_used


class CreditLine(_CreditSensor):
    """The credit line itself."""

    _key = "line"

    @property
    def native_value(self) -> float | None:
        return self.coordinator.data.credit_line


class CreditAvailable(_CreditSensor):
    """What is left of it."""

    _key = "available"

    @property
    def native_value(self) -> float | None:
        data = self.coordinator.data
        if not data.credit_line:
            return None
        return round(data.credit_line - (data.credit_used or 0), 2)


CREDIT_SENSORS: tuple[type[_CreditSensor], ...] = (CreditUsed, CreditLine, CreditAvailable)


FIXED_TERM_SENSORS: tuple[type[_FixedTermSensor], ...] = (
    FixedTermAmount,
    FixedTermInterestRate,
    FixedTermAccrued,
    FixedTermMaturity,
)


# --- Wealth ------------------------------------------------------------------------

# A managed portfolio is a device of its own beside the broker's. Scalable says
# what it is worth and what it has made, and nothing about what is in it.


class _WealthSensor(_ScalableSensor):
    """Something about one Wealth portfolio - unavailable once it is gone."""

    _key: str

    def __init__(
        self, coordinator: ScalableCoordinator, parent_device_id: str, wealth: Wealth
    ) -> None:
        super().__init__(coordinator)
        portfolio_id = coordinator.data.portfolio_id
        self._wealth_id = wealth.portfolio_id
        self._attr_translation_key = f"wealth_{self._key}"
        self._attr_unique_id = f"{coordinator.unique_prefix}_wealth_{wealth.portfolio_id}_{self._key}"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, f"{portfolio_id}_wealth_{wealth.portfolio_id}")},
            name=f"{coordinator.entry_name} {wealth.name}",
            manufacturer=MANUFACTURER,
            model="Wealth",
            model_id=wealth.portfolio_id,
            via_device_id=parent_device_id,
            entry_type=DeviceEntryType.SERVICE,
        )
        # "Wealth Portfolio" is what Scalable calls one unless the user names
        # it: no second "wealth" in front of that.
        name = slugify(wealth.name)
        if not name.startswith("wealth"):
            name = f"wealth_{name}"
        self.entity_id = (
            f"sensor.{coordinator.prefix}_{name}_{slugify(wealth.portfolio_id)[:6]}_{self._key}"
        )

    @property
    def wealth(self) -> Wealth | None:
        return next(
            (item for item in self.coordinator.data.wealth if item.portfolio_id == self._wealth_id),
            None,
        )

    @property
    def available(self) -> bool:
        return super().available and self.wealth is not None

    def _value(self, wealth: Wealth) -> float | None:
        raise NotImplementedError

    def _attributes(self, wealth: Wealth) -> dict[str, Any] | None:
        return None

    @property
    def native_value(self) -> float | None:
        return self._value(self.wealth) if self.wealth else None

    @property
    def extra_state_attributes(self) -> dict[str, Any] | None:
        return self._attributes(self.wealth) if self.wealth else None


class WealthValue(_WealthSensor):
    """What the portfolio is worth."""

    _key = "value"

    def __init__(self, *args: Any) -> None:
        super().__init__(*args)
        self._monetary()

    def _value(self, wealth: Wealth) -> float | None:
        return wealth.value

    def _attributes(self, wealth: Wealth) -> dict[str, Any]:
        return {
            "portfolio_name": wealth.name,
            "type": wealth.kind,
            "invested": wealth.invested,
            "valuation_time": wealth.as_of,
        }


class WealthReturn(_WealthSensor):
    """What it has made, in euros."""

    _key = "return"

    def __init__(self, *args: Any) -> None:
        super().__init__(*args)
        self._monetary()

    def _value(self, wealth: Wealth) -> float | None:
        return wealth.gain


class WealthReturnPct(_WealthSensor):
    """The simple rate of return, in percent."""

    _key = "return_pct"

    def __init__(self, *args: Any) -> None:
        super().__init__(*args)
        self._percentage()

    def _value(self, wealth: Wealth) -> float | None:
        return _percent(wealth.simple_return)


class WealthTimeWeightedReturn(_WealthSensor):
    """The time-weighted return, in percent: the portfolio's own performance,
    with the effect of deposits and withdrawals taken out."""

    _key = "time_weighted_return"

    def __init__(self, *args: Any) -> None:
        super().__init__(*args)
        self._percentage()

    def _value(self, wealth: Wealth) -> float | None:
        return _percent(wealth.time_weighted_return)


WEALTH_SENSORS: tuple[type[_WealthSensor], ...] = (
    WealthValue,
    WealthReturn,
    WealthReturnPct,
    WealthTimeWeightedReturn,
)


# --- Price alerts ------------------------------------------------------------------


def _alerts_device(coordinator: ScalableCoordinator, parent_device_id: str) -> DeviceInfo:
    return DeviceInfo(
        identifiers={(DOMAIN, f"{coordinator.data.portfolio_id}_alerts")},
        name=f"{coordinator.entry_name} {device_word(coordinator.hass, 'alerts')}",
        manufacturer=MANUFACTURER,
        model="Price alerts",
        via_device_id=parent_device_id,
        entry_type=DeviceEntryType.SERVICE,
    )


def _current_price(portfolio: Portfolio, identifier: str) -> float | None:
    """The security's price, where a position or the watchlist has one anyway."""
    for known in (portfolio.positions, portfolio.watchlist):
        if identifier in known:
            return known[identifier].quote.price
    return None


class ActiveAlertsSensor(_ScalableSensor):
    """How many price alerts are still waiting."""

    _attr_translation_key = "alerts_active"
    _attr_state_class = SensorStateClass.MEASUREMENT

    def __init__(self, coordinator: ScalableCoordinator, parent_device_id: str) -> None:
        """One for the whole list."""
        super().__init__(coordinator)
        self._attr_unique_id = f"{coordinator.unique_prefix}_alerts_active"
        self._attr_device_info = _alerts_device(coordinator, parent_device_id)
        self.entity_id = f"sensor.{coordinator.prefix}_alerts_active"

    @property
    def native_value(self) -> int:
        """Alerts that have not triggered yet."""
        return sum(1 for alert in self.coordinator.data.alerts.values() if alert.active)

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """The ones that have."""
        return {
            "triggered": sum(
                1 for alert in self.coordinator.data.alerts.values() if alert.triggered
            )
        }


class AlertSensor(_ScalableSensor):
    """One price alert: the price it waits for, and whether it has been reached."""

    _attr_translation_key = "alert"

    def __init__(
        self, coordinator: ScalableCoordinator, parent_device_id: str, alert: Alert
    ) -> None:
        """All alerts share one device."""
        super().__init__(coordinator)
        self._alert_id = alert.alert_id
        self._monetary()
        price = f"{alert.price:g}" if alert.price is not None else ""
        self._attr_translation_placeholders = {"name": alert.name, "price": price}
        self._attr_unique_id = f"{coordinator.unique_prefix}_alert_{alert.alert_id}"
        self._attr_device_info = _alerts_device(coordinator, parent_device_id)
        self.entity_id = f"sensor.{coordinator.prefix}_alert_{slugify(f'{alert.name} {price}')}"

    @property
    def alert(self) -> Alert | None:
        """This alert in the last update - None once it is deleted."""
        return self.coordinator.data.alerts.get(self._alert_id)

    @property
    def available(self) -> bool:
        """Only while Scalable still lists it."""
        return super().available and self.alert is not None

    @property
    def native_value(self) -> float | None:
        """The price the alert waits for."""
        return self.alert.price if self.alert else None

    @property
    def extra_state_attributes(self) -> dict[str, Any] | None:
        """Which security, which way, and how far the price still is."""
        if (alert := self.alert) is None:
            return None
        current = _current_price(self.coordinator.data, alert.identifier)
        distance = (
            round((alert.price - current) / current * 100, 2)
            if current and alert.price is not None
            else None
        )
        return {
            "isin": alert.identifier,
            "type": alert.security_type,
            "direction": alert.direction,
            "active": alert.active,
            "triggered": alert.triggered is not None,
            "triggered_time": alert.triggered,
            "current_price": current,
            "distance_pct": distance,
        }
