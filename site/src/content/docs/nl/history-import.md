---
title: "Geschiedenis importeren"
description: "De waarde van de portefeuille van vóór het instellen van de integratie laden, uit een export van de opdrachtregel van Scalable."
---

Home Assistant kent je portefeuille vanaf de dag waarop je de integratie hebt ingesteld, dus de twee curves van de kaart onder **Insights**, **Totaalrendement** en **Portefeuillewaarde**, beginnen daar. De actie **`scalable.import_history`** vult de tijd daarvoor: ze neemt een export van het verloop van de portefeuille en schrijft die in de langetermijnstatistieken.

De export komt uit de [Scalable CLI](https://github.com/ScalableCapital/scalable-cli), de eigen opdrachtregel van Scalable. Die draait op je computer, niet in Home Assistant, en je hebt hem maar één keer nodig.

## Stap voor stap

1. **De CLI toestaan.** Schakel in de webapp van Scalable **Scalable CLI** in onder **Profiel → Beveiliging → Agentic Investing**.
2. **De CLI installeren** op je computer, uit de repository van Scalable, en inloggen. Met `--local-read-only` kan deze sessie geen orders plaatsen:
   ```bash
   sc login --local-read-only
   ```
3. **Het verloop exporteren** naar één bestand. De opdracht vraagt drie perioden op, omdat Scalable het recente verleden in fijnere stappen bewaart. Op macOS en Linux:
   ```bash
   for t in max 1m 7d; do sc broker chart --timeframe $t --json; done > scalable-history.json
   ```
   Op Windows, in PowerShell en in de map van `scalable-cli.exe`:
   ```powershell
   "max","1m","7d" | ForEach-Object { .\scalable-cli.exe broker chart --timeframe $_ --json } | Out-File -Encoding utf8 scalable-history.json
   ```
4. **Importeren.** Open het bestand in een teksteditor en kopieer alles. Open in Home Assistant **Ontwikkelhulpmiddelen → Acties** (in nieuwere versies van Home Assistant **Instellingen → Hulpmiddelen → Acties**), kies **Scalable Capital: Geschiedenis importeren**, plak het in **Export** en voer de actie uit.

De curve toont de oudere dagen na een paar minuten, zodra de recorder ze heeft opgeslagen. Daarna kun je **Scalable CLI** in je profiel weer uitschakelen.

## Wat er wordt geschreven

| Uit de export | Gaat naar |
|---|---|
| De waarde van de portefeuille | De sensor **Totale waarde** (`sensor.scalable_portfolio_total`) |
| Het rendement sinds de eerste aankoop | De sensor **Verandering sinds aankoop** (`sensor.scalable_portfolio_change_since_buy`), alleen uit de periode `max` |

- **Zo fijn als Scalable het heeft.** De lange termijn komt met één waarde per dag, de laatste maand en de laatste week in fijnere stappen; Home Assistant bewaart hooguit één waarde per uur. De actie voegt de drie exports samen; één export werkt ook.
- **Alleen de tijd vóór de eerste eigen waarde van Home Assistant.** Niets van wat is vastgelegd wordt gewijzigd, en de actie een tweede keer uitvoeren schrijft niets meer.
- **Beide Insights-curves krijgen het verleden.** De kaart tekent het totaalrendement uit dezelfde waarden, min wat je hebt gestort, wat ze uit je transacties kent.
- **Andere sensoren blijven zoals ze zijn.** De export heeft geen verleden voor de waarde van de effecten alleen, de aankoopwaarde of het rendement van de posities.

Aangeroepen met een antwoord noemt de actie de sensoren waarin ze heeft geschreven, hoeveel waarden elk kreeg en welke uren ze beslaan. `entry` noemt het item en is alleen nodig als er meer dan één is ingesteld.

```yaml
- action: scalable.import_history
  data:
    chart: '{"ok": true, "command": "broker.chart", "data": { }}'
  response_variable: imported
```
