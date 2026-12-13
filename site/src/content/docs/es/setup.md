---
title: "Configuración inicial"
description: "Añadir la integración: el nombre de la entrada y el inicio de sesión en Scalable."
---

**Configuración → Dispositivos y servicios → Añadir integración → Scalable Capital**

1. **Nombre.** Se propone *Scalable*. Pasa a ser el título de la entrada y el comienzo de cada ID de entidad (`sensor.scalable_…`) y de cada nombre de dispositivo. Una segunda cuenta de Scalable necesita un nombre propio.
2. Al enviar, este Home Assistant se registra en Scalable - un nombre y una dirección de retorno, nada sobre ti.
3. **Iniciar sesión en Scalable.** Abre el enlace, inicia sesión, confirma el segundo factor y autoriza **Home Assistant**. Tu navegador llega después a una página que **no carga**; su dirección empieza por `http://127.0.0.1:47861`. Es lo esperado: Scalable solo deja que una aplicación vuelva al ordenador en el que se ejecuta el navegador. Copia toda la dirección de la barra de direcciones y pégala en el formulario. Funciona una sola vez y solo durante unos minutos.

Esto se hace una vez. A partir de entonces el inicio de sesión se renueva en segundo plano; cuando Scalable lo da por terminado, Home Assistant te pide que inicies sesión de nuevo - en Configuración → Repairs (las reparaciones) - y la tarjeta lo indica: su hora de actualización y su símbolo de actualización se ponen en rojo hasta que lo hagas, y las curvas de Insights muestran en gris el tramo en el que no se leyó nada.

A una cuenta con más de una cartera se le pregunta cuál; cada cartera es una entrada propia.
