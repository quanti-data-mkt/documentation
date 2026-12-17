---
description: 'Connectez Microsoft Advertising à QUANTI: en suivant notre guide de configuration'
---

# Microsoft Advertising

<a href="https://dbdiagram.io/e/682704361227bdcb4e9c9d5b/6827045e1227bdcb4e9ca579" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## <mark style="background-color:blue;">Prérequis</mark>

Pour connecter Microsoft Advertising à QUANTI:, vous devez avoir accès à un compte [Microsoft Advertising](https://ads.microsoft.com/?signout=true\&ccuisrc=4).

***

## <mark style="background-color:blue;">Instructions de configuration</mark>

* Connectez votre compte Microsoft pour permettre à QUANTI: d'accéder à vos données
* Informations du connecteur
  1. Connector Name : nommez votre connecteur. Le nom doit être unique.
  2. Dataset ID : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
* Sélectionnez les comptes à synchroniser.
* Sélectionnez les requêtes : vous pouvez choisir les requêtes pre-built que vous souhaitez synchroniser.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 2 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### Ad Performance Daily Report

Performance publicitaire quotidienne au niveau de l'annonce. Analyser les résultats de diffusion des annonces Microsoft Ads (impressions, clics, dépenses, conversions). Comparer la performance par annonce, groupe d'annonces et campagne.

Table: `ad_performance_daily_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport pour les métriques agrégées par jour |
| `account_id` (clé) | STRING | ID du compte publicitaire |
| `account_name` | STRING | Nom du compte publicitaire |
| `account_number` | STRING | Numéro de compte |
| `ad_description` | STRING | Description de l'annonce |
| `ad_description2` | STRING | Description 2 de l'annonce |
| `ad_distribution` (clé) | STRING | Diffusion de l'annonce |
| `ad_group_id` (clé) | STRING | ID du groupe d'annonces |
| `ad_group_name` | STRING | Nom du groupe d'annonces |
| `ad_group_status` | STRING | Statut du groupe d'annonces |
| `ad_id` (clé) | STRING | ID de l'annonce |
| `ad_title` | STRING | Titre de l'annonce |
| `ad_type` | STRING | Type d'annonce |
| `bid_match_type` (clé) | STRING | Type de correspondance de l'enchère |
| `campaign_id` | STRING | ID de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `campaign_status` | STRING | Statut de la campagne |
| `currency_code` | STRING | Code de la devise |
| `custom_parameters` | STRING | Paramètres personnalisés |
| `delivered_match_type` (clé) | STRING | Type de correspondance diffusé |
| `destination_url` | STRING | URL de destination |
| `device_os` (clé) | STRING | Système d'exploitation |
| `device_type` (clé) | STRING | Type d'appareil |
| `final_app_url` | STRING | URL finale de l'app |
| `language` (clé) | STRING | Langue |
| `network` (clé) | STRING | Réseau de distribution |
| `top_vs_other` (clé) | STRING | Position (Top ou Other) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `all_conversion_rate` | STRING | Taux de conversion (toutes) |
| `all_conversions` | INTEGER | Toutes les conversions |
| `all_conversions_qualified` | FLOAT | Toutes les conversions qualifiées |
| `all_cost_per_conversion` | FLOAT | Coût par conversion (toutes) |
| `all_return_on_ad_spend` | FLOAT | ROAS (toutes conversions) |
| `all_revenue` | FLOAT | Chiffre d'affaires (toutes conversions) |
| `all_revenue_per_conversion` | FLOAT | Chiffre d'affaires par conversion (toutes) |
| `assists` | INTEGER | Conversions assistées |
| `average_cpc` | STRING | CPC moyen |
| `average_position` | STRING | Position moyenne |
| `clicks` | INTEGER | Nombre de clics |
| `conversion_rate` | STRING | Taux de conversion |
| `conversions` | INTEGER | Nombre de conversions |
| `conversions_qualified` | FLOAT | Conversions qualifiées |
| `cost_per_assist` | FLOAT | Coût par assistance |
| `cost_per_conversion` | FLOAT | Coût par conversion |
| `ctr` | STRING | Taux de clic (CTR) |
| `impressions` | INTEGER | Nombre d'impressions |
| `return_on_ad_spend` | FLOAT | Retour sur dépenses publicitaires |
| `revenue` | FLOAT | Chiffre d'affaires |
| `revenue_per_assist` | FLOAT | Chiffre d'affaires par assistance |
| `revenue_per_conversion` | FLOAT | Chiffre d'affaires par conversion |
| `spend` | FLOAT | Dépenses totales |
| `view_through_conversions` | STRING | Conversions après affichage |
| `view_through_conversions_qualified` | STRING | Conversions qualifiées après affichage |

</details>

### Campaign Performance Daily Report

Performance publicitaire quotidienne au niveau de la campagne. Analyser les résultats de diffusion des campagnes Microsoft Ads (impressions, clics, dépenses, conversions). Comparer la performance dans le temps et par appareil/réseau.

Table: `campaign_performance_daily_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport pour les métriques agrégées par jour |
| `account_id` (clé) | STRING | ID du compte publicitaire |
| `account_name` | STRING | Nom du compte publicitaire |
| `account_number` | STRING | Numéro de compte |
| `ad_distribution` (clé) | STRING | Diffusion de l'annonce (Search, Audience) |
| `bid_match_type` (clé) | STRING | Type de correspondance de l'enchère |
| `budget_association_status` | STRING | Statut d'association du budget |
| `budget_name` | STRING | Nom du budget |
| `budget_status` | STRING | Statut du budget |
| `campaign_id` (clé) | STRING | ID de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `campaign_status` | STRING | Statut de la campagne |
| `currency_code` | STRING | Code de la devise |
| `custom_parameters` | STRING | Paramètres personnalisés |
| `delivered_match_type` (clé) | STRING | Type de correspondance diffusé |
| `device_os` (clé) | STRING | Système d'exploitation de l'appareil |
| `device_type` (clé) | STRING | Type d'appareil |
| `network` (clé) | STRING | Réseau de distribution |
| `top_vs_other` (clé) | STRING | Position (Top ou Other) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `ad_relevance` | STRING | Score de pertinence de l'annonce |
| `all_conversion_rate` | STRING | Taux de conversion (toutes conversions) |
| `all_conversions` | INTEGER | Nombre total de conversions (toutes) |
| `all_conversions_qualified` | FLOAT | Conversions qualifiées (toutes) |
| `all_cost_per_conversion` | FLOAT | Coût par conversion (toutes) |
| `all_return_on_ad_spend` | FLOAT | ROAS (toutes conversions) |
| `all_revenue` | FLOAT | Chiffre d'affaires total (toutes conversions) |
| `all_revenue_per_conversion` | FLOAT | Chiffre d'affaires par conversion (toutes) |
| `assists` | INTEGER | Nombre d'assistances |
| `average_cpc` | STRING | Coût moyen par clic |
| `average_position` | STRING | Position moyenne |
| `clicks` | INTEGER | Nombre de clics |
| `conversion_rate` | STRING | Taux de conversion |
| `conversions` | INTEGER | Nombre de conversions |
| `conversions_qualified` | FLOAT | Conversions qualifiées |
| `cost_per_assist` | FLOAT | Coût par assistance |
| `cost_per_conversion` | FLOAT | Coût par conversion |
| `ctr` | STRING | Taux de clic (CTR) |
| `expected_ctr` | STRING | CTR attendu |
| `historical_ad_relevance` | STRING | Pertinence historique de l'annonce |
| `historical_expected_ctr` | STRING | CTR attendu historique |
| `historical_landing_page_experience` | STRING | Expérience historique sur la page de destination |
| `historical_quality_score` | STRING | Quality Score historique |
| `impressions` | INTEGER | Nombre d'impressions |
| `landing_page_experience` | STRING | Expérience sur la page de destination |
| `low_quality_clicks` | STRING | Clics de faible qualité |
| `low_quality_clicks_percent` | STRING | Pourcentage de clics de faible qualité |
| `low_quality_conversion_rate` | STRING | Taux de conversion de faible qualité |
| `low_quality_conversions` | STRING | Conversions de faible qualité |
| `low_quality_conversions_qualified` | STRING | Conversions qualifiées de faible qualité |
| `low_quality_general_clicks` | STRING | Clics généraux de faible qualité |
| `low_quality_impressions` | STRING | Impressions de faible qualité |
| `low_quality_impressions_percent` | STRING | Pourcentage d'impressions de faible qualité |
| `low_quality_sophisticated_clicks` | STRING | Clics sophistiqués de faible qualité |
| `phone_calls` | STRING | Nombre d'appels téléphoniques |
| `phone_impressions` | STRING | Impressions du numéro de téléphone |
| `ptr` | STRING | Taux d'appel |
| `quality_score` | STRING | Quality Score |
| `return_on_ad_spend` | FLOAT | Retour sur dépenses publicitaires (ROAS) |
| `revenue` | FLOAT | Chiffre d'affaires généré |
| `revenue_per_assist` | FLOAT | Chiffre d'affaires par assistance |
| `revenue_per_conversion` | FLOAT | Chiffre d'affaires par conversion |
| `spend` | FLOAT | Dépenses totales |
| `view_through_conversions` | STRING | Conversions après affichage |
| `view_through_conversions_qualified` | STRING | Conversions qualifiées après affichage |

</details>

<!-- End of the pre-built reports -->
