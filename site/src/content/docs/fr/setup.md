---
title: "Configuration"
description: "Ajouter l'intégration : le nom de l'entrée et la connexion à Scalable."
---

**Paramètres → Appareils et services → Ajouter une intégration → Scalable Capital**

1. **Nom.** *Scalable* est proposé. Il devient le titre de l'entrée et le début de chaque identifiant d'entité (`sensor.scalable_…`) et de chaque nom d'appareil. Un second compte Scalable a besoin de son propre nom.
2. En validant, ce Home Assistant est enregistré auprès de Scalable - un nom et une adresse de retour, rien à votre sujet.
3. **Se connecter à Scalable.** Ouvrez le lien, connectez-vous, confirmez le second facteur et autorisez **Home Assistant**. Votre navigateur arrive ensuite sur une page qui **ne se charge pas** ; son adresse commence par `http://127.0.0.1:47861`. C'est normal : Scalable ne laisse une application revenir que vers l'ordinateur sur lequel tourne le navigateur. Copiez toute l'adresse depuis la barre d'adresse et collez-la dans le formulaire. Elle ne fonctionne qu'une fois et seulement quelques minutes.

Cela ne se fait qu'une fois. La connexion est ensuite renouvelée en arrière-plan ; quand Scalable y met fin, Home Assistant vous demande de vous reconnecter - sous Paramètres → Réparations - et la carte le signale : son heure de mise à jour et son symbole d'actualisation passent au rouge jusqu'à ce que ce soit fait, et les courbes d'Insights grisent la période pendant laquelle rien n'a été lu.

Un compte qui a plusieurs portefeuilles se voit demander lequel ; chaque portefeuille est une entrée distincte.
