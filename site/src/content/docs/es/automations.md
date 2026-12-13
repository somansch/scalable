---
title: "Automatizaciones"
description: "Las entidades que lee una automatización y la acción de actualización con su respuesta."
---

## Uso en tus propias automatizaciones

Cada cifra es un sensor, así que una automatización la lee como cualquier otra - los IDs de abajo suponen el nombre *Scalable*:

| Qué | Entidad |
|---|---|
| Valor de la cartera | `sensor.scalable_portfolio_total`, con `_securities`, `_crypto` y `_cash` a su lado |
| Saldo de la cuenta de ahorro | `sensor.scalable_overnight_balance` por cuenta |
| Importe a plazo fijo | `sensor.scalable_<account>_amount` por cuenta |
| Crédito | `sensor.scalable_credit_used`, `_line`, `_available` |
| Última actualización | `sensor.scalable_last_update` - cuándo se leyó Scalable correctamente por última vez |
| Intervalo de actualización | `number.scalable_update_interval` - la opción de la entrada, en minutos |
| Actualizar | `button.scalable_refresh` - vuelve a leer Scalable ahora |

Un intervalo de actualización largo para el día a día y una actualización cuando importa: ajusta el intervalo en las [opciones](../options/) o mediante la entidad numérica, y haz que la automatización pulse el botón - o llame a la acción de abajo, que además espera la respuesta.

## La acción de actualización

**`scalable.refresh`** vuelve a leer Scalable ahora y espera a que termine. Llamada con respuesta, devuelve el valor de la cartera, el efectivo, los saldos, la línea de crédito y el momento de la lectura - así una automatización puede pedir cifras frescas y actuar sobre ellas en la misma ejecución. `entry` indica la entrada, y solo hace falta cuando hay más de una configurada.

```yaml
- action: scalable.refresh
  response_variable: scalable
- condition: template
  value_template: "{{ scalable.portfolio.cash > 1000 }}"
- action: notify.mobile_app_phone
  data:
    message: "Cash at Scalable: {{ scalable.portfolio.cash }} EUR, read {{ scalable.updated }}"
```

La respuesta: `updated`, `portfolio` (`total`, `securities`, `crypto`, `cash`, `buying_power`, `estimated_taxes`, `valuation_time`), `overnight` (una lista de `id`, `name`, `balance`, `interest_rate`), `fixed_term` (una lista de `id`, `name`, `amount`, `maturity`), `credit` (`line`, `used`) y `wealth` (una lista de `id`, `name`, `value`, `return`).
