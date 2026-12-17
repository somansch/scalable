---
title: "Verlauf importieren"
description: "Den Portfoliowert aus der Zeit vor der Einrichtung der Integration laden, aus einem Export von Scalables Kommandozeile."
---

Home Assistant kennt dein Portfolio ab dem Tag, an dem du die Integration eingerichtet hast. Dort beginnen deshalb die beiden Kurven der Karte unter **Insights**, **Gesamtrendite** und **Portfoliowert**. Die Aktion **`scalable.import_history`** füllt die Zeit davor: Sie nimmt einen Export des Portfolioverlaufs und schreibt ihn in die Langzeitstatistik.

Der Export kommt aus der [Scalable CLI](https://github.com/ScalableCapital/scalable-cli), Scalables eigener Kommandozeile. Sie läuft auf deinem Computer, nicht in Home Assistant, und du brauchst sie nur einmal.

## Schritt für Schritt

1. **CLI erlauben.** Schalte in Scalables Web-App unter **Profil → Sicherheit → Agentic Investing** die **Scalable CLI** ein.
2. **CLI installieren**, auf deinem Computer und aus Scalables Repository, und anmelden. Mit `--local-read-only` kann diese Sitzung keine Orders aufgeben:
   ```bash
   sc login --local-read-only
   ```
3. **Verlauf exportieren**, in eine Datei. Der Befehl fragt drei Zeiträume ab, weil Scalable die jüngere Vergangenheit in feineren Schritten aufhebt. Unter macOS und Linux:
   ```bash
   for t in max 1m 7d; do sc broker chart --timeframe $t --json; done > scalable-history.json
   ```
   Unter Windows, in der PowerShell und im Ordner von `scalable-cli.exe`:
   ```powershell
   "max","1m","7d" | ForEach-Object { .\scalable-cli.exe broker chart --timeframe $_ --json } | Out-File -Encoding utf8 scalable-history.json
   ```
4. **Importieren.** Öffne die Datei in einem Texteditor und kopiere alles. Öffne in Home Assistant **Entwicklerwerkzeuge → Aktionen** (in neueren Versionen von Home Assistant **Einstellungen → Werkzeuge → Aktionen**), wähle **Scalable Capital: Verlauf importieren**, füge es bei **Export** ein und führe die Aktion aus.

Die Kurve zeigt die älteren Tage nach ein paar Minuten, sobald der Recorder sie gespeichert hat. Danach kannst du die **Scalable CLI** in deinem Profil wieder ausschalten.

## Was geschrieben wird

| Aus dem Export | Geht an |
|---|---|
| Der Portfoliowert | Den Sensor **Gesamtwert** (`sensor.scalable_portfolio_total`) |
| Die Rendite seit dem ersten Kauf | Den Sensor **Veränderung seit Kauf** (`sensor.scalable_portfolio_change_since_buy`), nur aus dem Zeitraum `max` |

- **So fein, wie Scalable es hat.** Die lange Sicht kommt mit einem Wert pro Tag, der letzte Monat und die letzte Woche in feineren Schritten; Home Assistant hält höchstens einen Wert pro Stunde. Die Aktion führt die drei Exporte zusammen; ein einzelner Export geht auch.
- **Nur die Zeit vor dem ersten eigenen Wert von Home Assistant.** Aufgezeichnetes wird nicht geändert, und ein zweiter Aufruf schreibt nichts mehr dazu.
- **Beide Insights-Kurven bekommen die Vergangenheit.** Die Karte zeichnet die Gesamtrendite aus denselben Werten, abzüglich deiner Einzahlungen, die sie aus deinen Transaktionen kennt.
- **Andere Sensoren bleiben, wie sie sind.** Der Export kennt keine Vergangenheit für den Wert der Wertpapiere allein, den Kaufwert oder die Rendite der Positionen.

Mit Antwort aufgerufen, nennt die Aktion die Sensoren, in die sie geschrieben hat, wie viele Werte jeder bekam und welche Stunden sie umfassen. `entry` nennt den Eintrag und ist nur nötig, wenn mehr als einer eingerichtet ist.

```yaml
- action: scalable.import_history
  data:
    chart: '{"ok": true, "command": "broker.chart", "data": { }}'
  response_variable: imported
```
