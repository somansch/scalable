---
title: "Installazione"
description: "Installare l'integrazione tramite il Marketplace (HACS) o a mano."
---

Richiede Home Assistant **2026.9** o successivo.

## Cosa ottieni

Tre cose, in un solo download:

- L'**integrazione** vera e propria.
- La **[scheda Scalable](../card/)** e la **[scheda Scalable Ticker](../ticker-card/)**. Vengono servite dall'integrazione e consegnate a ogni dashboard, quindi non c'è nessun file da copiare in `www` e nessuna risorsa da registrare.
  Dopo la prima installazione, ricarica una volta la pagina della dashboard - una pagina già aperta non ha ancora nulla della scheda. Da lì in poi un aggiornamento raggiunge da solo ogni pagina aperta: dopo il riavvio di Home Assistant, la scheda controlla quale versione viene servita e passa a quella nuova sul posto, senza ricaricare e senza cache da svuotare.

## Marketplace (HACS)

Il modo consigliato. Scalable Capital è nell'elenco predefinito del Marketplace - lo store incluso in Home Assistant 2026.11, HACS nelle versioni precedenti - quindi non c'è nessun repository da aggiungere:

[![Apri il repository del Marketplace su My Home Assistant](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=scalable&category=Integration)

1. Fai clic sul pulsante qui sopra, oppure apri il Marketplace (HACS) in Home Assistant e cerca "Scalable Capital"
2. Fai clic su **Download** (il pulsante per scaricare)
3. Riavvia Home Assistant

## Manuale

Scarica `scalable.zip` dall'[ultima release](https://github.com/somansch/scalable/releases/latest) ed estrailo in `config/custom_components/scalable`:

```bash
mkdir -p custom_components/scalable
cd custom_components/scalable
wget https://github.com/somansch/scalable/releases/latest/download/scalable.zip
unzip scalable.zip
rm scalable.zip
```

Nemmeno un'installazione manuale richiede un passaggio a parte per la risorsa della scheda: l'integrazione la serve a ogni avvio.
