---
title: "Automations"
description: "The entities an automation reads, and the refresh action with its answer."
---

## Use in your own automations

Every figure is a sensor, so an automation reads it like any other - the ids below assume the name *Scalable*:

| What | Entity |
|---|---|
| Portfolio value | `sensor.scalable_portfolio_total`, with `_securities`, `_crypto` and `_cash` beside it |
| Overnight balance | `sensor.scalable_overnight_balance` per account |
| Fixed-term amount | `sensor.scalable_<account>_amount` per account |
| Credit | `sensor.scalable_credit_used`, `_line`, `_available` |
| Last update | `sensor.scalable_last_update` - when Scalable was last read successfully |
| Update interval | `number.scalable_update_interval` - the entry's option, in minutes |
| Refresh | `button.scalable_refresh` - reads Scalable again now |

A long update interval for the everyday and a refresh when it matters: set the interval under [Configure](../options/) or through the number entity, and have the automation press the button - or call the action below, which also waits for the answer.

## The refresh action

**`scalable.refresh`** reads Scalable again now and waits for it. Called with a response, it answers with the portfolio value, the cash, the balances, the credit line and the moment of the read - so an automation can ask for fresh figures and act on them in the same run. `entry` names the entry, and is needed only when more than one is set up.

```yaml
- action: scalable.refresh
  response_variable: scalable
- condition: template
  value_template: "{{ scalable.portfolio.cash > 1000 }}"
- action: notify.mobile_app_phone
  data:
    message: "Cash at Scalable: {{ scalable.portfolio.cash }} EUR, read {{ scalable.updated }}"
```

The answer: `updated`, `portfolio` (`total`, `securities`, `crypto`, `cash`, `buying_power`, `estimated_taxes`, `valuation_time`), `overnight` (a list of `id`, `name`, `balance`, `interest_rate`), `fixed_term` (a list of `id`, `name`, `amount`, `maturity`), `credit` (`line`, `used`) and `wealth` (a list of `id`, `name`, `value`, `return`).
