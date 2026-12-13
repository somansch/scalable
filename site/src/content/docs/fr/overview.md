---
title: "Vue d'ensemble"
description: "Ce que fait l'intégration Scalable Capital pour Home Assistant, à qui elle s'adresse, et le démarrage rapide."
---

Jeter un œil à son portefeuille, c'est en général ouvrir l'application du courtier. Cette intégration amène en plus un portefeuille de courtage Scalable Capital dans Home Assistant, présenté comme le présente la web app de Scalable : l'aperçu avec son solde, chaque position avec ce qu'elle a coûté et ce qu'elle a rapporté, la watchlist, les alertes de prix et les transactions - et, à côté du broker, le compte épargne, les dépôts à terme et la ligne de crédit sur titres.

Elle lit via **Scalable MCP**, la connexion que Scalable propose aux assistants IA - Scalable ne publie aucune autre interface pour un logiciel qui n'est pas sa propre application. Home Assistant contient déjà ce qu'il faut pour lui parler : il n'y a donc ni module complémentaire ni programme supplémentaire à installer.

Les raisons habituelles de l'utiliser :

- **Voir le portefeuille sur un tableau de bord.** La [carte Scalable](card/) est fournie avec l'intégration et se lit comme la web app de Scalable : les mêmes onglets, le même sélecteur de période, une page par titre et par ordre. Rien à télécharger et aucune ressource à déclarer.
- **Le garder à l'œil sur une ligne.** La [carte Scalable Ticker](ticker-card/) fait défiler les positions et la watchlist en bandeau défilant, en ligne compacte ou en carrousel, et ouvre la page d'un titre dans une fenêtre.
- **Savoir ce qu'une position a rapporté.** Valeur, valeur d'achat, cours moyen et rendement latent pour chaque position - un chiffre que Scalable ne fournit pas de lui-même et que l'intégration calcule à partir des transactions.
- **Voir aussi l'épargne et le crédit.** Le compte épargne, chaque dépôt à terme et la ligne de crédit, sous forme de capteurs et de pages de la carte, à un menu déroulant du broker. Un portefeuille Scalable Wealth aussi.
- **Suivre la watchlist et les alertes de prix** sans ouvrir l'application : un cours et la variation du jour par entrée, et la distance qui sépare encore chaque alerte du cours actuel.
- **Utiliser les chiffres partout.** Chaque valeur est un simple capteur : graphiques d'historique, statistiques, templates et automatisations fonctionnent donc comme avec n'importe quel autre capteur.
- **Séparer par produit et par type.** Le broker, le compte épargne, les dépôts à terme et la ligne de crédit ont chacun un groupe sur la page de l'intégration ; chaque type de titre - actions, ETF, … - en a un à côté de celui du broker, et sa propre valeur.
- **Regarder, rien de plus.** Elle ne fait que lire - voir [Lecture seule](reading-only/) pour ce sur quoi cela repose.

**Des questions, des retours, ou simplement envie de voir ce que d'autres en font ?** Rejoignez la discussion sur le [fil de la Home Assistant Community](https://community.home-assistant.io/t/scalable-capital-bring-your-broker-depot-into-home-assistant/1027344).

## Démarrage rapide

1. Dans la version **web** de Scalable, activez **Scalable MCP** ([Avant de commencer](scalable-mcp/)).
2. **Installez** via le [Marketplace (HACS)](installation/#marketplace-hacs) ou [manuellement](installation/#installation-manuelle), puis redémarrez Home Assistant.
3. **Paramètres → Appareils et services → Ajouter une intégration**, cherchez « Scalable Capital », donnez un nom à l'entrée et connectez-vous à Scalable ([Configuration](setup/)).
4. Placez-la sur un tableau de bord : **Ajouter une carte → Scalable Capital** vous donne la [carte fournie avec l'intégration](card/), **Scalable Capital Ticker** son [bandeau](ticker-card/). Ou utilisez les [capteurs](entities/) dans la carte de votre choix.

C'est toute la mise en place. Les autres pages détaillent chaque partie.
