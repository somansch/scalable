---
title: "Automationen"
description: "Die Entitäten, die eine Automation liest, und die Aktion zum Aktualisieren mit ihrer Antwort."
---

## In eigenen Automationen nutzen

Jede Zahl ist ein Sensor, eine Automation liest sie also wie jeden anderen - die IDs unten gehen vom Namen *Scalable* aus:

| Was | Entität |
|---|---|
| Portfoliowert | `sensor.scalable_portfolio_total`, daneben `_securities`, `_crypto` und `_cash` |
| Tagesgeld-Guthaben | `sensor.scalable_overnight_balance` je Konto |
| Festgeld-Betrag | `sensor.scalable_<account>_amount` je Konto |
| Credit | `sensor.scalable_credit_used`, `_line`, `_available` |
| Letzte Aktualisierung | `sensor.scalable_last_update` - wann Scalable zuletzt erfolgreich gelesen wurde |
| Aktualisierungsintervall | `number.scalable_update_interval` - die Option des Eintrags, in Minuten |
| Aktualisieren | `button.scalable_refresh` - liest Scalable jetzt neu |

Ein langes Intervall für den Alltag und eine Aktualisierung, wenn es darauf ankommt: Stelle das Intervall unter [Optionen](../options/) oder über die Number-Entität ein und lass die Automation den Button drücken - oder die Aktion unten aufrufen, die auch auf die Antwort wartet.

## Die Aktion zum Aktualisieren

**`scalable.refresh`** liest Scalable jetzt neu und wartet darauf. Mit Antwort aufgerufen, liefert sie den Portfoliowert, das Guthaben, die Kontostände, die Kreditlinie und den Zeitpunkt des Abrufs - eine Automation kann also frische Zahlen anfordern und im selben Lauf darauf reagieren. `entry` nennt den Eintrag und ist nur nötig, wenn mehr als einer eingerichtet ist.

```yaml
- action: scalable.refresh
  response_variable: scalable
- condition: template
  value_template: "{{ scalable.portfolio.cash > 1000 }}"
- action: notify.mobile_app_phone
  data:
    message: "Cash at Scalable: {{ scalable.portfolio.cash }} EUR, read {{ scalable.updated }}"
```

Die Antwort: `updated`, `portfolio` (`total`, `securities`, `crypto`, `cash`, `buying_power`, `estimated_taxes`, `valuation_time`), `overnight` (eine Liste aus `id`, `name`, `balance`, `interest_rate`), `fixed_term` (eine Liste aus `id`, `name`, `amount`, `maturity`), `credit` (`line`, `used`) und `wealth` (eine Liste aus `id`, `name`, `value`, `return`).
