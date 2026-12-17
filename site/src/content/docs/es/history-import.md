---
title: "Importar el historial"
description: "Cargar el valor de la cartera de antes de configurar la integración, a partir de una exportación de la línea de comandos de Scalable."
---

Home Assistant conoce tu cartera desde el día en que configuraste la integración, así que las dos curvas de la tarjeta en **Insights**, **Rentabilidad total** y **Valor de la cartera**, empiezan ahí. La acción **`scalable.import_history`** rellena el tiempo anterior: toma una exportación de la evolución de la cartera y la escribe en las estadísticas a largo plazo.

La exportación procede de la [Scalable CLI](https://github.com/ScalableCapital/scalable-cli), la línea de comandos propia de Scalable. Se ejecuta en tu ordenador, no en Home Assistant, y solo la necesitas una vez.

## Paso a paso

1. **Permitir la CLI.** En la aplicación web de Scalable, activa **Scalable CLI** en **Perfil → Seguridad → Agentic Investing**.
2. **Instalar la CLI** en tu ordenador, desde el repositorio de Scalable, e iniciar sesión. Con `--local-read-only` esta sesión no puede enviar órdenes:
   ```bash
   sc login --local-read-only
   ```
3. **Exportar la evolución** a un archivo. El comando pide tres periodos, porque Scalable conserva el pasado reciente en pasos más finos. En macOS y Linux:
   ```bash
   for t in max 1m 7d; do sc broker chart --timeframe $t --json; done > scalable-history.json
   ```
   En Windows, en PowerShell y en la carpeta de `scalable-cli.exe`:
   ```powershell
   "max","1m","7d" | ForEach-Object { .\scalable-cli.exe broker chart --timeframe $_ --json } | Out-File -Encoding utf8 scalable-history.json
   ```
4. **Importar.** Abre el archivo en un editor de texto y copia todo. En Home Assistant abre **Herramientas para desarrolladores → Acciones** (en versiones más recientes de Home Assistant **Configuración → Herramientas → Acciones**), elige **Scalable Capital: Importar historial**, pégalo en **Exportación** y ejecuta la acción.

La curva muestra los días anteriores al cabo de unos minutos, cuando el recorder los ha guardado. Después puedes volver a desactivar **Scalable CLI** en tu perfil.

## Qué se escribe

| De la exportación | Va a |
|---|---|
| El valor de la cartera | El sensor **Valor total** (`sensor.scalable_portfolio_total`) |
| La rentabilidad desde la primera compra | El sensor **Variación desde la compra** (`sensor.scalable_portfolio_change_since_buy`), solo del periodo `max` |

- **Tan fino como lo tiene Scalable.** El largo plazo llega con un valor por día, el último mes y la última semana en pasos más finos; Home Assistant guarda como máximo un valor por hora. La acción une las tres exportaciones; una sola también sirve.
- **Solo el tiempo anterior al primer valor propio de Home Assistant.** No se cambia nada de lo registrado, y ejecutar la acción por segunda vez no escribe nada más.
- **Las dos curvas de Insights reciben el pasado.** La tarjeta dibuja la rentabilidad total a partir de los mismos valores, menos lo que has ingresado, que conoce por tus transacciones.
- **Los demás sensores se quedan como están.** La exportación no tiene pasado para el valor de los títulos por separado, el valor de compra ni la rentabilidad de las posiciones.

Llamada con respuesta, la acción indica los sensores en los que ha escrito, cuántos valores recibió cada uno y qué horas abarcan. `entry` nombra la entrada y solo hace falta cuando hay más de una configurada.

```yaml
- action: scalable.import_history
  data:
    chart: '{"ok": true, "command": "broker.chart", "data": { }}'
  response_variable: imported
```
