---
title: "Installation"
description: "Installer l'intégration via le Marketplace (HACS) ou à la main."
---

Nécessite Home Assistant **2026.9** ou plus récent.

## Ce que vous obtenez

Trois choses, en un seul téléchargement :

- L'**intégration** elle-même.
- La **[carte Scalable](../card/)** et la **[carte Scalable Ticker](../ticker-card/)**. Elles sont servies par l'intégration et remises à chaque tableau de bord : il n'y a donc aucun fichier à copier dans `www` et aucune ressource à déclarer.
  Après la première installation, chargez une fois la page du tableau de bord - une page déjà ouverte ne contient encore rien de la carte. Ensuite, une mise à jour atteint d'elle-même chaque page ouverte : après le redémarrage de Home Assistant, la carte vérifie quelle version est servie et prend la nouvelle sur place, sans rechargement et sans cache à vider.

## Marketplace (HACS)

La méthode recommandée. Scalable Capital figure dans la liste par défaut du Marketplace - la boutique livrée avec Home Assistant 2026.11, HACS sur les versions antérieures - il n'y a donc aucun dépôt à ajouter :

[![Ouvrir le dépôt du Marketplace sur My Home Assistant](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=scalable&category=Integration)

1. Cliquez sur le bouton ci-dessus, ou ouvrez le Marketplace (HACS) dans Home Assistant et cherchez « Scalable Capital »
2. Cliquez sur le bouton de téléchargement (**Download** en anglais)
3. Redémarrez Home Assistant

## Installation manuelle

Téléchargez `scalable.zip` depuis la [dernière version publiée](https://github.com/somansch/scalable/releases/latest) et extrayez-le dans `config/custom_components/scalable` :

```bash
mkdir -p custom_components/scalable
cd custom_components/scalable
wget https://github.com/somansch/scalable/releases/latest/download/scalable.zip
unzip scalable.zip
rm scalable.zip
```

Une installation manuelle ne demande pas non plus d'étape distincte pour déclarer la carte comme ressource : l'intégration la sert à chaque démarrage.
