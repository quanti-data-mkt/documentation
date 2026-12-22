---
description: 'Connectez Snapchat à QUANTI: en suivant notre guide de configuration.'
---

# Snapchat

<a href="https://dbdiagram.io/e/68c0383661a46d388e362747/68c03a9361a46d388e36b65a" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## <mark style="background-color:blue;">Prérequis</mark>

Pour connecter Snapchat à QUANTI:, vous devez avoir accès à un [compte Business](https://accounts.snapchat.com/v2/login).

***

## <mark style="background-color:blue;">Instructions de configuration</mark>

1. Connectez votre compte Snapchat pour autoriser QUANTI: à accéder à vos données
2. Informations du connecteur
   1. Connector Name : nommez votre connecteur. Le nom doit être unique.
   2. Dataset ID : définissez l'ID du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
3. Select accounts : choisissez les comptes à synchroniser.
4. Select queries : choisissez les requêtes pre-built que vous souhaitez synchroniser, ou passez cette étape si aucune ne convient.
5. Create queries : créez vos propres requêtes personnalisées à synchroniser, ou passez cette étape si aucune ne convient.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 26 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Ad Account History

Données de dimension des comptes publicitaires (leurs métadonnées). Récupère les métadonnées des comptes publicitaires Snapchat Ads.

Table: `ad_account_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID du compte publicitaire. |
| `updated_at` | DATETIME | Horodatage de la dernière mise à jour de l'entité. |
| `organization_id` (clé) | STRING | ID de l'organisation propriétaire du compte publicitaire. |
| `advertiser` | STRING | Nom de l'annonceur du compte publicitaire. |
| `created_at` | DATETIME | Horodatage de création de l'entité. |
| `currency` | STRING | Devise du compte publicitaire. |
| `name` | STRING | Nom du compte publicitaire. |
| `status` | STRING | Statut du compte publicitaire (par ex. ACTIVE, PENDING). |
| `timezone` | STRING | Fuseau horaire du compte publicitaire. Snap stocke toutes les heures en UTC. |
| `type` | STRING | Type de compte publicitaire (DIRECT ou PARTNER). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `lifetime_spend_cap_micro` | INTEGER | Plafond de dépenses total du compte publicitaire, en micro-unités de devise (1 000 000 = 1 unité de devise). |

</details>

### Ad History

Données de dimension des annonces (métadonnées des annonces). Récupère les métadonnées des annonces Snapchat Ads.

Table: `ad_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID de l'annonce. |
| `updated_at` | DATETIME | Horodatage de la dernière mise à jour de l'entité. |
| `ad_squad_id` (clé) | STRING | ID de l'ad squad qui possède l'annonce. |
| `ad_account_id` (clé) | STRING |  |
| `created_at` | DATETIME | Horodatage de création de l'entité. |
| `name` | STRING | Nom de l'annonce. |
| `review_status` | STRING | Statut d'examen de l'annonce (PENDING, APPROVED ou REJECTED). |
| `review_status_reason` | STRING | Liste des motifs de rejet de l'examen de l'annonce, renseignée si l'annonce est rejetée. |
| `status` | STRING | Statut de l'annonce (ACTIVE ou PAUSED). |
| `type` | STRING | Type d'annonce (par ex. SNAP_AD, STORY, LENS). |

</details>

### Ad Squad History

Données de dimension des ad squads (métadonnées des ad squads). Récupère les métadonnées des ad squads Snapchat Ads.

Table: `ad_squad_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID de l'ad squad. |
| `updated_at` | DATETIME | Horodatage de la dernière mise à jour de l'entité. |
| `campaign_id` (clé) | STRING | ID de la campagne qui possède l'ad squad. |
| `audience_size_max` | STRING |  |
| `audience_size_min` | STRING |  |
| `auto_bid` | STRING | Indique si l'enchère automatique est activée (abandonné par Snap au profit de bid_strategy). |
| `bid_estimate_max` | STRING | Maximum de l'estimation d'enchère renvoyée pour l'ad squad. |
| `bid_estimate_min` | STRING | Minimum de l'estimation d'enchère renvoyée pour l'ad squad. |
| `bid_micro` | STRING | Enchère maximale, en micro-unités de devise. |
| `billing_event` | STRING | Événement de facturation de l'ad squad (actuellement IMPRESSION uniquement). |
| `created_at` | DATETIME | Horodatage de création de l'entité. |
| `daily_budget_micro` | STRING | Budget quotidien, en micro-devise. |
| `delivery_constraint` | STRING | Type de diffusion : DAILY_BUDGET, LIFETIME_BUDGET ou REACH_AND_FREQUENCY. |
| `end_time` | DATETIME | Heure de fin de l'ad squad. |
| `lifetime_budget_micro` | STRING | Budget sur toute la durée, en micro-unités de devise. |
| `name` | STRING | Nom de l'ad squad. |
| `optimization_goal` | STRING | Objectif d'optimisation de l'ad squad ; détermine l'interprétation de bid_micro. |
| `pacing_type` | STRING | Type de rythme de diffusion : STANDARD ou ACCELERATED. |
| `placement` | STRING | Emplacement de l'ad squad (abandonné par Snap au profit de placement_v2). |
| `start_time` | DATETIME | Heure de début de l'ad squad. |
| `status` | STRING | Statut de l'ad squad (ACTIVE ou PAUSED). |
| `target_audience` | STRING |  |
| `type` | STRING | Type d'ad squad (SNAP_ADS, LENS ou FILTER). |

</details>

### Campaign History

Données de dimension des campagnes (métadonnées des campagnes). Récupère les métadonnées des campagnes Snapchat Ads.

Table: `campaign_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID de la campagne. |
| `updated_at` | DATETIME | Horodatage de la dernière mise à jour de l'entité. |
| `ad_account_id` (clé) | STRING |  |
| `created_at` | DATETIME | Horodatage de création de l'entité. |
| `daily_budget_micro` | INTEGER | Budget quotidien, en micro-devise. |
| `end_time` | DATETIME | Heure de fin de la campagne. |
| `name` | STRING | Nom de la campagne. |
| `start_time` | DATETIME | Heure de début de la campagne. |
| `status` | STRING | Statut de la campagne (ACTIVE ou PAUSED). |
| `measurement_spec_` | STRING | Applications suivies pour la campagne (ID d'application iOS, URL d'application Android). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `lifetime_spend_micro` | INTEGER |  |

</details>

### Organization History

Données de dimension des organisations (métadonnées de l'entreprise/organisation). Récupère les métadonnées des organisations Snapchat Ads liées aux comptes configurés.

Table: `organization_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID de l'organisation. |
| `updated_at` | DATETIME | Horodatage de la dernière mise à jour de l'entité. |
| `address_line_1` | STRING | Rue de l'adresse de l'organisation. |
| `administrative_district_level_1` | STRING | État ou région de l'adresse de l'organisation. |
| `country` | STRING | Code pays ISO de l'organisation. |
| `created_at` | DATETIME | Horodatage de création de l'entité. |
| `locality` | STRING | Ville de l'adresse de l'organisation. |
| `name` | STRING | Nom de l'organisation. |
| `postal_code` | STRING | Code postal de l'adresse de l'organisation. |
| `type` | STRING | Type d'organisation (par ex. ENTERPRISE). |

</details>

## Tables de faits

### Ad Daily Report

Rapport quotidien de performance publicitaire au niveau de l'annonce. Analyser la performance publicitaire quotidienne au niveau des annonces (impressions, swipes, conversions).

Table: `ad_daily_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_id` (clé) | STRING | ID de l'annonce à laquelle se rapportent les statistiques. |
| `date` (clé) | DATE | Jour auquel appartiennent les statistiques (granularité quotidienne). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `conversion_add_cart` | INTEGER | Nombre d'événements de conversion ADD_CART attribués. |
| `conversion_app_opens` | INTEGER | Nombre d'événements de conversion APP_OPEN attribués. |
| `conversion_page_views` | INTEGER | Nombre d'événements de conversion PAGE_VIEW attribués. |
| `conversion_purchases` | INTEGER | Nombre d'événements de conversion PURCHASE attribués. |
| `conversion_purchases_value` | INTEGER | Valeur des événements de conversion PURCHASE attribués, en micro-unités de la devise du compte publicitaire. |
| `conversion_save` | INTEGER | Nombre d'événements de conversion SAVE attribués. |
| `conversion_searches` | INTEGER | Nombre d'événements de conversion SEARCH attribués. |
| `conversion_sign_ups` | INTEGER | Nombre d'événements de conversion SIGN_UP attribués. |
| `conversion_start_checkout` | INTEGER | Nombre d'événements de conversion START_CHECKOUT attribués. |
| `conversion_view_content` | INTEGER | Nombre d'événements de conversion VIEW_CONTENT attribués. |
| `conversion_level_completes` | INTEGER | Nombre d'événements de conversion LEVEL_COMPLETE attribués. |
| `android_installs` | INTEGER | Installations d'application Android. |
| `avg_screen_time_millis` | FLOAT | Temps moyen passé sur la Top Snap sur l'ensemble des impressions, en millisecondes. |
| `avg_view_time_millis` | FLOAT | Temps de visionnage moyen de la Top Snap par utilisateur touché, en millisecondes (déprécié par Snap au profit de avg_screen_time_millis). |
| `impressions` | INTEGER | Nombre d'impressions. |
| `ios_installs` | INTEGER | Installations de l'application iOS. |
| `quartile_1` | INTEGER | Vues de vidéo jusqu'à 25 %. |
| `quartile_2` | INTEGER | Vues de vidéo jusqu'à 50 %. |
| `quartile_3` | INTEGER | Vues de vidéo jusqu'à 75 %. |
| `screen_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes. |
| `spend` | INTEGER | Montant dépensé, en micro-unités de devise (1 000 000 = 1 unité de la devise du compte publicitaire). |
| `story_completes` | INTEGER | Vues jusqu'au dernier Snap d'une Story Ad. |
| `story_opens` | INTEGER | Taps sur la vignette de l'annonce pour voir une Story Ad. |
| `swipe_up_percent` | FLOAT | Part des impressions ayant abouti à un swipe-up. |
| `swipes` | INTEGER | Nombre de swipe-ups. |
| `total_installs` | INTEGER | Total des installations d'application. |
| `video_views` | INTEGER | Impressions avec au moins 2 secondes de visionnage consécutif, ou un swipe-up sur le Top Snap. |
| `video_views_15s` | INTEGER | Impressions avec au moins 15 secondes de visionnage (ou 97 % de complétion si la vidéo est plus courte), ou un swipe-up. |
| `view_completion` | INTEGER | Vues de vidéo jusqu'à la fin. |
| `view_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes (abandonné par Snap au profit de screen_time_millis). |

</details>

### Ad Demographic Daily Report

Rapport quotidien de performance publicitaire au niveau de l'annonce, ventilé par données démographiques (âge, sexe). Analyser la performance publicitaire au niveau des annonces, par segment démographique (âge, sexe).

Table: `ad_demographic_daily_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_id` (clé) | STRING | ID de l'annonce à laquelle se rapportent les statistiques. |
| `date` (clé) | DATE | Jour auquel appartiennent les statistiques (granularité quotidienne). |
| `gender` | STRING | Genre selon lequel les métriques sont ventilées. |
| `age_bucket` | STRING | Tranche d'âge selon laquelle les métriques sont ventilées. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Installations d'application Android. |
| `impressions` | INTEGER | Nombre d'impressions. |
| `ios_installs` | INTEGER | Installations de l'application iOS. |
| `quartile_1` | INTEGER | Vues de vidéo jusqu'à 25 %. |
| `quartile_2` | INTEGER | Vues de vidéo jusqu'à 50 %. |
| `quartile_3` | INTEGER | Vues de vidéo jusqu'à 75 %. |
| `screen_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes. |
| `spend` | INTEGER | Montant dépensé, en micro-unités de devise (1 000 000 = 1 unité de la devise du compte publicitaire). |
| `story_completes` | INTEGER | Vues jusqu'au dernier Snap d'une Story Ad. |
| `story_opens` | INTEGER | Taps sur la vignette de l'annonce pour voir une Story Ad. |
| `swipe_up_percent` | FLOAT | Part des impressions ayant abouti à un swipe-up. |
| `swipes` | INTEGER | Nombre de swipe-ups. |
| `total_installs` | INTEGER | Total des installations d'application. |
| `video_views` | INTEGER | Impressions avec au moins 2 secondes de visionnage consécutif, ou un swipe-up sur le Top Snap. |
| `video_views_15s` | INTEGER | Impressions avec au moins 15 secondes de visionnage (ou 97 % de complétion si la vidéo est plus courte), ou un swipe-up. |
| `view_completion` | INTEGER | Vues de vidéo jusqu'à la fin. |
| `view_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes (abandonné par Snap au profit de screen_time_millis). |

</details>

### Ad Device Make Daily Report

Rapport quotidien de performance publicitaire au niveau de l'annonce, ventilé par marque de l'appareil. Analyser la performance publicitaire au niveau des annonces, par fabricant d'appareil.

Table: `ad_device_make_daily_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_id` (clé) | STRING | ID de l'annonce à laquelle se rapportent les statistiques. |
| `date` (clé) | DATE | Jour auquel appartiennent les statistiques (granularité quotidienne). |
| `make` | STRING | Marque d'appareil selon laquelle les métriques sont ventilées. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Installations d'application Android. |
| `impressions` | INTEGER | Nombre d'impressions. |
| `ios_installs` | INTEGER | Installations de l'application iOS. |
| `quartile_1` | INTEGER | Vues de vidéo jusqu'à 25 %. |
| `quartile_2` | INTEGER | Vues de vidéo jusqu'à 50 %. |
| `quartile_3` | INTEGER | Vues de vidéo jusqu'à 75 %. |
| `screen_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes. |
| `spend` | INTEGER | Montant dépensé, en micro-unités de devise (1 000 000 = 1 unité de la devise du compte publicitaire). |
| `story_completes` | INTEGER | Vues jusqu'au dernier Snap d'une Story Ad. |
| `story_opens` | INTEGER | Taps sur la vignette de l'annonce pour voir une Story Ad. |
| `swipe_up_percent` | FLOAT | Part des impressions ayant abouti à un swipe-up. |
| `swipes` | INTEGER | Nombre de swipe-ups. |
| `total_installs` | INTEGER | Total des installations d'application. |
| `video_views` | INTEGER | Impressions avec au moins 2 secondes de visionnage consécutif, ou un swipe-up sur le Top Snap. |
| `video_views_15s` | INTEGER | Impressions avec au moins 15 secondes de visionnage (ou 97 % de complétion si la vidéo est plus courte), ou un swipe-up. |
| `view_completion` | INTEGER | Vues de vidéo jusqu'à la fin. |
| `view_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes (abandonné par Snap au profit de screen_time_millis). |

</details>

### Ad Device OS Daily Report

Rapport quotidien de performance publicitaire au niveau de l'annonce, ventilé par OS de l'appareil. Analyser la performance publicitaire au niveau des annonces, par système d'exploitation.

Table: `ad_device_os_daily_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_id` (clé) | STRING | ID de l'annonce à laquelle se rapportent les statistiques. |
| `date` (clé) | DATE | Jour auquel appartiennent les statistiques (granularité quotidienne). |
| `operating_system` | STRING | Système d'exploitation de l'appareil selon lequel les métriques sont ventilées. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Installations d'application Android. |
| `impressions` | INTEGER | Nombre d'impressions. |
| `ios_installs` | INTEGER | Installations de l'application iOS. |
| `quartile_1` | INTEGER | Vues de vidéo jusqu'à 25 %. |
| `quartile_2` | INTEGER | Vues de vidéo jusqu'à 50 %. |
| `quartile_3` | INTEGER | Vues de vidéo jusqu'à 75 %. |
| `screen_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes. |
| `spend` | INTEGER | Montant dépensé, en micro-unités de devise (1 000 000 = 1 unité de la devise du compte publicitaire). |
| `story_completes` | INTEGER | Vues jusqu'au dernier Snap d'une Story Ad. |
| `story_opens` | INTEGER | Taps sur la vignette de l'annonce pour voir une Story Ad. |
| `swipe_up_percent` | FLOAT | Part des impressions ayant abouti à un swipe-up. |
| `swipes` | INTEGER | Nombre de swipe-ups. |
| `total_installs` | INTEGER | Total des installations d'application. |
| `video_views` | INTEGER | Impressions avec au moins 2 secondes de visionnage consécutif, ou un swipe-up sur le Top Snap. |
| `video_views_15s` | INTEGER | Impressions avec au moins 15 secondes de visionnage (ou 97 % de complétion si la vidéo est plus courte), ou un swipe-up. |
| `view_completion` | INTEGER | Vues de vidéo jusqu'à la fin. |
| `view_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes (abandonné par Snap au profit de screen_time_millis). |

</details>

### Ad Geo Country Daily Report

Rapport quotidien de performance publicitaire au niveau de l'annonce, ventilé par pays. Analyser la performance publicitaire au niveau des annonces, par pays.

Table: `ad_geo_country_daily_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_id` (clé) | STRING | ID de l'annonce à laquelle se rapportent les statistiques. |
| `date` (clé) | DATE | Jour auquel appartiennent les statistiques (granularité quotidienne). |
| `country` | STRING | Code pays ISO selon lequel les métriques sont ventilées. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Installations d'application Android. |
| `impressions` | INTEGER | Nombre d'impressions. |
| `ios_installs` | INTEGER | Installations de l'application iOS. |
| `quartile_1` | INTEGER | Vues de vidéo jusqu'à 25 %. |
| `quartile_2` | INTEGER | Vues de vidéo jusqu'à 50 %. |
| `quartile_3` | INTEGER | Vues de vidéo jusqu'à 75 %. |
| `screen_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes. |
| `spend` | INTEGER | Montant dépensé, en micro-unités de devise (1 000 000 = 1 unité de la devise du compte publicitaire). |
| `story_completes` | INTEGER | Vues jusqu'au dernier Snap d'une Story Ad. |
| `story_opens` | INTEGER | Taps sur la vignette de l'annonce pour voir une Story Ad. |
| `swipe_up_percent` | FLOAT | Part des impressions ayant abouti à un swipe-up. |
| `swipes` | INTEGER | Nombre de swipe-ups. |
| `total_installs` | INTEGER | Total des installations d'application. |
| `video_views` | INTEGER | Impressions avec au moins 2 secondes de visionnage consécutif, ou un swipe-up sur le Top Snap. |
| `video_views_15s` | INTEGER | Impressions avec au moins 15 secondes de visionnage (ou 97 % de complétion si la vidéo est plus courte), ou un swipe-up. |
| `view_completion` | INTEGER | Vues de vidéo jusqu'à la fin. |
| `view_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes (abandonné par Snap au profit de screen_time_millis). |

</details>

### Ad Geo DMA Daily Report

Rapport quotidien de performance publicitaire au niveau de l'annonce, ventilé par DMA (designated market area). Analyser la performance publicitaire au niveau des annonces, par zone de marché désignée (DMA).

Table: `ad_geo_dma_daily_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_id` (clé) | STRING | ID de l'annonce à laquelle se rapportent les statistiques. |
| `date` (clé) | DATE | Jour auquel appartiennent les statistiques (granularité quotidienne). |
| `dma` | STRING | DMA (designated market area) selon laquelle les métriques sont ventilées. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Installations d'application Android. |
| `impressions` | INTEGER | Nombre d'impressions. |
| `ios_installs` | INTEGER | Installations de l'application iOS. |
| `quartile_1` | INTEGER | Vues de vidéo jusqu'à 25 %. |
| `quartile_2` | INTEGER | Vues de vidéo jusqu'à 50 %. |
| `quartile_3` | INTEGER | Vues de vidéo jusqu'à 75 %. |
| `screen_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes. |
| `spend` | INTEGER | Montant dépensé, en micro-unités de devise (1 000 000 = 1 unité de la devise du compte publicitaire). |
| `story_completes` | INTEGER | Vues jusqu'au dernier Snap d'une Story Ad. |
| `story_opens` | INTEGER | Taps sur la vignette de l'annonce pour voir une Story Ad. |
| `swipe_up_percent` | FLOAT | Part des impressions ayant abouti à un swipe-up. |
| `swipes` | INTEGER | Nombre de swipe-ups. |
| `total_installs` | INTEGER | Total des installations d'application. |
| `video_views` | INTEGER | Impressions avec au moins 2 secondes de visionnage consécutif, ou un swipe-up sur le Top Snap. |
| `video_views_15s` | INTEGER | Impressions avec au moins 15 secondes de visionnage (ou 97 % de complétion si la vidéo est plus courte), ou un swipe-up. |
| `view_completion` | INTEGER | Vues de vidéo jusqu'à la fin. |
| `view_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes (abandonné par Snap au profit de screen_time_millis). |

</details>

### Ad Geo Region Daily Report

Rapport quotidien de performance publicitaire au niveau de l'annonce, ventilé par région. Analyser la performance publicitaire au niveau des annonces, par région.

Table: `ad_geo_region_daily_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_id` (clé) | STRING | ID de l'annonce à laquelle se rapportent les statistiques. |
| `date` (clé) | DATE | Jour auquel appartiennent les statistiques (granularité quotidienne). |
| `region` | STRING | Région selon laquelle les métriques sont ventilées. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Installations d'application Android. |
| `impressions` | INTEGER | Nombre d'impressions. |
| `ios_installs` | INTEGER | Installations de l'application iOS. |
| `quartile_1` | INTEGER | Vues de vidéo jusqu'à 25 %. |
| `quartile_2` | INTEGER | Vues de vidéo jusqu'à 50 %. |
| `quartile_3` | INTEGER | Vues de vidéo jusqu'à 75 %. |
| `screen_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes. |
| `spend` | INTEGER | Montant dépensé, en micro-unités de devise (1 000 000 = 1 unité de la devise du compte publicitaire). |
| `story_completes` | INTEGER | Vues jusqu'au dernier Snap d'une Story Ad. |
| `story_opens` | INTEGER | Taps sur la vignette de l'annonce pour voir une Story Ad. |
| `swipe_up_percent` | FLOAT | Part des impressions ayant abouti à un swipe-up. |
| `swipes` | INTEGER | Nombre de swipe-ups. |
| `total_installs` | INTEGER | Total des installations d'application. |
| `video_views` | INTEGER | Impressions avec au moins 2 secondes de visionnage consécutif, ou un swipe-up sur le Top Snap. |
| `video_views_15s` | INTEGER | Impressions avec au moins 15 secondes de visionnage (ou 97 % de complétion si la vidéo est plus courte), ou un swipe-up. |
| `view_completion` | INTEGER | Vues de vidéo jusqu'à la fin. |
| `view_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes (abandonné par Snap au profit de screen_time_millis). |

</details>

### Ad Squad Daily Report

Rapport quotidien de performance publicitaire au niveau de l'ad squad. Analyser la performance publicitaire quotidienne au niveau des ad squads.

Table: `ad_squad_daily_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_squad_id` (clé) | STRING | ID de l'ad squad auquel se rapportent les statistiques. |
| `date` (clé) | DATE | Jour auquel appartiennent les statistiques (granularité quotidienne). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Installations d'application Android. |
| `avg_screen_time_millis` | FLOAT | Temps moyen passé sur la Top Snap sur l'ensemble des impressions, en millisecondes. |
| `avg_view_time_millis` | FLOAT | Temps de visionnage moyen de la Top Snap par utilisateur touché, en millisecondes (déprécié par Snap au profit de avg_screen_time_millis). |
| `impressions` | INTEGER | Nombre d'impressions. |
| `ios_installs` | INTEGER | Installations de l'application iOS. |
| `quartile_1` | INTEGER | Vues de vidéo jusqu'à 25 %. |
| `quartile_2` | INTEGER | Vues de vidéo jusqu'à 50 %. |
| `quartile_3` | INTEGER | Vues de vidéo jusqu'à 75 %. |
| `screen_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes. |
| `spend` | INTEGER | Montant dépensé, en micro-unités de devise (1 000 000 = 1 unité de la devise du compte publicitaire). |
| `story_completes` | INTEGER | Vues jusqu'au dernier Snap d'une Story Ad. |
| `story_opens` | INTEGER | Taps sur la vignette de l'annonce pour voir une Story Ad. |
| `swipe_up_percent` | FLOAT | Part des impressions ayant abouti à un swipe-up. |
| `swipes` | INTEGER | Nombre de swipe-ups. |
| `total_installs` | INTEGER | Total des installations d'application. |
| `video_views` | INTEGER | Impressions avec au moins 2 secondes de visionnage consécutif, ou un swipe-up sur le Top Snap. |
| `video_views_15s` | INTEGER | Impressions avec au moins 15 secondes de visionnage (ou 97 % de complétion si la vidéo est plus courte), ou un swipe-up. |
| `view_completion` | INTEGER | Vues de vidéo jusqu'à la fin. |
| `view_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes (abandonné par Snap au profit de screen_time_millis). |

</details>

### Ad Squad Demographic Daily Report

Rapport quotidien de performance publicitaire au niveau de l'ad squad, ventilé par données démographiques (âge, sexe). Analyser la performance publicitaire au niveau des ad squads, par segment démographique (âge, sexe).

Table: `ad_squad_demographic_daily_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_squad_id` (clé) | STRING | ID de l'ad squad auquel se rapportent les statistiques. |
| `date` (clé) | DATE | Jour auquel appartiennent les statistiques (granularité quotidienne). |
| `gender` | STRING | Genre selon lequel les métriques sont ventilées. |
| `age_bucket` | STRING | Tranche d'âge selon laquelle les métriques sont ventilées. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Installations d'application Android. |
| `impressions` | INTEGER | Nombre d'impressions. |
| `ios_installs` | INTEGER | Installations de l'application iOS. |
| `quartile_1` | INTEGER | Vues de vidéo jusqu'à 25 %. |
| `quartile_2` | INTEGER | Vues de vidéo jusqu'à 50 %. |
| `quartile_3` | INTEGER | Vues de vidéo jusqu'à 75 %. |
| `screen_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes. |
| `spend` | INTEGER | Montant dépensé, en micro-unités de devise (1 000 000 = 1 unité de la devise du compte publicitaire). |
| `story_completes` | INTEGER | Vues jusqu'au dernier Snap d'une Story Ad. |
| `story_opens` | INTEGER | Taps sur la vignette de l'annonce pour voir une Story Ad. |
| `swipe_up_percent` | FLOAT | Part des impressions ayant abouti à un swipe-up. |
| `swipes` | INTEGER | Nombre de swipe-ups. |
| `total_installs` | INTEGER | Total des installations d'application. |
| `video_views` | INTEGER | Impressions avec au moins 2 secondes de visionnage consécutif, ou un swipe-up sur le Top Snap. |
| `video_views_15s` | INTEGER | Impressions avec au moins 15 secondes de visionnage (ou 97 % de complétion si la vidéo est plus courte), ou un swipe-up. |
| `view_completion` | INTEGER | Vues de vidéo jusqu'à la fin. |
| `view_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes (abandonné par Snap au profit de screen_time_millis). |

</details>

### Ad Squad Device Make Daily Report

Rapport quotidien de performance publicitaire au niveau de l'ad squad, ventilé par marque de l'appareil. Analyser la performance publicitaire au niveau des ad squads, par fabricant d'appareil.

Table: `ad_squad_device_make_daily_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_squad_id` (clé) | STRING | ID de l'ad squad auquel se rapportent les statistiques. |
| `date` (clé) | DATE | Jour auquel appartiennent les statistiques (granularité quotidienne). |
| `make` | STRING | Marque d'appareil selon laquelle les métriques sont ventilées. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Installations d'application Android. |
| `impressions` | INTEGER | Nombre d'impressions. |
| `ios_installs` | INTEGER | Installations de l'application iOS. |
| `quartile_1` | INTEGER | Vues de vidéo jusqu'à 25 %. |
| `quartile_2` | INTEGER | Vues de vidéo jusqu'à 50 %. |
| `quartile_3` | INTEGER | Vues de vidéo jusqu'à 75 %. |
| `screen_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes. |
| `spend` | INTEGER | Montant dépensé, en micro-unités de devise (1 000 000 = 1 unité de la devise du compte publicitaire). |
| `story_completes` | INTEGER | Vues jusqu'au dernier Snap d'une Story Ad. |
| `story_opens` | INTEGER | Taps sur la vignette de l'annonce pour voir une Story Ad. |
| `swipe_up_percent` | FLOAT | Part des impressions ayant abouti à un swipe-up. |
| `swipes` | INTEGER | Nombre de swipe-ups. |
| `total_installs` | INTEGER | Total des installations d'application. |
| `video_views` | INTEGER | Impressions avec au moins 2 secondes de visionnage consécutif, ou un swipe-up sur le Top Snap. |
| `video_views_15s` | INTEGER | Impressions avec au moins 15 secondes de visionnage (ou 97 % de complétion si la vidéo est plus courte), ou un swipe-up. |
| `view_completion` | INTEGER | Vues de vidéo jusqu'à la fin. |
| `view_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes (abandonné par Snap au profit de screen_time_millis). |

</details>

### Ad Squad Device OS Daily Report

Rapport quotidien de performance publicitaire au niveau de l'ad squad, ventilé par OS de l'appareil. Analyser la performance publicitaire au niveau des ad squads, par système d'exploitation.

Table: `ad_squad_device_os_daily_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_squad_id` (clé) | STRING | ID de l'ad squad auquel se rapportent les statistiques. |
| `date` (clé) | DATE | Jour auquel appartiennent les statistiques (granularité quotidienne). |
| `operating_system` | STRING | Système d'exploitation de l'appareil selon lequel les métriques sont ventilées. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Installations d'application Android. |
| `impressions` | INTEGER | Nombre d'impressions. |
| `quartile_1` | INTEGER | Vues de vidéo jusqu'à 25 %. |
| `quartile_2` | INTEGER | Vues de vidéo jusqu'à 50 %. |
| `quartile_3` | INTEGER | Vues de vidéo jusqu'à 75 %. |
| `screen_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes. |
| `spend` | INTEGER | Montant dépensé, en micro-unités de devise (1 000 000 = 1 unité de la devise du compte publicitaire). |
| `story_completes` | INTEGER | Vues jusqu'au dernier Snap d'une Story Ad. |
| `story_opens` | INTEGER | Taps sur la vignette de l'annonce pour voir une Story Ad. |
| `swipe_up_percent` | FLOAT | Part des impressions ayant abouti à un swipe-up. |
| `swipes` | INTEGER | Nombre de swipe-ups. |
| `total_installs` | INTEGER | Total des installations d'application. |
| `video_views` | INTEGER | Impressions avec au moins 2 secondes de visionnage consécutif, ou un swipe-up sur le Top Snap. |
| `video_views_15s` | INTEGER | Impressions avec au moins 15 secondes de visionnage (ou 97 % de complétion si la vidéo est plus courte), ou un swipe-up. |
| `view_completion` | INTEGER | Vues de vidéo jusqu'à la fin. |
| `view_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes (abandonné par Snap au profit de screen_time_millis). |

</details>

### Ad Squad Geo Country Daily Report

Rapport quotidien de performance publicitaire au niveau de l'ad squad, ventilé par pays. Analyser la performance publicitaire au niveau des ad squads, par pays.

Table: `ad_squad_geo_country_daily_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_squad_id` (clé) | STRING | ID de l'ad squad auquel se rapportent les statistiques. |
| `date` (clé) | DATE | Jour auquel appartiennent les statistiques (granularité quotidienne). |
| `country` | STRING | Code pays ISO selon lequel les métriques sont ventilées. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Installations d'application Android. |
| `impressions` | INTEGER | Nombre d'impressions. |
| `ios_installs` | INTEGER | Installations de l'application iOS. |
| `quartile_1` | INTEGER | Vues de vidéo jusqu'à 25 %. |
| `quartile_2` | INTEGER | Vues de vidéo jusqu'à 50 %. |
| `quartile_3` | INTEGER | Vues de vidéo jusqu'à 75 %. |
| `screen_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes. |
| `spend` | INTEGER | Montant dépensé, en micro-unités de devise (1 000 000 = 1 unité de la devise du compte publicitaire). |
| `story_completes` | INTEGER | Vues jusqu'au dernier Snap d'une Story Ad. |
| `story_opens` | INTEGER | Taps sur la vignette de l'annonce pour voir une Story Ad. |
| `swipe_up_percent` | FLOAT | Part des impressions ayant abouti à un swipe-up. |
| `swipes` | INTEGER | Nombre de swipe-ups. |
| `total_installs` | INTEGER | Total des installations d'application. |
| `video_views` | INTEGER | Impressions avec au moins 2 secondes de visionnage consécutif, ou un swipe-up sur le Top Snap. |
| `video_views_15s` | INTEGER | Impressions avec au moins 15 secondes de visionnage (ou 97 % de complétion si la vidéo est plus courte), ou un swipe-up. |
| `view_completion` | INTEGER | Vues de vidéo jusqu'à la fin. |
| `view_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes (abandonné par Snap au profit de screen_time_millis). |

</details>

### Ad Squad Geo DMA Daily Report

Rapport quotidien de performance publicitaire au niveau de l'ad squad, ventilé par DMA (designated market area). Analyser la performance publicitaire au niveau des ad squads, par zone de marché désignée (DMA).

Table: `ad_squad_geo_dma_daily_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_squad_id` (clé) | STRING | ID de l'ad squad auquel se rapportent les statistiques. |
| `date` (clé) | DATE | Jour auquel appartiennent les statistiques (granularité quotidienne). |
| `dma` | STRING | DMA (designated market area) selon laquelle les métriques sont ventilées. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Installations d'application Android. |
| `impressions` | INTEGER | Nombre d'impressions. |
| `ios_installs` | INTEGER | Installations de l'application iOS. |
| `quartile_1` | INTEGER | Vues de vidéo jusqu'à 25 %. |
| `quartile_2` | INTEGER | Vues de vidéo jusqu'à 50 %. |
| `quartile_3` | INTEGER | Vues de vidéo jusqu'à 75 %. |
| `screen_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes. |
| `spend` | INTEGER | Montant dépensé, en micro-unités de devise (1 000 000 = 1 unité de la devise du compte publicitaire). |
| `story_completes` | INTEGER | Vues jusqu'au dernier Snap d'une Story Ad. |
| `story_opens` | INTEGER | Taps sur la vignette de l'annonce pour voir une Story Ad. |
| `swipe_up_percent` | FLOAT | Part des impressions ayant abouti à un swipe-up. |
| `swipes` | INTEGER | Nombre de swipe-ups. |
| `total_installs` | INTEGER | Total des installations d'application. |
| `video_views` | INTEGER | Impressions avec au moins 2 secondes de visionnage consécutif, ou un swipe-up sur le Top Snap. |
| `video_views_15s` | INTEGER | Impressions avec au moins 15 secondes de visionnage (ou 97 % de complétion si la vidéo est plus courte), ou un swipe-up. |
| `view_completion` | INTEGER | Vues de vidéo jusqu'à la fin. |
| `view_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes (abandonné par Snap au profit de screen_time_millis). |

</details>

### Ad Squad Geo Region Daily Report

Rapport quotidien de performance publicitaire au niveau de l'ad squad, ventilé par région. Analyser la performance publicitaire au niveau des ad squads, par région.

Table: `ad_squad_geo_region_daily_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_squad_id` (clé) | STRING | ID de l'ad squad auquel se rapportent les statistiques. |
| `date` (clé) | DATE | Jour auquel appartiennent les statistiques (granularité quotidienne). |
| `region` | STRING | Région selon laquelle les métriques sont ventilées. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Installations d'application Android. |
| `impressions` | INTEGER | Nombre d'impressions. |
| `ios_installs` | INTEGER | Installations de l'application iOS. |
| `quartile_1` | INTEGER | Vues de vidéo jusqu'à 25 %. |
| `quartile_2` | INTEGER | Vues de vidéo jusqu'à 50 %. |
| `quartile_3` | INTEGER | Vues de vidéo jusqu'à 75 %. |
| `screen_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes. |
| `spend` | INTEGER | Montant dépensé, en micro-unités de devise (1 000 000 = 1 unité de la devise du compte publicitaire). |
| `story_completes` | INTEGER | Vues jusqu'au dernier Snap d'une Story Ad. |
| `story_opens` | INTEGER | Taps sur la vignette de l'annonce pour voir une Story Ad. |
| `swipe_up_percent` | FLOAT | Part des impressions ayant abouti à un swipe-up. |
| `swipes` | INTEGER | Nombre de swipe-ups. |
| `total_installs` | INTEGER | Total des installations d'application. |
| `video_views` | INTEGER | Impressions avec au moins 2 secondes de visionnage consécutif, ou un swipe-up sur le Top Snap. |
| `video_views_15s` | INTEGER | Impressions avec au moins 15 secondes de visionnage (ou 97 % de complétion si la vidéo est plus courte), ou un swipe-up. |
| `view_completion` | INTEGER | Vues de vidéo jusqu'à la fin. |
| `view_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes (abandonné par Snap au profit de screen_time_millis). |

</details>

### Campaign Daily Report

Rapport quotidien de performance publicitaire au niveau de la campagne. Analyser la performance publicitaire quotidienne au niveau des campagnes.

Table: `campaign_daily_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING | ID de la campagne à laquelle se rapportent les statistiques. |
| `date` (clé) | DATE | Jour auquel appartiennent les statistiques (granularité quotidienne). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Installations d'application Android. |
| `avg_screen_time_millis` | FLOAT | Temps moyen passé sur la Top Snap sur l'ensemble des impressions, en millisecondes. |
| `avg_view_time_millis` | FLOAT | Temps de visionnage moyen de la Top Snap par utilisateur touché, en millisecondes (déprécié par Snap au profit de avg_screen_time_millis). |
| `impressions` | INTEGER | Nombre d'impressions. |
| `ios_installs` | INTEGER | Installations de l'application iOS. |
| `quartile_1` | INTEGER | Vues de vidéo jusqu'à 25 %. |
| `quartile_2` | INTEGER | Vues de vidéo jusqu'à 50 %. |
| `quartile_3` | INTEGER | Vues de vidéo jusqu'à 75 %. |
| `screen_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes. |
| `spend` | INTEGER | Montant dépensé, en micro-unités de devise (1 000 000 = 1 unité de la devise du compte publicitaire). |
| `story_completes` | INTEGER | Vues jusqu'au dernier Snap d'une Story Ad. |
| `story_opens` | INTEGER | Taps sur la vignette de l'annonce pour voir une Story Ad. |
| `swipe_up_percent` | FLOAT | Part des impressions ayant abouti à un swipe-up. |
| `swipes` | INTEGER | Nombre de swipe-ups. |
| `total_installs` | INTEGER | Total des installations d'application. |
| `video_views` | INTEGER | Impressions avec au moins 2 secondes de visionnage consécutif, ou un swipe-up sur le Top Snap. |
| `video_views_15s` | INTEGER | Impressions avec au moins 15 secondes de visionnage (ou 97 % de complétion si la vidéo est plus courte), ou un swipe-up. |
| `view_completion` | INTEGER | Vues de vidéo jusqu'à la fin. |
| `view_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes (abandonné par Snap au profit de screen_time_millis). |

</details>

### Campaign Demographic Daily Report

Rapport quotidien de performance publicitaire au niveau de la campagne, ventilé par données démographiques (âge, sexe). Analyser la performance publicitaire au niveau des campagnes, par segment démographique (âge, sexe).

Table: `campaign_demographic_daily_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING | ID de la campagne à laquelle se rapportent les statistiques. |
| `date` (clé) | DATE | Jour auquel appartiennent les statistiques (granularité quotidienne). |
| `gender` | STRING | Genre selon lequel les métriques sont ventilées. |
| `age_bucket` | STRING | Tranche d'âge selon laquelle les métriques sont ventilées. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Installations d'application Android. |
| `impressions` | INTEGER | Nombre d'impressions. |
| `ios_installs` | INTEGER | Installations de l'application iOS. |
| `quartile_1` | INTEGER | Vues de vidéo jusqu'à 25 %. |
| `quartile_2` | INTEGER | Vues de vidéo jusqu'à 50 %. |
| `quartile_3` | INTEGER | Vues de vidéo jusqu'à 75 %. |
| `screen_time_millis` | INTEGER | Temps total passé sur la Snap Ad principale, en millisecondes. |
| `spend` | INTEGER | Montant dépensé, en micro-unités de devise (1 000 000 = 1 unité de la devise du compte publicitaire). |
| `story_completes` | INTEGER | Vues jusqu'au dernier Snap d'une Story Ad. |
| `story_opens` | INTEGER | Taps sur la vignette de l'annonce pour voir une Story Ad. |
| `swipe_up_percent` | FLOAT | Part des impressions ayant abouti à un swipe-up. |
| `swipes` | INTEGER | Nombre de swipe-ups. |
| `total_installs` | INTEGER | Total des installations d'application. |
| `video_views` | INTEGER | Impressions avec au moins 2 secondes de visionnage consécutif, ou un swipe-up sur le Top Snap. |
| `video_views_15s` | INTEGER | Impressions avec au moins 15 secondes de visionnage (ou 97 % de complétion si la vidéo est plus courte), ou un swipe-up. |
| `view_completion` | INTEGER | Vues de vidéo jusqu'à la fin. |
| `view_time_millis` | INTEGER | Temps total passé sur la Snap Ad principale, en millisecondes (abandonné par Snap au profit de screen_time_millis). |

</details>

### Campaign Device Make Daily Report

Rapport quotidien de performance publicitaire au niveau de la campagne, ventilé par marque de l'appareil. Analyser la performance publicitaire au niveau des campagnes, par fabricant d'appareil.

Table: `campaign_device_make_daily_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING | ID de la campagne à laquelle se rapportent les statistiques. |
| `date` (clé) | DATE | Jour auquel appartiennent les statistiques (granularité quotidienne). |
| `make` | STRING | Marque d'appareil selon laquelle les métriques sont ventilées. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Installations d'application Android. |
| `impressions` | INTEGER | Nombre d'impressions. |
| `ios_installs` | INTEGER | Installations de l'application iOS. |
| `quartile_1` | INTEGER | Vues de vidéo jusqu'à 25 %. |
| `quartile_2` | INTEGER | Vues de vidéo jusqu'à 50 %. |
| `quartile_3` | INTEGER | Vues de vidéo jusqu'à 75 %. |
| `screen_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes. |
| `spend` | INTEGER | Montant dépensé, en micro-unités de devise (1 000 000 = 1 unité de la devise du compte publicitaire). |
| `story_completes` | INTEGER | Vues jusqu'au dernier Snap d'une Story Ad. |
| `story_opens` | INTEGER | Taps sur la vignette de l'annonce pour voir une Story Ad. |
| `swipe_up_percent` | FLOAT | Part des impressions ayant abouti à un swipe-up. |
| `swipes` | INTEGER | Nombre de swipe-ups. |
| `total_installs` | INTEGER | Total des installations d'application. |
| `video_views` | INTEGER | Impressions avec au moins 2 secondes de visionnage consécutif, ou un swipe-up sur le Top Snap. |
| `video_views_15s` | INTEGER | Impressions avec au moins 15 secondes de visionnage (ou 97 % de complétion si la vidéo est plus courte), ou un swipe-up. |
| `view_completion` | INTEGER | Vues de vidéo jusqu'à la fin. |
| `view_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes (abandonné par Snap au profit de screen_time_millis). |

</details>

### Campaign Device OS Daily Report

Rapport quotidien de performance publicitaire au niveau de la campagne, ventilé par OS de l'appareil. Analyser la performance publicitaire au niveau des campagnes, par système d'exploitation.

Table: `campaign_device_os_daily_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING | ID de la campagne à laquelle se rapportent les statistiques. |
| `date` (clé) | DATE | Jour auquel appartiennent les statistiques (granularité quotidienne). |
| `operating_system` | STRING | Système d'exploitation de l'appareil selon lequel les métriques sont ventilées. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Installations d'application Android. |
| `impressions` | INTEGER | Nombre d'impressions. |
| `ios_installs` | INTEGER | Installations de l'application iOS. |
| `quartile_1` | INTEGER | Vues de vidéo jusqu'à 25 %. |
| `quartile_2` | INTEGER | Vues de vidéo jusqu'à 50 %. |
| `quartile_3` | INTEGER | Vues de vidéo jusqu'à 75 %. |
| `screen_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes. |
| `spend` | INTEGER | Montant dépensé, en micro-unités de devise (1 000 000 = 1 unité de la devise du compte publicitaire). |
| `story_completes` | INTEGER | Vues jusqu'au dernier Snap d'une Story Ad. |
| `story_opens` | INTEGER | Taps sur la vignette de l'annonce pour voir une Story Ad. |
| `swipe_up_percent` | FLOAT | Part des impressions ayant abouti à un swipe-up. |
| `swipes` | INTEGER | Nombre de swipe-ups. |
| `total_installs` | INTEGER | Total des installations d'application. |
| `video_views` | INTEGER | Impressions avec au moins 2 secondes de visionnage consécutif, ou un swipe-up sur le Top Snap. |
| `video_views_15s` | INTEGER | Impressions avec au moins 15 secondes de visionnage (ou 97 % de complétion si la vidéo est plus courte), ou un swipe-up. |
| `view_completion` | INTEGER | Vues de vidéo jusqu'à la fin. |
| `view_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes (abandonné par Snap au profit de screen_time_millis). |

</details>

### Campaign Geo Country Daily Report

Rapport quotidien de performance publicitaire au niveau de la campagne, ventilé par pays. Analyser la performance publicitaire au niveau des campagnes, par pays.

Table: `campaign_geo_country_daily_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING | ID de la campagne à laquelle se rapportent les statistiques. |
| `date` (clé) | DATE | Jour auquel appartiennent les statistiques (granularité quotidienne). |
| `country` | STRING | Code pays ISO selon lequel les métriques sont ventilées. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Installations d'application Android. |
| `impressions` | INTEGER | Nombre d'impressions. |
| `ios_installs` | INTEGER | Installations de l'application iOS. |
| `quartile_1` | INTEGER | Vues de vidéo jusqu'à 25 %. |
| `quartile_2` | INTEGER | Vues de vidéo jusqu'à 50 %. |
| `quartile_3` | INTEGER | Vues de vidéo jusqu'à 75 %. |
| `screen_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes. |
| `spend` | INTEGER | Montant dépensé, en micro-unités de devise (1 000 000 = 1 unité de la devise du compte publicitaire). |
| `story_completes` | INTEGER | Vues jusqu'au dernier Snap d'une Story Ad. |
| `story_opens` | INTEGER | Taps sur la vignette de l'annonce pour voir une Story Ad. |
| `swipe_up_percent` | FLOAT | Part des impressions ayant abouti à un swipe-up. |
| `swipes` | INTEGER | Nombre de swipe-ups. |
| `total_installs` | INTEGER | Total des installations d'application. |
| `video_views` | INTEGER | Impressions avec au moins 2 secondes de visionnage consécutif, ou un swipe-up sur le Top Snap. |
| `video_views_15s` | INTEGER | Impressions avec au moins 15 secondes de visionnage (ou 97 % de complétion si la vidéo est plus courte), ou un swipe-up. |
| `view_completion` | INTEGER | Vues de vidéo jusqu'à la fin. |
| `view_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes (abandonné par Snap au profit de screen_time_millis). |

</details>

### Campaign Geo DMA Daily Report

Rapport quotidien de performance publicitaire au niveau de la campagne, ventilé par DMA (designated market area). Analyser la performance publicitaire au niveau des campagnes, par zone de marché désignée (DMA).

Table: `campaign_geo_dma_daily_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING | ID de la campagne à laquelle se rapportent les statistiques. |
| `date` (clé) | DATE | Jour auquel appartiennent les statistiques (granularité quotidienne). |
| `dma` | STRING | DMA (designated market area) selon laquelle les métriques sont ventilées. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Installations d'application Android. |
| `impressions` | INTEGER | Nombre d'impressions. |
| `ios_installs` | INTEGER | Installations de l'application iOS. |
| `quartile_1` | INTEGER | Vues de vidéo jusqu'à 25 %. |
| `quartile_2` | INTEGER | Vues de vidéo jusqu'à 50 %. |
| `quartile_3` | INTEGER | Vues de vidéo jusqu'à 75 %. |
| `screen_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes. |
| `spend` | INTEGER | Montant dépensé, en micro-unités de devise (1 000 000 = 1 unité de la devise du compte publicitaire). |
| `story_completes` | INTEGER | Vues jusqu'au dernier Snap d'une Story Ad. |
| `story_opens` | INTEGER | Taps sur la vignette de l'annonce pour voir une Story Ad. |
| `swipe_up_percent` | FLOAT | Part des impressions ayant abouti à un swipe-up. |
| `swipes` | INTEGER | Nombre de swipe-ups. |
| `total_installs` | INTEGER | Total des installations d'application. |
| `video_views` | INTEGER | Impressions avec au moins 2 secondes de visionnage consécutif, ou un swipe-up sur le Top Snap. |
| `video_views_15s` | INTEGER | Impressions avec au moins 15 secondes de visionnage (ou 97 % de complétion si la vidéo est plus courte), ou un swipe-up. |
| `view_completion` | INTEGER | Vues de vidéo jusqu'à la fin. |
| `view_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes (abandonné par Snap au profit de screen_time_millis). |

</details>

### Campaign Geo Region Daily Report

Rapport quotidien de performance publicitaire au niveau de la campagne, ventilé par région. Analyser la performance publicitaire au niveau des campagnes, par région.

Table: `campaign_geo_region_daily_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING | ID de la campagne à laquelle se rapportent les statistiques. |
| `date` (clé) | DATE | Jour auquel appartiennent les statistiques (granularité quotidienne). |
| `region` | STRING | Région selon laquelle les métriques sont ventilées. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Installations d'application Android. |
| `impressions` | INTEGER | Nombre d'impressions. |
| `ios_installs` | INTEGER | Installations de l'application iOS. |
| `quartile_1` | INTEGER | Vues de vidéo jusqu'à 25 %. |
| `quartile_2` | INTEGER | Vues de vidéo jusqu'à 50 %. |
| `quartile_3` | INTEGER | Vues de vidéo jusqu'à 75 %. |
| `screen_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes. |
| `spend` | INTEGER | Montant dépensé, en micro-unités de devise (1 000 000 = 1 unité de la devise du compte publicitaire). |
| `story_completes` | INTEGER | Vues jusqu'au dernier Snap d'une Story Ad. |
| `story_opens` | INTEGER | Taps sur la vignette de l'annonce pour voir une Story Ad. |
| `swipe_up_percent` | FLOAT | Part des impressions ayant abouti à un swipe-up. |
| `swipes` | INTEGER | Nombre de swipe-ups. |
| `total_installs` | INTEGER | Total des installations d'application. |
| `video_views` | INTEGER | Impressions avec au moins 2 secondes de visionnage consécutif, ou un swipe-up sur le Top Snap. |
| `video_views_15s` | INTEGER | Impressions avec au moins 15 secondes de visionnage (ou 97 % de complétion si la vidéo est plus courte), ou un swipe-up. |
| `view_completion` | INTEGER | Vues de vidéo jusqu'à la fin. |
| `view_time_millis` | FLOAT | Temps total passé sur la Snap Ad principale, en millisecondes (abandonné par Snap au profit de screen_time_millis). |

</details>

<!-- End of the pre-built reports -->
