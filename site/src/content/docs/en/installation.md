---
title: "Installation"
description: "Installing the integration through the Marketplace (HACS) or by hand."
---

Needs Home Assistant **2026.9** or newer.

## What you get

Three things, in one download:

- The **integration** itself.
- The **[Scalable card](../card/)** and the **[Scalable Ticker card](../ticker-card/)**. Served by the integration and handed to every dashboard, so there is no file to copy into `www` and no resource to register.
  After the first installation, load the dashboard page once - a page that is already open holds nothing of the card yet. From then on an update reaches every open page by itself: after Home Assistant restarts, the card checks which version is served and takes the new one over in place, with no reload and no cache to clear.

## Marketplace (HACS)

The recommended way. Scalable Capital is in the default list of the Marketplace - the store Home Assistant 2026.11 ships, HACS on earlier versions - so there is no repository to add:

[![Open Marketplace repository on My Home Assistant](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=scalable&category=Integration)

1. Click the button above, or open Marketplace (HACS) in Home Assistant and search for "Scalable Capital"
2. Click **Download**
3. Restart Home Assistant

## Manual

Download `scalable.zip` from the [latest release](https://github.com/somansch/scalable/releases/latest) and extract it to `config/custom_components/scalable`:

```bash
mkdir -p custom_components/scalable
cd custom_components/scalable
wget https://github.com/somansch/scalable/releases/latest/download/scalable.zip
unzip scalable.zip
rm scalable.zip
```

A manual install needs no separate resource step for the card either: the integration serves it on every start.
