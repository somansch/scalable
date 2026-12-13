"""Groups: config subentries that sort the entry's devices on the integration page.

Home Assistant shows every subentry of an entry as a group with its devices
inside, one level deep. The groups follow Scalable's products: Broker holds the
broker itself, the watchlist and the price alerts; every kind of security the
portfolio holds - stocks, ETFs, ... - gets a group of its own beside it, titled
"Broker · Stocks" since a group cannot sit inside another; the overnight
account, the fixed-term deposits, the credit line and the Wealth portfolios
have one each. A group is
created when it is first needed. Its key is its unique_id; its title is only a
starting point - in the language Home Assistant is set to - and the user's to
rename.
"""

from __future__ import annotations

from types import MappingProxyType

from homeassistant.config_entries import ConfigEntry, ConfigSubentry
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers import device_registry as dr, entity_registry as er
from homeassistant.util import slugify

from .const import DOMAIN

SUBENTRY_TYPE_GROUP = "group"
GROUP_BROKER = "broker"
GROUP_OVERNIGHT = "overnight"
GROUP_FIXED = "fixed"
GROUP_CREDIT = "credit"
GROUP_WEALTH = "wealth"
GROUP_OTHER = "other"

# The kinds of security Scalable names, under the titles their groups start
# with. A kind that is not listed gets a group titled with Scalable's own name
# for it, behind the broker's.
KIND_TITLES = {
    "stock": "Stocks",
    "etf": "ETFs",
    "etc": "ETCs",
    "etn": "ETNs",
    "etp": "ETPs",
    "fund": "Funds",
    "bond": "Bonds",
    "derivative": "Derivatives",
    "crypto": "Crypto",
    GROUP_OTHER: "Other",
}
PRODUCT_TITLES = {
    GROUP_BROKER: "Broker",
    GROUP_OVERNIGHT: "Overnight savings",
    GROUP_FIXED: "Fixed-term deposits",
    GROUP_CREDIT: "Credit",
    GROUP_WEALTH: "Wealth",
}


# The same titles, and the words in a device's name, in the other languages the
# integration speaks - the words the card uses. English is the tables above.
DEVICE_WORDS = {"watchlist": "Watchlist", "alerts": "Price alerts", "credit": "Credit"}
TRANSLATED = {
    "de": {
        "stock": "Aktien", "etf": "ETFs", "etc": "ETCs", "etn": "ETNs", "etp": "ETPs",
        "fund": "Fonds", "bond": "Anleihen", "derivative": "Derivate", "crypto": "Crypto",
        GROUP_OTHER: "Sonstige",
        GROUP_BROKER: "Broker", GROUP_OVERNIGHT: "Tagesgeld", GROUP_FIXED: "Festgelder",
        GROUP_CREDIT: "Credit", GROUP_WEALTH: "Wealth",
        "device_watchlist": "Watchlist", "device_alerts": "Preisalarme", "device_credit": "Credit",
    },
    "fr": {
        "stock": "Actions", "etf": "ETF", "etc": "ETC", "etn": "ETN", "etp": "ETP",
        "fund": "Fonds", "bond": "Obligations", "derivative": "Produits dérivés", "crypto": "Crypto",
        GROUP_OTHER: "Autres",
        GROUP_BROKER: "Broker", GROUP_OVERNIGHT: "Compte épargne", GROUP_FIXED: "Dépôts à terme",
        GROUP_CREDIT: "Crédit", GROUP_WEALTH: "Wealth",
        "device_watchlist": "Watchlist", "device_alerts": "Alertes de prix", "device_credit": "Crédit",
    },
    "it": {
        "stock": "Azioni", "etf": "ETF", "etc": "ETC", "etn": "ETN", "etp": "ETP",
        "fund": "Fondi", "bond": "Obbligazioni", "derivative": "Derivati", "crypto": "Crypto",
        GROUP_OTHER: "Altro",
        GROUP_BROKER: "Broker", GROUP_OVERNIGHT: "Conto deposito", GROUP_FIXED: "Depositi vincolati",
        GROUP_CREDIT: "Credito", GROUP_WEALTH: "Wealth",
        "device_watchlist": "Watchlist", "device_alerts": "Avvisi di prezzo", "device_credit": "Credito",
    },
    "es": {
        "stock": "Acciones", "etf": "ETF", "etc": "ETC", "etn": "ETN", "etp": "ETP",
        "fund": "Fondos", "bond": "Bonos", "derivative": "Derivados", "crypto": "Crypto",
        GROUP_OTHER: "Otros",
        GROUP_BROKER: "Broker", GROUP_OVERNIGHT: "Cuenta de ahorro", GROUP_FIXED: "Depósitos a plazo fijo",
        GROUP_CREDIT: "Crédito", GROUP_WEALTH: "Wealth",
        "device_watchlist": "Watchlist", "device_alerts": "Alertas de precio", "device_credit": "Crédito",
    },
    "nl": {
        "stock": "Aandelen", "etf": "ETF's", "etc": "ETC's", "etn": "ETN's", "etp": "ETP's",
        "fund": "Fondsen", "bond": "Obligaties", "derivative": "Derivaten", "crypto": "Crypto",
        GROUP_OTHER: "Overig",
        GROUP_BROKER: "Broker", GROUP_OVERNIGHT: "Spaarrekening", GROUP_FIXED: "Termijndeposito's",
        GROUP_CREDIT: "Krediet", GROUP_WEALTH: "Wealth",
        "device_watchlist": "Watchlist", "device_alerts": "Prijsalarmen", "device_credit": "Krediet",
    },
}


def language_of(hass: HomeAssistant) -> str:
    """The language Home Assistant is set to, as one of ours - else English."""
    language = (hass.config.language or "en").split("-")[0].lower()
    return language if language in TRANSLATED else "en"


def _word(key: str, language: str) -> str | None:
    """A product's or a kind's title in `language`, None for a key not listed."""
    if language in TRANSLATED and key in TRANSLATED[language]:
        return TRANSLATED[language][key]
    return PRODUCT_TITLES.get(key) or KIND_TITLES.get(key)


def group_title(key: str, security_type: str | None = None, language: str = "en") -> str:
    """The title a group starts with."""
    if key in PRODUCT_TITLES:
        return _word(key, language)
    return f"{_word(GROUP_BROKER, language)} · {_word(key, language) or security_type or key}"


def device_word(hass: HomeAssistant, key: str) -> str:
    """What stands behind the entry's name in the name of the watchlist's, the
    price alerts' or the credit line's device."""
    return TRANSLATED.get(language_of(hass), {}).get(f"device_{key}") or DEVICE_WORDS[key]


def type_key(security_type: str | None) -> str:
    """The key of the kind of security Scalable calls `security_type`."""
    return slugify(security_type) if security_type else GROUP_OTHER


@callback
def async_group(
    hass: HomeAssistant, entry: ConfigEntry, key: str, security_type: str | None = None
) -> ConfigSubentry:
    """The group with this key, created if this is the first time it is needed."""
    for subentry in entry.subentries.values():
        if subentry.subentry_type == SUBENTRY_TYPE_GROUP and subentry.unique_id == key:
            return subentry
    subentry = ConfigSubentry(
        data=MappingProxyType({}),
        subentry_type=SUBENTRY_TYPE_GROUP,
        title=group_title(key, security_type, language_of(hass)),
        unique_id=key,
    )
    hass.config_entries.async_add_subentry(entry, subentry)
    return subentry


@callback
def async_carry_over_groups(hass: HomeAssistant, entry: ConfigEntry) -> None:
    """Bring the groups of an earlier version into the product scheme.

    Up to 1.0.x the broker, the watchlist and the alerts sat under General and
    a kind of security under its bare name. General becomes the Broker group -
    its key changes, so the devices follow without moving - and a kind's group
    is retitled behind the broker. A title the user has changed is left alone.

    A group that still carries its starting title in another of our languages
    - English from before 3.1.0, or the one Home Assistant was set to when it
    was made - takes the title in Home Assistant's language.
    """
    for subentry in list(entry.subentries.values()):
        if subentry.subentry_type != SUBENTRY_TYPE_GROUP:
            continue
        if subentry.unique_id == "general":
            hass.config_entries.async_update_subentry(
                entry,
                subentry,
                unique_id=GROUP_BROKER,
                title=PRODUCT_TITLES[GROUP_BROKER] if subentry.title == "General" else subentry.title,
            )
        elif subentry.unique_id in KIND_TITLES and subentry.title == KIND_TITLES[subentry.unique_id]:
            hass.config_entries.async_update_subentry(
                entry, subentry, title=group_title(subentry.unique_id)
            )
    language = language_of(hass)
    for subentry in list(entry.subentries.values()):
        key = subentry.unique_id
        if subentry.subentry_type != SUBENTRY_TYPE_GROUP or not key:
            continue
        if key not in PRODUCT_TITLES and key not in KIND_TITLES:
            continue
        wanted = group_title(key, None, language)
        starts = {group_title(key, None, other) for other in ("en", *TRANSLATED)}
        if subentry.title != wanted and subentry.title in starts:
            hass.config_entries.async_update_subentry(entry, subentry, title=wanted)


@callback
def async_place_device(
    hass: HomeAssistant, entry: ConfigEntry, identifier: str, group: ConfigSubentry
) -> None:
    """Move a device that already exists, and its entities, into `group`.

    A device that does not exist yet needs nothing: it is created in its group.
    One that does may sit elsewhere - set up before there were groups, or filed
    under Other because Scalable had not said yet what kind of security it is.
    """
    device_registry = dr.async_get(hass)
    device = next(
        (
            device
            for device in dr.async_entries_for_config_entry(device_registry, entry.entry_id)
            if (DOMAIN, identifier) in device.identifiers
        ),
        None,
    )
    if device is None:
        return
    if device.config_subentry_id != group.subentry_id:
        device_registry.async_update_device(
            device.id, new_config_subentry_id=group.subentry_id
        )
    entity_registry = er.async_get(hass)
    for entity in er.async_entries_for_device(
        entity_registry, device.id, include_disabled_entities=True
    ):
        if (
            entity.config_entry_id == entry.entry_id
            and entity.config_subentry_id != group.subentry_id
        ):
            entity_registry.async_update_entity(
                entity.entity_id, config_subentry_id=group.subentry_id
            )
