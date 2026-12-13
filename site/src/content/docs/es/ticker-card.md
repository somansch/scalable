---
title: "La tarjeta Scalable Ticker"
description: "Los valores como cinta en movimiento, fila compacta o carrusel, con una ventana emergente por valor."
---

![La tarjeta Scalable Ticker en movimiento: la cinta en movimiento arriba, debajo la fila compacta y el carrusel, y al lado los mismos tres formatos en otros tamaños y con el código bursátil en lugar del nombre](/scalable/docs/scalable-ticker-card-overview.gif)

La segunda tarjeta de la integración: los valores uno tras otro, para donde una tarjeta entera es demasiado - en lo alto de un panel, en una columna estrecha, junto a otras tarjetas. Viene con la integración igual que la [tarjeta Scalable](../card/), está bajo **Scalable Capital Ticker** en el selector de tarjetas y se sugiere bajo **By entity** (por entidad) para los sensores de una posición o de una entrada de la watchlist. En YAML es simplemente:

```yaml
type: custom:scalable-ticker-card
```

**Formato** en **Ajustes → General** elige uno de tres:

- **Cinta** - una línea en movimiento con todos los valores, sin final. Se detiene bajo el puntero.
- **Fila compacta** - un valor cada vez: logotipo, nombre, variación, una pequeña curva y el precio. Un deslizamiento con el dedo o un arrastre pasa al siguiente.
- **Carrusel** - mosaicos uno al lado de otro, cada uno con nombre, precio, variación, logotipo y una pequeña curva.

Como la tarjeta Scalable, **solo muestra**.

## Qué recorre

**Muestra** en **Ajustes → Contenido** determina qué valores:

- **Posiciones de la cartera** - con un interruptor por grupo cuando hay grupos creados en la app de Scalable, y otro para las posiciones fuera de todo grupo.
- **Watchlist** - un valor que también es una posición aparece una sola vez.
- **Valor total** - la cartera en su conjunto delante del resto: su valor, su variación en el periodo elegido y la curva de su rentabilidad.
- **Valores** - un menú con todo lo que dejan pasar los interruptores de arriba, cada elemento con una marca. Desmarca los que quieras dejar fuera y aplica. Lo que Scalable añada más tarde a una lista aparece por sí solo.

**Variación en** indica el periodo que cubren la variación y la pequeña curva, de **1D** a **1A**; **Orden** ordena por nombre, por valor o por variación. Por valor, las posiciones van primero y las entradas de la watchlist siguen según su precio.

## Una entrada

**Qué muestra una entrada** tiene un interruptor para cada parte: el [logotipo](../logos/), el destello de Market Insights delante del nombre, el código bursátil - AAPL para Apple - el nombre, el precio, la variación, y en la fila compacta y el carrusel la pequeña curva. **Valor de la posición**, bajo el precio, muestra lo que vale toda la posición en lugar del precio de una participación; un valor que solo está en la watchlist mantiene su precio.

## La ventana emergente

Un clic en un valor abre su página en una ventana emergente, la misma página que en la [tarjeta Scalable](../card-pages/#la-página-de-un-valor): el precio con su variación, los dos precios de los botones **Vender** y **Comprar** de Scalable, Market Insights, el gráfico de **1D** a **MAX** y **Tu posición**. **Ventana** en **Ajustes → Contenido** tiene un interruptor para el logotipo, Market Insights, el gráfico, los dos precios y tu posición. Un clic en el destello abre la página con el resumen de Market Insights encima, y el reloj de un valor con varias órdenes abiertas las lista bajo la página.

Las flechas en la parte superior de la ventana emergente, las teclas de flecha y un deslizamiento con el dedo llevan al siguiente valor, en el orden propio de la cinta. Un clic en **Valor total** abre en su lugar la curva de [Insights](../card-pages/#insights) de la cartera - **Rentabilidad total** o **Valor de la cartera**, de **1D** a **MAX**.

![La ventana emergente de la tarjeta Ticker con Siemens Energy: las flechas y 5 / 6 arriba, el logotipo y el nombre, el precio con la variación de hoy, el precio de venta y el de compra, la línea de Market Insights, el gráfico de un día, y Tu posición con sus cifras difuminadas](../../../assets/docs/scalable-ticker-card-pop-up.png)

## Cómo se mueve

En **Ajustes → Animación**:

- **Segundos por valor** - cuánto permanece uno antes del siguiente, de 2 a 120; en la cinta en movimiento y con el deslizamiento continuo, cuánto tarda uno en pasar.
- **Bucle sin fin** - tras el último valor vuelve el primero, sin el retroceso hasta el principio. Activado de forma predeterminada.
- **Avanzar automáticamente** - desactivado, recorres los valores a mano. Se detiene bajo el puntero y mientras la ventana emergente está abierta.
- **Efecto** - para la fila compacta: deslizamiento, fundido cruzado, desplazamiento hacia arriba, panel de aletas o fundido con zoom. Para el carrusel: deslizamiento, deslizamiento continuo, enfoque, aparición escalonada o coverflow. **Duración** fija cuánto dura un cambio, de 100 a 3000 milisegundos.

![Cuatro filas compactas que pasan de un valor al siguiente, cada una con otro efecto: fundido cruzado, desplazamiento hacia arriba, panel de aletas y fundido con zoom](/scalable/docs/scalable-ticker-card-animations-compact-row.gif)

![Cuatro carruseles en movimiento, cada uno con otro efecto: deslizamiento continuo, enfoque, aparición escalonada y coverflow](/scalable/docs/scalable-ticker-card-animations-carousel.gif)

Cuando el dispositivo pide menos movimiento, los efectos ceden el paso al deslizamiento sencillo, y la cinta en movimiento se queda quieta y se mueve a mano.

Con el teclado, la cinta en movimiento y la fila compacta son una sola parada cada una: Intro abre el valor que está delante, y las flechas de la ventana emergente llevan desde ahí al siguiente.
