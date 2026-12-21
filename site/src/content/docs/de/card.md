---
title: "Die Scalable-Karte"
description: "Die Karte, die das Depot so zeigt wie Scalables Web-App, und was von der Web-App abweicht."
---

![Der Überblick der Scalable-Karte: der Kopf des Brokers mit seinem Tarif, der Gesamtwert mit der Veränderung von heute und einer Kurve daneben, das Guthaben mit dem, was investierbar ist, und die Positionen unter Aktien und ETFs, jede mit ihrem Logo, einer kleinen Kurve, ihrer Veränderung und ihrem Kurs - zwei davon mit einer offenen Order, eine mit dem Funken von Market Insights; daneben die Watchlist und eine dritte Karte auf dem Tagesgeld. Beträge und die Namen der anderen Positionen sind unkenntlich gemacht](../../../assets/docs/scalable-card-overview.png)

Die eigene Karte der Integration: das Depot, wie Scalables Web-App es zeigt, mit denselben Reitern - **Überblick, Sparpläne, Preisalarme, Insights, Transaktionen**. Wo das Konto mehr hat als den Broker, schaltet ein Dropdown unter dem Titel auf [das Tagesgeld, ein Festgeld oder Credit](../card-pages/#tagesgeld-festgeld-und-credit) oder ein Wealth-Portfolio um, so wie die Startseite der Web-App sie anbietet. Jedes Produkt beginnt mit seinem Kopf: sein Symbol auf einer Scheibe, sein Name und, beim Broker, der Tarif, abgelesen an seiner monatlichen Gebührenbuchung.

Sie kommt mit der Integration. Es gibt nichts herunterzuladen, nichts nach `www` zu kopieren und nichts als Dashboard-Ressource einzutragen - starte Home Assistant nach der Installation neu, und die Karte ist da, unter **Scalable Capital** in der Kartenauswahl - und in der Auswahl nach Entität (englisch **By entity**) wird sie für jede Entität der Integration vorgeschlagen; bei mehr als einem Scalable-Konto eingestellt auf das, zu dem die Entität gehört. Der Eintrag, der in den Einstellungen unter den Ressourcen der Dashboards auftaucht (englisch **Settings → Dashboards → Resources**), gehört der Integration: Sie schreibt ihn, lässt ihn auf die Version zeigen, die sie ausliefert, und nimmt ihn mit dem letzten Eintrag wieder heraus. In YAML ist es nur:

```yaml
type: custom:scalable-card
```

Die Karte **zeigt nur**. Sie hat keine Schaltflächen, um zu kaufen, zu verkaufen, eine Order zu stornieren oder einen Alarm zu setzen, und die Integration dahinter kann nichts davon.

Neben dem Titel stehen die Zeit der letzten Aktualisierung und ein kleines Symbol, das Scalable sofort neu liest, statt auf die nächste zu warten. Beide werden rot, solange Scalable auf eine neue Anmeldung wartet, und beide bleiben, wenn der Titel ausgeblendet ist - das Dropdown nimmt dann die Zeile des Titels ein.

## Was von der Web-App abweicht

Drei Dinge, weil Scalable sie nicht herausgibt:

- **Die eigene Kurve des Depots** - neben dem Gesamtwert und unter Insights - wird aus dem gezeichnet, was Home Assistant für den Wert des Depots aufgezeichnet hat. Sie reicht deshalb bis zu dem Tag zurück, an dem die Integration eingerichtet wurde, nicht bis zu dem Tag, an dem das Depot eröffnet wurde, und zeigt eine graue Lücke, wo nichts aufgezeichnet wurde.
- **Krypto** ist eine einzige Zahl; einzelne Coins werden nicht aufgelistet.
- **Die Artikel hinter Market Insights.** Ihre Schlagzeilen werden aufgelistet; die Artikel selbst öffnen sich nur in Scalables App.

**Logos** gibt Scalable ebenfalls nicht heraus. Die Karten holen sie woanders - siehe [Logos und Kürzel](../logos/).

Und zwei Dinge, die die Karte ergänzt. **3M** und **6M** stehen auf dem Schalter des Überblicks; die Web-App behält sie der eigenen Seite eines Wertpapiers vor. Und die Veränderung steht in Prozent, in Klammern hinter dem Namen des Zeitraums und hinter der **Gesamtrendite** unter Insights: Scalable meldet die Veränderung nur in Euro, Ein- und Auszahlungen herausgerechnet, der Prozentwert ist also diese Veränderung als Anteil dessen, womit der Zeitraum begann - der Wert zu seinem Beginn plus das, was seitdem eingezahlt wurde, also der Wert jetzt abzüglich der Veränderung. Eine Einzahlung innerhalb des Zeitraums ist deshalb kein Gewinn, und ein Zeitraum, der vor die Eröffnung des Kontos zurückreicht, zählt ab null. **Veränderung in Prozent** unter **Einstellungen → Inhalt → Broker** schaltet das ab.

![Der Kopf des Überblicks mit dem Zeitraumschalter von 1T bis Seit Kauf, darunter 3M und 6M, und unter dem Gesamtwert die Veränderung von heute in Euro, gefolgt von Heute und der Veränderung in Prozent in Klammern](../../../assets/docs/scalable-card-percentage-3m-6m.png)
