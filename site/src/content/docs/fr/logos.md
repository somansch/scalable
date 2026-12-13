---
title: "Logos et mnémoniques"
description: "D'où les cartes tirent le logo et le mnémonique d'un titre, et ce qui quitte votre Home Assistant pour cela."
---

Scalable désigne un titre par son ISIN et ne fournit ni logo ni le mnémonique sous lequel il se négocie. Les cartes obtiennent les deux auprès de services publics qui ne demandent aucun compte :

- **Le logo** auprès du service de logos de [Parqet](https://www.parqet.com/).
- **Le mnémonique** - AAPL pour Apple - auprès d'[OpenFIGI](https://www.openfigi.com/), qui liste toutes les bourses où un titre se négocie. L'intégration en choisit une : pour une action, une cotation sur l'une des grandes bourses américaines - sauf pour une action allemande - sinon la bourse de son pays d'origine, sinon la bourse allemande ; pour un ETF, la bourse allemande.

Ce qui quitte votre Home Assistant pour cela, c'est l'**ISIN de chaque titre qu'une carte affiche** - rien sur vous, sur votre compte ni sur ce que vous en détenez. C'est Home Assistant qui interroge, pas le navigateur : une fois par titre, et la réponse est conservée 30 jours dans le stockage propre à Home Assistant ; les deux services voient donc un Home Assistant de temps à autre plutôt que chaque tableau de bord ouvert. Un service qui ne répond pas est laissé tranquille pendant un quart d'heure.

La carte Scalable interroge pour les titres dont elle dessine le logo - les entrées de ses listes tant que **Symbole** sous **Paramètres → Liste** est activé, et un titre dont la page est ouverte. La carte Ticker interroge pour chaque titre qu'elle fait défiler.

Un titre sans logo garde un symbole rond avec sa première lettre, et les ETF propres à Scalable portent l'emblème de Scalable. Les logos appartiennent à leurs propriétaires.
