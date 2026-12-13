---
title: "Automatiseringen"
description: "De entiteiten die een automatisering leest, en de actie Vernieuwen met haar antwoord."
---

## Gebruik in je eigen automatiseringen

Elk cijfer is een sensor, dus een automatisering leest het zoals elk ander - de ID's hieronder gaan uit van de naam *Scalable*:

| Wat | Entiteit |
|---|---|
| Portefeuillewaarde | `sensor.scalable_portfolio_total`, met `_securities`, `_crypto` en `_cash` ernaast |
| Saldo spaarrekening | `sensor.scalable_overnight_balance` per rekening |
| Bedrag termijndeposito | `sensor.scalable_<account>_amount` per rekening |
| Krediet | `sensor.scalable_credit_used`, `_line`, `_available` |
| Laatste update | `sensor.scalable_last_update` - wanneer Scalable voor het laatst met succes is gelezen |
| Update-interval | `number.scalable_update_interval` - de optie van het item, in minuten |
| Vernieuwen | `button.scalable_refresh` - leest Scalable nu opnieuw |

Een lang update-interval voor alledag en een verversing wanneer het ertoe doet: stel het interval in onder [Opties](../options/) of via de number-entiteit, en laat de automatisering op de knop drukken - of roep de actie hieronder aan, die ook op het antwoord wacht.

## De actie Vernieuwen

**`scalable.refresh`** leest Scalable nu opnieuw en wacht erop. Aangeroepen met een antwoord geeft ze de portefeuillewaarde, het kassaldo, de saldi, de kredietlijn en het moment van lezen terug - zodat een automatisering verse cijfers kan opvragen en er in dezelfde run op kan handelen. `entry` noemt het item, en is alleen nodig als er meer dan één is ingesteld.

```yaml
- action: scalable.refresh
  response_variable: scalable
- condition: template
  value_template: "{{ scalable.portfolio.cash > 1000 }}"
- action: notify.mobile_app_phone
  data:
    message: "Cash at Scalable: {{ scalable.portfolio.cash }} EUR, read {{ scalable.updated }}"
```

Het antwoord: `updated`, `portfolio` (`total`, `securities`, `crypto`, `cash`, `buying_power`, `estimated_taxes`, `valuation_time`), `overnight` (een lijst van `id`, `name`, `balance`, `interest_rate`), `fixed_term` (een lijst van `id`, `name`, `amount`, `maturity`), `credit` (`line`, `used`) en `wealth` (een lijst van `id`, `name`, `value`, `return`).
