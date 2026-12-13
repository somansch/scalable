---
title: "Installatie"
description: "De integratie installeren via de Marketplace (HACS) of met de hand."
---

Vereist Home Assistant **2026.9** of nieuwer.

## Wat je krijgt

Drie dingen, in één download:

- De **integratie** zelf.
- De **[Scalable-kaart](../card/)** en de **[Scalable Ticker-kaart](../ticker-card/)**. Ze worden door de integratie geleverd en aan elk dashboard doorgegeven, dus er is geen bestand om naar `www` te kopiëren en geen bron om te registreren.
  Laad na de eerste installatie de dashboardpagina één keer opnieuw - een pagina die al open is, heeft nog niets van de kaart. Vanaf dan bereikt een update elke open pagina vanzelf: nadat Home Assistant opnieuw is opgestart, kijkt de kaart welke versie wordt geleverd en neemt ze de nieuwe ter plekke over, zonder herladen en zonder een cache te legen.

## Marketplace (HACS)

De aanbevolen manier. Scalable Capital staat in de standaardlijst van de Marketplace - de winkel die Home Assistant 2026.11 meelevert, HACS in eerdere versies - dus er is geen repository om toe te voegen:

[![Marketplace-repository openen op My Home Assistant](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=scalable&category=Integration)

1. Klik op de knop hierboven, of open de Marketplace (HACS) in Home Assistant en zoek naar "Scalable Capital"
2. Klik op de downloadknop (**Download**)
3. Start Home Assistant opnieuw op

## Handmatig

Download `scalable.zip` van de [nieuwste release](https://github.com/somansch/scalable/releases/latest) en pak het uit in `config/custom_components/scalable`:

```bash
mkdir -p custom_components/scalable
cd custom_components/scalable
wget https://github.com/somansch/scalable/releases/latest/download/scalable.zip
unzip scalable.zip
rm scalable.zip
```

Ook een handmatige installatie heeft geen aparte bronstap voor de kaart nodig: de integratie levert ze bij elke start.
