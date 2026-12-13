---
title: "Entitäten"
description: "Jedes Gerät und jede Entität, die die Integration anlegt, mit ihren Attributen."
---

Die Integrationsseite fasst die Geräte in Gruppen zusammen:

| Gruppe | Geräte |
|---|---|
| **Broker** | *‹Name› Broker*, *‹Name› Watchlist*, *‹Name› Preisalarme* |
| **Broker · Aktien**, **Broker · ETFs**, … | ein Gerät je Position, unter ihrer Wertpapierart |
| **Tagesgeld** | ein Gerät je Tagesgeldkonto, das Scalable herausgibt |
| **Festgelder** | ein Gerät je Festgeldkonto |
| **Credit** | *‹Name› Credit* |
| **Wealth** | ein Gerät je Wealth-Portfolio |

Eine Gruppe erscheint, sobald sie zum ersten Mal gebraucht wird - eine Wertpapierart mit der ersten Position dieser Art, ein Produkt, wenn das Konto es hat. Home Assistant zeigt eine Ebene von Gruppen, deshalb steht eine Wertpapierart neben der Gruppe des Brokers und nicht in ihr. Gruppen lassen sich umbenennen; die Gruppen einer früheren Version werden übernommen. Gruppen- und Gerätenamen stehen in der Sprache, auf die Home Assistant eingestellt ist.

Die Entity-IDs unten gehen vom Namen *Scalable* aus.

## Broker

| Entität | Was sie ist |
|---|---|
| `sensor.scalable_portfolio_total` | Gesamtwert, einschließlich Guthaben |
| `sensor.scalable_portfolio_cash` | Guthaben; Attribute `buying_power`, `pending_buy_orders` |
| `sensor.scalable_portfolio_estimated_taxes` | Die Steuern, die Scalable schätzt, so wie die Schnittstelle sie zusammen mit dem Guthaben nennt |
| `sensor.scalable_portfolio_securities` | Wert aller Wertpapiere |
| `sensor.scalable_portfolio_crypto` | Wert aller Kryptowährungen |
| `sensor.scalable_portfolio_change_day` / `_week` / `_month` / `_3_months` / `_6_months` / `_ytd` / `_year` / `_since_buy` | Die Veränderung in Euro je Zeitraum, wie der Schalter der Web-App sie zeigt |
| `sensor.scalable_portfolio_invested` | Kaufwert aller Positionen |
| `sensor.scalable_portfolio_return` / `_return_pct` | Unrealisierte Rendite aller Positionen |
| `sensor.scalable_portfolio_type_stock`, `_type_etf`, … | Wert je Wertpapierart; Attribute `positions`, `names`, `share_pct`, `invested`, `return`, `return_pct` |
| `sensor.scalable_last_update` | Wann Scalable zuletzt erfolgreich gelesen wurde (Diagnose) |
| `number.scalable_update_interval` | Minuten zwischen zwei Abfragen - die Option des Eintrags, auch hier einstellbar (Konfiguration) |
| `button.scalable_refresh` | Liest Scalable jetzt neu |

## Eine Position

Mit `‹position›` als Name des Wertpapiers, z. B. `sensor.scalable_caterpillar_value`:

| Entität | Was sie ist |
|---|---|
| `…_value` | Was die Position wert ist; Attribute `isin`, `type`, `quantity`, `invested` und die Veränderung je Zeitraum für die ganze Position |
| `…_price` | Der aktuelle Kurs; Attribute `bid`, `ask`, `price_time`, `outdated` und die Veränderung je Zeitraum für ein Stück |
| `…_quantity` | Gehaltene Stücke |
| `…_change_day` | Veränderung von heute in Prozent |
| `…_invested` | Kaufwert; Attribut `average_price` |
| `…_return` / `…_return_pct` | Unrealisierte Rendite seit Kauf |
| `…_open_orders` | Orders, die noch nicht ausgeführt sind; Attribut `orders` mit Seite, Stückzahl, Limit und Stop |

Die Veränderung je Zeitraum kommt als `change_day`, `change_week`, `change_month`, `change_3_months`, `change_6_months`, `change_ytd`, `change_year`, `change_max`, jeweils auch als `…_pct`.

**Den Kaufwert** liefert Scalable nicht. Er wird aus dem Transaktionsverlauf nachgebaut - Käufe hinzugerechnet, Verkäufe zum Durchschnittspreis abgezogen - und dann gegen die Stückzahl der Position gehalten. Wo beides nicht zusammenpasst, etwa nach einem Depotübertrag oder einem Split, zeigen die Sensoren, die davon abhängen, *unbekannt* statt einer Zahl, die nur richtig aussieht.

Die Sensoren einer verkauften Position werden *nicht verfügbar*; ihr Gerät lässt sich dann löschen - oder wird für dich gelöscht, siehe **Entfernen, was Scalable nicht mehr auflistet** unter [Optionen](../options/).

## Tagesgeld, Festgeld und Credit

Die Produkte neben dem Broker, jedes ein eigenes Gerät: jedes Tagesgeldkonto, das Scalable herausgibt, jedes Festgeldkonto und der Wertpapierkredit. Zinssätze stehen in Prozent pro Jahr. Das erste Tagesgeldkonto behält die IDs unten; ein weiteres wird an seinem Namen und dem Anfang seiner ID unterschieden, so wie ein Festgeldkonto: `sensor.scalable_overnight_<name>_<id>_balance`.

| Entität | Was sie enthält |
|---|---|
| `sensor.scalable_overnight_balance` | Was auf dem Tagesgeldkonto liegt; Attribute `account_name`, `owner_kind` (`personal` oder `junior`), `active`, `interest_bearing`, `lifetime_interest` |
| `sensor.scalable_overnight_interest_rate` | Der Zinssatz des Kontos |
| `sensor.scalable_overnight_accrued` | Seit der letzten Gutschrift angesammelte Zinsen; Attribut `lifetime_interest` |
| `sensor.scalable_overnight_next_payout` | Was die nächste Gutschrift voraussichtlich bringt; Attribut `next_payout_date` |
| `sensor.scalable_<name>_<id>_amount` | Was in das Festgeldkonto geflossen ist; Attribute `state`, `months`, `start`, `maturity`, `auto_renewal`, `estimated_payout` |
| `…_interest_rate` | Der Nominalzins; Attribut `effective_rate` |
| `…_accrued` | Bisher angesammelte Bruttozinsen; Attribut `estimated_payout` |
| `…_maturity` | Wann die Laufzeit endet; Attribute `start`, `months`, `auto_renewal` |
| `sensor.scalable_credit_used` / `_line` / `_available` | Der Wertpapierkredit - was davon genutzt ist, die Linie, was übrig ist; jeder mit allen dreien als Attribute. Nur wo eine Linie eingerichtet ist. Scalables Schnittstelle gibt weder den Zinssatz noch den nächsten Zinstermin heraus |

Ein Konto, das Scalable nicht mehr auflistet, zeigt nicht verfügbar. Scalables Schnittstelle nennt das persönliche Tagesgeldkonto von selbst. Das Junior-Konto eines Kindes verweigert sie derzeit, sogar über seine ID; die Integration merkt sich jede Konto-ID, die sie gesehen hat, und fragt sie bei jeder Aktualisierung ab, sodass ein solches Konto von selbst zurückkommt, sobald Scalable es wieder herausgibt. Junior-Festgeldkonten bietet Scalables Schnittstelle nicht an.

## Wealth

Ein Wealth-Portfolio von Scalable - ein verwaltetes - ist ein eigenes Gerät. Die Integration liest, was es wert ist und was es eingebracht hat, und die Scalable-Karte zeigt es auf einer eigenen Seite.

| Entität | Was sie enthält |
|---|---|
| `sensor.scalable_wealth_<name>_<id>_value` | Was das Portfolio wert ist; Attribute `portfolio_name`, `type`, `invested`, `valuation_time` |
| `…_return` | Was es eingebracht hat, in Euro |
| `…_return_pct` | Die einfache Rendite, in Prozent |
| `…_time_weighted_return` | Die zeitgewichtete Rendite in Prozent - die Leistung des Portfolios selbst, ohne den Effekt von Ein- und Auszahlungen |

Ein gekündigtes Portfolio wird ausgelassen, und eines, für das Scalable keine Bewertung hat, zeigt *unbekannt*.

## Watchlist

Je Eintrag `sensor.scalable_watchlist_‹name›_price` und `…_change_day`, der Kurs mit denselben Attributen wie der einer Position.

## Preisalarme

`sensor.scalable_alerts_active` zählt die Alarme, die noch warten (Attribut `triggered`). Jeder Alarm ist ein Sensor, z. B. `sensor.scalable_alert_caterpillar_785_84`, dessen Zustand der Kurs ist, auf den er wartet; Attribute `direction`, `active`, `triggered`, `triggered_time` und - wo das Wertpapier eine Position ist oder auf der Watchlist steht - `current_price` und `distance_pct`.
