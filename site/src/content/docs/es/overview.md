---
title: "Visión general"
description: "Qué hace la integración Scalable Capital para Home Assistant, para quién es y el inicio rápido."
---

Echar un vistazo a una cartera suele significar abrir la app del bróker. Esta integración lleva además una cartera de bróker de Scalable Capital a Home Assistant, dispuesta como la dispone la propia web app de Scalable: el resumen con su saldo, cada posición con lo que costó y lo que ha rendido, la watchlist, las alertas de precio y las transacciones - y junto al bróker la cuenta de ahorro, los depósitos a plazo fijo y la línea de crédito sobre valores.

Lee a través de **Scalable MCP**, la conexión que Scalable ofrece a los asistentes de IA - Scalable no publica ninguna otra interfaz para software que no sea su propia app. Home Assistant ya trae lo necesario para hablar con ella, así que no hay ningún complemento ni programa adicional que instalar.

Motivos habituales para usarla:

- **Ver la cartera en un panel.** La [tarjeta Scalable](card/) viene con la integración y se lee como la web app de Scalable: las mismas pestañas, el mismo selector de periodo, una página por valor y por orden. Nada que descargar y ningún recurso que registrar.
- **Tenerla a la vista en una línea.** La [tarjeta Scalable Ticker](ticker-card/) recorre las posiciones y la watchlist como cinta en movimiento, fila compacta o carrusel, y abre la página de un valor en una ventana emergente.
- **Saber lo que ha rendido una posición.** Valor, valor de compra, precio medio y rentabilidad no realizada de cada posición - una cifra que Scalable no comunica por sí misma y que la integración calcula a partir de las transacciones.
- **Ver también el ahorro y el crédito.** La cuenta de ahorro, cada depósito a plazo fijo y la línea de crédito, como sensores y como páginas de la tarjeta, a un desplegable del bróker. También una cartera Scalable Wealth.
- **Seguir la watchlist y las alertas de precio** sin abrir la app: un precio y la variación de hoy por entrada, y cuánto le falta todavía a cada alerta hasta el precio actual.
- **Usar las cifras donde quieras.** Cada valor es un sensor corriente, así que los gráficos de historial, las estadísticas, las plantillas y las automatizaciones funcionan como con cualquier otro sensor.
- **Mantenerlo separado por producto y tipo.** El bróker, la cuenta de ahorro, los depósitos a plazo fijo y la línea de crédito reciben cada uno un grupo en la página de la integración; cada tipo de valor - acciones, ETF, … - recibe uno junto al del bróker, y una cifra propia.
- **Mirar, nada más.** Solo lee - consulta [Solo lectura](reading-only/) para saber en qué se basa.

**¿Preguntas, comentarios o simplemente ganas de ver qué hacen otros con ella?** Únete a la conversación en el [hilo de la Home Assistant Community](https://community.home-assistant.io/t/scalable-capital-bring-your-broker-depot-into-home-assistant/1027344).

## Inicio rápido

1. En la versión **web** de Scalable, activa **Scalable MCP** ([Antes de empezar](scalable-mcp/)).
2. **Instala** a través del [Marketplace (HACS)](installation/#marketplace-hacs) o [manualmente](installation/#manual), y después reinicia Home Assistant.
3. **Configuración → Dispositivos y servicios → Añadir integración**, busca «Scalable Capital», da un nombre a la entrada e inicia sesión en Scalable ([Configuración inicial](setup/)).
4. Ponla en un panel: **Añadir tarjeta → Scalable Capital** te da la [tarjeta que viene con la integración](card/), **Scalable Capital Ticker** su [cinta](ticker-card/). O usa los [sensores](entities/) en la tarjeta que prefieras.

Esa es toda la puesta en marcha. Las demás páginas tratan cada parte con más detalle.
