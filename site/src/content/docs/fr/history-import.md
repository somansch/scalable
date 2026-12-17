---
title: "Importer l'historique"
description: "Charger la valeur du portefeuille d'avant la configuration de l'intégration, à partir d'un export de la ligne de commande de Scalable."
---

Home Assistant connaît votre portefeuille depuis le jour où vous avez configuré l'intégration ; les deux courbes de la carte sous **Insights**, **Rendement total** et **Valeur du portefeuille**, commencent donc là. L'action **`scalable.import_history`** comble la période d'avant : elle prend un export de l'évolution du portefeuille et l'écrit dans les statistiques à long terme.

L'export provient de la [Scalable CLI](https://github.com/ScalableCapital/scalable-cli), la ligne de commande de Scalable. Elle s'exécute sur votre ordinateur, pas dans Home Assistant, et vous n'en avez besoin qu'une fois.

## Pas à pas

1. **Autoriser la CLI.** Dans l'application web de Scalable, activez **Scalable CLI** sous **Profil → Sécurité → Agentic Investing**.
2. **Installer la CLI** sur votre ordinateur, depuis le dépôt de Scalable, et vous connecter. Avec `--local-read-only`, cette session ne peut pas passer d'ordres :
   ```bash
   sc login --local-read-only
   ```
3. **Exporter l'évolution** dans un fichier. La commande demande trois périodes, car Scalable conserve le passé récent par pas plus fins. Sous macOS et Linux :
   ```bash
   for t in max 1m 7d; do sc broker chart --timeframe $t --json; done > scalable-history.json
   ```
   Sous Windows, dans PowerShell et dans le dossier de `scalable-cli.exe` :
   ```powershell
   "max","1m","7d" | ForEach-Object { .\scalable-cli.exe broker chart --timeframe $_ --json } | Out-File -Encoding utf8 scalable-history.json
   ```
4. **Importer.** Ouvrez le fichier dans un éditeur de texte et copiez tout. Dans Home Assistant, ouvrez **Outils de développement → Actions** (dans les versions récentes de Home Assistant **Paramètres → Outils → Actions**), choisissez **Scalable Capital : Importer l'historique**, collez-le dans **Export** et exécutez l'action.

La courbe affiche les jours plus anciens après quelques minutes, une fois que le recorder les a enregistrés. Vous pouvez ensuite désactiver de nouveau **Scalable CLI** dans votre profil.

## Ce qui est écrit

| De l'export | Va vers |
|---|---|
| La valeur du portefeuille | Le capteur **Valeur totale** (`sensor.scalable_portfolio_total`) |
| Le rendement depuis le premier achat | Le capteur **Variation depuis l'achat** (`sensor.scalable_portfolio_change_since_buy`), uniquement à partir de la période `max` |

- **Aussi fin que Scalable le conserve.** Le long terme arrive avec une valeur par jour, le dernier mois et la dernière semaine par pas plus fins ; Home Assistant conserve au plus une valeur par heure. L'action réunit les trois exports ; un seul export fonctionne aussi.
- **Uniquement la période précédant la première valeur propre de Home Assistant.** Rien de ce qui est enregistré n'est modifié, et exécuter l'action une seconde fois n'écrit rien de plus.
- **Les deux courbes d'Insights reçoivent le passé.** La carte trace le rendement total à partir des mêmes valeurs, moins ce que vous avez versé, qu'elle connaît par vos transactions.
- **Les autres capteurs restent tels quels.** L'export n'a pas de passé pour la valeur des titres seuls, la valeur d'achat ni le rendement des positions.

Appelée avec une réponse, l'action indique les capteurs dans lesquels elle a écrit, combien de valeurs chacun a reçues et quelles heures elles couvrent. `entry` nomme l'entrée et n'est nécessaire que s'il y en a plusieurs.

```yaml
- action: scalable.import_history
  data:
    chart: '{"ok": true, "command": "broker.chart", "data": { }}'
  response_variable: imported
```
