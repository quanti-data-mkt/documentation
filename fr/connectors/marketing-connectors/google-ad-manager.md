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

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 9 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Ad Unit

Hiérarchie de l'inventaire des ad units et de leurs propriétés. Hiérarchie de l'inventaire des ad units et de leurs propriétés.

Table: `ad_unit`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `network_code` (clé) | STRING | Code numérique unique identifiant le réseau Ad Manager |
| `ad_unit_id` (clé) | STRING | Identifiant unique du bloc d'annonces |
| `update_time` (clé) | TIMESTAMP | [Clé d'historisation] Horodatage de la dernière modification |
| `display_name` | STRING | Nom lisible (255 caractères max.) |
| `ad_unit_code` | STRING | Code de diffusion immuable utilisé dans les tags publicitaires |
| `parent_ad_unit_id` | STRING | ID de l'ad unit parent (null pour la racine) |
| `status` | STRING | Statut (ACTIVE, INACTIVE, ARCHIVED) |
| `has_children` | BOOLEAN | Indique si le bloc d'annonces a des blocs d'annonces enfants |
| `explicitly_targeted` | BOOLEAN | Si true, doit être explicitement ciblé par les line items |
| `target_window` | STRING | Fenêtre cible des clics sur les liens d'annonce (TOP, BLANK) |
| `description` | STRING | Description facultative (65 535 caractères max.) |
| `ad_unit_sizes` | STRING | Tableau JSON des tailles (largeur, hauteur, type d'environnement) |

</details>

### Company

Annuaire des entreprises annonceurs et agences. Annuaire des entreprises annonceurs et agences.

Table: `company`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `network_code` (clé) | STRING | Code numérique unique identifiant le réseau Ad Manager |
| `company_id` (clé) | STRING | Identifiant unique de l'entreprise |
| `display_name` | STRING | Nom lisible de l'entreprise |
| `type` | STRING | Type d'entreprise (ADVERTISER, AGENCY, HOUSE_ADVERTISER, ...) |
| `external_id` | STRING | ID de référence externe |
| `address` | STRING | Adresse postale |
| `email` | STRING | E-mail du contact principal |
| `fax` | STRING | Numéro de fax |
| `phone` | STRING | Numéro de téléphone |
| `comment` | STRING | Notes en texte libre |
| `update_time` | TIMESTAMP | Horodatage de la dernière modification |

</details>

### Line Item

Paramètres de diffusion, ciblage et budget des line items. Paramètres de diffusion, ciblage et budget des line items.

Table: `line_item`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `network_code` (clé) | STRING | Code numérique unique identifiant le réseau Ad Manager |
| `line_item_id` (clé) | STRING | Identifiant unique de la ligne de commande |
| `order_id` | STRING | ID de la commande parente |
| `display_name` | STRING | Nom lisible |
| `line_item_type` | STRING | Type (SPONSORSHIP, STANDARD, NETWORK, PRICE_PRIORITY, HOUSE, ...) |
| `status` | STRING | Statut de diffusion (DRAFT, NEEDS_CREATIVES, READY, DELIVERING, ...) |
| `start_time` | TIMESTAMP | Date de début programmée |
| `end_time` | TIMESTAMP | Date de fin programmée (null si illimitée) |
| `unlimited_end_time` | BOOLEAN | Indique si la ligne de commande n'a pas de date de fin |
| `cost_type` | STRING | Modèle de coût (CPM, CPC, CPD, VCPM, FLAT_FEE) |
| `cost_per_unit` | STRING | Objet JSON {currencyCode, units, nanos} (format Google Money) |
| `currency_code` | STRING | Code devise ISO 4217 |
| `units_bought` | INTEGER | Volume contracté (impressions, clics ou jours) |
| `unit_type` | STRING | Unité de l'objectif de réservation (IMPRESSIONS, CLICKS, DAYS) |
| `line_item_priority` | INTEGER | Priorité de diffusion (1 = la plus haute) |
| `creative_rotation_type` | STRING | Stratégie de rotation (EVEN, OPTIMIZED, MANUAL, SEQUENTIAL) |
| `delivery_rate_type` | STRING | Stratégie de rythme de diffusion (EVENLY, FRONTLOADED, AS_FAST_AS_POSSIBLE) |
| `targeting` | STRING | Objet JSON du ciblage d'inventaire, géographique et personnalisé |
| `external_id` | STRING | ID de référence externe |

</details>

### Network

Configuration et paramètres du réseau Ad Manager. Configuration et paramètres du réseau Ad Manager.

Table: `network`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `network_code` (clé) | STRING | Code numérique unique identifiant le réseau Ad Manager |
| `display_name` | STRING | Nom lisible du réseau |
| `property_code` | STRING | Code de propriété AdSense (par ex. ca-pub-XXXX) |
| `time_zone` | STRING | Fuseau horaire du réseau (par ex. America/New_York) |
| `currency_code` | STRING | Code de devise ISO 4217 principal |
| `secondary_currency_codes` | STRING | Tableau JSON des codes devises secondaires |
| `effective_root_ad_unit` | STRING | Nom de ressource du bloc d'annonces racine |
| `test_network` | BOOLEAN | Indique s'il s'agit d'un réseau de test |
| `network_id` | STRING | ID numérique interne (distinct de networkCode) |

</details>

### Order

Ordres d'insertion et associations annonceur/agence. Ordres d'insertion et associations annonceur/agence.

Table: `order`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `network_code` (clé) | STRING | Code numérique unique identifiant le réseau Ad Manager |
| `order_id` (clé) | STRING | Identifiant unique de la commande |
| `update_time` (clé) | TIMESTAMP | [Clé d'historisation] Horodatage de la dernière modification |
| `display_name` | STRING | Nom lisible (unique au sein du réseau) |
| `status` | STRING | Statut (DRAFT, PENDING_APPROVAL, APPROVED, PAUSED, CANCELED, ARCHIVED) |
| `start_time` | TIMESTAMP | Date de début programmée |
| `end_time` | TIMESTAMP | Date de fin programmée (null si illimitée) |
| `unlimited_end_time` | BOOLEAN | Indique si l'ordre n'a pas de date de fin |
| `advertiser_id` | STRING | ID de l'entreprise annonceur |
| `agency_id` | STRING | ID de l'entreprise agence (null si aucune agence) |
| `trafficker_id` | STRING | ID de l'utilisateur responsable du trafficking |
| `currency_code` | STRING | Code devise ISO 4217 |
| `total_budget_amount` | FLOAT | Budget total dans la devise de la commande |
| `external_order_id` | STRING | ID de référence externe |
| `po_number` | STRING | Numéro du bon de commande |
| `notes` | STRING | Notes en texte libre |
| `create_time` | TIMESTAMP | Horodatage de création de la commande |

</details>

### Placement

Groupes d'emplacements et leurs blocs d'annonces ciblés. Groupes d'emplacements et leurs blocs d'annonces ciblés.

Table: `placement`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `network_code` (clé) | STRING | Code numérique unique identifiant le réseau Ad Manager |
| `placement_id` (clé) | STRING | Identifiant unique de l'emplacement |
| `update_time` (clé) | TIMESTAMP | [Clé d'historisation] Horodatage de la dernière modification |
| `display_name` | STRING | Nom lisible de l'emplacement |
| `placement_code` | STRING | Code unique utilisé dans les tags publicitaires |
| `status` | STRING | Statut (ACTIVE, INACTIVE, ARCHIVED) |
| `description` | STRING | Description facultative |
| `targeted_ad_units` | STRING | Tableau JSON des noms de ressource des ad units |

</details>

## Tables de faits

### Delivery Stats

Performance de diffusion quotidienne sur toutes les sources de trafic (Ad Server + AdSense + Ad Exchange) par bloc d'annonces. Performance de diffusion quotidienne sur toutes les sources de trafic (Ad Server + AdSense + Ad Exchange) par bloc d'annonces.

Table: `delivery_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date des métriques (YYYY-MM-DD) |
| `network_code` (clé) | STRING | Code numérique unique identifiant le réseau Ad Manager |
| `ad_unit_id` (clé) | STRING | Identifiant unique du bloc d'annonces |
| `ad_unit_name` | STRING | Nom d'affichage du bloc d'annonces (dimension native du rapport) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Total des impressions, toutes sources confondues (Ad Server, AdSense, Ad Exchange, partenaires de rendement) |
| `clicks` | INTEGER | Total des clics, toutes sources confondues |
| `ctr` | FLOAT | Taux de clic, toutes sources confondues (clicks / impressions) |
| `revenue` | FLOAT | Revenus CPM/CPC/CPD totaux, toutes sources confondues (Ad Server, AdSense, Ad Exchange, Mediation) |
| `average_ecpm` | FLOAT | CPM effectif moyen, toutes sources confondues (Ad Server, AdSense, Ad Exchange) |

</details>

### Delivery Stats by Creative

Performance de diffusion quotidienne sur toutes les sources de trafic (Ad Server + AdSense + Ad Exchange) par création, ligne de commande et bloc d'annonces, avec type, taille et format d'inventaire de la création. Performance de diffusion quotidienne sur toutes les sources de trafic (Ad Server + AdSense + Ad Exchange) par création, ligne de commande et bloc d'annonces, avec type, taille et format d'inventaire de la création.

Table: `delivery_stats_by_creative`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date des métriques (YYYY-MM-DD) |
| `network_code` (clé) | STRING | Code numérique unique identifiant le réseau Ad Manager |
| `line_item_id` (clé) | STRING | Identifiant unique de la ligne de commande |
| `ad_unit_id` (clé) | STRING | Identifiant unique du bloc d'annonces |
| `creative_id` (clé) | STRING | Identifiant unique de la création |
| `creative_target_ad_unit_size` (clé) | STRING | Taille du bloc d'annonces ciblé par la création (par ex. 300 x 250) |
| `inventory_format_name` (clé) | STRING | Format du bloc d'annonces où l'annonce a été demandée (ex. Banner) |
| `line_item_name` | STRING | Nom d'affichage de la ligne de commande (dimension native du rapport) |
| `ad_unit_name` | STRING | Nom d'affichage du bloc d'annonces (dimension native du rapport) |
| `creative_name` | STRING | Nom d'affichage de la création (dimension native du rapport) |
| `creative_type_name` | STRING | Type de création (ex. Image, Third party, Programmatic) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Total des impressions, toutes sources confondues (Ad Server, AdSense, Ad Exchange, partenaires de rendement) |
| `clicks` | INTEGER | Total des clics, toutes sources confondues |
| `ctr` | FLOAT | Taux de clic, toutes sources confondues (clicks / impressions) |
| `revenue` | FLOAT | Revenus CPM/CPC/CPD totaux, toutes sources confondues (Ad Server, AdSense, Ad Exchange, Mediation) |
| `average_ecpm` | FLOAT | CPM effectif moyen, toutes sources confondues (Ad Server, AdSense, Ad Exchange) |

</details>

### Delivery Stats by Line Item

Performance de diffusion quotidienne sur toutes les sources de trafic (Ad Server + AdSense + Ad Exchange) par ligne de commande et bloc d'annonces. Performance de diffusion quotidienne sur toutes les sources de trafic (Ad Server + AdSense + Ad Exchange) par ligne de commande et bloc d'annonces.

Table: `delivery_stats_by_line_item`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date des métriques (YYYY-MM-DD) |
| `network_code` (clé) | STRING | Code numérique unique identifiant le réseau Ad Manager |
| `line_item_id` (clé) | STRING | Identifiant unique de la ligne de commande |
| `ad_unit_id` (clé) | STRING | Identifiant unique du bloc d'annonces |
| `line_item_name` | STRING | Nom d'affichage de la ligne de commande (dimension native du rapport) |
| `ad_unit_name` | STRING | Nom d'affichage du bloc d'annonces (dimension native du rapport) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Total des impressions, toutes sources confondues (Ad Server, AdSense, Ad Exchange, partenaires de rendement) |
| `clicks` | INTEGER | Total des clics, toutes sources confondues |
| `ctr` | FLOAT | Taux de clic, toutes sources confondues (clicks / impressions) |
| `revenue` | FLOAT | Revenus CPM/CPC/CPD totaux, toutes sources confondues (Ad Server, AdSense, Ad Exchange, Mediation) |
| `average_ecpm` | FLOAT | CPM effectif moyen, toutes sources confondues (Ad Server, AdSense, Ad Exchange) |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Limites de débit** : les réseaux Ad Manager standard sont limités à 2 requêtes par seconde, les réseaux Ad Manager 360 à 8 requêtes par seconde. QUANTI: gère automatiquement les temps d'attente entre les tentatives (backoff).
* **Récupération de l'historique** : 95 jours au maximum par exécution de synchronisation de l'historique. Pour un historique plus long, lancez plusieurs synchronisations de l'historique avec des plages de dates différentes.
* **Fenêtre de rattrapage (lookback window)** : 7 jours par défaut. Passez à 30 jours si votre ad server a des sources de trafic dont les données remontent tardivement (AdSense, Ad Exchange).
* **Champs JSON** : les colonnes suivantes sont stockées sous forme de chaînes JSON et doivent être analysées dans BigQuery : `ad_unit_sizes`, `targeted_ad_units`, `targeting`, `cost_per_unit`. Pour extraire la valeur du coût unitaire : `CAST(JSON_VALUE(cost_per_unit, '$.units') AS FLOAT64) + CAST(JSON_VALUE(cost_per_unit, '$.nanos') AS FLOAT64) / 1e9`.
* **Hiérarchie des blocs d'annonces** : `ad_unit` est une structure arborescente (de 2 à 5 niveaux). Reconstruisez le chemin complet avec des CTE récursives sur `parent_ad_unit_id`.
* **Dimensions SCD2** : `ad_unit`, `placement`, `order` et `line_item` sont historisées, chaque modification crée une nouvelle ligne. Pour obtenir l'état actuel, filtrez sur le dernier `update_time` par identifiant d'entité.
* **Reporting** : `delivery_stats` et `delivery_stats_item` utilisent l'API Reporting asynchrone de GAM. Le rapport est généré côté serveur, puis récupéré une fois prêt. Cela peut ajouter quelques minutes à la durée de synchronisation pour les grands réseaux.
