---
title: "Entités"
description: "Tous les appareils et entités que crée l'intégration, avec leurs attributs."
---

La page de l'intégration regroupe les appareils :

| Groupe | Appareils |
|---|---|
| **Broker** | *‹Nom› Broker*, *‹Nom› Watchlist*, *‹Nom› Alertes de prix* |
| **Broker · Actions**, **Broker · ETF**, … | un appareil par position, sous son type de titre |
| **Compte épargne** | un appareil par compte épargne que Scalable fournit |
| **Dépôts à terme** | un appareil par dépôt à terme |
| **Crédit** | *‹Nom› Crédit* |
| **Wealth** | un appareil par portefeuille Wealth |

Un groupe apparaît dès qu'il devient nécessaire - un type de titre avec la première position de ce type, un produit quand le compte le possède. Home Assistant n'affiche qu'un niveau de groupes : c'est pourquoi un type de titre se trouve à côté du groupe du broker plutôt qu'à l'intérieur. Les groupes peuvent être renommés ; ceux d'une version antérieure sont repris. Les noms des groupes et des appareils sont dans la langue réglée pour Home Assistant.

Les identifiants d'entité ci-dessous supposent le nom *Scalable*.

## Broker

| Entité | Ce que c'est |
|---|---|
| `sensor.scalable_portfolio_total` | Valeur totale, liquidités comprises |
| `sensor.scalable_portfolio_cash` | Solde en espèces ; attributs `buying_power`, `pending_buy_orders` |
| `sensor.scalable_portfolio_estimated_taxes` | Les impôts estimés par Scalable, tels que son interface les fournit avec le solde en espèces |
| `sensor.scalable_portfolio_securities` | Valeur de tous les titres |
| `sensor.scalable_portfolio_crypto` | Valeur de toutes les cryptos |
| `sensor.scalable_portfolio_change_day` / `_week` / `_month` / `_3_months` / `_6_months` / `_ytd` / `_year` / `_since_buy` | La variation en euros par période, telle que l'affiche le sélecteur de la web app |
| `sensor.scalable_portfolio_invested` | Valeur d'achat de toutes les positions |
| `sensor.scalable_portfolio_return` / `_return_pct` | Rendement latent de toutes les positions |
| `sensor.scalable_portfolio_type_stock`, `_type_etf`, … | Valeur par type de titre ; attributs `positions`, `names`, `share_pct`, `invested`, `return`, `return_pct` |
| `sensor.scalable_last_update` | Quand Scalable a été lu avec succès pour la dernière fois (diagnostic) |
| `number.scalable_update_interval` | Minutes entre deux lectures - l'option de l'entrée, réglable ici aussi (configuration) |
| `button.scalable_refresh` | Relit Scalable maintenant |

## Une position

Avec `‹position›` le nom du titre, p. ex. `sensor.scalable_caterpillar_value` :

| Entité | Ce que c'est |
|---|---|
| `…_value` | Ce que vaut la position ; attributs `isin`, `type`, `quantity`, `invested` et la variation par période pour la position entière |
| `…_price` | Le cours actuel ; attributs `bid`, `ask`, `price_time`, `outdated` et la variation par période pour une part |
| `…_quantity` | Nombre de parts détenues |
| `…_change_day` | La variation du jour en pourcentage |
| `…_invested` | Valeur d'achat ; attribut `average_price` |
| `…_return` / `…_return_pct` | Rendement latent depuis l'achat |
| `…_open_orders` | Ordres pas encore exécutés ; attribut `orders` avec le sens, la quantité, la limite et le stop |

La variation par période est fournie sous `change_day`, `change_week`, `change_month`, `change_3_months`, `change_6_months`, `change_ytd`, `change_year`, `change_max`, chacune aussi sous `…_pct`.

**La valeur d'achat** n'est pas une donnée que Scalable fournit. Elle est reconstituée à partir de l'historique des transactions - les achats ajoutés, les ventes retranchées au cours moyen - puis comparée à la quantité de la position. Quand les deux ne concordent pas, par exemple après un transfert de titres ou un fractionnement, les capteurs qui en dépendent affichent *inconnu* plutôt qu'un nombre qui a seulement l'air juste.

Les capteurs d'une position vendue deviennent *indisponibles* ; son appareil peut alors être supprimé - ou l'est pour vous, voir **Supprimer ce que Scalable ne liste plus** sous [Configurer](../options/).

## Compte épargne, dépôt à terme et crédit

Les produits à côté du broker, chacun étant un appareil distinct : chaque compte épargne que Scalable fournit, chaque dépôt à terme et la ligne de crédit sur titres. Les taux sont en pourcentage par an. Le premier compte épargne garde les identifiants ci-dessous ; un compte supplémentaire se distingue par son nom et le début de son identifiant, comme un dépôt à terme : `sensor.scalable_overnight_<name>_<id>_balance`.

| Entité | Ce qu'elle contient |
|---|---|
| `sensor.scalable_overnight_balance` | Ce qui se trouve sur le compte épargne ; attributs `account_name`, `owner_kind` (`personal` ou `junior`), `active`, `interest_bearing`, `lifetime_interest` |
| `sensor.scalable_overnight_interest_rate` | Le taux d'intérêt du compte |
| `sensor.scalable_overnight_accrued` | Intérêts courus depuis le dernier versement ; attribut `lifetime_interest` |
| `sensor.scalable_overnight_next_payout` | Ce que le prochain versement devrait rapporter ; attribut `next_payout_date` |
| `sensor.scalable_<name>_<id>_amount` | Ce qui a été placé sur le dépôt à terme ; attributs `state`, `months`, `start`, `maturity`, `auto_renewal`, `estimated_payout` |
| `…_interest_rate` | Le taux nominal ; attribut `effective_rate` |
| `…_accrued` | Intérêts bruts courus jusqu'ici ; attribut `estimated_payout` |
| `…_maturity` | Quand la durée prend fin ; attributs `start`, `months`, `auto_renewal` |
| `sensor.scalable_credit_used` / `_line` / `_available` | La ligne de crédit sur titres - ce qui en est utilisé, la ligne, ce qui reste ; chacun avec les trois en attributs. Seulement quand une ligne est mise en place. L'interface de Scalable ne fournit ni le taux ni la prochaine date d'intérêts |

Un compte que Scalable ne liste plus s'affiche comme indisponible. L'interface de Scalable désigne d'elle-même le compte épargne personnel. Le compte junior d'un enfant, elle le refuse pour l'instant, même par son identifiant ; l'intégration garde chaque identifiant de compte qu'elle a vu et l'interroge à chaque mise à jour : un tel compte revient donc de lui-même dès que Scalable le fournit de nouveau. Les dépôts à terme junior ne sont pas proposés par l'interface de Scalable.

## Wealth

Un portefeuille Scalable Wealth - un portefeuille géré - est un appareil distinct. L'intégration lit ce qu'il vaut et ce qu'il a rapporté, et la carte Scalable l'affiche sur une page à part.

| Entité | Ce qu'elle contient |
|---|---|
| `sensor.scalable_wealth_<name>_<id>_value` | Ce que vaut le portefeuille ; attributs `portfolio_name`, `type`, `invested`, `valuation_time` |
| `…_return` | Ce qu'il a rapporté, en euros |
| `…_return_pct` | Le taux de rendement simple, en pourcentage |
| `…_time_weighted_return` | Le rendement pondéré dans le temps, en pourcentage - la performance propre du portefeuille, sans l'effet des versements et des retraits |

Un portefeuille résilié est laissé de côté, et celui pour lequel Scalable n'a pas de valorisation s'affiche comme *inconnu*.

## Watchlist

Par entrée, `sensor.scalable_watchlist_‹name›_price` et `…_change_day`, le cours avec les mêmes attributs que celui d'une position.

## Alertes de prix

`sensor.scalable_alerts_active` compte les alertes encore en attente (attribut `triggered`). Chaque alerte est un capteur, p. ex. `sensor.scalable_alert_caterpillar_785_84`, dont l'état est le prix qu'elle attend ; attributs `direction`, `active`, `triggered`, `triggered_time`, et - quand le titre est une position ou figure dans la watchlist - `current_price` et `distance_pct`.
