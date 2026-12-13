---
title: "Die Scalable-Ticker-Karte"
description: "Die Wertpapiere als Laufband, als kompakte Zeile oder als Karussell, mit einem Pop-up je Wertpapier."
---

![Die Scalable-Ticker-Karte in Bewegung: oben das Laufband, darunter die kompakte Zeile und das Karussell, und daneben dieselben drei Formate in anderen Größen und mit dem Kürzel anstelle des Namens](/scalable/docs/scalable-ticker-card-overview.gif)

Die zweite Karte der Integration: die Wertpapiere eines nach dem anderen, für dort, wo eine ganze Karte zu viel ist - oben über einem Dashboard, in einer schmalen Spalte, neben anderen Karten. Sie kommt auf dieselbe Weise mit der Integration wie die [Scalable-Karte](../card/), steht unter **Scalable Capital Ticker** in der Kartenauswahl und wird in der Auswahl nach Entität (englisch **By entity**) für die Sensoren einer Position oder eines Watchlist-Eintrags vorgeschlagen. In YAML ist es nur:

```yaml
type: custom:scalable-ticker-card
```

**Format** unter **Einstellungen → Allgemein** wählt eines von dreien:

- **Laufband** - eine laufende Zeile aller Wertpapiere, ohne Ende. Unter dem Zeiger hält sie an.
- **Kompakte Zeile** - ein Wertpapier nach dem anderen: Logo, Name, Veränderung, eine kleine Kurve und der Kurs. Ein Wischen oder Ziehen führt weiter.
- **Karussell** - Kacheln nebeneinander, jede mit Name, Kurs, Veränderung, Logo und einer kleinen Kurve.

Wie die Scalable-Karte **zeigt sie nur**.

## Was sie durchläuft

**Zeigt** unter **Einstellungen → Inhalt** legt fest, welche Wertpapiere:

- **Portfolio-Positionen** - mit einem Schalter je Gruppe, wo in Scalables App Gruppen angelegt sind, und einem für die Positionen außerhalb jeder Gruppe.
- **Watchlist** - ein Wertpapier, das auch eine Position ist, erscheint einmal.
- **Gesamtwert** - das Depot als Ganzes vor dem Rest: sein Wert, seine Veränderung über den gewählten Zeitraum und die Kurve seiner Rendite.
- **Wertpapiere** - ein Menü mit allem, was die Schalter darüber durchlassen, jedes mit einem Haken. Entferne den Haken bei denen, die wegbleiben sollen, und übernimm die Auswahl. Was Scalable später auf eine Liste setzt, erscheint von selbst.

**Veränderung über** nennt den Zeitraum, den die Veränderung und die kleine Kurve abdecken, von **1T** bis **1J**; **Reihenfolge** sortiert nach Name, nach Wert oder nach Veränderung. Nach Wert kommen zuerst die Positionen, danach die Watchlist-Einträge nach Kurs.

## Ein Eintrag

**Was ein Eintrag zeigt** hat einen Schalter für jeden Teil: das [Logo](../logos/), den Funken von Market Insights vor dem Namen, das Kürzel - AAPL für Apple -, den Namen, den Kurs, die Veränderung und in der kompakten Zeile und im Karussell die kleine Kurve. **Positionswert** unter dem Kurs zeigt statt des Kurses eines Anteils, was die ganze Position wert ist; ein Wertpapier, das nur auf der Watchlist steht, behält seinen Kurs.

## Das Pop-up

Ein Klick auf ein Wertpapier öffnet seine Seite in einem Pop-up, dieselbe Seite wie in der [Scalable-Karte](../card-pages/#die-seite-eines-wertpapiers): der Kurs mit seiner Veränderung, die beiden Kurse von Scalables Schaltflächen **Verkaufen** und **Kaufen**, Market Insights, das Chart über **1T** bis **MAX** und **Ihre Position**. **Pop-up** unter **Einstellungen → Inhalt** hat einen Schalter für das Logo, Market Insights, das Diagramm, die beiden Kurse und deine Position. Ein Klick auf den Funken öffnet die Seite mit der Zusammenfassung von Market Insights darüber, und die Uhr an einem Wertpapier mit mehreren offenen Orders listet sie unter der Seite auf.

Pfeile oben im Pop-up, die Pfeiltasten und ein Wischen führen zum nächsten Wertpapier, in der Reihenfolge des Tickers. Ein Klick auf **Gesamtwert** öffnet stattdessen die [Insights](../card-pages/#insights)-Kurve des Depots - **Gesamtrendite** oder **Portfoliowert**, über **1T** bis **MAX**.

![Das Pop-up der Ticker-Karte auf Siemens Energy: oben die Pfeile und 5 / 6, das Logo und der Name, der Kurs mit der Veränderung von heute, der Verkaufs- und der Kaufkurs, die Zeile von Market Insights, das Ein-Tages-Chart und Ihre Position mit unkenntlich gemachten Zahlen](../../../assets/docs/scalable-ticker-card-pop-up.png)

## Wie sie sich bewegt

Unter **Einstellungen → Animation**:

- **Sekunden je Wertpapier** - wie lange eines stehen bleibt, bevor das nächste kommt, 2 bis 120; beim Laufband und beim Durchgleiten, wie lange eines zum Durchlaufen braucht.
- **Endlosschleife** - nach dem letzten Wertpapier kommt wieder das erste, ohne zum Anfang zurückzulaufen. Standardmäßig eingeschaltet.
- **Automatisch wechseln** - aus, gehst du die Wertpapiere von Hand durch. Der Wechsel pausiert unter dem Zeiger und solange das Pop-up offen ist.
- **Effekt** - für die kompakte Zeile: Schieben, Überblenden, Von unten nachrücken, Fallblatt oder Zoom-Überblendung. Für das Karussell: Schieben, Durchgleiten, Fokus, Gestaffelt einblenden oder Coverflow. **Dauer** legt fest, wie lange ein Wechsel dauert, 100 bis 3000 Millisekunden.

![Vier kompakte Zeilen beim Wechsel von einem Wertpapier zum nächsten, jede mit einem anderen Effekt: Überblenden, Von unten nachrücken, Fallblatt und Zoom-Überblendung](/scalable/docs/scalable-ticker-card-animations-compact-row.gif)

![Vier Karussells in Bewegung, jedes mit einem anderen Effekt: Durchgleiten, Fokus, Gestaffelt einblenden und Coverflow](/scalable/docs/scalable-ticker-card-animations-carousel.gif)

Wo das Gerät weniger Bewegung verlangt, weichen die Effekte dem einfachen Schieben, und das Laufband steht still und wird von Hand bewegt.

Mit der Tastatur sind das Laufband und die kompakte Zeile je ein Halt: Enter öffnet das vorderste Wertpapier, und die Pfeile des Pop-ups führen von dort weiter.
