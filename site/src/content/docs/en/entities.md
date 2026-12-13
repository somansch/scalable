---
title: "Entities"
description: "Every device and entity the integration creates, with its attributes."
---

The integration page groups the devices:

| Group | Devices |
|---|---|
| **Broker** | *‹Name› Broker*, *‹Name› Watchlist*, *‹Name› Price alerts* |
| **Broker · Stocks**, **Broker · ETFs**, … | one device per position, under its kind of security |
| **Overnight savings** | one device per overnight account Scalable gives out |
| **Fixed-term deposits** | one device per fixed-term account |
| **Credit** | *‹Name› Credit* |
| **Wealth** | one device per Wealth portfolio |

A group appears when it is first needed - a kind of security with the first position of that kind, a product when the account has it. Home Assistant shows one level of groups, which is why a kind of security stands beside the broker's group rather than inside it. Groups can be renamed; the groups of an earlier version are carried over. Group and device names are in the language Home Assistant is set to.

Entity ids below assume the name *Scalable*.

## Broker

| Entity | What it is |
|---|---|
| `sensor.scalable_portfolio_total` | Total value, cash included |
| `sensor.scalable_portfolio_cash` | Cash balance; attributes `buying_power`, `pending_buy_orders` |
| `sensor.scalable_portfolio_estimated_taxes` | The taxes Scalable estimates, as its interface gives them out with the cash balance |
| `sensor.scalable_portfolio_securities` | Value of all securities |
| `sensor.scalable_portfolio_crypto` | Value of all crypto |
| `sensor.scalable_portfolio_change_day` / `_week` / `_month` / `_3_months` / `_6_months` / `_ytd` / `_year` / `_since_buy` | The change in euros per period, as the web app's switch shows it |
| `sensor.scalable_portfolio_invested` | Purchase value of all positions |
| `sensor.scalable_portfolio_return` / `_return_pct` | Unrealised return of all positions |
| `sensor.scalable_portfolio_type_stock`, `_type_etf`, … | Value per kind of security; attributes `positions`, `names`, `share_pct`, `invested`, `return`, `return_pct` |
| `sensor.scalable_last_update` | When Scalable was last read successfully (diagnostic) |
| `number.scalable_update_interval` | Minutes between two reads - the entry's option, settable here too (configuration) |
| `button.scalable_refresh` | Reads Scalable again now |

## A position

With `‹position›` the security's name, e.g. `sensor.scalable_caterpillar_value`:

| Entity | What it is |
|---|---|
| `…_value` | What the position is worth; attributes `isin`, `type`, `quantity`, `invested` and the change per period for the whole position |
| `…_price` | The current price; attributes `bid`, `ask`, `price_time`, `outdated` and the change per period for one unit |
| `…_quantity` | Units held |
| `…_change_day` | Today's change in percent |
| `…_invested` | Purchase value; attribute `average_price` |
| `…_return` / `…_return_pct` | Unrealised return since purchase |
| `…_open_orders` | Orders that have not run yet; attribute `orders` with side, quantity, limit and stop |

The change per period comes as `change_day`, `change_week`, `change_month`, `change_3_months`, `change_6_months`, `change_ytd`, `change_year`, `change_max`, each also as `…_pct`.

**The purchase value** is not something Scalable reports. It is rebuilt from the transaction history - purchases added, sales taken off at the average price - and then held against the position's quantity. Where the two do not agree, for instance after a securities transfer or a split, the sensors that depend on it read *unknown* rather than a number that only looks right.

A sold position's sensors turn *unavailable*; its device can then be deleted - or is deleted for you, see **Remove what Scalable no longer lists** under [Configure](../options/).

## Overnight, fixed-term and credit

The products beside the broker, each a device of its own: every overnight account Scalable gives out, every fixed-term account and the securities credit line. Rates are in percent per year. The first overnight account keeps the ids below; a further one is told apart by its name and the start of its id, the way a fixed-term account is: `sensor.scalable_overnight_<name>_<id>_balance`.

| Entity | What it holds |
|---|---|
| `sensor.scalable_overnight_balance` | What is on the overnight account; attributes `account_name`, `owner_kind` (`personal` or `junior`), `active`, `interest_bearing`, `lifetime_interest` |
| `sensor.scalable_overnight_interest_rate` | The account's interest rate |
| `sensor.scalable_overnight_accrued` | Interest run up since the last payout; attribute `lifetime_interest` |
| `sensor.scalable_overnight_next_payout` | What the next payout is expected to bring; attribute `next_payout_date` |
| `sensor.scalable_<name>_<id>_amount` | What went into the fixed-term account; attributes `state`, `months`, `start`, `maturity`, `auto_renewal`, `estimated_payout` |
| `…_interest_rate` | The nominal rate; attribute `effective_rate` |
| `…_accrued` | Gross interest run up so far; attribute `estimated_payout` |
| `…_maturity` | When the term ends; attributes `start`, `months`, `auto_renewal` |
| `sensor.scalable_credit_used` / `_line` / `_available` | The securities credit line - what is drawn on it, the line, what is left; each with the three as attributes. Only where a line is set up. Scalable's interface does not give the rate or the next interest date |

An account Scalable no longer lists reads unavailable. Scalable's interface names the personal overnight account by itself. A child's junior account it currently refuses, even by its id; the integration keeps every account id it has seen and asks for it on every update, so such an account comes back by itself once Scalable gives it out again. Fixed-term junior accounts are not offered by Scalable's interface.

## Wealth

A Scalable Wealth portfolio - a managed one - is a device of its own. The integration reads what it is worth and what it has made, and the Scalable card shows it on a page of its own.

| Entity | What it holds |
|---|---|
| `sensor.scalable_wealth_<name>_<id>_value` | What the portfolio is worth; attributes `portfolio_name`, `type`, `invested`, `valuation_time` |
| `…_return` | What it has made, in euros |
| `…_return_pct` | The simple rate of return, in percent |
| `…_time_weighted_return` | The time-weighted return in percent - the portfolio's own performance, with the effect of deposits and withdrawals taken out |

A cancelled portfolio is left out, and one Scalable has no valuation for reads *unknown*.

## Watchlist

Per entry `sensor.scalable_watchlist_‹name›_price` and `…_change_day`, the price with the same attributes as a position's.

## Price alerts

`sensor.scalable_alerts_active` counts the alerts still waiting (attribute `triggered`). Each alert is a sensor, e.g. `sensor.scalable_alert_caterpillar_785_84`, whose state is the price it waits for; attributes `direction`, `active`, `triggered`, `triggered_time`, and - where the security is a position or on the watchlist - `current_price` and `distance_pct`.
