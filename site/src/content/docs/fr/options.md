---
title: "Options"
description: "L'intervalle de mise à jour, la suppression de ce que Scalable ne liste plus, la reconnexion et les identifiants des comptes épargne."
---

La roue dentée sur la page de l'intégration :

- **Paramètres** - l'intervalle de mise à jour en minutes, de 5 à 1440, 15 par défaut ; et **Supprimer ce que Scalable ne liste plus**. Activé, une position vendue, une entrée retirée de la watchlist, une alerte de prix supprimée et un produit d'épargne disparu - un dépôt à terme arrivé à échéance, un compte épargne ou une ligne de crédit clôturés - sont retirés de Home Assistant à la prochaine mise à jour - les appareils, les entités, l'historique enregistré pour eux et leurs statistiques à long terme. Désactivé, ce qui est le réglage par défaut, ils restent et s'affichent comme *indisponibles*.
- **Se reconnecter à Scalable** - par exemple après avoir changé le niveau d'accès chez Scalable.

**Identifiants des comptes épargne au jour le jour.** Scalable nommait autrefois ses comptes épargne tout en refusant d'en choisir un. Depuis la fin octobre 2026, il choisit de lui-même le compte personnel et refuse les autres - le compte junior d'un enfant, par exemple - même par leur identifiant (« not accessible »). Les identifiants saisis ici, séparés par des virgules, sont interrogés à chaque mise à jour comme ceux qui ont été trouvés, et leurs comptes arrivent d'eux-mêmes dès que Scalable les fournit de nouveau. Un identifiant figure dans le journal de débogage de l'intégration, à la suite d'un refus antérieur.
