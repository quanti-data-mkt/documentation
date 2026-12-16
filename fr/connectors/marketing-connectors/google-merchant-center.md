---
description: 'Connectez Google Merchant Center à QUANTI: en suivant notre guide de configuration.'
---

# Google Merchant Center

<a href="https://dbdiagram.io/e/698b4b39bd82f5fce2470793/698b4dddbd82f5fce2476a9a" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Avant de connecter Google Merchant Center à QUANTI:, assurez-vous de disposer des éléments suivants :

* **Compte Google Merchant Center** : un compte Google Merchant Center actif, avec des flux de produits configurés
* **Accès au compte Google** : un accès Owner ou Admin au compte Merchant Center
* **Flux de produits** : au moins un flux de produits contenant des produits approuvés
* **Accès API** : vérifiez que l'accès API est activé pour votre compte Merchant Center

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Autorisez la connexion Google

* Cliquez sur **Connect to Google**
* Vous êtes redirigé vers la page d'autorisation de Google
* Connectez-vous avec les identifiants de votre compte Google
* Vérifiez et acceptez les autorisations demandées :
  * Consulter et gérer vos comptes Google Merchant Center
  * Accéder aux données de produits et de performance
* Cliquez sur **Allow** pour accorder l'accès
{% endstep %}

{% step %}
#### Sélectionnez le ou les comptes Merchant Center

* Après l'autorisation, la liste de vos comptes Merchant Center s'affiche
* Sélectionnez le ou les comptes que vous souhaitez connecter à QUANTI:
* Vous pouvez sélectionner plusieurs comptes pour suivre des produits issus de sources différentes
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

* Passez en revue les pre-built reports disponibles (voir la section ci-dessous pour le détail)
* Toutes les tables sont sélectionnées par défaut, vous pouvez désélectionner celles dont vous n'avez pas besoin
* Recommandation : gardez toutes les tables activées pour un suivi complet des produits et de l'analyse de performance
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### Terminez la configuration

* Définissez une fréquence de synchronisation et une fenêtre de rattrapage (lookback window), puis cliquez sur **Save**
* Pour la première synchronisation, vous avez les options suivantes :
  * Activer la synchronisation automatique, pour des synchronisations récurrentes selon vos paramètres, en cliquant sur l'interrupteur
  * Lancer une récupération de l'historique en choisissant les dates souhaitées dans l'onglet des données historiques (historical data)
  * Lancer immédiatement une synchronisation manuelle en cliquant sur le bouton **Sync now**
* Attendez la fin de la synchronisation. Rendez-vous ensuite dans votre data warehouse pour vérifier que les tables sont alimentées
* Consultez le tableau de bord du connecteur pour voir le statut de la synchronisation et les éventuelles erreurs
{% endstep %}
{% endstepper %}

***

## Pre-built reports

### Tables de dimensions

* **product** : catalogue de produits complet, avec suivi des changements d'attributs. Contient le détail des produits : ID, offer ID, titre, marque, disponibilité, état, prix, langue, libellé de flux, liens et dates Merchant Center. Cette table est historisée pour suivre les changements d'attributs des produits dans le temps.
* **item\_issue** : table enfant des problèmes de produits, liée à la table product. Recense tous les problèmes qui touchent les produits : code du problème, attribut concerné, description, type de résolution, niveau de gravité, liens vers la documentation et lien vers la vignette du produit. Chaque produit peut avoir plusieurs problèmes.

### Tables de métriques

* **product\_performance** : métriques quotidiennes de performance des produits : clics, impressions, taux de clics, conversions, taux de conversion et valeur de conversion. Les données sont segmentées par méthode marketing (Shopping Ads, Free Listings, etc.) et par pays du client. Inclut une catégorisation hiérarchique avec les catégories Google (5 niveaux), les types de produits (5 niveaux) et les libellés personnalisés (5 libellés).

{% hint style="info" %}
### **La relation parent-enfant entre `product` et `item_issue`**

`item_issues` est un objet imbriqué dans la table `product`, qui représente une relation un-à-plusieurs entre les produits et leurs problèmes. Chaque produit peut avoir plusieurs problèmes associés. Pour relier les problèmes à leurs produits respectifs, utilisez le champ `_quanti_id` présent dans les deux tables : ce champ permet la jointure entre les deux tables et garantit que chaque problème est correctement associé à l'enregistrement de son produit parent.
{% endhint %}

***

<a href="https://dbdiagram.io/e/698b4b39bd82f5fce2470793/698b4dddbd82f5fce2476a9a" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Notes

* **Limites de l'historique** : l'API de Google permet de récupérer jusqu'à 18 mois de données historiques pour les métriques de performance.
* **Merchant API v1** : depuis octobre 2026, le connecteur utilise la Merchant API v1 de Google (la Content API for Shopping a été arrêtée par Google).
  * `availability` et `condition` sont stockés tels que l'API les renvoie (par exemple `IN_STOCK`, `NEW`) ; les lignes plus anciennes utilisent l'ancien format (`in stock`, `new`).
  * `price` est stocké tel que l'API le renvoie : `{"amountMicros": "...", "currencyCode": "..."}`.
  * `channel`, `target_country` et `tax_category` n'existent plus dans la Merchant API et sont laissés vides.
  * Dans `item_issue`, la colonne `link` a été remplacée par `thumbnail_link` (URL de l'image du produit).
