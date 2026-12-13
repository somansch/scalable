---
title: "Instalación"
description: "Instalar la integración a través del Marketplace (HACS) o a mano."
---

Requiere Home Assistant **2026.9** o posterior.

## Qué obtienes

Tres cosas, en una sola descarga:

- La **integración** en sí.
- La **[tarjeta Scalable](../card/)** y la **[tarjeta Scalable Ticker](../ticker-card/)**. Las sirve la integración y las entrega a todos los paneles, así que no hay ningún archivo que copiar a `www` ni ningún recurso que registrar.
  Tras la primera instalación, carga una vez la página del panel - una página que ya está abierta todavía no tiene nada de la tarjeta. A partir de ahí, una actualización llega por sí sola a cada página abierta: cuando Home Assistant se reinicia, la tarjeta comprueba qué versión se sirve y adopta la nueva sobre la marcha, sin recargar y sin caché que vaciar.

## Marketplace (HACS)

La vía recomendada. Scalable Capital está en la lista predeterminada del Marketplace - la tienda que trae Home Assistant 2026.11, HACS en las versiones anteriores -, así que no hay ningún repositorio que añadir:

[![Abrir el repositorio del Marketplace en My Home Assistant](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=scalable&category=Integration)

1. Haz clic en el botón de arriba, o abre el Marketplace (HACS) en Home Assistant y busca «Scalable Capital»
2. Haz clic en **Download** (el botón de descarga)
3. Reinicia Home Assistant

## Manual

Descarga `scalable.zip` de la [última versión publicada](https://github.com/somansch/scalable/releases/latest) y extráelo en `config/custom_components/scalable`:

```bash
mkdir -p custom_components/scalable
cd custom_components/scalable
wget https://github.com/somansch/scalable/releases/latest/download/scalable.zip
unzip scalable.zip
rm scalable.zip
```

Una instalación manual tampoco necesita un paso aparte para registrar la tarjeta como recurso: la integración la sirve en cada arranque.
