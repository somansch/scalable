---
title: "La carte Scalable Ticker"
description: "Les titres en bandeau défilant, en ligne compacte ou en carrousel, avec une fenêtre par titre."
---

![La carte Scalable Ticker en mouvement : le bandeau défilant tout en haut, en dessous la ligne compacte et le carrousel, et à côté les trois mêmes formats dans d'autres tailles et avec le mnémonique à la place du nom](/scalable/docs/scalable-ticker-card-overview.gif)

La seconde carte de l'intégration : les titres l'un après l'autre, là où une carte entière est de trop - tout en haut d'un tableau de bord, dans une colonne étroite, à côté d'autres cartes. Elle est fournie avec l'intégration de la même façon que la [carte Scalable](../card/), se trouve sous **Scalable Capital Ticker** dans le sélecteur de cartes et est suggérée, dans la partie du sélecteur qui propose des cartes par entité (**By entity** en anglais), pour les capteurs d'une position ou d'une entrée de la watchlist. En YAML, c'est simplement :

```yaml
type: custom:scalable-ticker-card
```

**Format** sous **Paramètres → Général** choisit l'un des trois :

- **Bandeau défilant** - une seule ligne défilante de tous les titres, sans fin. Il s'arrête sous le pointeur.
- **Ligne compacte** - un titre à la fois : logo, nom, variation, une petite courbe et le cours. Un balayage ou un glisser fait avancer.
- **Carrousel** - des tuiles côte à côte, chacune avec nom, cours, variation, logo et une petite courbe.

Comme la carte Scalable, elle **ne fait qu'afficher**.

## Ce qu'elle fait défiler

**Affiche** sous **Paramètres → Contenu** indique quels titres :

- **Positions du portefeuille** - avec un interrupteur par groupe quand des groupes sont créés dans l'application de Scalable, et un pour les positions hors de tout groupe.
- **Watchlist** - un titre qui est aussi une position n'apparaît qu'une fois.
- **Valeur totale** - le portefeuille dans son ensemble devant le reste : sa valeur, sa variation sur la période choisie et la courbe de son rendement.
- **Titres** - un menu de tout ce que les interrupteurs ci-dessus laissent passer, chacun avec une coche. Décochez ceux à laisser de côté et appliquez. Ce que Scalable ajoute plus tard à une liste apparaît de lui-même.

**Variation sur** désigne la période que couvrent la variation et la petite courbe, de **1J** à **1A** ; **Ordre** trie par nom, par valeur ou par variation. Par valeur, les positions passent d'abord et les entrées de la watchlist suivent selon leur cours.

## Une entrée

**Ce qu'affiche une entrée** a un interrupteur pour chaque élément : le [logo](../logos/), l'étincelle Market Insights devant le nom, le mnémonique - AAPL pour Apple - le nom, le cours, la variation, et dans la ligne compacte et le carrousel la petite courbe. **Valeur de la position** sous le cours affiche ce que vaut la position entière à la place du cours d'une part ; un titre qui n'est que dans la watchlist garde son cours.

## La fenêtre

Un clic sur un titre ouvre sa page dans une fenêtre, la même page que dans la [carte Scalable](../card-pages/#la-page-dun-titre) : le cours avec sa variation, les deux cours des boutons **Vendre** et **Acheter** de Scalable, Market Insights, le graphique de **1J** à **MAX** et **Votre position**. **Fenêtre** sous **Paramètres → Contenu** a un interrupteur pour le logo, Market Insights, le graphique, les deux cours et votre position. Un clic sur l'étincelle ouvre la page avec la synthèse Market Insights par-dessus, et l'horloge d'un titre ayant plusieurs ordres en cours les liste sous la page.

Les flèches en haut de la fenêtre, les touches fléchées et un balayage mènent au titre suivant, dans l'ordre du bandeau. Un clic sur **Valeur totale** ouvre à la place la courbe [Insights](../card-pages/#insights) du portefeuille - **Rendement total** ou **Valeur du portefeuille**, de **1J** à **MAX**.

![La fenêtre de la carte Ticker sur Siemens Energy : les flèches et 5 / 6 en haut, le logo et le nom, le cours avec la variation du jour, le cours de vente et le cours d'achat, la ligne Market Insights, le graphique sur un jour, et Votre position avec ses chiffres floutés](../../../assets/docs/scalable-ticker-card-pop-up.png)

## Comment elle bouge

Sous **Paramètres → Animation** :

- **Secondes par titre** - le temps pendant lequel un titre reste affiché avant le suivant, de 2 à 120 ; dans le bandeau défilant et avec le glissement continu, le temps qu'il met à passer.
- **Boucle sans fin** - après le dernier titre revient le premier, sans retour en arrière jusqu'au début. Activé par défaut.
- **Avancer automatiquement** - désactivé, vous parcourez les titres à la main. Le défilement se met en pause sous le pointeur et tant que la fenêtre est ouverte.
- **Effet** - pour la ligne compacte : glissement, fondu enchaîné, défilement vers le haut, afficheur à palettes ou fondu avec zoom. Pour le carrousel : glissement, glissement continu, focus, apparition échelonnée ou coverflow. **Durée** règle le temps que prend un passage, de 100 à 3000 millisecondes.

![Quatre lignes compactes passant d'un titre au suivant, chacune avec un autre effet : fondu enchaîné, défilement vers le haut, afficheur à palettes et fondu avec zoom](/scalable/docs/scalable-ticker-card-animations-compact-row.gif)

![Quatre carrousels en mouvement, chacun avec un autre effet : glissement continu, focus, apparition échelonnée et coverflow](/scalable/docs/scalable-ticker-card-animations-carousel.gif)

Quand l'appareil demande moins de mouvement, les effets cèdent la place au simple glissement, et le bandeau défilant reste immobile et se déplace à la main.

Au clavier, le bandeau défilant et la ligne compacte forment chacun un seul arrêt : Entrée ouvre le titre situé devant, et les flèches de la fenêtre mènent plus loin à partir de là.
