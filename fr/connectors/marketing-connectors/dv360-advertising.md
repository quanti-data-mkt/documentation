---
description: 'Connectez Google Display & Video 360 à QUANTI: en suivant notre guide de configuration.'
---

# Google Display & Video 360

<a href="https://dbdiagram.io/e/689b4a341d75ee360a3f3158/689b4a4c1d75ee360a3f363f" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## <mark style="background-color:blue;">Prérequis</mark>

Pour connecter Google DV360 à QUANTI:, vous devez avoir accès à un compte Google et à un compte annonceur, [ici](https://marketingplatform.google.com/about/display-video-360/).

***

## <mark style="background-color:blue;">Instructions de configuration</mark>

1. Connectez votre compte Google pour autoriser QUANTI: à accéder à vos données
2. Informations du connecteur
   1. Connector Name : nommez votre connecteur. Ce nom doit être unique.
   2. Dataset ID : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
3. Select Partners & Advertisers : choisissez les comptes à synchroniser.
4. Select queries : choisissez les requêtes prédéfinies que vous souhaitez synchroniser.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 5 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### Campaign Age Gender

Performance des campagnes par tranche d'âge et par sexe. Analyser la couverture des campagnes par tranche d'âge et par sexe.

Table: `campaign_age_gender`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport |
| `advertiser` | STRING | Nom de l'annonceur |
| `advertiser_id` (clé) | STRING | ID de l'annonceur DV360 |
| `campaign` | STRING | Nom de la campagne |
| `campaign_id` (clé) | STRING | ID de la campagne |
| `age` (clé) | STRING | Tranche d'âge |
| `country` (clé) | STRING | Pays |
| `gender` (clé) | STRING | Genre |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions |
| `clicks` | INTEGER | Nombre de clics |

</details>

### Campaign Geo Device

Performance des campagnes par région, pays et type d'appareil. Analyser la performance des campagnes par région géographique, pays et type d'appareil.

Table: `campaign_geo_device`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport |
| `advertiser` | STRING | Nom de l'annonceur |
| `advertiser_id` (clé) | STRING | ID de l'annonceur DV360 |
| `campaign` | STRING | Nom de la campagne |
| `campaign_id` (clé) | STRING | ID de la campagne |
| `advertiser_currency` | STRING | Code de devise de l'annonceur |
| `region` (clé) | STRING | Région géographique |
| `country` (clé) | STRING | Pays |
| `device_type` (clé) | STRING | Type d'appareil |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `billable_cost_adv_currency` | FLOAT | Coût facturable dans la devise de l'annonceur |
| `billable_impressions` | FLOAT | Impressions facturables |
| `clicks` | INTEGER | Nombre de clics |
| `active_view_measurable_impressions` | INTEGER | Impressions mesurables Active View |
| `active_view_viewable_impressions` | INTEGER | Impressions visibles Active View |
| `complete_views_video` | INTEGER | Vues de vidéo complètes |
| `first_quartile_views_video` | INTEGER | Vues de vidéo au premier quartile (25 %) |
| `impressions` | INTEGER | Nombre d'impressions |
| `midpoint_views_video` | INTEGER | Vues de vidéo à mi-parcours (50 %) |
| `post_click_conversions` | INTEGER | Conversions post-clic |
| `post_view_conversions` | INTEGER | Conversions post-vue |
| `starts_video` | INTEGER | Lancements de lecture de la vidéo |
| `third_quartile_views_video` | INTEGER | Vues de vidéo au troisième quartile (75 %) |
| `video_cost_ecpcv_adv_currency` | FLOAT | Coût média vidéo eCPCV dans la devise de l'annonceur |
| `video_revenue_ecpcv_adv_currency` | FLOAT | Chiffre d'affaires dans la devise de l'annonceur |

</details>

### Campaign Stats

Statistiques de performance au niveau des campagnes, par jour, avec les métriques vidéo. Analyser les résultats de diffusion des campagnes avec les métriques vidéo (impressions, clics, coût, quartiles de vidéo).

Table: `campaign_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport |
| `advertiser` | STRING | Nom de l'annonceur |
| `advertiser_id` (clé) | STRING | ID de l'annonceur DV360 |
| `campaign` | STRING | Nom de la campagne |
| `campaign_id` (clé) | STRING | ID de la campagne |
| `advertiser_currency` | STRING | Code de devise de l'annonceur |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `billable_cost_adv_currency` | FLOAT | Coût facturable dans la devise de l'annonceur |
| `clicks` | INTEGER | Nombre de clics |
| `complete_views_video` | INTEGER | Vues de vidéo complètes |
| `first_quartile_views_video` | INTEGER | Vues de vidéo au premier quartile (25 %) |
| `impressions` | INTEGER | Nombre d'impressions |
| `midpoint_views_video` | INTEGER | Vues de vidéo à mi-parcours (50 %) |
| `starts_video` | INTEGER | Lancements de lecture de la vidéo |
| `third_quartile_views_video` | INTEGER | Vues de vidéo au troisième quartile (75 %) |
| `total_video_media_cost_ecpcv_adv_currency` | FLOAT | Coût média vidéo total eCPCV dans la devise de l'annonceur |
| `video_cost_ecpcv_adv_currency` | FLOAT | Coût média vidéo eCPCV dans la devise de l'annonceur |

</details>

### Creative Stats

Statistiques quotidiennes de performance par création, ventilées par IO et ligne de commande. Analyser la performance au niveau des créations avec toute la hiérarchie campagne/IO/line item.

Table: `creative_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport |
| `advertiser` | STRING | Nom de l'annonceur |
| `advertiser_currency` | STRING | Code de devise de l'annonceur |
| `advertiser_id` (clé) | STRING | ID de l'annonceur DV360 |
| `campaign` | STRING | Nom de la campagne |
| `campaign_id` (clé) | STRING | ID de la campagne |
| `insertion_order` | STRING | Nom de l'Insertion Order |
| `insertion_order_id` (clé) | STRING | ID de l'Insertion Order |
| `line_item` | STRING | Nom du line item |
| `line_item_id` (clé) | STRING | ID du line item |
| `creative` | STRING | Nom de la création |
| `creative_id` (clé) | STRING | ID de la création |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `billable_cost_adv_currency` | FLOAT | Coût facturable dans la devise de l'annonceur |
| `billable_impressions` | FLOAT | Impressions facturables |
| `clicks` | INTEGER | Nombre de clics |
| `complete_views_video` | INTEGER | Vues de vidéo complètes |
| `first_quartile_views_video` | INTEGER | Vues de vidéo au premier quartile (25 %) |
| `impressions` | INTEGER | Nombre d'impressions |
| `active_view_measurable_impressions` | FLOAT | Impressions mesurables Active View |
| `active_view_viewable_impressions` | INTEGER | Impressions visibles Active View |
| `midpoint_views_video` | INTEGER | Vues de vidéo à mi-parcours (50 %) |
| `post_click_conversions` | INTEGER | Conversions post-clic |
| `post_view_conversions` | INTEGER | Conversions post-vue |
| `starts_video` | INTEGER | Lancements de lecture de la vidéo |
| `third_quartile_views_video` | INTEGER | Vues de vidéo au troisième quartile (75 %) |
| `video_cost_ecpcv_adv_currency` | FLOAT | Coût média vidéo eCPCV dans la devise de l'annonceur |
| `video_revenue_ecpcv_adv_currency` | FLOAT | Chiffre d'affaires dans la devise de l'annonceur |

</details>

### URL Stats

Performance des campagnes par emplacement application/URL. Analyser la performance par emplacement application/URL pour identifier les sites les plus performants.

Table: `url_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport |
| `advertiser` | STRING | Nom de l'annonceur |
| `advertiser_currency` | STRING | Code de devise de l'annonceur |
| `advertiser_id` (clé) | STRING | ID de l'annonceur DV360 |
| `campaign` | STRING | Nom de la campagne |
| `campaign_id` (clé) | STRING | ID de la campagne |
| `appurl` (clé) | STRING | Emplacement application ou URL |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `billable_cost_adv_currency` | FLOAT | Coût facturable dans la devise de l'annonceur |
| `billable_impressions` | FLOAT | Impressions facturables |
| `clicks` | INTEGER | Nombre de clics |
| `complete_views_video` | INTEGER | Vues de vidéo complètes |
| `first_quartile_views_video` | INTEGER | Vues de vidéo au premier quartile (25 %) |
| `impressions` | INTEGER | Nombre d'impressions |
| `midpoint_views_video` | INTEGER | Vues de vidéo à mi-parcours (50 %) |
| `post_click_conversions` | INTEGER | Conversions post-clic |
| `post_view_conversions` | INTEGER | Conversions post-vue |
| `starts_video` | INTEGER | Lancements de lecture de la vidéo |
| `third_quartile_views_video` | INTEGER | Vues de vidéo au troisième quartile (75 %) |
| `video_cost_ecpcv_adv_currency` | FLOAT | Coût média vidéo eCPCV dans la devise de l'annonceur |
| `video_revenue_ecpcv_adv_currency` | FLOAT | Chiffre d'affaires dans la devise de l'annonceur |
| `active_view_viewable_impressions` | INTEGER | Impressions visibles Active View |
| `active_view_measurable_impressions` | INTEGER | Impressions mesurables Active View |

</details>

<!-- End of the pre-built reports -->
