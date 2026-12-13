---
title: "Überblick"
description: "Was die Scalable-Capital-Integration für Home Assistant kann, für wen sie gedacht ist, und der Schnellstart."
---

Wer nach seinem Depot sehen will, öffnet dafür meist die App des Brokers. Diese Integration holt ein Broker-Depot von Scalable Capital zusätzlich in Home Assistant, aufgebaut wie Scalables eigene Web-App: der Überblick mit dem Guthaben, jede Position mit dem, was sie gekostet und was sie gebracht hat, die Watchlist, die Preisalarme und die Transaktionen - und neben dem Broker das Tagesgeld, die Festgelder und der Wertpapierkredit.

Sie liest über **Scalable MCP**, den Zugang, den Scalable für KI-Assistenten anbietet - eine andere Schnittstelle für Software, die nicht die eigene App ist, veröffentlicht Scalable nicht. Home Assistant bringt schon mit, was für das Gespräch damit nötig ist: Es gibt also kein Add-on und kein zusätzliches Programm zu installieren.

Typische Gründe, sie zu nutzen:

- **Das Depot auf einem Dashboard sehen.** Die [Scalable-Karte](card/) kommt mit der Integration und liest sich wie Scalables Web-App: dieselben Reiter, derselbe Zeitraumschalter, eine Seite je Wertpapier und je Order. Nichts herunterzuladen und keine Ressource einzutragen.
- **Es in einer Zeile im Blick behalten.** Die [Scalable-Ticker-Karte](ticker-card/) läuft durch die Positionen und die Watchlist, als Laufband, als kompakte Zeile oder als Karussell, und öffnet die Seite eines Wertpapiers in einem Pop-up.
- **Wissen, was eine Position gebracht hat.** Wert, Kaufwert, Durchschnittspreis und die unrealisierte Rendite für jede Position - eine Zahl, die Scalable selbst nicht liefert und die die Integration aus den Transaktionen errechnet.
- **Auch das Ersparte und den Kredit sehen.** Das Tagesgeld, jedes Festgeld und die Kreditlinie, als Sensoren und als Seiten der Karte, ein Dropdown vom Broker entfernt. Ein Wealth-Portfolio ebenso.
- **Die Watchlist und die Preisalarme verfolgen**, ohne die App zu öffnen: ein Kurs und die Veränderung von heute je Eintrag, und wie weit jeder Alarm noch vom aktuellen Kurs entfernt ist.
- **Die Zahlen überall nutzen.** Jeder Wert ist ein gewöhnlicher Sensor: Verlaufsdiagramme, Statistiken, Templates und Automationen funktionieren also wie bei jedem anderen Sensor.
- **Nach Produkt und Art getrennt halten.** Der Broker, das Tagesgeld, die Festgelder und die Kreditlinie bekommen auf der Integrationsseite je eine Gruppe; jede Wertpapierart - Aktien, ETFs, … - bekommt eine neben der des Brokers und einen eigenen Wert.
- **Schauen, mehr nicht.** Sie liest nur - worauf das beruht, steht unter [Nur lesen](reading-only/).

**Fragen, Rückmeldungen, oder einfach neugierig, was andere damit machen?** Diskutiere mit im [Thread der Home Assistant Community](https://community.home-assistant.io/t/scalable-capital-bring-your-broker-depot-into-home-assistant/1027344).

## Schnellstart

1. In der **Web**-Version von Scalable **Scalable MCP** einschalten ([Bevor du beginnst](scalable-mcp/)).
2. Über den [Marketplace (HACS)](installation/#marketplace-hacs) oder [von Hand](installation/#manuell) **installieren**, dann Home Assistant neu starten.
3. **Einstellungen → Geräte & Dienste → Integration hinzufügen**, nach „Scalable Capital“ suchen, dem Eintrag einen Namen geben und bei Scalable anmelden ([Einrichtung](setup/)).
4. Auf ein Dashboard setzen: **Karte hinzufügen → Scalable Capital** bringt dir die [Karte, die mit der Integration kommt](card/), **Scalable Capital Ticker** ihren [Ticker](ticker-card/). Oder nutze die [Sensoren](entities/) in jeder beliebigen Karte.

Das ist die ganze Einrichtung. Die anderen Seiten gehen auf die einzelnen Teile genauer ein.
