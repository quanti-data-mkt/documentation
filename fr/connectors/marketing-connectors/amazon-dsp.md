---
description: 'Connectez Amazon DSP à QUANTI: en suivant notre guide de configuration.'
---

# Amazon DSP

{% hint style="warning" %}
Ce connecteur est actuellement en **bêta**.
{% endhint %}

<a href="https://dbdiagram.io/e/69cd3ad0fb2db18e3b5a76bf/69cd3b0578c6c4bc7abfda08" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Pour connecter Amazon DSP à QUANTI:, vous devez avoir accès à un compte [Amazon Advertising](https://advertising.amazon.com) comportant au moins un profil DSP actif.

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Autorisez votre compte Amazon

* Cliquez sur **Continue with Amazon**
* Vous serez redirigé vers la page d'autorisation d'Amazon
* Connectez-vous avec vos identifiants Amazon Advertising
* Passez en revue les autorisations demandées et acceptez-les
* Cliquez sur **Allow** pour accorder l'accès
{% endstep %}

{% step %}
#### Sélectionnez les profils DSP

Choisissez les profils Amazon DSP que vous souhaitez synchroniser.
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

Passez en revue les pre-built reports disponibles et sélectionnez ceux que vous souhaitez activer.
{% endstep %}

{% step %}
#### Informations du connecteur

* **Connector Name** : nommez votre connecteur. Ce nom doit être unique.
* **Dataset ID** : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
{% endstep %}
{% endstepper %}

***

## Pre-built reports

**Tables de dimensions** : instantanés des entités, mis à jour à chaque synchronisation :

* **advertiser\_history** : données de l'entité annonceur, dont le nom, la devise, le pays et le fuseau horaire.
* **campaign\_history** : entités campagne avec les paramètres de budget, les objectifs d'optimisation, les dates de diffusion, le statut de diffusion et la configuration du ciblage.
* **ad\_group\_history** : entités groupe d'annonces avec les paramètres d'enchères, les plafonds de budget, les paramètres de ciblage, la planification et le statut de diffusion.
* **creative\_history** : éléments créatifs avec le type, les dimensions, les URL de destination, le statut de modération et les balises de suivi.

**Table de faits** : données de performance quotidiennes :

* **campaign\_stats** : performance des campagnes ventilée par date, annonceur, ordre et création. Comprend les impressions, les clics, le coût, les achats, les ventes, le ROAS, les métriques de complétion vidéo, la couverture et la visibilité.

***

<a href="https://dbdiagram.io/e/69cd3ad0fb2db18e3b5a76bf/69cd3b0578c6c4bc7abfda08" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Notes

* **Limite de l'historique** : l'API Amazon DSP fournit au maximum **90 jours** d'historique.
* **Fenêtre de rattrapage (lookback window)** : la fenêtre de rattrapage par défaut est de **5 jours**, pour tenir compte des délais de traitement de l'attribution par Amazon.
* **Statut bêta** : ce connecteur est en bêta, certaines fonctionnalités ou certains champs de rapport peuvent évoluer.
