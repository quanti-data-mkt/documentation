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

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 5 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Ad Groups

Entités groupes d'annonces.

Table: `ad_group_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_group_id` (clé) | INTEGER | Identifiant unique du groupe d'annonces. |
| `advertised_product_category_ids` | STRING | Tableau JSON des ID de catégories de produits annoncés. |
| `advertiser_id` (clé) | STRING | Identifiant unique de l'annonceur. |
| `bid` | STRING | Objet JSON contenant les paramètres d'enchère. |
| `budget_amount` | STRING | Montant du budget du groupe d'annonces. |
| `budget_caps` | STRING | Tableau JSON des plafonds de budget. |
| `campaign_id` (clé) | INTEGER | Identifiant unique de la campagne parente. |
| `comments` | STRING | Commentaires sur le groupe d'annonces. |
| `creation_date_time` | STRING | Date et heure de création du groupe d'annonces. |
| `creative_rotation_type` | STRING | Type de rotation des créations. |
| `delivery_status` | STRING | Statut de diffusion du groupe d'annonces. |
| `digital_out_of_home_product_locations` | STRING | Tableau JSON des emplacements produits en affichage numérique extérieur (DOOH). |
| `end_date_time` | STRING | Date et heure de fin du groupe d'annonces. |
| `fees` | STRING | Tableau JSON des paramètres de frais. |
| `frequencies` | STRING | Tableau JSON des paramètres de répétition. |
| `inventory_type` | STRING | Type d'inventaire du groupe d'annonces. |
| `last_updated_date_time` (clé) | STRING | Date et heure de la dernière mise à jour. |
| `name` | STRING | Nom du groupe d'annonces. |
| `optimization_automate_budget_allocation` | STRING | Indique si la répartition du budget est automatisée. |
| `optimization_bid_strategy` | STRING | Stratégie d'optimisation des enchères. |
| `optimization_daily_min_spend_amount` | STRING | Montant minimum de dépenses quotidiennes. |
| `optimization_pacing_catch_up_boost_percentage` | STRING | Pourcentage de boost de rattrapage pour le rythme de dépense. |
| `optimization_pacing_delivery_profile` | STRING | Profil de diffusion pour le rythme. |
| `purchase_order_number` | STRING | Numéro du bon de commande. |
| `start_date_time` | STRING | Date et heure de début du groupe d'annonces. |
| `state` | STRING | État du groupe d'annonces. |
| `targeting_settings_amazon_viewability_include_unmeasurable_impressions` | STRING | Indique s'il faut inclure les impressions non mesurables. |
| `targeting_settings_amazon_viewability_viewability_tier` | STRING | Paramètre de palier de visibilité. |
| `targeting_settings_automated_targeting_tactic` | STRING | Tactique de ciblage automatisé. |
| `targeting_settings_default_audience_targeting_match_type` | STRING | Type de correspondance du ciblage d'audience par défaut. |
| `targeting_settings_enable_language_targeting` | STRING | Indique si le ciblage par langue est activé. |
| `targeting_settings_site_language` | STRING | Ciblage linguistique du site. |
| `targeting_settings_tactics_converters_exclusion_type` | STRING | Type d'exclusion des convertisseurs de la tactique. |
| `targeting_settings_targeted_pgdeal_id` | STRING | ID du deal programmatique garanti ciblé. |
| `targeting_settings_time_zone_type` | STRING | Type de fuseau horaire pour le ciblage. |
| `targeting_settings_user_location_signal` | STRING | Paramètre du signal de localisation de l'utilisateur. |
| `targeting_settings_video_completion_tier` | STRING | Paramètre de palier de lecture complète de la vidéo. |

</details>

### Advertisers

Entités annonceurs.

Table: `advertiser_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `advertiser_id` (clé) | STRING | Identifiant unique de l'annonceur. |
| `name` | STRING | Nom de l'annonceur. |
| `currency` | STRING | Code de la devise de l'annonceur. |
| `url` | STRING | URL de l'annonceur. |
| `country` | STRING | Pays. |
| `timezone` | STRING | Fuseau horaire de l'annonceur. |

</details>

### Campaigns

Entités campagnes.

Table: `campaign_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `advertiser_id` (clé) | STRING | Identifiant unique de l'annonceur. |
| `campaign_id` (clé) | INTEGER | Identifiant unique de la campagne. |
| `name` | STRING | Nom de la campagne. |
| `comments` | STRING | Commentaires sur la campagne. |
| `country` | STRING | Pays de la campagne. |
| `purchase_order_number` | STRING | Numéro du bon de commande. |
| `skan_app_id` | STRING | Identifiant d'application SKAdNetwork. |
| `targets_amazon_deal` | STRING | Indique si la campagne cible les offres Amazon. |
| `start_date_time` | STRING | Date et heure de début de la campagne. |
| `end_date_time` | STRING | Date et heure de fin de la campagne. |
| `creation_date_time` | STRING | Date et heure de création de la campagne. |
| `last_updated_date_time` (clé) | STRING | Date et heure de la dernière mise à jour. |
| `state` | STRING | État de la campagne. |
| `delivery_status` | STRING | Statut de diffusion de la campagne. |
| `fees_agency_fee_percentage` | STRING | Pourcentage des frais d'agence. |
| `optimization_automate_bid_allocation` | STRING | Indique si la répartition des enchères est automatisée. |
| `optimization_automate_budget_allocation` | STRING | Indique si la répartition du budget est automatisée. |
| `optimization_bid_strategy` | STRING | Stratégie d'optimisation des enchères. |
| `optimization_flight_budget_rollover_setting_rollover_strategy` | STRING | Stratégie de report du budget de la période de diffusion. |
| `optimization_goal_setting_currency_code` | STRING | Code de la devise de l'objectif d'optimisation. |
| `optimization_goal_setting_goal` | STRING | Objectif d'optimisation. |
| `optimization_goal_setting_kpi` | STRING | KPI de l'objectif d'optimisation. |
| `optimization_goal_setting_target_kpi` | STRING | Valeur cible du KPI. |
| `budget_caps` | STRING | Tableau des plafonds de budget, sérialisé en chaîne JSON. |
| `flights` | STRING | Tableau des périodes de diffusion de la campagne, sérialisé en chaîne JSON. |
| `frequencies` | STRING | Tableau des paramètres de répétition, sérialisé en chaîne JSON. |
| `primary_inventory_types` | STRING | Tableau des types d'inventaire principaux, sérialisé en chaîne JSON. |

</details>

### Creatives

Éléments et spécifications de la création.

Table: `creative_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_group_id` | INTEGER | ID numérique unique du groupe d'annonces. |
| `ad_verification_status` | STRING | Statut de vérification de l'annonce. |
| `profile_id` (clé) | STRING | Identifiant unique du profil DSP. |
| `advertiser_id` (clé) | STRING | Identifiant unique de l'annonceur. |
| `approval_date_time` | STRING | Date et heure d'approbation de la création. |
| `audio_file_url` | STRING | URL du fichier audio. |
| `campaign_id` | INTEGER | Identifiant unique de la campagne parente. |
| `click_through_url` | STRING | URL de destination du clic. |
| `comments` | STRING | Commentaires sur la création. |
| `creation_date_time` | STRING | Date et heure de création de la création. |
| `creative_id` (clé) | STRING | Identifiant unique de la création. |
| `creative_type` | STRING | Type de création (image, vidéo, audio, etc.). |
| `duration` | STRING | Durée de la création. |
| `file_url` | STRING | URL du fichier de la création. |
| `height` | STRING | Hauteur de la création en pixels. |
| `impression_trackers` | STRING | Tableau JSON des URL de trackers d'impressions. |
| `landing_page_url` | STRING | URL de la page de destination. |
| `last_updated_date_time` (clé) | STRING | Date et heure de la dernière mise à jour. |
| `moderation_status` | STRING | Statut de modération de la création. |
| `name` | STRING | Nom de la création. |
| `rejection_reasons` | STRING | Tableau JSON des motifs de rejet. |
| `serving_status` | STRING | Statut de diffusion de la création. |
| `state` | STRING | État de la création. |
| `third_party_trackers` | STRING | Tableau JSON des URL de trackers tiers. |
| `vast_tag_url` | STRING | URL du tag VAST des annonces vidéo. |
| `video_file_url` | STRING | URL du fichier vidéo. |
| `width` | STRING | Largeur de la création en pixels. |

</details>

## Tables de faits

### Campaign Stats

Les rapports de campagne contiennent les données de performance ventilées au niveau des campagnes.

Table: `campaign_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport. |
| `advertiser_id` (clé) | STRING | Identifiant unique de l'annonceur. |
| `advertiser_name` | STRING | Nom de l'annonceur. |
| `advertiser_country` | STRING | Pays de l'annonceur. |
| `advertiser_timezone` | STRING | Fuseau horaire de l'annonceur. |
| `order_id` (clé) | STRING | Identifiant unique de l'ordre (campagne). |
| `order_name` | STRING | Nom de l'order (campagne). |
| `order_currency` | STRING | Devise de la commande. |
| `order_budget` | FLOAT | Budget de l'ordre d'insertion. |
| `order_start_date` | DATE | Date de début de la commande. |
| `order_end_date` | DATE | Date de fin de la commande. |
| `creative_id` (clé) | STRING | Identifiant unique de la création. |
| `creative_name` | STRING | Nom de la création. |
| `creative_type` | STRING | Type de création. |
| `creative_size` | STRING | Taille de la création. |
| `marketplace` | STRING | Marketplace Amazon. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions. |
| `clicks` | INTEGER | Nombre de clics. |
| `click_through_rate` | FLOAT | Taux de clic. |
| `total_cost` | FLOAT | Coût total (dépenses). |
| `e_cpm` | FLOAT | Coût effectif pour mille impressions. |
| `e_cpc` | FLOAT | Coût effectif par clic. |
| `purchases` | INTEGER | Nombre total d'achats. |
| `purchases_clicks` | INTEGER | Nombre d'achats attribués aux clics. |
| `purchases_views` | INTEGER | Nombre d'achats attribués aux vues. |
| `purchase_rate` | FLOAT | Taux d'achat. |
| `sales` | FLOAT | Montant total des ventes. |
| `units_sold` | INTEGER | Nombre total d'unités vendues. |
| `e_cpp` | FLOAT | Coût effectif par achat. |
| `roas` | FLOAT | Retour sur dépenses publicitaires. |
| `detail_page_views` | INTEGER | Nombre de vues de pages produit. |
| `add_to_cart` | INTEGER | Nombre d'ajouts au panier. |
| `add_to_cart_rate` | FLOAT | Taux d'ajout au panier. |
| `new_to_brand_purchases` | INTEGER | Nombre d'achats par de nouveaux clients de la marque. |
| `new_to_brand_purchases_clicks` | INTEGER | Achats new-to-brand attribués aux clics. |
| `new_to_brand_purchases_percentage` | FLOAT | Pourcentage d'achats réalisés par de nouveaux clients de la marque. |
| `new_to_brand_product_sales` | FLOAT | Ventes issues d'achats par de nouveaux clients de la marque. |
| `new_to_brand_roas` | FLOAT | ROAS des achats par de nouveaux clients de la marque. |
| `new_to_brand_units_sold` | INTEGER | Unités vendues à de nouveaux clients de la marque. |
| `video_ad_start` | INTEGER | Nombre de démarrages de l'annonce vidéo. |
| `video_ad_complete` | INTEGER | Nombre de lectures complètes de l'annonce vidéo. |
| `video_ad_completion_rate` | FLOAT | Taux de lecture complète des annonces vidéo. |
| `video_ad_first_quartile` | INTEGER | Nombre de vues de l'annonce vidéo jusqu'au premier quartile. |
| `video_ad_midpoint` | INTEGER | Nombre de vues de l'annonce vidéo jusqu'à la moitié. |
| `video_ad_third_quartile` | INTEGER | Nombre de vues de l'annonce vidéo jusqu'au troisième quartile. |
| `reach` | INTEGER | Utilisateurs uniques touchés. |
| `frequency_average` | FLOAT | Répétition moyenne par utilisateur. |
| `viewable_impressions` | INTEGER | Nombre d'impressions visibles. |
| `viewability_rate` | FLOAT | Taux de visibilité. |
| `supply_cost` | FLOAT | Coût d'approvisionnement. |
| `amazon_dsp_console_fee` | FLOAT | Frais de console Amazon DSP. |
| `amazon_dsp_audience_fee` | FLOAT | Frais d'audience Amazon DSP. |
| `agency_fee` | FLOAT | Frais d'agence. |
| `three_p_fees` | FLOAT | Frais tiers. |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Limite de l'historique** : l'API Amazon DSP fournit au maximum **90 jours** d'historique.
* **Fenêtre de rattrapage (lookback window)** : la fenêtre de rattrapage par défaut est de **5 jours**, pour tenir compte des délais de traitement de l'attribution par Amazon.
* **Statut bêta** : ce connecteur est en bêta, certaines fonctionnalités ou certains champs de rapport peuvent évoluer.
