---
title: "Installation"
description: "Die Integration über den Marketplace (HACS) oder von Hand installieren."
---

Benötigt Home Assistant **2026.9** oder neuer.

## Was du bekommst

Drei Dinge, in einem Download:

- Die **Integration** selbst.
- Die **[Scalable-Karte](../card/)** und die **[Scalable-Ticker-Karte](../ticker-card/)**. Die Integration liefert sie aus und reicht sie an jedes Dashboard weiter: Es gibt also keine Datei nach `www` zu kopieren und keine Ressource einzutragen.
  Lade die Dashboard-Seite nach der ersten Installation einmal neu - eine Seite, die schon offen ist, hat von der Karte noch nichts. Von da an erreicht ein Update jede offene Seite von selbst: Nach einem Neustart von Home Assistant prüft die Karte, welche Version ausgeliefert wird, und übernimmt die neue an Ort und Stelle, ohne Neuladen und ohne einen Cache zu leeren.

## Marketplace (HACS)

Der empfohlene Weg. Scalable Capital steht in der Standardliste des Marketplace - des Stores, den Home Assistant 2026.11 mitbringt, HACS in früheren Versionen -, es ist also kein Repository hinzuzufügen:

[![Marketplace-Repository in My Home Assistant öffnen](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=scalable&category=Integration)

1. Klicke auf die Schaltfläche oben, oder öffne den Marketplace (HACS) in Home Assistant und suche nach „Scalable Capital“
2. Klicke auf die Schaltfläche zum Herunterladen (englisch **Download**)
3. Starte Home Assistant neu

## Manuell

Lade `scalable.zip` aus dem [neuesten Release](https://github.com/somansch/scalable/releases/latest) herunter und entpacke es nach `config/custom_components/scalable`:

```bash
mkdir -p custom_components/scalable
cd custom_components/scalable
wget https://github.com/somansch/scalable/releases/latest/download/scalable.zip
unzip scalable.zip
rm scalable.zip
```

Auch eine Installation von Hand braucht keinen eigenen Ressourcen-Schritt für die Karte: Die Integration liefert sie bei jedem Start aus.
