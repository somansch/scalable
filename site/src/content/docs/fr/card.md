---
title: "La carte Scalable"
description: "La carte qui affiche le portefeuille comme le fait la web app de Scalable, et ce qui diffère de la web app."
---

![L'aperçu de la carte Scalable : l'en-tête du broker avec son forfait, la valeur totale avec la variation du jour et une courbe à côté, le solde de liquidités avec ce qui peut être investi, et les positions sous Actions et ETF, chacune avec son logo, une petite courbe, sa variation et son cours - deux d'entre elles avec un ordre en cours, une avec l'étincelle Market Insights ; à côté, la watchlist, et une troisième carte sur le compte épargne. Les montants et les noms des autres positions sont floutés](../../../assets/docs/scalable-card-overview.png)

La carte propre à l'intégration : le portefeuille tel que l'affiche la web app de Scalable, avec les mêmes onglets - **Aperçu, Plans d'épargne, Alertes de prix, Insights, Transactions**. Quand le compte possède plus que le broker, un menu déroulant sous le titre passe au [compte épargne, à un dépôt à terme ou au crédit](../card-pages/#compte-épargne-dépôts-à-terme-et-crédit) ou à un portefeuille Wealth, comme les propose la page d'accueil de la web app. Chaque produit s'ouvre sur son en-tête : son symbole sur un disque, son nom et, pour le broker, le forfait, lu dans le prélèvement mensuel de ses frais.

Elle est fournie avec l'intégration. Il n'y a rien à télécharger, rien à copier dans `www` et rien à déclarer comme ressource de tableau de bord - redémarrez Home Assistant après l'installation et la carte est là, sous **Scalable Capital** dans le sélecteur de cartes - et dans la partie du sélecteur qui propose des cartes par entité (**By entity** en anglais), elle est suggérée pour chaque entité de l'intégration ; avec plusieurs comptes Scalable, réglée sur celui auquel l'entité appartient. L'entrée qui apparaît dans la liste des ressources des tableaux de bord (en anglais **Settings → Dashboards → Resources**) est celle de l'intégration : elle l'écrit, la maintient pointée sur la version qu'elle sert, et la retire avec la dernière entrée. En YAML, c'est simplement :

```yaml
type: custom:scalable-card
```

La carte **ne fait qu'afficher**. Elle n'a aucun bouton pour acheter, vendre, annuler un ordre ou créer une alerte, et l'intégration qui est derrière ne peut rien faire de tout cela non plus.

À côté du titre figurent l'heure de la dernière mise à jour et un petit symbole qui relit Scalable tout de suite au lieu d'attendre la prochaine. Les deux passent au rouge tant que Scalable attend une nouvelle connexion, et les deux restent quand le titre est masqué - le menu déroulant prend alors la ligne du titre.

## Ce qui diffère de la web app

Trois choses, parce que Scalable ne les fournit pas :

- **La courbe propre au portefeuille** - à côté de la valeur totale et sous Insights - est tracée à partir de ce que Home Assistant a enregistré pour la valeur du portefeuille. Elle remonte donc au jour où l'intégration a été configurée, pas au jour de l'ouverture du portefeuille, et montre un trou gris là où rien n'a été enregistré.
- **Les cryptos** sont un seul chiffre ; les cryptomonnaies ne sont pas listées une à une.
- **Les articles derrière Market Insights.** Leurs titres sont listés ; les articles eux-mêmes ne s'ouvrent que dans l'application de Scalable.

**Les logos**, Scalable ne les fournit pas non plus. Les cartes les obtiennent ailleurs - voir [Logos et mnémoniques](../logos/).

Et deux choses que la carte ajoute. **3M** et **6M** figurent dans le sélecteur de l'aperçu, alors que la web app les réserve à la page d'un titre. Et la variation figure en pourcentage, entre parenthèses après le nom de la période et après le **Rendement total** sous Insights : Scalable ne fournit la variation qu'en euros, dépôts et retraits déduits ; le pourcentage est donc cette variation rapportée à ce avec quoi la période a commencé - la valeur à son début plus ce qui a été versé depuis, soit la valeur actuelle moins la variation. Un dépôt pendant la période n'est donc pas un gain, et une période qui remonte avant l'ouverture du compte part de zéro. **Variation en pourcentage** sous **Paramètres → Contenu → Broker** le désactive.

![L'en-tête de l'aperçu avec le sélecteur de période de 1J à Depuis l'achat, 3M et 6M compris, et sous la valeur totale la variation du jour en euros suivie d'Aujourd'hui et de la variation en pourcentage entre parenthèses](../../../assets/docs/scalable-card-percentage-3m-6m.png)
