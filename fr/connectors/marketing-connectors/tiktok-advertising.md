---
description: 'Connectez Tiktok à QUANTI: en suivant notre guide de configuration.'
---

# Tiktok

<a href="https://dbdiagram.io/e/683722b0c07db17e778d3253/683722bdc07db17e778d3643" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## <mark style="background-color:blue;">Prérequis</mark>

Pour connecter Tiktok à QUANTI:, vous devez avoir accès à un compte [Tiktok](https://ads.tiktok.com/).

***

## <mark style="background-color:blue;">Instructions de configuration</mark>

1. Connectez votre compte Tiktok pour autoriser QUANTI: à accéder à vos données
2. Connector information
   1. Connector Name : nommez votre connecteur. Ce nom doit être unique.
   2. Dataset ID : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
3. Sélectionnez les comptes à synchroniser.
4. Select queries : vous pouvez sélectionner les requêtes prédéfinies que vous souhaitez synchroniser.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 7 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Ad Group History

Informations d'attributs au niveau des groupes d'annonces.

Table: `adgroup_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `adgroup_id` (clé) | INTEGER | ID du groupe d'annonces. |
| `adgroup_app_profile_page_state` | STRING | Indique si le groupe d'annonces utilise la page de profil de l'application : INVALID, UNSET, ON ou OFF. |
| `adgroup_name` | STRING | Nom du groupe d'annonces. |
| `advertiser_id` | INTEGER | ID de l'annonceur (compte publicitaire). |
| `age_groups` | STRING | Tranches d'âge ciblées. |
| `app_download_url` | STRING | Lien de téléchargement de l'application. |
| `app_id` | INTEGER | ID de l'application promue. |
| `app_type` | STRING | Type de l'application promue : APP_ANDROID ou APP_IOS. |
| `attribution_event_count` | STRING | Mode de comptage des conversions par personne : UNSET, EVERY (chaque événement) ou ONCE. |
| `audience_type` | STRING | Type d'audience de retargeting d'application. |
| `bid_display_mode` | STRING | Mode de calcul et de mesure du coût par vue. |
| `bid_price` | FLOAT | Prix d'enchère : coût moyen cible par résultat (enchère Cost Cap). |
| `bid_type` | STRING | Stratégie d'enchères du groupe d'annonces. |
| `billing_event` | STRING | Événement de facturation du groupe d'annonces. |
| `brand_safety_partner` | STRING | Partenaire tiers de brand safety, lorsque brand_safety_type vaut THIRD_PARTY. |
| `brand_safety_type` | STRING | Type de brand safety (par ex. NO_BRAND_SAFETY, EXPANDED_INVENTORY, THIRD_PARTY). |
| `budget` | FLOAT | Budget du groupe d'annonces (0 quand Campaign Budget Optimization est activé). |
| `budget_mode` | STRING | Mode de budget du groupe d'annonces (BUDGET_MODE_INFINITE quand Campaign Budget Optimization est activé). |
| `campaign_id` | INTEGER | ID de la campagne à laquelle appartient le groupe d'annonces. |
| `click_attribution_window` | STRING | Fenêtre d'attribution après clic : OFF, ONE_DAY, SEVEN_DAYS, FOURTEEN_DAYS, etc. |
| `comment_disabled` | BOOLEAN | Indique si les commentaires sont désactivés sur les annonces du groupe d'annonces. |
| `conversion_bid_price` | FLOAT | Coût cible par conversion pour l'oCPM. |
| `cpm` | FLOAT | CPM estimé après remise sur le budget (annonces TopView uniquement). |
| `cpv_video_duration` | STRING | Durée de lecture vidéo optimisée : SIX_SECONDS ou TWO_SECONDS. |
| `create_time` | TIMESTAMP | Date de création du groupe d'annonces. |
| `creative_material_mode` | STRING | Stratégie de diffusion de la création : CUSTOM, DYNAMIC ou SMART_CREATIVE. |
| `dayparting` | STRING | Calendrier de diffusion sur 48 x 7 caractères, un par créneau de 30 minutes du lundi au dimanche (1 = diffusion). |
| `deep_bid_type` | STRING | Stratégie d'enchères pour les événements in-app. |
| `deep_cpa_bid` | FLOAT | Prix d'enchère pour la stratégie d'enchères sur événement in-app. |
| `discount_amount` | FLOAT | Montant fixe de la remise sur le budget (annonces TopView, remise BY_AMOUNT). |
| `discount_percentage` | FLOAT | Pourcentage de remise appliqué au budget (annonces TopView, remise BY_PERCENTAGE). |
| `discount_type` | STRING | Type de remise sur le budget (annonces TopView) : NO_DISCOUNT, BY_PERCENTAGE ou BY_AMOUNT. |
| `engaged_view_attribution_window` | STRING | Fenêtre d'attribution des vues engagées (après au moins 6 secondes de visionnage). |
| `feed_type` | STRING | Type de fil : STANDARD_FEED ou TOP_FEED. |
| `frequency` | INTEGER | Nombre de fois qu'une annonce peut être diffusée, utilisé avec frequency_schedule (annonces Reach). |
| `frequency_schedule` | INTEGER | Nombre de jours sur lesquels s'applique la répétition (annonces Reach). |
| `gender` | STRING | Genre ciblé : GENDER_FEMALE, GENDER_MALE ou GENDER_UNLIMITED. |
| `identity_authorized_bc_id` | STRING | ID du Business Center auquel l'identité est associée (lorsque identity_type vaut BC_AUTH_TT). |
| `identity_id` | STRING | ID de l'identité (Shopping ads). |
| `identity_type` | STRING | Type d'identité (Shopping ads) : AUTH_CODE, TT_USER ou BC_AUTH_TT. |
| `inventory_filter_enabled` | BOOLEAN | Indique si le filtrage de l'inventaire (masquage des vidéos à risque) est activé, emplacement TikTok uniquement. |
| `is_hfss` | BOOLEAN | Indique si le produit ou la marque promu est HFSS (High Fat, Salt, Sugar : riche en graisses, sel, sucre). |
| `is_new_structure` | BOOLEAN | Indique si la campagne utilise la nouvelle structure. |
| `is_smart_performance_campaign` | BOOLEAN | Indique si la campagne est une ancienne Smart+ Campaign. |
| `keywords` | STRING |  |
| `languages` | STRING | Codes des langues ciblées. |
| `min_android_version` | STRING | Version Android minimale ciblée. |
| `min_ios_version` | STRING | Version iOS minimale ciblée. |
| `network_types` | STRING | Types de réseau (connexion) ciblés. |
| `next_day_retention` | FLOAT | Taux de rétention visé au lendemain (jour 2), entre 0 et 1, calculé à partir des enchères : conversion_bid_price / deep_cpa_bid. Renseigné uniquement pour l'emplacement Pangle. |
| `operating_systems` | STRING | Système d'exploitation de l'appareil ciblé : ANDROID ou IOS. |
| `operation_status` | STRING | Statut de fonctionnement : ENABLE (activé), DISABLE (désactivé) ou FROZEN (terminé, ne peut pas être activé). |
| `optimization_event` | STRING | Événement de conversion pour lequel le groupe d'annonces est optimisé. |
| `optimization_goal` | STRING | Objectif d'optimisation du groupe d'annonces. |
| `pacing` | STRING | Rythme de dépense du budget : PACING_MODE_SMOOTH (de façon régulière sur la programmation) ou PACING_MODE_FAST (le plus vite possible). |
| `package` | STRING |  |
| `pixel_id` | INTEGER | ID du pixel (pages de destination uniquement). |
| `placement_type` | STRING | Stratégie d'emplacement : PLACEMENT_TYPE_AUTOMATIC ou PLACEMENT_TYPE_NORMAL (emplacements choisis). |
| `placements` | STRING | Applications où les annonces sont diffusées. |
| `pre_discount_budget` | FLOAT | Budget avant remise (annonces TopView uniquement). |
| `pre_discount_cpm` | FLOAT | CPM estimé avant remise sur le budget (annonces TopView uniquement). |
| `predict_impression` | INTEGER | Nombre estimé d'impressions, en milliers (annonces TopView uniquement). |
| `product_source` | STRING | Source des produits des annonces Shopping : UNSET, CATALOG, STORE ou SHOWCASE. |
| `promotion_target_type` | STRING | Type de promotion pour l'objectif Lead Generation : INSTANT_PAGE ou EXTERNAL_WEBSITE. |
| `promotion_type` | STRING | Type de promotion (lieu d'optimisation). |
| `purchased_impression` | INTEGER | Impressions achetées (annonces Reach & Frequency uniquement). |
| `purchased_reach` | INTEGER | Couverture d'utilisateurs achetée (annonces Reach & Frequency uniquement). |
| `rf_estimated_cpr` | FLOAT | Coût estimé pour mille de couverture (annonces Reach & Frequency uniquement). |
| `rf_estimated_frequency` | FLOAT | Répétition d'affichage estimée (annonces Reach & Frequency uniquement). |
| `rf_purchased_type` | STRING | Mode de facturation des groupes d'annonces Reach & Frequency. |
| `roas_bid` | FLOAT | Objectif de ROAS pour Value Optimization. |
| `saved_audience_id` | STRING | ID de l'audience enregistrée. |
| `schedule_end_time` | TIMESTAMP | Heure de fin de diffusion de l'annonce (UTC). |
| `schedule_start_time` | TIMESTAMP | Heure de début de diffusion de l'annonce (UTC). |
| `schedule_type` | STRING | Type de programmation : SCHEDULE_START_END ou SCHEDULE_FROM_NOW. |
| `scheduled_budget` | FLOAT | Budget prévu pour le lendemain (0 s'il n'est pas défini). |
| `search_result_enabled` | BOOLEAN | Indique si les annonces sont aussi affichées dans les résultats de recherche TikTok. |
| `secondary_optimization_event` | STRING | Objectif secondaire quand optimization_goal vaut INSTALL ou VALUE. |
| `secondary_status` | STRING | Statut secondaire du groupe d'annonces (statut de diffusion). |
| `share_disabled` | BOOLEAN | Indique si le partage des annonces du groupe d'annonces vers des plateformes tierces est désactivé. |
| `shopping_ads_retargeting_custom_audience_relation` | STRING | Relation logique (OR/AND) entre l'audience de retargeting VSA et l'audience personnalisée. |
| `shopping_ads_retargeting_type` | STRING | Type de retargeting des annonces shopping (par ex. LAB1 : produit vu ou ajouté au panier sans achat). |
| `shopping_ads_type` | STRING | Type d'annonces Shopping : VIDEO, LIVE, PRODUCT_SHOPPING_ADS ou CATALOG_LISTING_ADS. |
| `skip_learning_phase` | BOOLEAN | Indique si la phase d'apprentissage est ignorée. |
| `smart_audience_enabled` | BOOLEAN | Indique si Smart audience est activé. |
| `smart_interest_behavior_enabled` | BOOLEAN | Indique si Smart interests & behaviors est activé. |
| `spending_power` | STRING | Pouvoir d'achat ciblé : ALL ou HIGH. |
| `split_test_group_id` | STRING | ID du groupe de test fractionné, si le groupe d'annonces fait partie d'un test fractionné. |
| `split_test_status` | STRING | Statut du test fractionné, si le groupe d'annonces fait partie d'un test fractionné. |
| `statistic_type` | STRING | Type de statistique d'enchère de conversion : EVERYTIME (chaque achat) ou NONE (achat unique). |
| `store_authorized_bc_id` | STRING | ID du Business Center autorisé à accéder à la boutique. |
| `store_id` | STRING | ID de la boutique TikTok Shop. |
| `tiktok_subplacements` | STRING | Sous-emplacements de TikTok où les annonces apparaissent (par ex. IN_FEED, SEARCH_FEED). |
| `vbo_window` | STRING | Fenêtre temporelle de la stratégie d'enchères d'optimisation de la valeur (par ex. SEVEN_DAYS, ZERO_DAY). |
| `vertical_sensitivity_id` | STRING | ID de la catégorie de sensibilité sectorielle. |
| `video_download_disabled` | BOOLEAN | Indique si le téléchargement des vidéos des annonces du groupe d'annonces est désactivé. |
| `view_attribution_window` | STRING | Fenêtre d'attribution après affichage : OFF, ONE_DAY, SEVEN_DAYS, etc. |

</details>

### Ad History

Informations d'attributs au niveau des annonces.

Table: `ad_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_id` (clé) | INTEGER | ID de l'annonce (pour les annonces Upgraded Smart+, l'ID d'une création). |
| `ad_format` | STRING | Format de l'annonce : SINGLE_IMAGE, SINGLE_VIDEO, LIVE_CONTENT, CAROUSEL_ADS ou CATALOG_CAROUSEL. |
| `ad_name` | STRING | Nom de l'annonce. |
| `ad_text` | STRING | Texte de l'annonce affiché à l'audience dans la création. |
| `adgroup_id` | INTEGER | ID du groupe d'annonces auquel appartient l'annonce. |
| `advertiser_id` | INTEGER | ID de l'annonceur (compte publicitaire). |
| `aigc_disclosure_type` | STRING | Indique si l'annonce est déclarée par l'annonceur comme contenant du contenu généré par IA (par exemple SELF_DISCLOSURE). |
| `app_name` | STRING | Nom de l'application affiché dans l'annonce. |
| `avatar_icon_web_uri` | STRING | ID de l'image d'avatar. |
| `brand_safety_postbid_partner` | STRING | Partenaire tiers de mesure de la brand safety après enchère : UNSET, DOUBLE_VERIFY, IAS ou ZEFR. |
| `brand_safety_vast_url` | STRING | URL VAST encapsulée utilisée par le partenaire post-bid pour mesurer la sécurité de la marque (null sauf si le partenaire est IAS). |
| `branded_content_disabled` | BOOLEAN | Indique si le contenu de marque est désactivé pour l'annonce ; si true, dark_post_status ne peut pas être modifié. |
| `call_to_action` | STRING | Texte de l'appel à l'action de l'annonce. |
| `call_to_action_id` | STRING | ID du portefeuille de CTA (groupe de CTA optimisés automatiquement) utilisé dans l'annonce. |
| `campaign_id` | INTEGER | ID de la campagne à laquelle appartient l'annonce. |
| `card_id` | STRING | ID du portefeuille de créations. |
| `carousel_image_index` | INTEGER | Position de l'image produit supplémentaire utilisée dans une annonce VSA Carousel. |
| `click_tracking_url` | STRING | URL de suivi des clics. |
| `cpp_url` | STRING | URL de la Custom Product Page (CPP) de l'app promue. |
| `create_time` | TIMESTAMP | Date de création de l'annonce (UTC). |
| `creative_authorized` | BOOLEAN | Indique si l'annonce peut être affichée dans le Creative Center de TikTok For Business (annonces vidéo, annonceurs hors États-Unis). |
| `creative_type` | STRING | Type de création pour les annonces Live Shopping, Product Shopping, App Pre-Registration ou Automotive (ex. SHOP_PDP, SHOP_PLP). |
| `dark_post_status` | STRING | Indique si l'annonce est un dark post Spark Ads : ON ou OFF. |
| `deeplink` | STRING | Emplacement du lien profond vers lequel l'audience est envoyée si elle a installé l'app. |
| `deeplink_type` | STRING | Type de lien profond : NORMAL (non différé) ou DEFERRED_DEEPLINK. |
| `display_name` | STRING | Nom d'affichage de la page de destination ou de l'annonce d'exposition pure. |
| `dynamic_destination` | STRING | Stratégie de destination dynamique (ex. DLP, Dynamic Landing Page). |
| `dynamic_format` | STRING | Format dynamique : UNSET ou DYNAMIC_CREATIVE (création intelligente). |
| `fallback_type` | STRING | Repli quand l'audience n'a pas installé l'app (ex. APP_INSTALL, site web). |
| `identity_authorized_bc_id` | STRING | ID du Business Center auquel l'identité est associée (lorsque identity_type vaut BC_AUTH_TT). |
| `identity_id` | STRING | ID de l'identité utilisée pour publier l'annonce. |
| `identity_type` | STRING | Type d'identité : CUSTOMIZED_USER, AUTH_CODE, TT_USER ou BC_AUTH_TT. |
| `image_ids` | STRING | Liste des ID d'images utilisées dans l'annonce. |
| `impression_tracking_url` | STRING | URL de suivi des impressions par défaut. |
| `is_aco` | BOOLEAN | Indique si l'annonce est une annonce automatisée (Smart Creative). |
| `is_new_structure` | BOOLEAN | Indique si la campagne utilise la nouvelle structure (même structure pour la campagne, les groupes d'annonces et les annonces). |
| `item_duet_status` | STRING | Indique si le duo est activé pour le post Spark Ad : ENABLE ou DISABLE. |
| `item_stitch_status` | STRING | Indique si le collage (stitch) est activé pour le post Spark Ad : ENABLE ou DISABLE. |
| `landing_page_url` | STRING | URL de la page de destination. |
| `music_id` | STRING | ID de la musique utilisée dans la TikTok Carousel Ad. |
| `operation_status` | STRING | Statut de fonctionnement : ENABLE (activé), DISABLE (désactivé) ou FROZEN (terminé, ne peut pas être activé). |
| `optimization_event` | STRING | Événement de conversion pour lequel l'annonce est optimisée. |
| `page_id` | STRING | ID de la page. |
| `phone_number` | STRING | Numéro de téléphone que l'audience peut appeler depuis l'annonce (annonces Lead Generation click-to-call uniquement). |
| `phone_region_calling_code` | STRING | Indicatif régional du numéro de téléphone click-to-call (annonces Lead Generation click-to-call uniquement). |
| `phone_region_code` | STRING | Code de région du numéro de téléphone click-to-call (annonces Lead Generation click-to-call uniquement). |
| `playable_url` | STRING | URL du contenu jouable. |
| `product_set_id` | STRING | ID de l'ensemble de produits. |
| `product_specific_type` | STRING | Mode de sélection des produits : ALL, PRODUCT_SET ou CUSTOMIZED_PRODUCTS. |
| `profile_image_url` | STRING | URL de l'avatar. |
| `promotional_music_disabled` | BOOLEAN | Indique si l'usage promotionnel de la musique du post Spark Ad est désactivé. |
| `secondary_status` | STRING | Statut secondaire de l'annonce (statut de diffusion). |
| `shopping_ads_deeplink_type` | STRING | Source du lien profond utilisé dans les Shopping Ads : NONE, CUSTOM ou SHOPPING_ADS (lien profond produit). |
| `shopping_ads_fallback_type` | STRING | Type de site de repli quand le lien profond Shopping Ads échoue : DEFAULT, CUSTOM ou SHOPPING_ADS (lien produit). |
| `shopping_ads_video_package_id` | STRING | ID du modèle de vidéo catalogue (campagnes Product Sales). |
| `tiktok_item_id` | STRING | ID de la publication TikTok utilisée comme Spark Ad. |
| `tiktok_page_category` | STRING | Catégorie de la page TikTok promue : PROFILE_PAGE ou OTHER_TIKTOK_PAGE. |
| `tracking_app_id` | STRING | ID de l'application suivie. |
| `tracking_pixel_id` | STRING | ID du pixel suivi, pour les événements hors site. |
| `vast_moat_enabled` | BOOLEAN | Indique si la vérification de visibilité Moat est activée pour l'annonce. |
| `vertical_video_strategy` | STRING | Type de vidéo utilisé pour Product Sales : UNSET, SINGLE_VIDEO, CATALOG_VIDEOS, CATALOG_UPLOADED_VIDEOS ou LIVE_STREAM. |
| `video_id` | STRING | ID de la vidéo (null pour les Spark Ads issues de posts organiques, voir tiktok_item_id). |
| `viewability_postbid_partner` | STRING | Partenaire tiers de mesure de la visibilité après enchère : UNSET, MOAT, DOUBLE_VERIFY, IAS ou ZEFR. |
| `viewability_vast_url` | STRING | URL VAST encapsulée utilisée par le partenaire post-bid pour mesurer la visibilité (null sauf si le partenaire est IAS). |

</details>

### Advertiser History

Informations d'attributs au niveau des annonceurs.

Table: `advertiser`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `advertiser_id` (clé) | INTEGER | ID de l'annonceur (compte publicitaire). |
| `name` (clé) | STRING | Nom du compte publicitaire. |
| `address` | STRING | Adresse du compte publicitaire. |
| `balance` | FLOAT | Solde total du compte publicitaire, dans la devise du compte. |
| `cellphone_number` | STRING | Numéro de mobile du contact (masqué). |
| `company` | STRING | Nom de l'entreprise du compte publicitaire. |
| `contacter` | STRING | Nom de la personne de contact responsable du compte (masqué). |
| `country` | STRING | Code du lieu d'enregistrement du compte publicitaire (par ex. US). |
| `create_time` | TIMESTAMP | Date de création du compte publicitaire. |
| `currency` | STRING | Devise du compte publicitaire (code ISO 4217). |
| `description` | STRING | Description de la marque. |
| `email` | STRING | E-mail de contact du compte publicitaire (masqué). |
| `industry` | STRING | Code de catégorie sectorielle du compte publicitaire. |
| `language` | STRING | Code de langue du compte publicitaire. |
| `license_no` | STRING | Numéro de licence commerciale. |
| `license_url` | STRING | URL d'aperçu de la licence commerciale (valable une heure). |
| `promotion_area` | STRING | Zone géographique sur laquelle se concentrent les promotions du compte publicitaire (bientôt obsolète chez TikTok). |
| `rejection_reason` | STRING | Motif de refus du compte publicitaire. |
| `role` | STRING | Rôle du compte publicitaire (par ex. ROLE_ADVERTISER). |
| `status` | STRING | Statut du compte publicitaire (par ex. STATUS_ENABLE). |
| `telephone_number` | STRING | Numéro de téléphone fixe (masqué). |
| `timezone` | STRING | Fuseau horaire du compte publicitaire (par ex. Europe/London). |

</details>

### Campaign History

Informations d'attributs au niveau des campagnes.

Table: `campaign_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | INTEGER | ID de la campagne. |
| `advertiser_id` | INTEGER | ID de l'annonceur (compte publicitaire). |
| `app_id` | STRING | ID de l'application promue. |
| `app_promotion_type` | STRING | Type de promotion d'application : APP_INSTALL, APP_RETARGETING ou APP_PREREGISTRATION. |
| `bid_type` | STRING | Stratégie d'enchères au niveau de la campagne. |
| `budget` | FLOAT | Budget de la campagne. |
| `budget_mode` | STRING | Mode de budget : BUDGET_MODE_INFINITE, BUDGET_MODE_TOTAL, BUDGET_MODE_DAY ou BUDGET_MODE_DYNAMIC_DAILY_BUDGET. |
| `budget_optimize_on` | BOOLEAN | Indique si la Campaign Budget Optimization (CBO) est activée. |
| `campaign_app_profile_page_state` | STRING | Statut de l'App Profile Page : INVALID, UNSET, ON ou OFF. |
| `campaign_name` | STRING | Nom de la campagne. |
| `campaign_product_source` | STRING | Source des produits d'une campagne Product Sales : CATALOG ou STORE. |
| `campaign_type` | STRING | Type de campagne : REGULAR_CAMPAIGN ou IOS14_CAMPAIGN. |
| `create_time` | TIMESTAMP | Date de création de la campagne. |
| `deep_bid_type` | STRING | Stratégie d'enchères pour les événements in-app. |
| `is_advanced_dedicated_campaign` | BOOLEAN | Indique si la campagne est une Advanced Dedicated Campaign. |
| `is_new_structure` | STRING | Indique si la campagne utilise la nouvelle structure (même structure pour la campagne, les groupes d'annonces et les annonces). |
| `is_search_campaign` | BOOLEAN | Indique si la campagne est une Search Ads Campaign. |
| `is_smart_performance_campaign` | BOOLEAN | Indique si la campagne est une ancienne Smart+ Campaign. |
| `objective` | STRING | Type de campagne : APP ou LANDING_PAGE. |
| `objective_type` | STRING | Objectif publicitaire. |
| `operation_status` | STRING | Statut de fonctionnement : ENABLE (activé) ou DISABLE (désactivé). |
| `optimization_goal` | STRING | Objectif d'optimisation. |
| `postback_window_mode` | STRING | Postback SKAN 4.0 à sécuriser (par ex. POSTBACK_WINDOW_MODE1 pour la fenêtre de 0 à 2 jours). |
| `rf_campaign_type` | STRING | Type de campagne sur réservation quand objective_type vaut RF_REACH : STANDARD, PULSE ou TOPVIEW. |
| `roas_bid` | FLOAT | Objectif de ROAS pour Value Optimization. |
| `rta_id` | STRING | ID de stratégie Realtime API (RTA). |
| `secondary_status` | STRING | Statut secondaire de la campagne (statut de diffusion). |

</details>

### Image History

Informations sur les assets image.

Table: `image_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `image_id` (clé) | STRING | ID de l'image. |
| `advertiser_id` | STRING |  |
| `displayable` | BOOLEAN | Indique si l'image peut être affichée sur la plateforme. |
| `file_name` | STRING | Nom de l'image. |
| `format` | STRING | Format de l'image. |
| `height` | INTEGER | Hauteur de l'image. |
| `image_url` | STRING | URL d'aperçu de l'image (valide une heure). |
| `is_carousel_usable` | BOOLEAN | Indique si la source de l'image est valide pour les Carousel Ads. |
| `material_id` | STRING | ID du matériel. |
| `signature` | STRING | MD5 de l'image. |
| `size` | INTEGER | Taille de l'image. |
| `width` | INTEGER | Largeur de l'image. |

</details>

### Video History

Métadonnées des éléments de création vidéo (format, dimensions, miniature) des vidéos utilisées dans les annonces TikTok.

Table: `video_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `video_id` (clé) | STRING | ID de la vidéo. |
| `advertiser_id` | STRING |  |
| `file_name` | STRING | Nom de la vidéo. |
| `format` | STRING | Format de la vidéo. |
| `height` | INTEGER | Hauteur de la vidéo. |
| `poster_url` | STRING |  |
| `width` | INTEGER | Largeur de la vidéo. |

</details>

## Tables de faits

### Ad Daily Report

Rapport publicitaire au niveau des annonces.

Table: `ad_daily_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_id` (clé) | INTEGER | ID de l'annonce. |
| `stat_time_day` | DATETIME | Jour de reporting des statistiques. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `app_event_add_to_cart` | INTEGER | Nombre d'actions uniques d'ajout au panier dans l'application attribuées à l'annonce. |
| `average_video_play` | FLOAT | Durée moyenne de lecture de la vidéo par vue de vidéo, relectures comprises. |
| `average_video_play_per_user` | FLOAT | Durée moyenne de lecture de la vidéo par utilisateur, relectures comprises. |
| `clicks` | INTEGER | Nombre de clics depuis l'annonce vers une destination définie. |
| `comments` | INTEGER | Nombre de commentaires sur l'annonce pendant l'impression de l'annonce (payant). |
| `complete_payment` | INTEGER | Nombre d'actions d'achat sur le site attribuées à l'annonce. |
| `complete_payment_rate` | FLOAT | Pourcentage d'actions d'achat sur le site sur l'ensemble des clics attribués à l'annonce. |
| `conversion` | INTEGER | Nombre de fois où l'annonce a abouti à l'événement d'optimisation choisi. |
| `conversion_rate` | FLOAT | Pourcentage de conversions sur l'ensemble des clics vers la destination (TikTok calcule cette métrique à partir des impressions depuis fin octobre 2023). |
| `cost_per_1000_reached` | FLOAT | Coût moyen pour toucher 1 000 utilisateurs uniques. |
| `cost_per_complete_payment` | FLOAT | Coût moyen par action d'achat sur le site web attribuée à l'annonce. |
| `cost_per_conversion` | FLOAT | Montant moyen dépensé par conversion. |
| `cost_per_landing_page_view` | FLOAT | Coût moyen par événement de vue de page de destination sur le site web. |
| `cost_per_purchase` | FLOAT | Coût moyen par action d'achat unique dans l'application attribuée à l'annonce. |
| `cost_per_web_event_add_to_cart` | FLOAT | Coût moyen par action d'ajout au panier sur le site web attribuée à l'annonce. |
| `ctr` | FLOAT | Pourcentage d'impressions ayant abouti à un clic vers la destination. |
| `follows` | INTEGER | Nombre d'abonnements au profil associé pendant l'impression de l'annonce (payant). |
| `frequency` | FLOAT | Nombre moyen de fois où chaque utilisateur a vu l'annonce sur la période. |
| `impressions` | INTEGER | Nombre de diffusions de l'annonce. |
| `landing_page_view_rate` | FLOAT | Pourcentage des événements de clic qui sont des événements de vue de la page de destination. |
| `likes` | INTEGER | Nombre de j'aime sur l'annonce pendant l'impression de l'annonce (payant). |
| `profile_visits` | INTEGER | Nombre de visites du profil associé pendant l'impression de l'annonce (payant). |
| `purchase` | INTEGER | Nombre d'actions uniques d'achat dans l'application attribuées à l'annonce. |
| `purchase_rate` | FLOAT | Pourcentage d'actions d'achat dans l'application sur l'ensemble des installations attribuées à l'annonce. |
| `reach` | INTEGER | Nombre d'utilisateurs uniques ayant vu l'annonce au moins une fois. |
| `real_time_conversion` | INTEGER | Nombre de conversions pour l'événement d'optimisation choisi, comptées à la date de conversion. |
| `real_time_conversion_rate` | FLOAT | Pourcentage de conversions, à la date de conversion, sur l'ensemble des clics vers la destination (TikTok calcule cette métrique à partir des impressions depuis fin octobre 2023). |
| `real_time_cost_per_conversion` | FLOAT | Montant moyen dépensé par conversion, compté selon la date de conversion. |
| `shares` | INTEGER | Nombre de partages de l'annonce pendant l'impression de l'annonce (payant). |
| `spend` | FLOAT | Dépenses publicitaires totales, dans la devise du compte. |
| `total_active_pay_roas` | FLOAT | Retour sur dépenses publicitaires des actions d'achat dans l'application. |
| `total_landing_page_view` | INTEGER | Nombre d'événements de vue de la page de destination issus de l'annonce. |
| `total_purchase_value` | FLOAT | Valeur totale des achats dans l'application attribués à l'annonce. |
| `value_per_complete_payment` | FLOAT | Valeur moyenne par action d'achat sur le site web attribuée à l'annonce. |
| `value_per_total_purchase` | FLOAT | Valeur moyenne par action d'achat dans l'application attribuée à l'annonce. |
| `video_views_p_25` | INTEGER | Nombre de lectures de la vidéo sur au moins 25 % de sa durée (relectures exclues). |
| `video_views_p_50` | INTEGER | Nombre de lectures de la vidéo sur au moins 50 % de sa durée (relectures exclues). |
| `video_views_p_75` | INTEGER | Nombre de lectures de la vidéo sur au moins 75 % de sa durée (relectures exclues). |
| `video_views_p_100` | INTEGER | Nombre de lectures de la vidéo sur 100 % de sa durée (relectures exclues). |
| `video_watched_2_s` | INTEGER | Nombre de lectures de la vidéo pendant au moins 2 secondes (relectures exclues). |
| `video_watched_6_s` | INTEGER | Nombre de lectures de la vidéo pendant au moins 6 secondes (relectures exclues). |
| `web_event_add_to_cart` | INTEGER | Nombre d'actions d'ajout au panier sur le site attribuées à l'annonce. |
| `web_event_add_to_cart_rate` | FLOAT | Pourcentage d'actions d'ajout au panier sur le site sur l'ensemble des clics attribués à l'annonce. |

</details>

<!-- End of the pre-built reports -->
