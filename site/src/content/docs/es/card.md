---
title: "La tarjeta Scalable"
description: "La tarjeta que muestra la cartera como lo hace la web app de Scalable, y en qué se diferencia de la web app."
---

![El resumen de la tarjeta Scalable: la cabecera del bróker con su plan, el valor total con la variación de hoy y una curva al lado, el saldo en efectivo con lo que se puede invertir, y las posiciones bajo Acciones y ETF, cada una con su logotipo, una pequeña curva, su variación y su precio - dos de ellas con una orden abierta, una con el destello de Market Insights; al lado la watchlist, y una tercera tarjeta en la cuenta de ahorro. Los importes y los nombres de las demás posiciones están difuminados](../../../assets/docs/scalable-card-overview.png)

La tarjeta propia de la integración: la cartera tal como la muestra la web app de Scalable, con las mismas pestañas - **Resumen, Planes de ahorro, Alertas de precio, Insights, Transacciones**. Cuando la cuenta tiene algo más que el bróker, un desplegable bajo el título cambia a la [cuenta de ahorro, a un depósito a plazo fijo o al crédito](../card-pages/#cuenta-de-ahorro-depósitos-a-plazo-fijo-y-crédito) o a una cartera Wealth, como los ofrece la página de inicio de la web app. Cada producto se abre con su cabecera: su símbolo sobre un disco, su nombre y, en el bróker, el plan, leído del cargo de su comisión mensual.

Viene con la integración. No hay nada que descargar, nada que copiar a `www` y nada que registrar como recurso del panel - reinicia Home Assistant tras la instalación y la tarjeta está ahí, bajo **Scalable Capital** en el selector de tarjetas - y bajo **By entity** (por entidad) se sugiere para cada entidad de la integración; con más de una cuenta de Scalable, ya ajustada a la cuenta a la que pertenece la entidad. La entrada que aparece en **Configuración → Dashboards → Resources** (los recursos de los paneles) es de la propia integración: ella la escribe, la mantiene apuntando a la versión que sirve y la retira de nuevo junto con la última entrada. En YAML es simplemente:

```yaml
type: custom:scalable-card
```

La tarjeta **solo muestra**. No tiene botones para comprar, vender, cancelar una orden o crear una alerta, y la integración que hay detrás tampoco puede hacer nada de eso.

Junto al título están la hora de la última actualización y un pequeño símbolo que vuelve a leer Scalable de inmediato en lugar de esperar a la siguiente. Ambos se ponen en rojo mientras Scalable espera un nuevo inicio de sesión, y ambos se mantienen cuando el título está oculto - el desplegable ocupa entonces la línea del título.

## En qué se diferencia de la web app

Tres cosas, porque Scalable no las entrega:

- **La curva propia de la cartera** - junto al valor total y en Insights - se dibuja a partir de lo que Home Assistant ha registrado del valor de la cartera. Por eso llega hasta el día en que se configuró la integración, no hasta el día en que se abrió la cartera, y muestra un hueco gris donde no se registró nada.
- **Crypto** es una sola cifra; las monedas no se listan una a una.
- **Los artículos que hay detrás de Market Insights.** Se listan sus titulares; los artículos en sí solo se abren en la app de Scalable.

Los **logotipos** tampoco los entrega Scalable. Las tarjetas los obtienen de otro sitio - consulta [Logotipos y códigos bursátiles](../logos/).

Y dos cosas que la tarjeta añade. **3M** y **6M** están en el selector del resumen, mientras que la web app los reserva para la página propia de un valor. Y la variación aparece en porcentaje, entre paréntesis tras el nombre del periodo y tras la **Rentabilidad total** en Insights: Scalable comunica la variación solo en euros, descontados los ingresos y las retiradas, así que el porcentaje es esa variación como parte de aquello con lo que empezó el periodo - el valor a su inicio más lo ingresado desde entonces, que es el valor actual menos la variación. Un ingreso dentro del periodo no es, por tanto, una ganancia, y un periodo que llega hasta antes de la apertura de la cuenta cuenta desde cero. **Variación en porcentaje** en **Ajustes → Contenido → Broker** lo desactiva.

![La cabecera del resumen con el selector de periodo de 1D a Desde la compra, con 3M y 6M entre ellos, y bajo el valor total la variación de hoy en euros seguida de Hoy y la variación en porcentaje entre paréntesis](../../../assets/docs/scalable-card-percentage-3m-6m.png)
