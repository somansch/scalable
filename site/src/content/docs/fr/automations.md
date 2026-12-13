---
title: "Automatisations"
description: "Les entités que lit une automatisation, et l'action d'actualisation avec sa réponse."
---

## Utilisation dans vos propres automatisations

Chaque chiffre est un capteur, une automatisation le lit donc comme n'importe quel autre - les identifiants ci-dessous supposent le nom *Scalable* :

| Quoi | Entité |
|---|---|
| Valeur du portefeuille | `sensor.scalable_portfolio_total`, avec `_securities`, `_crypto` et `_cash` à côté |
| Solde du compte épargne | `sensor.scalable_overnight_balance` par compte |
| Montant du dépôt à terme | `sensor.scalable_<account>_amount` par compte |
| Crédit | `sensor.scalable_credit_used`, `_line`, `_available` |
| Dernière mise à jour | `sensor.scalable_last_update` - quand Scalable a été lu avec succès pour la dernière fois |
| Intervalle de mise à jour | `number.scalable_update_interval` - l'option de l'entrée, en minutes |
| Actualiser | `button.scalable_refresh` - relit Scalable maintenant |

Un long intervalle de mise à jour pour le quotidien et une actualisation quand cela compte : réglez l'intervalle sous [Configurer](../options/) ou via l'entité numérique, et faites appuyer l'automatisation sur le bouton - ou appelez l'action ci-dessous, qui attend aussi la réponse.

## L'action d'actualisation

**`scalable.refresh`** relit Scalable maintenant et attend la fin. Appelée avec une réponse, elle renvoie la valeur du portefeuille, les liquidités, les soldes, la ligne de crédit et le moment de la lecture - une automatisation peut ainsi demander des chiffres frais et agir en conséquence dans la même exécution. `entry` désigne l'entrée, et n'est nécessaire que lorsque plusieurs sont configurées.

```yaml
- action: scalable.refresh
  response_variable: scalable
- condition: template
  value_template: "{{ scalable.portfolio.cash > 1000 }}"
- action: notify.mobile_app_phone
  data:
    message: "Cash at Scalable: {{ scalable.portfolio.cash }} EUR, read {{ scalable.updated }}"
```

La réponse : `updated`, `portfolio` (`total`, `securities`, `crypto`, `cash`, `buying_power`, `estimated_taxes`, `valuation_time`), `overnight` (une liste de `id`, `name`, `balance`, `interest_rate`), `fixed_term` (une liste de `id`, `name`, `amount`, `maturity`), `credit` (`line`, `used`) et `wealth` (une liste de `id`, `name`, `value`, `return`).
