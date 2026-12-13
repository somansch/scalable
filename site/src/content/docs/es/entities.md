---
title: "Entidades"
description: "Todos los dispositivos y entidades que crea la integración, con sus atributos."
---

La página de la integración agrupa los dispositivos:

| Grupo | Dispositivos |
|---|---|
| **Broker** | *‹Nombre› Broker*, *‹Nombre› Watchlist*, *‹Nombre› Alertas de precio* |
| **Broker · Acciones**, **Broker · ETF**, … | un dispositivo por posición, bajo su tipo de valor |
| **Cuenta de ahorro** | un dispositivo por cada cuenta de ahorro que Scalable ofrece |
| **Depósitos a plazo fijo** | un dispositivo por cada cuenta a plazo fijo |
| **Crédito** | *‹Nombre› Crédito* |
| **Wealth** | un dispositivo por cada cartera Wealth |

Un grupo aparece cuando hace falta por primera vez - un tipo de valor con la primera posición de ese tipo, un producto cuando la cuenta lo tiene. Home Assistant muestra un solo nivel de grupos, y por eso un tipo de valor está junto al grupo del bróker y no dentro de él. Los grupos se pueden renombrar; los grupos de una versión anterior se conservan. Los nombres de los grupos y de los dispositivos están en el idioma configurado en Home Assistant.

Los IDs de entidad de abajo suponen el nombre *Scalable*.

## Broker

| Entidad | Qué es |
|---|---|
| `sensor.scalable_portfolio_total` | Valor total, efectivo incluido |
| `sensor.scalable_portfolio_cash` | Saldo en efectivo; atributos `buying_power`, `pending_buy_orders` |
| `sensor.scalable_portfolio_estimated_taxes` | Los impuestos que estima Scalable, tal como su interfaz los da junto con el saldo en efectivo |
| `sensor.scalable_portfolio_securities` | Valor de todos los valores |
| `sensor.scalable_portfolio_crypto` | Valor de todas las criptomonedas |
| `sensor.scalable_portfolio_change_day` / `_week` / `_month` / `_3_months` / `_6_months` / `_ytd` / `_year` / `_since_buy` | La variación en euros por periodo, como la muestra el selector de la web app |
| `sensor.scalable_portfolio_invested` | Valor de compra de todas las posiciones |
| `sensor.scalable_portfolio_return` / `_return_pct` | Rentabilidad no realizada de todas las posiciones |
| `sensor.scalable_portfolio_type_stock`, `_type_etf`, … | Valor por tipo de valor; atributos `positions`, `names`, `share_pct`, `invested`, `return`, `return_pct` |
| `sensor.scalable_last_update` | Cuándo se leyó Scalable correctamente por última vez (diagnóstico) |
| `number.scalable_update_interval` | Minutos entre dos lecturas - la opción de la entrada, que también se puede ajustar aquí (configuración) |
| `button.scalable_refresh` | Vuelve a leer Scalable ahora |

## Una posición

Con `‹position›` como nombre del valor, p. ej. `sensor.scalable_caterpillar_value`:

| Entidad | Qué es |
|---|---|
| `…_value` | Lo que vale la posición; atributos `isin`, `type`, `quantity`, `invested` y la variación por periodo de toda la posición |
| `…_price` | El precio actual; atributos `bid`, `ask`, `price_time`, `outdated` y la variación por periodo de una unidad |
| `…_quantity` | Unidades en cartera |
| `…_change_day` | La variación de hoy en porcentaje |
| `…_invested` | Valor de compra; atributo `average_price` |
| `…_return` / `…_return_pct` | Rentabilidad no realizada desde la compra |
| `…_open_orders` | Órdenes que aún no se han ejecutado; atributo `orders` con sentido, cantidad, límite y stop |

La variación por periodo llega como `change_day`, `change_week`, `change_month`, `change_3_months`, `change_6_months`, `change_ytd`, `change_year`, `change_max`, cada una también como `…_pct`.

**El valor de compra** no es algo que Scalable comunique. Se reconstruye a partir del historial de transacciones - las compras se suman, las ventas se restan al precio medio - y después se contrasta con la cantidad de la posición. Cuando los dos no coinciden, por ejemplo tras un traspaso de valores o un split, los sensores que dependen de él aparecen como *desconocido* en lugar de mostrar una cifra que solo parece correcta.

Los sensores de una posición vendida pasan a *no disponible*; su dispositivo se puede borrar entonces - o se borra por ti, consulta **Eliminar lo que Scalable ya no lista** en las [opciones](../options/).

## Cuenta de ahorro, plazo fijo y crédito

Los productos junto al bróker, cada uno un dispositivo propio: cada cuenta de ahorro que Scalable ofrece, cada cuenta a plazo fijo y la línea de crédito sobre valores. Los tipos de interés van en porcentaje anual. La primera cuenta de ahorro conserva los IDs de abajo; otra más se distingue por su nombre y el comienzo de su ID, como una cuenta a plazo fijo: `sensor.scalable_overnight_<name>_<id>_balance`.

| Entidad | Qué contiene |
|---|---|
| `sensor.scalable_overnight_balance` | Lo que hay en la cuenta de ahorro; atributos `account_name`, `owner_kind` (`personal` o `junior`), `active`, `interest_bearing`, `lifetime_interest` |
| `sensor.scalable_overnight_interest_rate` | El tipo de interés de la cuenta |
| `sensor.scalable_overnight_accrued` | Intereses acumulados desde el último abono; atributo `lifetime_interest` |
| `sensor.scalable_overnight_next_payout` | Lo que se espera que aporte el próximo abono; atributo `next_payout_date` |
| `sensor.scalable_<name>_<id>_amount` | Lo que se ingresó en la cuenta a plazo fijo; atributos `state`, `months`, `start`, `maturity`, `auto_renewal`, `estimated_payout` |
| `…_interest_rate` | El tipo nominal; atributo `effective_rate` |
| `…_accrued` | Intereses brutos acumulados hasta ahora; atributo `estimated_payout` |
| `…_maturity` | Cuándo termina el plazo; atributos `start`, `months`, `auto_renewal` |
| `sensor.scalable_credit_used` / `_line` / `_available` | La línea de crédito sobre valores - lo que se ha dispuesto de ella, la línea, lo que queda; cada uno con los tres como atributos. Solo donde hay una línea contratada. La interfaz de Scalable no da el tipo de interés ni la próxima fecha de intereses |

Una cuenta que Scalable ya no lista aparece como no disponible. La interfaz de Scalable nombra por sí misma la cuenta de ahorro personal. La cuenta junior de un hijo la rechaza por ahora, incluso por su ID; la integración guarda cada ID de cuenta que ha visto y lo consulta en cada actualización, de modo que una cuenta así vuelve por sí sola en cuanto Scalable la ofrezca de nuevo. La interfaz de Scalable no ofrece cuentas junior a plazo fijo.

## Wealth

Una cartera Scalable Wealth - una cartera gestionada - es un dispositivo propio. La integración lee cuánto vale y cuánto ha rendido, y la tarjeta Scalable la muestra en una página propia.

| Entidad | Qué contiene |
|---|---|
| `sensor.scalable_wealth_<name>_<id>_value` | Lo que vale la cartera; atributos `portfolio_name`, `type`, `invested`, `valuation_time` |
| `…_return` | Lo que ha rendido, en euros |
| `…_return_pct` | La tasa de rentabilidad simple, en porcentaje |
| `…_time_weighted_return` | La rentabilidad ponderada por tiempo, en porcentaje - el rendimiento propio de la cartera, sin el efecto de aportaciones y retiradas |

Una cartera cancelada se deja fuera, y una para la que Scalable no tiene valoración aparece como *desconocido*.

## Watchlist

Por entrada, `sensor.scalable_watchlist_‹name›_price` y `…_change_day`, el precio con los mismos atributos que el de una posición.

## Alertas de precio

`sensor.scalable_alerts_active` cuenta las alertas que siguen esperando (atributo `triggered`). Cada alerta es un sensor, p. ej. `sensor.scalable_alert_caterpillar_785_84`, cuyo estado es el precio que espera; atributos `direction`, `active`, `triggered`, `triggered_time` y - cuando el valor es una posición o está en la watchlist - `current_price` y `distance_pct`.
