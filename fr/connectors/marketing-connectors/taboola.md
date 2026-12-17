---
description: 'Connectez Taboola à QUANTI: en suivant notre guide de configuration.'
---

# Taboola

<a href="https://dbdiagram.io/e/68d2990c7c85fb9961f96134/68d299e47c85fb9961f98ba6" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## <mark style="background-color:blue;">Prérequis</mark>

La connexion de Taboola à QUANTI: nécessite l'accès à un compte [Taboola](https://authentication.taboola.com/authentication/login) ainsi qu'un Client ID et un Secret ID, que vous ne pouvez obtenir qu'en contactant votre Account Manager Taboola.

***

## <mark style="background-color:blue;">Instructions de configuration</mark>

1. Connectez votre compte Taboola pour permettre à QUANTI: d'accéder à vos données
2. Informations du connecteur
   1. Connector Name : donnez un nom à votre connecteur. Il doit être unique.
   2. Dataset ID : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
3. Sélectionnez les comptes à synchroniser.
4. Sélectionnez les requêtes : vous pouvez sélectionner les requêtes prédéfinies que vous souhaitez synchroniser.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 5 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Account History

Données de dimension des comptes pour les annonceurs Taboola.

Table: `account_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | ID numérique du compte Taboola. |
| `account_id` (clé) | STRING | ID alphabétique du compte Taboola (par ex. taboola-demo-advertiser). |
| `is_active` | BOOLEAN |  |
| `language` | STRING |  |
| `name` | STRING | Nom du compte. |
| `parent_network` | STRING | ID du compte auquel appartiennent les identifiants API (users/current/account), par exemple le compte réseau. |
| `timezone` | STRING | Nom du fuseau horaire du compte (par ex. US/Eastern). |
| `type` | STRING | Type de compte (par ex. PARTNER). |

</details>

### Campaign History

Données de dimension des campagnes pour les annonceurs Taboola.

Table: `campaign_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` (clé) | STRING | ID alphabétique du compte annonceur ayant créé la campagne. |
| `id` (clé) | INTEGER | ID unique de la campagne (numérique). |
| `approval_state` | STRING | État d'approbation de la campagne : APPROVED, REJECTED ou PENDING. Seules les campagnes APPROVED peuvent être diffusées. |
| `cpc` | FLOAT | Enchère au coût par clic de la campagne. |
| `daily_ad_delivery_model` | STRING | Modèle de diffusion quotidienne : BALANCED (plafond quotidien équilibré par rapport au budget mensuel) ou STRICT (daily_cap appliqué). |
| `daily_cap` | FLOAT | Budget quotidien maximum de la campagne, appliqué quand daily_ad_delivery_model vaut STRICT (0 signifie illimité). |
| `end_date` | DATE | Date de fin de la campagne (9999-12-31 si sans fin). |
| `is_active` | BOOLEAN | Indique si la campagne est active et peut diffuser des annonces (quand le statut est RUNNING). |
| `name` | STRING | Nom de la campagne. |
| `spending_limit` | FLOAT | Montant maximal que la campagne peut dépenser. |
| `spending_limit_model` | STRING | Type de budget : MONTHLY (budget mensuel récurrent), ENTIRE (budget non récurrent) ou NONE (pas de limite de dépenses). |
| `spent` | FLOAT | Montant estimé consommé par la campagne. |
| `start_date` | DATE | Date de début de la campagne. |
| `status` | STRING | Statut de diffusion de la campagne (par ex. RUNNING, PAUSED, PENDING_START_DATE, DEPLETED, EXPIRED, TERMINATED, FROZEN, PENDING_APPROVAL). |
| `tracking_code` | STRING | Chaîne de requête ajoutée à l'URL des éléments de la campagne pour suivre le trafic Taboola. |
| `traffic_allocation_mode` | STRING | Mode d'exposition des articles : OPTIMIZED (l'algorithme favorise les articles engageants) ou EVEN (test A/B donnant aux articles les mêmes chances). |

</details>

## Tables de faits

### Campaign Item Report

Performance quotidienne par élément promu (article), avec l'URL de destination, pour Taboola.

Table: `campaign_item_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | TIMESTAMP |  |
| `campaign_id` (clé) | INTEGER | ID de la campagne Taboola (numérique). |
| `campaign_name` | STRING | Nom lisible de la campagne. |
| `item_id` (clé) | STRING | ID unique de l'élément (annonce), sous forme de chaîne numérique. |
| `item_name` | STRING | Titre (nom d'affichage) de l'élément. |
| `url` | STRING | URL de destination de l'élément. |
| `thumbnail_url` | STRING | URL de l'image miniature de l'élément. |
| `content_provider` | STRING | Nom technique de l'annonceur (ID du compte). |
| `currency` | STRING | Code devise ISO 4217 des colonnes de montants. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre total d'annonces diffusées. Utilisez visible_impressions pour mesurer les impressions (recommandations MRC). |
| `visible_impressions` | INTEGER | Nombre total d'impressions visibles (au moins 50 % des pixels visibles). Métrique d'impressions recommandée. |
| `clicks` | INTEGER | Nombre total de clics. |
| `spent` | FLOAT | Montant total dépensé, dans la devise du rapport. |
| `conversions_value` | FLOAT | Chiffre d'affaires total issu des conversions, dans la devise du rapport. |
| `ctr` | FLOAT | Taux de clic, en pourcentage (clicks / impressions). Déprécié par Taboola au profit de vctr. |
| `vctr` | FLOAT | Taux de clics sur impressions visibles, en pourcentage (clics / visible_impressions). Métrique de CTR recommandée. |
| `cpc` | FLOAT | Coût moyen par clic (spent / clicks). |
| `cpm` | FLOAT | Coût pour 1 000 impressions diffusées (spent / impressions * 1000). Abandonné par Taboola au profit de vcpm. |
| `vcpm` | FLOAT | Coût pour 1 000 impressions visibles (spent / visible_impressions * 1000). Métrique de CPM recommandée. |
| `cpa` | FLOAT | Coût moyen par action (spent / actions). |
| `cvr` | FLOAT | Taux de conversion moyen, en pourcentage (actions / clicks). |
| `roas` | FLOAT | Retour sur dépenses publicitaires : valeur de conversion totale divisée par les dépenses publicitaires totales. |

</details>

### Campaign Site Day Report

Rapport quotidien de performance des campagnes par site pour Taboola.

Table: `campaign_site_day_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | TIMESTAMP | Date de début de la période de reporting (identique à date_end_period pour les données quotidiennes). |
| `date_end_period` | TIMESTAMP | Date de fin de la période de reporting (identique à date pour les données quotidiennes). |
| `blocking_level` | STRING | Niveau de blocage du site : NONE, CAMPAIGN, ADVERTISER ou AUTO. |
| `campaign_id` (clé) | INTEGER | ID de la campagne Taboola (numérique). |
| `campaign_name` | STRING | Nom lisible de la campagne. |
| `currency` | STRING | Code devise ISO 4217 des colonnes de montants. |
| `date_time` | TIMESTAMP |  |
| `site` (clé) | STRING | ID alphabétique du site (compte éditeur). |
| `site_name` | STRING | Nom du site (éditeur). |
| `timezone` | STRING | Fuseau horaire des données du rapport, tel que renvoyé dans la réponse du rapport. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `clicks` | INTEGER | Total des clics. |
| `conversions_value` | FLOAT | Chiffre d'affaires total issu des conversions, dans la devise du rapport. |
| `cpa` | FLOAT | Coût par action, sur l'ensemble des conversions (spent / conversions). |
| `cpa_actions_num` | INTEGER | Nombre total d'actions (conversions). |
| `cpa_actions_num_from_clicks` | INTEGER | Nombre d'actions après clic (conversions) ; fenêtre de rattrapage définie par règle de conversion (30 jours par défaut). |
| `cpa_actions_num_from_views` | INTEGER | Nombre d'actions après vue (conversions) ; fenêtre de rattrapage définie par règle de conversion (24 heures par défaut). |
| `cpa_clicks` | FLOAT | Coût par action pour les seules conversions après clic (spent / conversions après clic). |
| `cpa_conversion_rate` | FLOAT | Taux de conversion, en pourcentage, sur l'ensemble des conversions (conversions / clics). |
| `cpa_conversion_rate_clicks` | FLOAT | Taux de conversion après clic, en pourcentage (conversions après clic / clics). |
| `cpa_conversion_rate_views` | FLOAT | Taux de conversion après affichage, en pourcentage (conversions après affichage / clics). |
| `cpa_views` | FLOAT | Coût par action pour les seules conversions après vue (spent / conversions après vue). |
| `cpc` | FLOAT | Coût réel par clic (spent / clicks). |
| `cpm` | FLOAT | Coût pour 1 000 impressions diffusées (spent / impressions * 1000). |
| `ctr` | FLOAT | Taux de clic, en pourcentage (clicks / impressions). Déprécié par Taboola au profit de vctr. |
| `impressions` | INTEGER | Nombre total d'annonces diffusées. Utilisez visible_impressions pour mesurer les impressions (recommandations MRC). |
| `roas` | FLOAT | Retour sur dépenses publicitaires, en pourcentage (conversions_value / spent). |
| `roas_clicks` | FLOAT | Retour sur dépenses publicitaires des conversions après clic, en pourcentage. |
| `roas_views` | FLOAT | Retour sur dépenses publicitaires des conversions après vue, en pourcentage. |
| `spent` | FLOAT | Montant total dépensé en enchères de campagne, dans la devise du rapport. |
| `vcpm` | FLOAT | Coût pour 1 000 impressions visibles (spent / visible_impressions * 1000). Métrique de CPM recommandée. |
| `vctr` | FLOAT | Taux de clics sur impressions visibles, en pourcentage (clics / visible_impressions). Métrique de CTR recommandée. |
| `visible_impressions` | INTEGER | Nombre total d'impressions visibles (au moins 50 % des pixels visibles). Métrique d'impressions recommandée. |

</details>

### User Segment Report

Performance quotidienne des campagnes ventilée par segment d'audience tiers (Marketplace Audiences) pour Taboola.

Table: `user_segment_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | TIMESTAMP | Jour de reporting des statistiques. |
| `campaign_id` (clé) | INTEGER | ID de la campagne Taboola (numérique) à laquelle appartiennent les statistiques d'audience. |
| `data_partner_audience_id` (clé) | STRING | ID technique de l'audience du partenaire de données. |
| `partner_name` | STRING | Nom lisible du partenaire de données fournissant l'audience. |
| `audience_name` | STRING | Nom lisible de l'audience (segment). |
| `audience_description` | STRING | Description du segment d'audience, telle que fournie par le partenaire de données. |
| `currency` | STRING | Code devise ISO 4217 des colonnes de montants. |
| `timezone` | STRING | Fuseau horaire des données du rapport, tel que renvoyé dans la réponse du rapport. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre total d'annonces diffusées. Utilisez visible_impressions pour mesurer les impressions (recommandations MRC). |
| `visible_impressions` | INTEGER | Nombre total d'impressions visibles (au moins 50 % des pixels visibles). Métrique d'impressions recommandée. |
| `clicks` | INTEGER | Total des clics. |
| `spent` | FLOAT | Montant total dépensé en enchères de campagne, dans la devise du rapport. |
| `conversions_value` | FLOAT | Chiffre d'affaires total issu des conversions, dans la devise du rapport. |
| `ctr` | FLOAT | Taux de clic, en pourcentage (clicks / impressions). Déprécié par Taboola au profit de vctr. |
| `vctr` | FLOAT | Taux de clics sur impressions visibles, en pourcentage (clics / visible_impressions). Métrique de CTR recommandée. |
| `cpc` | FLOAT | Coût réel par clic (spent / clicks). |
| `cpm` | FLOAT | Coût pour 1 000 impressions diffusées (spent / impressions * 1000). |
| `vcpm` | FLOAT | Coût pour 1 000 impressions visibles (spent / visible_impressions * 1000). Métrique de CPM recommandée. |
| `cpa` | FLOAT | Coût par action, sur l'ensemble des conversions (spent / conversions). |
| `cvr` | FLOAT |  |
| `roas` | FLOAT | Retour sur dépenses publicitaires, en pourcentage (conversions_value / spent). |

</details>

<!-- End of the pre-built reports -->

## <mark style="background-color:blue;">Schéma des données</mark>

### Dimensions

#### `account_history`

```mermaid
erDiagram
    account_history {
        timestamp _quanti_loaded_at PK
        int id PK
        string account_id PK
        boolean is_active
        string language
        string name
        string parent_network
        string timezone
        string type
    }
```

#### `campaign_history`

```mermaid
erDiagram
    campaign_history {
        timestamp _quanti_loaded_at PK
        string account_id PK
        int id PK
        string approval_state
        float cpc
        string daily_ad_delivery_model
        float daily_cap
        date end_date
        boolean is_active
        string name
        float spending_limit
        string spending_limit_model
        float spent
        date start_date
        string status
        string tracking_code
        string traffic_allocation_mode
    }
```

### Rapports

#### `campaign_site_day_report`

```mermaid
erDiagram
    campaign_site_day_report {
        timestamp _quanti_date PK
        int campaign_id PK
        string site PK
        string campaign_name
        string site_name
        int impressions
        int visible_impressions
        int clicks
        float spent
        float ctr
        float vctr
        float cpc
        float cpm
        float vcpm
        float cpa
        float roas
        float conversions_value
        string currency
        string timezone
    }
```

#### `campaign_item_report`

```mermaid
erDiagram
    campaign_item_report {
        timestamp _quanti_date PK
        int campaign_id PK
        string item_id PK
        string campaign_name
        string item_name
        string url
        string thumbnail_url
        string content_provider
        int impressions
        int visible_impressions
        int clicks
        float spent
        float conversions_value
        float ctr
        float vctr
        float cpc
        float cpm
        float vcpm
        float cpa
        float cvr
        float roas
        string currency
    }
```

#### `user_segment_report`

```mermaid
erDiagram
    user_segment_report {
        timestamp _quanti_date PK
        int campaign_id PK
        string data_partner_audience_id PK
        string partner_name
        string audience_name
        string audience_description
        int impressions
        int visible_impressions
        int clicks
        float spent
        float conversions_value
        float ctr
        float vctr
        float cpc
        float cpm
        float vcpm
        float cpa
        float cvr
        float roas
        string currency
        string timezone
    }
```

***

<a href="https://dbdiagram.io/e/68d2990c7c85fb9961f96134/68d299e47c85fb9961f98ba6" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>
