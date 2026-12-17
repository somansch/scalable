---
title: "Importare lo storico"
description: "Caricare il valore del portafoglio di prima della configurazione dell'integrazione, da un'esportazione della riga di comando di Scalable."
---

Home Assistant conosce il tuo portafoglio dal giorno in cui hai configurato l'integrazione, quindi le due curve della scheda in **Insights**, **Rendimento totale** e **Valore del portafoglio**, iniziano lì. L'azione **`scalable.import_history`** riempie il periodo precedente: prende un'esportazione dell'andamento del portafoglio e la scrive nelle statistiche a lungo termine.

L'esportazione proviene dalla [Scalable CLI](https://github.com/ScalableCapital/scalable-cli), la riga di comando di Scalable. Gira sul tuo computer, non in Home Assistant, e ti serve una volta sola.

## Passo dopo passo

1. **Consentire la CLI.** Nell'app web di Scalable attiva **Scalable CLI** in **Profilo → Sicurezza → Agentic Investing**.
2. **Installare la CLI** sul tuo computer, dal repository di Scalable, e accedere. Con `--local-read-only` questa sessione non può inviare ordini:
   ```bash
   sc login --local-read-only
   ```
3. **Esportare l'andamento** in un file. Il comando chiede tre periodi, perché Scalable conserva il passato recente a passi più fini. Su macOS e Linux:
   ```bash
   for t in max 1m 7d; do sc broker chart --timeframe $t --json; done > scalable-history.json
   ```
   Su Windows, in PowerShell e nella cartella di `scalable-cli.exe`:
   ```powershell
   "max","1m","7d" | ForEach-Object { .\scalable-cli.exe broker chart --timeframe $_ --json } | Out-File -Encoding utf8 scalable-history.json
   ```
4. **Importare.** Apri il file in un editor di testo e copia tutto. In Home Assistant apri **Strumenti per sviluppatori → Azioni** (nelle versioni più recenti di Home Assistant **Impostazioni → Strumenti → Azioni**), scegli **Scalable Capital: Importa storico**, incollalo in **Esportazione** ed esegui l'azione.

La curva mostra i giorni precedenti dopo qualche minuto, quando il recorder li ha salvati. Dopo puoi disattivare di nuovo **Scalable CLI** nel tuo profilo.

## Che cosa viene scritto

| Dall'esportazione | Va a |
|---|---|
| Il valore del portafoglio | Il sensore **Valore totale** (`sensor.scalable_portfolio_total`) |
| Il rendimento dal primo acquisto | Il sensore **Variazione dall'acquisto** (`sensor.scalable_portfolio_change_since_buy`), solo dal periodo `max` |

- **Fine quanto lo conserva Scalable.** Il lungo periodo arriva con un valore al giorno, l'ultimo mese e l'ultima settimana a passi più fini; Home Assistant conserva al massimo un valore all'ora. L'azione unisce le tre esportazioni; ne basta anche una sola.
- **Solo il periodo precedente al primo valore proprio di Home Assistant.** Nulla di quanto registrato viene modificato, ed eseguire l'azione una seconda volta non scrive altro.
- **Entrambe le curve di Insights ricevono il passato.** La scheda disegna il rendimento totale dagli stessi valori, meno quanto hai versato, che conosce dalle tue transazioni.
- **Gli altri sensori restano come sono.** L'esportazione non ha un passato per il valore dei soli titoli, il valore di acquisto o il rendimento delle posizioni.

Chiamata con una risposta, l'azione indica i sensori in cui ha scritto, quanti valori ha ricevuto ciascuno e quali ore coprono. `entry` indica la voce ed è necessario solo quando ne è configurata più di una.

```yaml
- action: scalable.import_history
  data:
    chart: '{"ok": true, "command": "broker.chart", "data": { }}'
  response_variable: imported
```
