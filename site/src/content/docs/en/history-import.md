---
title: "Import history"
description: "Load the portfolio's value from before the integration was set up, from an export of Scalable's command line."
---

Home Assistant knows your portfolio from the day you set the integration up, so the card's two curves under **Insights**, **Total return** and **Portfolio value**, start there. The action **`scalable.import_history`** fills in the time before: it takes an export of the portfolio's course and writes it into the long-term statistics.

The export comes from the [Scalable CLI](https://github.com/ScalableCapital/scalable-cli), Scalable's own command line. It runs on your computer, not in Home Assistant, and you need it once.

## Step by step

1. **Allow the CLI.** In Scalable's web app, switch on **Scalable CLI** under **Profile → Security → Agentic Investing**.
2. **Install the CLI** on your computer, from Scalable's repository, and sign in. `--local-read-only` keeps this session from placing orders:
   ```bash
   sc login --local-read-only
   ```
3. **Export the course** into one file. The command asks for three timeframes, because Scalable keeps the recent past in finer steps. On macOS and Linux:
   ```bash
   for t in max 1m 7d; do sc broker chart --timeframe $t --json; done > scalable-history.json
   ```
   On Windows, in PowerShell and in the folder of `scalable-cli.exe`:
   ```powershell
   "max","1m","7d" | ForEach-Object { .\scalable-cli.exe broker chart --timeframe $_ --json } | Out-File -Encoding utf8 scalable-history.json
   ```
4. **Import it.** Open the file in a text editor and copy all of it. In Home Assistant open **Developer tools → Actions** (in newer versions of Home Assistant **Settings → Tools → Actions**), choose **Scalable Capital: Import history**, paste it into **Export** and perform the action.

The curve shows the older days after a few minutes, once the recorder has stored them. Afterwards you can switch **Scalable CLI** off again in your profile.

## What is written

| From the export | Goes to |
|---|---|
| The portfolio's value | The sensor **Total value** (`sensor.scalable_portfolio_total`) |
| The return since the first purchase | The sensor **Change since purchase** (`sensor.scalable_portfolio_change_since_buy`), from the timeframe `max` only |

- **As fine as Scalable has it.** The long run comes as one value per day, the last month and the last week in finer steps; Home Assistant keeps one value an hour at most. The action puts the three exports together; a single export works too.
- **Only the time before Home Assistant's own first figure.** Nothing recorded is changed, and performing the action a second time writes nothing more.
- **Both Insights curves get the past.** The card draws the total return from the same values, less what you paid in, which it knows from your transactions.
- **Other sensors stay as they are.** The export has no past for the value of the securities alone, the purchase value or the return of the positions.

Called with a response, the action answers with the sensors it wrote to, how many values each got and the hours they span. `entry` names the entry, and is needed only when more than one is set up.

```yaml
- action: scalable.import_history
  data:
    chart: '{"ok": true, "command": "broker.chart", "data": { }}'
  response_variable: imported
```
