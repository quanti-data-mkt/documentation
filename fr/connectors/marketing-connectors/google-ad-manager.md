---
description: 'Connectez Google Ad Manager à QUANTI: en suivant notre guide de configuration.'
---

# Google Ad Manager

<a href="https://dbdiagram.io/e/6a427a9c36d348d120298fc8/6a427abe36d348d12029926f" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

{% hint style="info" %}
Ce connecteur est actuellement en **bêta**. L'API REST de Google Ad Manager est elle-même en Open Beta : des changements non rétrocompatibles peuvent survenir. Surveillez les [notes de version](https://developers.google.com/ad-manager/api/beta/docs/release-notes) avant toute mise à niveau.
{% endhint %}

***

## Prérequis

Avant de connecter Google Ad Manager à QUANTI:, assurez-vous de disposer des éléments suivants :

* Un compte Google Ad Manager actif (standard ou 360)
* Le rôle **Administrator** ou **Ad Manager** sur le réseau
* L'accès API activé dans GAM : **Admin** > **Global settings** > **Network settings** > activez **API access**

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Connectez votre compte Google

Cliquez sur **Continue with Google** et autorisez QUANTI: à accéder à vos données Ad Manager. QUANTI: demande le scope OAuth `admanager`, qui couvre à la fois les opérations de lecture et le point d'entrée de génération des rapports.
{% endstep %}

{% step %}
#### Sélectionnez votre réseau

QUANTI: liste tous les réseaux Ad Manager accessibles depuis votre compte Google. Sélectionnez le réseau que vous souhaitez synchroniser. Chaque réseau est synchronisé dans son propre dataset.
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

Choisissez les tables à activer. Les 8 rapports sont sélectionnés par défaut. Vous pouvez désélectionner les tables dont vous n'avez pas besoin.
{% endstep %}

{% step %}
#### Informations du connecteur

* **Connector Name** : donnez un nom unique à votre connecteur
* **Dataset ID** : le dataset sera créé automatiquement, sous le nom `googleadmanager_{networkCode}`
* **Sync frequency** : quotidienne (par défaut), hebdomadaire ou mensuelle
* **Lookback window** : 7 jours par défaut (jusqu'à 30)
* **Historical data** : jusqu'à 95 jours en arrière, via l'onglet de synchronisation de l'historique
{% endstep %}
{% endstepper %}

***

## Pre-built reports

### Dimensions (tables de référence)

* **network** : configuration et paramètres du réseau Ad Manager (code du réseau, nom d'affichage, code de propriété, fuseau horaire, devises principale et secondaires, bloc d'annonces racine, indicateur de réseau de test).

* **company** : annuaire des annonceurs et des agences (identifiant de l'entreprise, nom, type (`ADVERTISER`, `AGENCY`, `HOUSE_ADVERTISER`…), identifiant externe, coordonnées, horodatage de la dernière mise à jour).

* **ad\_unit** : hiérarchie de l'inventaire (identifiant du bloc d'annonces, nom, code de diffusion, identifiant du bloc d'annonces parent pour reconstruire l'arborescence, statut (`ACTIVE`, `INACTIVE`, `ARCHIVED`), fenêtre cible, tailles (JSON), horodatage de la dernière mise à jour). Historisée en SCD2 sur `update_time`.

* **placement** : groupes d'emplacements et blocs d'annonces qu'ils ciblent (identifiant de l'emplacement, nom, code de diffusion, statut, liste des noms de ressource des blocs d'annonces ciblés (JSON), horodatage de la dernière mise à jour). Historisée en SCD2 sur `update_time`.

* **order** : campagnes de trafficking (identifiant de la campagne, nom, statut (`DRAFT`, `PENDING_APPROVAL`, `APPROVED`, `PAUSED`, `CANCELED`, `ARCHIVED`), dates de début et de fin, identifiant de l'annonceur, identifiant de l'agence, identifiant du trafficker, budget total, numéro de bon de commande, horodatage de création). Historisée en SCD2 sur `update_time`.

* **line\_item** : paramètres de diffusion des éléments de campagne (identifiant de l'élément de campagne, identifiant de la campagne parente, nom, type (`SPONSORSHIP`, `STANDARD`, `NETWORK`, `PRICE_PRIORITY`, `HOUSE`…), statut, dates de début et de fin, type de coût (CPM, CPC, CPD…), coût unitaire (JSON, format Google Money), volume contractuel, priorité de diffusion, rotation des créations, stratégie de rythme de diffusion, règles de ciblage (JSON)). Historisée en SCD2 sur `update_time`.

### Métriques

* **delivery\_stats** : performance quotidienne de la diffusion par bloc d'annonces (impressions, clics, CTR, revenu et eCPM moyen, toutes sources de trafic confondues : Ad Server, AdSense, Ad Exchange). Granularité : une ligne par `date × ad_unit_id`. Actualisée en `delete_insert` sur la plage de dates synchronisée.

* **delivery\_stats\_item** : mêmes métriques que `delivery_stats` (toutes sources de trafic), ventilées par élément de campagne et bloc d'annonces, avec en plus `line_item_id` et `line_item_name`. Granularité : une ligne par `date × line_item_id × ad_unit_id`. La somme par bloc d'annonces donne les mêmes totaux que `delivery_stats` ; le trafic programmatique (AdSense, Ad Exchange) apparaît sur ses propres éléments de campagne. Joignez `line_item_id` à `line_item` pour obtenir le détail de la campagne et de l'annonceur. Actualisée en `delete_insert` sur la plage de dates synchronisée.

***

<a href="https://dbdiagram.io/e/6a427a9c36d348d120298fc8/6a427abe36d348d12029926f" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Notes

* **Limites de débit** : les réseaux Ad Manager standard sont limités à 2 requêtes par seconde, les réseaux Ad Manager 360 à 8 requêtes par seconde. QUANTI: gère automatiquement les temps d'attente entre les tentatives (backoff).
* **Récupération de l'historique** : 95 jours au maximum par exécution de synchronisation de l'historique. Pour un historique plus long, lancez plusieurs synchronisations de l'historique avec des plages de dates différentes.
* **Fenêtre de rattrapage (lookback window)** : 7 jours par défaut. Passez à 30 jours si votre ad server a des sources de trafic dont les données remontent tardivement (AdSense, Ad Exchange).
* **Champs JSON** : les colonnes suivantes sont stockées sous forme de chaînes JSON et doivent être analysées dans BigQuery : `ad_unit_sizes`, `targeted_ad_units`, `targeting`, `cost_per_unit`. Pour extraire la valeur du coût unitaire : `CAST(JSON_VALUE(cost_per_unit, '$.units') AS FLOAT64) + CAST(JSON_VALUE(cost_per_unit, '$.nanos') AS FLOAT64) / 1e9`.
* **Hiérarchie des blocs d'annonces** : `ad_unit` est une structure arborescente (de 2 à 5 niveaux). Reconstruisez le chemin complet avec des CTE récursives sur `parent_ad_unit_id`.
* **Dimensions SCD2** : `ad_unit`, `placement`, `order` et `line_item` sont historisées, chaque modification crée une nouvelle ligne. Pour obtenir l'état actuel, filtrez sur le dernier `update_time` par identifiant d'entité.
* **Reporting** : `delivery_stats` et `delivery_stats_item` utilisent l'API Reporting asynchrone de GAM. Le rapport est généré côté serveur, puis récupéré une fois prêt. Cela peut ajouter quelques minutes à la durée de synchronisation pour les grands réseaux.
