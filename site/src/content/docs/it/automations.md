---
title: "Automazioni"
description: "Le entità che un'automazione legge, e l'azione di aggiornamento con la sua risposta."
---

## Uso nelle tue automazioni

Ogni cifra è un sensore, quindi un'automazione la legge come qualsiasi altra - gli ID qui sotto presuppongono il nome *Scalable*:

| Che cosa | Entità |
|---|---|
| Valore del portafoglio | `sensor.scalable_portfolio_total`, con accanto `_securities`, `_crypto` e `_cash` |
| Saldo del conto deposito | `sensor.scalable_overnight_balance` per ogni conto |
| Importo del deposito vincolato | `sensor.scalable_<account>_amount` per ogni conto |
| Credito | `sensor.scalable_credit_used`, `_line`, `_available` |
| Ultimo aggiornamento | `sensor.scalable_last_update` - quando Scalable è stato letto con successo l'ultima volta |
| Intervallo di aggiornamento | `number.scalable_update_interval` - l'opzione della voce, in minuti |
| Aggiorna | `button.scalable_refresh` - rilegge Scalable adesso |

Un intervallo di aggiornamento lungo per tutti i giorni e un aggiornamento quando conta: imposta l'intervallo nelle [Opzioni](../options/) o tramite l'entità numerica, e fai premere il pulsante all'automazione - oppure chiama l'azione qui sotto, che attende anche la risposta.

## L'azione di aggiornamento

**`scalable.refresh`** rilegge Scalable adesso e attende la fine. Chiamata con una risposta, restituisce il valore del portafoglio, la liquidità, i saldi, la linea di credito e il momento della lettura - così un'automazione può chiedere cifre fresche e agire di conseguenza nella stessa esecuzione. `entry` indica la voce, e serve solo quando ne sono configurate più di una.

```yaml
- action: scalable.refresh
  response_variable: scalable
- condition: template
  value_template: "{{ scalable.portfolio.cash > 1000 }}"
- action: notify.mobile_app_phone
  data:
    message: "Cash at Scalable: {{ scalable.portfolio.cash }} EUR, read {{ scalable.updated }}"
```

La risposta: `updated`, `portfolio` (`total`, `securities`, `crypto`, `cash`, `buying_power`, `estimated_taxes`, `valuation_time`), `overnight` (un elenco di `id`, `name`, `balance`, `interest_rate`), `fixed_term` (un elenco di `id`, `name`, `amount`, `maturity`), `credit` (`line`, `used`) e `wealth` (un elenco di `id`, `name`, `value`, `return`).
