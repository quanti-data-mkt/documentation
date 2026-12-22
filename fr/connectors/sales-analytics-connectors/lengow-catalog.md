---
description: 'Connectez Lengow Catalog à QUANTI: en suivant notre guide de configuration.'
---

# Lengow Catalog

{% hint style="warning" %}
Ce connecteur est actuellement en **bêta**.
{% endhint %}

***

## Vue d'ensemble

Le connecteur Lengow Catalog importe vos flux de catalogue produits directement depuis les URL de flux publiques de [Lengow](https://www.lengow.com). Chaque requête personnalisée correspond à un flux de marketplace, et le schéma est détecté automatiquement à partir des en-têtes du flux.

À chaque synchronisation, un instantané complet du catalogue est inséré, ce qui vous permet de suivre les changements dans le temps et d'analyser l'impact des mises à jour du catalogue (changements de prix, variations de stock, modifications des fiches, etc.).

***

## Prérequis

Pour connecter un flux de catalogue Lengow à QUANTI:, vous avez besoin des éléments suivants :

* Un compte [Lengow](https://www.lengow.com) avec au moins un catalogue de marketplace configuré
* L'URL publique du flux de votre catalogue (par exemple `https://feeds.lengow.io/3/abc123`)

Pour récupérer l'URL de votre flux, connectez-vous à votre compte Lengow et accédez à **Catalog** > **Export** pour la marketplace souhaitée, puis copiez l'URL de flux générée.

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Informations du connecteur

* **Connector Name** : nommez votre connecteur. Ce nom doit être unique.
* **Dataset ID** : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
{% endstep %}

{% step %}
#### Ajoutez une requête personnalisée par flux de marketplace

Pour chaque catalogue de marketplace que vous souhaitez synchroniser, ajoutez une requête personnalisée :

* **Feed URL** : collez l'URL publique du flux Lengow de la marketplace (par exemple `https://feeds.lengow.io/3/abc123`)
* **Separator** *(facultatif)* : séparateur de colonnes utilisé dans le flux. Laissez vide pour une détection automatique.

{% hint style="info" %}
Séparateurs pris en charge : `,` (virgule), `;` (point-virgule), `|` (barre verticale), `\t` (tabulation). Si le champ est laissé vide, le connecteur détecte automatiquement le délimiteur à partir des en-têtes du flux.
{% endhint %}

Ajoutez une requête personnalisée pour chaque flux de marketplace que vous souhaitez synchroniser.
{% endstep %}
{% endstepper %}

***

## Notes

* **Détection automatique du schéma** : le schéma de la table est construit automatiquement à partir des en-têtes de colonnes du flux lors de la première synchronisation. Aucun mapping manuel des champs n'est nécessaire.
* **Mode insert** : chaque synchronisation insère un instantané complet du catalogue, les lignes ne sont jamais supprimées ni mises à jour. Vous pouvez ainsi interroger l'historique de votre catalogue et mesurer l'impact des changements dans le temps.
* **Un flux par requête** : chaque requête personnalisée correspond à une URL de flux de marketplace. Pour synchroniser plusieurs marketplaces, ajoutez une requête par flux.
* **Statut bêta** : ce connecteur est en bêta, certaines fonctionnalités peuvent évoluer.
