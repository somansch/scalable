---
title: "Logotipos y códigos bursátiles"
description: "De dónde obtienen las tarjetas el logotipo y el código bursátil de un valor, y qué sale de tu Home Assistant para ello."
---

Scalable nombra un valor por su ISIN y no entrega ni un logotipo ni el código bursátil con el que cotiza. Las tarjetas obtienen ambos de servicios públicos que no necesitan cuenta:

- **El logotipo**, del servicio de logotipos de [Parqet](https://www.parqet.com/).
- **El código bursátil** - AAPL para Apple -, de [OpenFIGI](https://www.openfigi.com/), que lista todas las bolsas en las que cotiza un valor. La integración elige una de ellas: para una acción, una cotización en una de las grandes bolsas de EE. UU. - salvo que sea una acción alemana -, si no la bolsa de su país de origen, si no la alemana; para un ETF, la alemana.

Lo que sale de tu Home Assistant para esto es el **ISIN de cada valor que muestra una tarjeta** - nada sobre ti, tu cuenta o lo que tienes de él. Quien pregunta es Home Assistant, no el navegador: una vez por valor, y la respuesta se guarda 30 días en el almacenamiento propio de Home Assistant, de modo que los dos servicios ven un Home Assistant de vez en cuando y no cada panel abierto. A un servicio que no responde se le deja en paz durante un cuarto de hora.

La tarjeta Scalable pregunta por los valores cuyo logotipo dibuja - las entradas de sus listas mientras **Símbolo** en **Ajustes → Lista** está activado, y un valor cuya página se abre. La tarjeta Ticker pregunta por cada valor que recorre.

Un valor sin logotipo conserva un símbolo redondo con su primera letra, y los ETF propios de Scalable llevan la marca de Scalable. Los logotipos pertenecen a sus propietarios.
