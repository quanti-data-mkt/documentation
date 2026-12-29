---
description: 'Connectez Meta à QUANTI: en suivant notre guide de configuration.'
---

# Meta Ads

<a href="https://dbdiagram.io/e/65c0ca08ac844320ae7740d3/67a5e256263d6cf9a06049b8" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## <mark style="background-color:blue;">Prérequis</mark>

Pour connecter Facebook Ads à QUANTI:, vous avez besoin des éléments suivants :

Un compte **Meta Ads Manager** actif disposant des autorisations suivantes pour les comptes que vous souhaitez synchroniser :

* Une autorisation `ads_read` pour synchroniser les informations des rapports publicitaires de tous les comptes publicitaires que vous possédez ou auxquels cette autorisation vous donne accès.
* Une autorisation `ads_management` pour synchroniser les métadonnées des comptes publicitaires. Cette autorisation demande aussi les champs `id` et `account_timezone` des comptes publicitaires. Le champ `account_timezone` est nécessaire pour enregistrer la bonne date de rapport dans la destination.
* Une autorisation `business_management`, obligatoire pour que la configuration aboutisse. Sans cette autorisation, les tests de configuration échouent

Les [breakdowns](https://developers.facebook.com/docs/marketing-api/insights/breakdowns) et les [champs](https://developers.facebook.com/docs/marketing-api/insights) que vous souhaitez synchroniser.

***

## <mark style="background-color:blue;">Instructions de configuration</mark>

1. Connectez votre compte Facebook pour autoriser QUANTI: à accéder à vos données
2. Informations du connecteur
   1. Connector Name : nommez votre connecteur. Le nom doit être unique.
   2. Dataset ID : définissez l'ID du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
3. Sélectionnez les comptes à synchroniser.
4. Créez des requêtes : vous pouvez soit sélectionner des requêtes pre-built, soit créer vos propres requêtes personnalisées.

{% hint style="warning" %}
### Expiration du jeton

Les jetons d'authentification des plateformes tierces peuvent expirer pour diverses raisons. D'après la documentation de Meta, les jetons de longue durée sont valables 60 jours. En pratique, toutefois, le comportement des jetons peut être irrégulier : certains se renouvellent automatiquement tandis que d'autres expirent à la date prévue. Une utilisation régulière de l'API réduit généralement le risque d'expiration, sans que cela soit garanti.

Si le renouvellement automatique échoue, les membres du projet reçoivent une notification par e-mail leur demandant de se réauthentifier depuis le tableau de bord du connecteur.
{% endhint %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 19 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

{% hint style="warning" %}
Lors d'un chargement de l'historique, les tables account\_history et campaign\_history ignorent la date de début sélectionnée : elles récupèrent toutes les données disponibles depuis la création du compte publicitaire.

À l'inverse, les tables creative\_history, ad\_history et adset\_history ne chargent que les éléments modifiés après la date de début indiquée.

Ce comportement est conçu pour optimiser les performances et réduire les temps de chargement.

Par conséquent, un élément qui n'a pas changé pendant la période sélectionnée n'apparaît pas dans ces tables \_history.

Nous recommandons de lancer deux chargements d'historique distincts :

* Un pour les statistiques de performance des campagnes
* Un autre pour les tables de dimensions (les tables \_history)

Veillez à choisir une date de début suffisamment ancienne pour que tous les éléments pertinents soient bien récupérés.
{% endhint %}

## Tables de dimensions

### Account History

Historique des métadonnées et de la configuration des comptes publicitaires connectés (statut, devise, plafonds de dépenses, etc.). Suivre dans le temps les changements de configuration et les paramètres du compte.

Table: `account_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) |  | Identifiant unique (ID) |
| `account_id` (clé) | INTEGER | ID unique du compte publicitaire |
| `account_status` (clé) |  | Statut du compte publicitaire (1=Active, 2=Disabled, 3=Unsettled, etc.) |
| `age` (clé) | STRING | Ancienneté du compte (nombre de jours depuis la création) |
| `amount_spent` (clé) | FLOAT | Montant total dépensé par le compte (peut être remis à zéro) |
| `balance` (clé) | FLOAT | Solde du compte (montant restant dû) |
| `business` (clé) |  | ID du Business Manager associé au compte (le cas échéant) |
| `business_city` (clé) | STRING | Ville de l'adresse professionnelle du compte |
| `business_country_code` (clé) | STRING | Code pays de l'adresse de l'entreprise |
| `business_name` (clé) | STRING | Nom de l'entreprise associée au compte |
| `business_street` (clé) | STRING | Adresse (ligne 1) de l'entreprise associée |
| `business_street2` (clé) | STRING | Adresse (ligne 2) de l'entreprise associée |
| `business_zip` (clé) | STRING | Code postal de l'adresse professionnelle |
| `can_create_brand_lift_study` (clé) | BOOLEAN | Indique si une étude automatisée de brand lift peut être créée pour ce compte |
| `capabilities` (clé) | STRING | Liste des fonctionnalités activées pour le compte publicitaire |
| `created_time` (clé) | TIMESTAMP | Date et heure de création du compte (ISO 8601) |
| `currency` (clé) | STRING | Devise utilisée par le compte (selon les réglages du compte) |
| `default_dsa_beneficiary` (clé) | STRING | Non documenté |
| `default_dsa_payor` (clé) | STRING | Non documenté |
| `disable_reason` (clé) |  | Motif de désactivation du compte (si le compte est désactivé) |
| `fb_entity` (clé) |  | Non documenté |
| `funding_source` (clé) |  | Non documenté |
| `has_migrated_permissions` (clé) | BOOLEAN | Non documenté |
| `is_attribution_spec_system_default` (clé) | BOOLEAN | Non documenté |
| `is_in_3ds_authorization_enabled_market` (clé) | BOOLEAN | Non documenté |
| `is_notifications_enabled` (clé) | BOOLEAN | Non documenté |
| `is_personal` (clé) |  | Non documenté |
| `is_prepay_account` (clé) | BOOLEAN | Non documenté |
| `is_tax_id_required` (clé) | BOOLEAN | Non documenté |
| `min_campaign_group_spend_cap` (clé) |  | Non documenté |
| `min_daily_budget` (clé) |  | Non documenté |
| `name` (clé) | STRING | Nom du compte publicitaire |
| `offsite_pixels_tos_accepted` (clé) | BOOLEAN | Non documenté |
| `owner` (clé) | STRING | Non documenté |
| `spend_cap` (clé) |  | Plafond de dépenses de la campagne |
| `tax_id` (clé) | STRING | Non documenté |
| `tax_id_status` (clé) |  | Code de statut TVA du compte : 0 inconnu, 1 TVA non requise (US/CA), 2 informations de TVA requises, 3 informations de TVA envoyées, 4 échec de la validation de TVA hors ligne, 5 compte personnel. |
| `tax_id_type` (clé) | STRING | Type d'identifiant fiscal. |
| `timezone_id` (clé) |  | Non documenté |
| `timezone_name` (clé) | STRING | Non documenté |
| `timezone_offset_hours_utc` (clé) | FLOAT | Non documenté |

</details>

### Ad History

Métadonnées de l'annonce (nom, ID de création, statut, type d'enchère, etc.). Consulter le détail des annonces et l'historique de leur configuration.

Table: `ad_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) |  | Identifiant unique (ID) |
| `account_id` (clé) | INTEGER | ID unique du compte publicitaire |
| `campaign_id` (clé) | INTEGER | ID unique de la campagne |
| `creative` (clé) |  | ID de la création utilisée par cette annonce. |
| `bid_amount` (clé) |  | Obsolète au niveau de l'annonce : l'enchère ne peut plus être définie au niveau de l'annonce ; bid_amount se définit sur l'ensemble de publicités. |
| `bid_type` (clé) | STRING | Non documenté |
| `configured_status` (clé) | STRING | Statut configuré de l'élément (tel que défini par l'utilisateur, par ex. PAUSED) |
| `conversion_domain` (clé) | STRING | Non documenté |
| `created_time` (clé) | TIMESTAMP |  |
| `effective_status` (clé) | STRING | Statut effectif actuel de l'annonce |
| `last_updated_by_app_id` (clé) |  | Non documenté |
| `name` (clé) | STRING | Nom de l'élément (campagne, ensemble de publicités ou annonce) |
| `preview_shareable_link` (clé) | STRING | Non documenté |
| `status` (clé) | STRING | Statut de l'élément (active, paused, etc.) |
| `ad_set_id` (clé) |  | ID de l'ensemble de publicités qui contient l'annonce. |
| `ad_source_id` (clé) |  | ID de l'annonce source, le cas échéant. |
| `global_pratiques_commerciales_inacceptables` (clé) | STRING |  |

</details>

### Ad Image History

Métadonnées des images publicitaires (URL, dimensions, statut) par compte publicitaire.

Table: `ad_image_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `hash` (clé) | STRING | Identifiant unique de hachage de l'image |
| `id` | STRING | ID composite (account_id:hash) |
| `account_id` | INTEGER | ID unique du compte publicitaire |
| `name` | STRING | Nom du fichier image |
| `status` | STRING | Statut de l'image (ACTIVE, etc.) |
| `width` | INTEGER | Largeur actuelle en pixels |
| `height` | INTEGER | Hauteur actuelle en pixels |
| `original_width` | INTEGER | Largeur d'origine en pixels |
| `original_height` | INTEGER | Hauteur d'origine en pixels |
| `url` | STRING | URL de l'image en taille réelle |
| `url_128` | STRING | URL de la miniature (128px) |
| `permalink_url` | STRING | Lien permanent vers l'image |
| `created_time` | TIMESTAMP | Horodatage de création de l'image |
| `updated_time` | TIMESTAMP | Horodatage de la dernière mise à jour de l'image |

</details>

### Ad Set History

Métadonnées et configuration des ensembles de publicités (budget, ciblage, objectifs d'optimisation, etc.). Suivre et diagnostiquer la configuration des ensembles de publicités et ses changements dans le temps.

Table: `ad_set_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) |  | Identifiant unique (ID) |
| `campaign_id` (clé) | INTEGER | ID unique de la campagne |
| `account_id` (clé) | INTEGER | ID unique du compte publicitaire |
| `asset_feed_id` (clé) |  | Non documenté |
| `bid_amount` (clé) |  | Non documenté |
| `bid_strategy` (clé) | STRING | Non documenté |
| `billing_event` (clé) | STRING | Non documenté |
| `budget_remaining` (clé) |  | Non documenté |
| `configured_status` (clé) | STRING | Non documenté |
| `created_time` (clé) | TIMESTAMP | Non documenté |
| `daily_budget` (clé) |  | Non documenté |
| `daily_min_spend_target` (clé) |  | Objectif de dépenses minimum quotidiennes de l'ensemble de publicités, dans la devise du compte. Au mieux, sans garantie. |
| `daily_spend_cap` (clé) |  | Plafond de dépenses quotidiennes de l'ensemble de publicités, dans la devise du compte. |
| `destination_type` (clé) | STRING | Destination des annonces de cet ensemble de publicités (ex. WEBSITE, APP, MESSENGER, INSTAGRAM_DIRECT). |
| `effective_status` (clé) | STRING | Non documenté |
| `end_time` (clé) | TIMESTAMP | Non documenté |
| `instagram_user_id` (clé) |  | ID du compte Instagram utilisé pour les annonces. |
| `is_dynamic_creative` (clé) | BOOLEAN | Non documenté |
| `lifetime_budget` (clé) |  | Non documenté |
| `lifetime_imps` (clé) |  | Impressions sur toute la durée. Disponible uniquement pour les campagnes avec buying_type FIXED_CPM. |
| `lifetime_min_spend_target` (clé) |  | Objectif de dépense minimale sur toute la durée de l'ensemble de publicités, dans la devise du compte. Au mieux, sans garantie. |
| `lifetime_spend_cap` (clé) |  | Plafond de dépenses sur toute la durée de l'ensemble de publicités, dans la devise du compte. |
| `multi_optimization_goal_weight` (clé) | STRING |  |
| `name` (clé) | STRING | Nom de l'élément (campagne, ensemble de publicités ou annonce) |
| `optimization_goal` (clé) | STRING | Non documenté |
| `optimization_sub_event` (clé) | STRING | Sous-événement d'optimisation pour un objectif d'optimisation donné (par ex. Sound-On pour l'objectif Video-View-2s). |
| `recurring_budget_semantics` (clé) | BOOLEAN | Non documenté |
| `review_feedback` (clé) | STRING | Non documenté |
| `rf_prediction_id` (clé) |  | ID de la prévision de couverture et de répétition. |
| `status` (clé) | STRING | Statut de l'élément (active, paused, etc.) |
| `start_time` (clé) | TIMESTAMP | Non documenté |
| `use_new_app_click` (clé) | BOOLEAN | Si défini, permet aux annonces Mobile App Engagement d'optimiser pour LINK_CLICKS. |
| `promoted_object_application_id` (clé) | STRING | ID d'une application Facebook, généralement pour des promotions d'applications mobiles ou de jeux canvas visant les installations ou l'engagement. |
| `promoted_object_custom_conversion_id` (clé) |  | ID d'une Custom Conversion. |
| `promoted_object_custom_event_str` (clé) | STRING | Nom d'événement d'app personnalisé pour une app mobile, absent de la liste standard. Nécessite custom_event_type OTHER. |
| `promoted_object_custom_event_type` (clé) | STRING | Type d'événement standard, par exemple un événement d'application, un événement de conversion hors ligne (Purchase, Lead, CompleteRegistration) ou un tag de pixel de conversion. |
| `promoted_object_event_id` (clé) |  | ID d'un événement Facebook. |
| `promoted_object_object_store_url` (clé) | STRING | Lien vers la boutique d'applications où l'application peut être achetée ou téléchargée. Propre à chaque plateforme ; avec application_id, il identifie de façon unique l'application promue. |
| `promoted_object_offer_id` (clé) |  | ID d'une offre d'une Page Facebook. |
| `promoted_object_offline_conversion_data_set_id` (clé) |  | ID du dataset de conversions hors ligne. |
| `promoted_object_page_id` (clé) |  | ID d'une Page Facebook. |
| `promoted_object_pixel_aggregation_rule` (clé) | STRING | Règle JSON qui décide si une action du pixel correspond à l'objet promu, d'après les résultats agrégés des déclenchements précédents du pixel. |
| `promoted_object_pixel_id` (clé) |  | ID d'un pixel de conversion Facebook, utilisé dans les campagnes de conversions hors site. |
| `promoted_object_pixel_rule` (clé) | STRING | Règle JSON qui décide si une action du pixel correspond à l'objet promu. |
| `promoted_object_place_page_set_id` (clé) |  | ID d'un Place Page Set utilisé dans les Dynamic Local Ads. |
| `promoted_object_product_catalog_id` (clé) |  | ID d'un catalogue produits, utilisé dans les Dynamic Product Ads. |
| `promoted_object_product_set_id` (clé) |  | ID d'un ensemble de produits au sein d'un catalogue produits au niveau de l'ensemble de publicités, utilisé dans les Dynamic Product Ads. |
| `promoted_object_retention_days` (clé) | STRING | Période de conservation utilisée par une règle basée sur une agrégation pour l'objet promu. |
| `learning_stage_info_attribution_windows` (clé) | STRING | Nombre de jours entre le moment où une personne a vu ou cliqué l'annonce et celui où elle a ensuite agi (par défaut 1 jour après vue et 28 jours après clic). |
| `learning_stage_info_conversions` (clé) |  | Nombre de conversions générées par l'ensemble de publicités depuis sa dernière modification importante, pendant la phase d'apprentissage. Zéro s'il est sorti de la phase d'apprentissage avec succès. |
| `learning_stage_info_last_sig_edit_ts` (clé) |  | Horodatage de la dernière modification significative ayant fait revenir l'ensemble de publicités en phase d'apprentissage. |
| `learning_stage_info_status` (clé) | STRING | Avancement de la phase d'apprentissage de l'ensemble de publicités : LEARNING, SUCCESS (sorti de l'apprentissage) ou FAIL (pas assez de résultats pour en sortir). |
| `targeting` (clé) | JSON | Non documenté |

</details>

### Ad Video History

Métadonnées des vidéos publicitaires (miniature, durée, statut) par compte publicitaire.

Table: `ad_video_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID unique de la vidéo |
| `title` | STRING | Titre de la vidéo |
| `description` | STRING | Description de la vidéo |
| `picture` | STRING | URL de la miniature de la vidéo (image d'affiche, généralement ≥128px) |
| `permalink_url` | STRING | Lien permanent vers la vidéo |
| `length` | FLOAT | Durée de la vidéo en secondes |
| `created_time` | TIMESTAMP | Horodatage de création de la vidéo |
| `updated_time` | TIMESTAMP | Horodatage de la dernière mise à jour de la vidéo |

</details>

### Campaign History

Métadonnées et configuration des campagnes (objectif, budget, stratégie d'enchères, etc.). Auditer la configuration des campagnes et comprendre son évolution dans le temps.

Table: `campaign_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) |  | Identifiant unique (ID) |
| `account_id` (clé) | INTEGER | ID unique du compte publicitaire |
| `source_campaign_id` (clé) |  | ID de la campagne source s'il s'agit d'une copie |
| `bid_strategy` (clé) | STRING | Non documenté |
| `boosted_object_id` (clé) |  | ID de l'objet boosté (en cas de boost de publication) |
| `budget_rebalance_flag` (clé) | BOOLEAN | Rééquilibrage automatique du budget quotidien entre les ensembles de publicités (oui/non) |
| `budget_remaining` (clé) |  | Montant du budget restant de la campagne |
| `buying_type` (clé) | STRING | Type d'achat de la campagne |
| `can_create_brand_lift_study` (clé) | BOOLEAN | Indique si une étude automatisée de brand lift peut être créée pour cette campagne |
| `can_use_spend_cap` (clé) | BOOLEAN | Indique si un plafond de dépenses peut être défini pour la campagne |
| `configured_status` (clé) | STRING | Statut configuré de l'élément (tel que défini par l'utilisateur, par ex. PAUSED) |
| `created_time` (clé) | TIMESTAMP | Date de création de la campagne |
| `daily_budget` (clé) |  | Budget quotidien de la campagne |
| `effective_status` (clé) | STRING | Statut effectif actuel de la campagne |
| `is_skadnetwork_attribution` (clé) | BOOLEAN | Si true, la campagne inclut l'attribution SKAdNetwork (iOS 14+). |
| `last_budget_toggling_time` (clé) | TIMESTAMP | Date/heure de la dernière modification du budget |
| `lifetime_budget` (clé) |  | Budget total (sur toute la durée) de la campagne |
| `name` (clé) | STRING | Nom de la campagne |
| `objective` (clé) | STRING | Objectif marketing de la campagne |
| `smart_promotion_type` (clé) | STRING | Type de promotion intelligente : guided_creation ou smart_app_promotion (sous l'objectif APP_INSTALLS). |
| `special_ad_category` (clé) | STRING | Catégorie publicitaire spéciale de la campagne : HOUSING, EMPLOYMENT, CREDIT ou NONE. Obsolète depuis la Marketing API 7.0 au profit de special_ad_categories. |
| `spend_cap` (clé) |  | Plafond de dépenses de la campagne |
| `start_time` (clé) | TIMESTAMP | Date/heure de début de la campagne |
| `status` (clé) | STRING | Statut de la campagne (Active, Paused, etc.) |
| `stop_time` (clé) | TIMESTAMP | Date/heure de fin de la campagne |
| `topline_id` (clé) |  | ID de topline associé à la campagne |
| `pacing_type` (clé) | STRING | Type de rythme de diffusion de la campagne, tableau d'options ("standard"). |
| `special_ad_categories` (clé) | STRING | Catégories publicitaires spéciales de la campagne. |
| `special_ad_category_country` (clé) | STRING | Pays de la Special Ad Category de la campagne. |
| `promoted_object_application_id` (clé) | STRING | ID d'une application Facebook, généralement pour des promotions d'applications mobiles ou de jeux canvas visant les installations ou l'engagement. |
| `promoted_object_custom_conversion_id` (clé) |  | ID d'une Custom Conversion. |
| `promoted_object_custom_event_str` (clé) | STRING | Nom d'événement d'app personnalisé pour une app mobile, absent de la liste standard. Nécessite custom_event_type OTHER. |
| `promoted_object_custom_event_type` (clé) | STRING | Type d'événement standard, par exemple un événement d'application, un événement de conversion hors ligne (Purchase, Lead, CompleteRegistration) ou un tag de pixel de conversion. |
| `promoted_object_event_id` (clé) |  | ID d'un événement Facebook. |
| `promoted_object_object_store_url` (clé) | STRING | Lien vers la boutique d'applications où l'application peut être achetée ou téléchargée. Propre à chaque plateforme ; avec application_id, il identifie de façon unique l'application promue. |
| `promoted_object_offer_id` (clé) |  | ID d'une offre d'une Page Facebook. |
| `promoted_object_offline_conversion_data_set_id` (clé) |  | ID du dataset de conversions hors ligne. |
| `promoted_object_page_id` (clé) |  | ID d'une Page Facebook. |
| `promoted_object_pixel_aggregation_rule` (clé) | STRING | Règle JSON qui décide si une action du pixel correspond à l'objet promu, d'après les résultats agrégés des déclenchements précédents du pixel. |
| `promoted_object_pixel_id` (clé) |  | ID d'un pixel de conversion Facebook, utilisé dans les campagnes de conversions hors site. |
| `promoted_object_pixel_rule` (clé) | STRING | Règle JSON qui décide si une action du pixel correspond à l'objet promu. |
| `promoted_object_place_page_set_id` (clé) |  | ID d'un Place Page Set utilisé dans les Dynamic Local Ads. |
| `promoted_object_product_catalog_id` (clé) |  | ID d'un catalogue produits, utilisé dans les Dynamic Product Ads. |
| `promoted_object_product_set_id` (clé) |  | ID d'un ensemble de produits au sein d'un catalogue produits au niveau de l'ensemble de publicités, utilisé dans les Dynamic Product Ads. |
| `promoted_object_retention_days` (clé) | STRING | Période de conservation utilisée par une règle basée sur une agrégation pour l'objet promu. |

</details>

### Creative History

Métadonnées des créations (titres, formats, URL, visuels, etc.) par compte publicitaire. Analyser les créations publicitaires et identifier les éléments créatifs les plus performants.

Table: `creative_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` (clé) | INTEGER | ID unique du compte publicitaire |
| `id` (clé) | STRING | Identifiant unique (ID) |
| `actor_id` (clé) | STRING | Non documenté |
| `applink_treatment` (clé) | STRING | Non documenté |
| `body` (clé) | STRING | Non documenté |
| `branded_content_sponsor_page_id` (clé) | STRING | Non documenté |
| `bundle_folder_id` (clé) | STRING | Non documenté |
| `call_to_action_type` (clé) | STRING | Non documenté |
| `destination_set_id` (clé) | STRING | Non documenté |
| `dynamic_ad_voice` (clé) | STRING | Utilisé pour l'objectif Store Traffic des Dynamic Ads : détermine quel nom de page et quelle photo de profil apparaissent dans la publication de l'annonce (DYNAMIC = page de l'établissement le plus proche, STORY_OWNER = page principale). |
| `effective_instagram_media_id` (clé) | STRING | Non documenté |
| `effective_object_story_id` (clé) | STRING | Non documenté |
| `enable_direct_install` (clé) | BOOLEAN | Non documenté |
| `image_hash` (clé) | STRING | Non documenté |
| `image_url` (clé) | STRING | Non documenté |
| `instagram_user_id` (clé) | STRING | Non documenté |
| `instagram_permalink_url` (clé) | STRING | Non documenté |
| `link_destination_display_url` (clé) | STRING | Remplace l'URL à afficher des annonces avec lien quand object_url est un click tag. |
| `link_og_id` (clé) | STRING | Non documenté |
| `link_url` (clé) | STRING | Non documenté |
| `name` (clé) | STRING | Nom de l'élément (campagne, ensemble de publicités ou annonce) |
| `object_id` (clé) | STRING | Non documenté |
| `object_store_url` (clé) | STRING | URL iTunes ou Google Play de destination d'une annonce pour application. |
| `object_story_id` (clé) | STRING | Non documenté |
| `object_type` (clé) | STRING | Non documenté |
| `object_url` (clé) | STRING | Non documenté |
| `place_page_set_id` (clé) | STRING | Non documenté |
| `playable_asset_id` (clé) | STRING | ID de l'asset jouable de cette création. |
| `product_set_id` (clé) | STRING | Non documenté |
| `source_instagram_media_id` (clé) | STRING | ID d'une publication Instagram utilisée pour créer des annonces. |
| `status` (clé) | STRING | Statut de l'élément (active, paused, etc.) |
| `template_url` (clé) | STRING | Non documenté |
| `thumbnail_id` (clé) | STRING |  |
| `thumbnail_url` (clé) | STRING | Non documenté |
| `title` (clé) | STRING | Non documenté |
| `use_page_actor_override` (clé) | BOOLEAN | Utilisé pour les App Ads. Si true, la page Facebook associée aux annonces de l'application est affichée. |
| `video_id` (clé) | STRING | ID d'objet Facebook de la vidéo dans cette création publicitaire. |
| `url_tags` (clé) | STRING | Non documenté |
| `asset_feed_spec_image_hash` | STRING | Hash de la première image DPA/catalogue (joignable avec ad_image_history.hash) |
| `asset_feed_spec_image_url` | STRING | URL de la première image DPA/catalogue |
| `asset_feed_spec_video_id` | STRING | ID de la première vidéo DPA/catalogue (joignable avec ad_video_history.id) |
| `object_story_spec_link_picture` | STRING | URL de l'image issue du link ad story spec |
| `object_story_spec_link_image_hash` | STRING | Hash de l'image issu du link ad story spec (joignable avec ad_image_history.hash) |
| `object_story_spec_carousel_image_hash` | STRING | Hash de l'image de la première carte du carrousel (joignable avec ad_image_history.hash) |
| `object_story_spec_video_image_url` | STRING | URL de la miniature issue du story spec de l'annonce vidéo |
| `object_story_spec_video_id` | STRING | ID de la vidéo issu du video ad story spec (joignable avec ad_video_history.id) |

</details>

## Tables de faits

### Ad Conversions

Données de conversion au niveau des annonces (actions, achats, leads, etc.), par jour et par compte publicitaire connecté. Analyser les résultats de conversion et le retour sur investissement (ROI) par annonce selon l'attribution de la plateforme (par défaut 7 jours après clic et 1 jour après vue sur Meta). Par exemple, cette table permet d'analyser les événements de conversion en ligne remontés par les balises Meta, mais aussi tous les événements de conversion hors ligne remontés via les événements hors ligne.

Table: `ad_conv`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` | INTEGER | ID unique du compte publicitaire |
| `account_name` | STRING | Nom du compte publicitaire |
| `campaign_id` | INTEGER | ID unique de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `adset_id` | INTEGER | ID unique de l'ensemble de publicités |
| `adset_name` | STRING | Nom de l'ensemble de publicités |
| `ad_id` (clé) | INTEGER | ID unique de l'annonce |
| `ad_name` | STRING | Nom de l'annonce |
| `account_currency` | STRING | Devise du compte |
| `actions` | SUBRECORDS | Actions et conversions par type d'action. Pas une colonne : stockées dans la table enfant ad_conv_actions |
| `action_values` | SUBRECORDS | Valeur monétaire des conversions par type d'action. Pas une colonne : stockée dans la table enfant ad_conv_action_values |

</details>

### Ad Conversions Age Gender

Conversions et valeurs par âge et sexe, par jour et par compte publicitaire connecté. Évaluer l'efficacité des conversions selon les tranches d'âge et le sexe.

Table: `ad_conv_age_gender`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` | INTEGER | ID unique du compte publicitaire |
| `account_name` | STRING | Nom du compte publicitaire |
| `ad_id` (clé) | INTEGER | ID unique de l'annonce |
| `ad_name` | STRING | Nom de l'annonce |
| `adset_id` | INTEGER | ID unique de l'ensemble de publicités |
| `adset_name` | STRING | Nom de l'ensemble de publicités |
| `campaign_id` | INTEGER | ID unique de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `account_currency` | STRING | Devise du compte |
| `actions` | SUBRECORDS | Actions et conversions par type d'action. Pas une colonne : stockées dans la table enfant ad_conv_age_gender_actions |
| `action_values` | SUBRECORDS | Valeur monétaire des conversions par type d'action. Pas une colonne : stockée dans la table enfant ad_conv_age_gender_action_values |
| `age` (clé) | STRING | Tranche d'âge de l'audience |
| `gender` (clé) | STRING | Sexe de l'audience (M/F) |

</details>

### Ad Conversions Country Region

Conversions et valeurs par pays et région, par jour et par compte publicitaire connecté. Mesurer la rentabilité et l'efficacité des campagnes par zone géographique, en vue d'attribution de la plateforme (par défaut 7 jours après clic et 1 jour après vue sur Meta).

Table: `ad_conv_country_region`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` | INTEGER | ID unique du compte publicitaire |
| `account_name` | STRING | Nom du compte publicitaire |
| `ad_id` (clé) | INTEGER | ID unique de l'annonce |
| `ad_name` | STRING | Nom de l'annonce |
| `adset_id` | INTEGER | ID unique de l'ensemble de publicités |
| `adset_name` | STRING | Nom de l'ensemble de publicités |
| `campaign_id` | INTEGER | ID unique de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `account_currency` | STRING | Devise du compte |
| `actions` | SUBRECORDS | Actions et conversions par type d'action. Pas une colonne : stockées dans la table enfant ad_conv_country_region_actions |
| `action_values` | SUBRECORDS | Valeur monétaire des conversions par type d'action. Pas une colonne : stockée dans la table enfant ad_conv_country_region_action_values |
| `country` (clé) | STRING | Pays de livraison |
| `region` (clé) | STRING | Région de livraison |

</details>

### Ad Conversions Device Platform Placement

Conversions et valeurs par appareil, plateforme (Instagram, Facebook, etc.) et placement publicitaire, par jour et par compte publicitaire. Identifier les canaux et emplacements les plus performants en conversions (par défaut 7 jours après clic et 1 jour après vue sur Meta).

Table: `ad_conv_device_platform_placement`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` | INTEGER | ID unique du compte publicitaire |
| `account_name` | STRING | Nom du compte publicitaire |
| `ad_id` (clé) | INTEGER | ID unique de l'annonce |
| `ad_name` | STRING | Nom de l'annonce |
| `adset_id` | INTEGER | ID unique de l'ensemble de publicités |
| `adset_name` | STRING | Nom de l'ensemble de publicités |
| `campaign_id` | INTEGER | ID unique de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `account_currency` | STRING | Devise du compte |
| `actions` | SUBRECORDS | Actions et conversions par type d'action. Pas une colonne : stockées dans la table enfant ad_conv_device_platform_placement_actions |
| `action_values` | SUBRECORDS | Valeur monétaire des conversions par type d'action. Pas une colonne : stockée dans la table enfant ad_conv_device_platform_placement_action_values |
| `device_platform` (clé) | STRING | Plateforme de l'appareil utilisée (ex. mobile, desktop ou OS de l'appareil) |
| `platform_position` (clé) | STRING | Emplacement de l'annonce sur la plateforme (par ex. fil d'actualité, story) |
| `publisher_platform` (clé) | STRING | Plateforme de diffusion de l'annonce (par ex. Facebook, Instagram) |

</details>

### Ad Set Conversions

Performance des conversions au niveau de l'ensemble de publicités.

Table: `adset_conv`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` | INTEGER | ID unique du compte publicitaire |
| `account_name` | STRING | Nom du compte publicitaire |
| `campaign_id` | INTEGER | ID unique de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `adset_id` (clé) | INTEGER | ID unique de l'ensemble de publicités |
| `adset_name` | STRING | Nom de l'ensemble de publicités |
| `account_currency` | STRING | Devise du compte |
| `actions` | SUBRECORDS | Actions et conversions par type d'action. Pas une colonne : stockées dans la table enfant adset_conv_actions |
| `action_values` | SUBRECORDS | Valeur monétaire des conversions par type d'action. Pas une colonne : stockée dans la table enfant adset_conv_action_values |

</details>

### Ad Stats

Statistiques de performance publicitaire au niveau des annonces (impressions, clics, dépenses, couverture, etc.), par jour et par compte publicitaire connecté. Mesurer et comparer la performance de chaque annonce. Utile pour l'analyse des campagnes.

Table: `ad_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` | INTEGER | ID unique du compte publicitaire |
| `account_name` | STRING | Nom du compte publicitaire |
| `campaign_id` | INTEGER | ID unique de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `adset_id` | INTEGER | ID unique de l'ensemble de publicités |
| `adset_name` | STRING | Nom de l'ensemble de publicités |
| `ad_id` (clé) | INTEGER | ID unique de l'annonce |
| `ad_name` | STRING | Nom de l'annonce |
| `account_currency` | STRING | Devise du compte |
| `impressions` | INTEGER | Nombre total d'impressions (nombre de fois où les annonces ont été affichées) |
| `clicks` | INTEGER | Nombre total de clics sur les annonces |
| `spend` | FLOAT | Dépenses publicitaires totales |
| `reach` | INTEGER | Nombre total de personnes touchées par les annonces |
| `buying_type` | STRING | Type d'achat |
| `conversion_rate_ranking` | STRING | Classement du taux de conversion |
| `frequency` | FLOAT | Répétition moyenne d'exposition |
| `full_view_impressions` | INTEGER | Nombre d'impressions en vue complète (annonce affichée en entier) |
| `full_view_reach` | INTEGER | Nombre de personnes touchées en vue complète (annonce affichée en entier) |
| `inline_link_clicks` | INTEGER | Nombre de clics sur les liens intégrés |
| `inline_post_engagement` | INTEGER | Interactions avec le post intégré |
| `objective` | STRING | Objectif de la campagne |
| `optimization_goal` | STRING | Objectif d'optimisation |
| `social_spend` | FLOAT | Dépenses publicitaires sur les réseaux sociaux |

</details>

### Ad Stats Age Gender

Statistiques de performances par âge et sexe au niveau de l'annonce, par jour et par compte publicitaire connecté. Comprendre les écarts de performance selon les profils démographiques.

Table: `ad_stats_age_gender`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` | INTEGER | ID unique du compte publicitaire |
| `account_name` | STRING | Nom du compte publicitaire |
| `ad_id` (clé) | INTEGER | ID unique de l'annonce |
| `ad_name` | STRING | Nom de l'annonce |
| `adset_id` | INTEGER | ID unique de l'ensemble de publicités |
| `adset_name` | STRING | Nom de l'ensemble de publicités |
| `campaign_id` | INTEGER | ID unique de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `clicks` | INTEGER | Nombre total de clics sur les annonces |
| `impressions` | INTEGER | Nombre total d'impressions (nombre de fois où les annonces ont été affichées) |
| `spend` | FLOAT | Dépenses publicitaires totales |
| `reach` | INTEGER | Nombre total de personnes touchées par les annonces |
| `age` (clé) | STRING | Tranche d'âge de l'audience |
| `gender` (clé) | STRING | Sexe de l'audience (M/F) |

</details>

### Ad Stats Country Region

Statistiques de performances par pays et région, par jour et par compte publicitaire connecté. Identifier les zones géographiques les plus performantes au niveau de l'annonce.

Table: `ad_stats_country_region`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` | INTEGER | ID unique du compte publicitaire |
| `account_name` | STRING | Nom du compte publicitaire |
| `ad_id` (clé) | INTEGER | ID unique de l'annonce |
| `ad_name` | STRING | Nom de l'annonce |
| `adset_id` | INTEGER | ID unique de l'ensemble de publicités |
| `adset_name` | STRING | Nom de l'ensemble de publicités |
| `campaign_id` | INTEGER | ID unique de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `clicks` | INTEGER | Nombre total de clics sur les annonces |
| `impressions` | INTEGER | Nombre total d'impressions (nombre de fois où les annonces ont été affichées) |
| `spend` | FLOAT | Dépenses publicitaires totales |
| `reach` | INTEGER | Nombre total de personnes touchées par les annonces |
| `country` (clé) | STRING | Pays de livraison |
| `region` (clé) | STRING | Région de livraison |

</details>

### Ad Stats Device Platform Placement

Statistiques par appareil, plateforme et emplacement publicitaire, par jour et par compte publicitaire connecté. Analyser la performance par support (mobile, desktop, Instagram, etc.).

Table: `ad_stats_device_platform_placement`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` | INTEGER | ID unique du compte publicitaire |
| `account_name` | STRING | Nom du compte publicitaire |
| `ad_id` (clé) | INTEGER | ID unique de l'annonce |
| `ad_name` | STRING | Nom de l'annonce |
| `adset_id` | INTEGER | ID unique de l'ensemble de publicités |
| `adset_name` | STRING | Nom de l'ensemble de publicités |
| `campaign_id` | INTEGER | ID unique de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `clicks` | INTEGER | Nombre total de clics sur les annonces |
| `impressions` | INTEGER | Nombre total d'impressions (nombre de fois où les annonces ont été affichées) |
| `spend` | FLOAT | Dépenses publicitaires totales |
| `reach` | INTEGER | Nombre total de personnes touchées par les annonces |
| `device_platform` (clé) | STRING | Plateforme de l'appareil utilisée (ex. mobile, desktop ou OS de l'appareil) |
| `platform_position` (clé) | STRING | Emplacement de l'annonce sur la plateforme (par ex. fil d'actualité, story) |
| `publisher_platform` (clé) | STRING | Plateforme de diffusion de l'annonce (par ex. Facebook, Instagram) |

</details>

### Adset Stats

Statistiques de performance au niveau des ensembles de publicités, par jour et par compte publicitaire connecté. Suivre la performance selon les audiences et les paramètres des ensembles de publicités.

Table: `adset_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` | INTEGER | ID unique du compte publicitaire |
| `account_name` | STRING | Nom du compte publicitaire |
| `campaign_id` | INTEGER | ID unique de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `adset_id` (clé) | INTEGER | ID unique de l'ensemble de publicités |
| `adset_name` | STRING | Nom de l'ensemble de publicités |
| `account_currency` | STRING | Devise du compte |
| `impressions` | INTEGER | Nombre total d'impressions (nombre de fois où les annonces ont été affichées) |
| `clicks` | INTEGER | Nombre total de clics sur les annonces |
| `spend` | FLOAT | Dépenses publicitaires totales |
| `reach` | INTEGER | Nombre total de personnes touchées par les annonces |
| `buying_type` | STRING | Type d'achat |
| `conversion_rate_ranking` | STRING | Classement du taux de conversion |
| `frequency` | FLOAT | Répétition moyenne d'exposition |
| `full_view_impressions` | INTEGER | Nombre d'impressions en vue complète |
| `full_view_reach` | INTEGER | Nombre de personnes touchées en vue complète |
| `inline_link_clicks` | INTEGER | Nombre de clics sur les liens intégrés |
| `inline_post_engagement` | INTEGER | Interactions avec le post intégré |
| `objective` | STRING | Objectif de la campagne |
| `optimization_goal` | STRING | Objectif d'optimisation |
| `social_spend` | FLOAT | Dépenses publicitaires sur les réseaux sociaux |

</details>

### Campaign Conversions

Performance des conversions au niveau de la campagne.

Table: `campaign_conv`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` | INTEGER | ID unique du compte publicitaire |
| `account_name` | STRING | Nom du compte publicitaire |
| `campaign_id` (clé) | INTEGER | ID unique de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `account_currency` | STRING | Devise du compte |
| `actions` | SUBRECORDS | Actions et conversions par type d'action. Pas une colonne : stockées dans la table enfant campaign_conv_actions |
| `action_values` | SUBRECORDS | Valeur monétaire des conversions par type d'action. Pas une colonne : stockée dans la table enfant campaign_conv_action_values |

</details>

### Campaign Stats

Statistiques de performance au niveau des campagnes, par jour. Évaluer la performance globale et la répartition du budget entre les campagnes.

Table: `campaign_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` | INTEGER | ID unique du compte publicitaire |
| `account_name` | STRING | Nom du compte publicitaire |
| `campaign_id` (clé) | INTEGER | ID unique de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `account_currency` | STRING | Devise du compte |
| `impressions` | INTEGER | Nombre total d'impressions (nombre de fois où les annonces ont été affichées) |
| `clicks` | INTEGER | Nombre total de clics sur les annonces |
| `spend` | FLOAT | Dépenses publicitaires totales |
| `reach` | INTEGER | Nombre total de personnes touchées par les annonces |
| `buying_type` | STRING | Type d'achat |
| `conversion_rate_ranking` | STRING | Classement du taux de conversion |
| `frequency` | FLOAT | Répétition moyenne d'exposition |
| `full_view_impressions` | INTEGER | Nombre d'impressions en vue complète |
| `full_view_reach` | INTEGER | Nombre de personnes touchées en vue complète |
| `inline_link_clicks` | INTEGER | Nombre de clics sur les liens intégrés |
| `inline_post_engagement` | INTEGER | Interactions avec le post intégré |
| `objective` | STRING | Objectif de la campagne |
| `optimization_goal` | STRING | Objectif d'optimisation |
| `social_spend` | FLOAT | Dépenses publicitaires sur les réseaux sociaux |

</details>

<!-- End of the pre-built reports -->

## <mark style="background-color:blue;">Requête personnalisée</mark>

Les rapports personnalisés vous permettent de construire vos propres requêtes sur la [Meta Ads Insights API](https://developers.facebook.com/docs/marketing-api/insights), avec un contrôle complet sur les champs, les breakdowns et les fenêtres d'attribution collectés. Chaque rapport personnalisé produit une table dédiée dans votre dataset.

Pour valider les combinaisons de champs et de breakdowns avant de les configurer dans QUANTI:, utilisez le [Facebook Graph API Explorer](https://developers.facebook.com/docs/graph-api/guides/explorer/) : il indique quels champs sont compatibles avec quels breakdowns et fait remonter les erreurs avant toute collecte de données.

<!-- Custom query format: written by scripts/build_custom_query_sections.py from the connector definitions. Edit the connector, then run the script. -->
### Format JSON

Une custom query est un objet JSON, avec les clés ci-dessous.

| Clé | Obligatoire | Type | Valeurs | Description |
|---|---|---|---|---|
| `level` | Oui | string | `account`, `campaign`, `adset`, `ad` | Niveau d'agrégation du rapport Insights |
| `fields` | Oui | array of string |  | Champs Insights à récupérer (ex. impressions, spend, clicks, actions, ad_id, campaign_name) |
| `breakdowns` | Non | array of string | par défaut : `[]` | Breakdowns qui découpent les données (ex. age, gender, country, publisher_platform) |
| `action_breakdowns` | Non | array of string | par défaut : `[]` | Action breakdowns des métriques basées sur les actions (ex. action_type, action_destination) |
| `action_attribution_windows` | Non | array of string | par défaut : `[]` | Fenêtres d'attribution des actions (ex. 1d_click, 7d_click, 1d_view) |

### Exemples

Requêtes de pre-built reports QUANTI:, qui tournent en production.

**Campaign Conversions** (pre-built report `campaign_conv`)

```json
{
  "level": "campaign",
  "breakdowns": [],
  "fields": ["account_id", "account_name", "campaign_id", "campaign_name", "account_currency", "actions", "action_values"],
  "action_attribution_windows": ["1d_view", "7d_click"]
}
```

**Ad Stats Age Gender** (pre-built report `ad_stats_age_gender`)

```json
{
  "level": "ad",
  "breakdowns": ["age", "gender"],
  "action_breakdowns": [],
  "fields": ["account_id", "account_name", "ad_id", "ad_name", "adset_id", "adset_name", "campaign_id", "campaign_name", "clicks", "impressions", "spend", "reach"],
  "action_attribution_windows": []
}
```

### Valeurs qui fonctionnent

Valeurs utilisées par les pre-built reports de ce connecteur. D'autres valeurs peuvent exister dans l'API du fournisseur : vérifiez sa documentation avant d'en utiliser une.

- `fields`: `account_currency`, `account_id`, `account_name`, `action_values`, `actions`, `ad_id`, `ad_name`, `adset_id`, `adset_name`, `buying_type`, `campaign_id`, `campaign_name`, `clicks`, `conversion_rate_ranking`, `frequency`, `full_view_impressions`, `full_view_reach`, `impressions`, `inline_link_clicks`, `inline_post_engagement`, `objective`, `optimization_goal`, `reach`, `social_spend`, `spend`
- `breakdowns`: `age`, `country`, `device_platform`, `gender`, `platform_position`, `publisher_platform`, `region`
- `action_attribution_windows`: `1d_view`, `7d_click`

<!-- End of the custom query format -->

### Comment QUANTI: exécute votre requête

* **Les dates sont fixées par QUANTI:.** Chaque synchronisation demande à Meta un jour à la fois. N'ajoutez pas `time_range`, `date_preset` ou `time_increment` au JSON.
* **Seules les cinq clés ci-dessus sont lues.** Toute autre clé est ignorée sans erreur : la requête tourne, mais sans elle.
* **Les listes deviennent des colonnes JSON.** Un champ que Meta renvoie sous forme de liste, comme `actions` ou `action_values`, est stocké dans une colonne JSON.
* **Tester une requête** l'envoie à Meta sur les 7 derniers jours, pour une ligne. Si Meta la refuse, son message d'erreur s'affiche tel quel : il nomme le champ ou le breakdown invalide.

### Limites de Meta

* **Historique** : Meta renvoie au plus 37 mois de données. Avec un breakdown, `reach` et les champs `unique_*` sont limités aux 13 derniers mois.
* **`action_breakdowns` exige `actions`** : si vous renseignez `action_breakdowns`, ajoutez `actions` à `fields`.
* **Action breakdown par défaut** : sans `action_breakdowns`, Meta découpe `actions` par `action_type`.

### Erreurs fréquentes

Une date dans le JSON est ignorée : la table garde une ligne par jour, pour chaque jour synchronisé.

```json
{ "level": "campaign", "fields": ["campaign_name", "spend"], "date_preset": "last_30d" }
```

Retirez la clé :

```json
{ "level": "campaign", "fields": ["campaign_name", "spend"] }
```

Un action breakdown sans `actions` dans les champs :

```json
{ "level": "ad", "fields": ["ad_id", "spend"], "action_breakdowns": ["action_type"] }
```

Ajoutez `actions` :

```json
{ "level": "ad", "fields": ["ad_id", "spend", "actions"], "action_breakdowns": ["action_type"] }
```

Sources :

* [Meta — Ad Account Insights reference](https://developers.facebook.com/docs/marketing-api/reference/ad-account/insights)
* [Meta — Insights API Limits and Best Practices](https://developers.facebook.com/documentation/ads-commerce/marketing-api/insights/best-practices)
* [Meta — Ads Insights API Metric Availability Updates (October 2025)](https://developers.facebook.com/blog/post/2025/10/16/ads-insights-api-metric-availability-updates/)

### Construire un rapport personnalisé

Dans la configuration du connecteur, cliquez sur **Add custom report** et configurez :

* **Fields** : métriques et dimensions de la Meta Insights API (par exemple `impressions`, `spend`, `clicks`, `actions`, `conversions`, `reach`, `frequency`, `cpm`, `cpc`, `ctr`…). La liste complète est disponible dans la [documentation de Meta](https://developers.facebook.com/docs/marketing-api/reference/ad-account/insights).
* **Breakdowns** : dimensions supplémentaires facultatives selon lesquelles ventiler les résultats (par exemple `age`, `gender`, `country`, `region`, `device_platform`, `publisher_platform`, `impression_device`, `placement`…). Les breakdowns doivent être compatibles avec les champs sélectionnés : le Graph API Explorer signale les combinaisons incompatibles.
* **Level** : granularité du rapport, soit `ad`, `adset`, `campaign` ou `account`.
* **Action attribution windows** : définit la fenêtre de conversion utilisée pour attribuer les actions aux annonces. Voir la section ci-dessous.

### Fenêtres d'attribution des actions

Le paramètre `action_attribution_windows` détermine quelles fenêtres de clic et de vue servent à compter les conversions (`actions`, `conversions`, `action_values`…). Depuis le **12 janvier 2026**, l'Ads Insights API ne renvoie des données que pour les fenêtres suivantes, en cohérence avec Meta Ads Manager :

| Fenêtre | Description |
|---|---|
| `1d_click` | Conversions dans un délai de 1 jour après un clic |
| `7d_click` | Conversions dans un délai de 7 jours après un clic |
| `28d_click` | Conversions dans un délai de 28 jours après un clic |
| `1d_view` | Conversions dans un délai de 1 jour après une vue de l'annonce |
| `1d_ev` | Conversions dans un délai de 1 jour après une vue engagée (vidéo) |

Si aucune fenêtre n'est précisée, Meta applique le paramètre d'attribution de chaque ensemble de publicités.

{% hint style="warning" %}
**`7d_view` et `28d_view` ne renvoient plus de données.** Meta a retiré ces deux fenêtres post-vue de l'Ads Insights API le 12 janvier 2026, pour toutes les campagnes et toutes les versions de l'API. Les rapports personnalisés qui les demandent encore renvoient des valeurs vides pour ces fenêtres. Utilisez `1d_view` ou une fenêtre de clic à la place.
{% endhint %}

{% hint style="info" %}
**Campagnes d'applications iOS 14+** : ces campagnes reposent sur SKAdNetwork d'Apple. Leurs résultats suivent le paramètre d'attribution de l'ensemble de publicités plutôt que les fenêtres demandées via `action_attribution_windows`.
{% endhint %}

Sources :

* [Meta, Ads Insights API Metric Availability Updates (octobre 2025)](https://developers.facebook.com/blog/post/2025/10/16/ads-insights-api-metric-availability-updates/)
* [Meta, Marketing API 2025 Out-of-cycle changes](https://developers.facebook.com/docs/marketing-api/out-of-cycle-changes/occ-2025)
* [Meta, Graph API changelog, 19 janvier 2021 (changements iOS 14)](https://developers.facebook.com/docs/graph-api/changelog/non-versioned-changes/jan-19-2021/)

### Paramètres dépréciés

Depuis le **10 juin 2025**, Meta a déprécié les deux paramètres suivants. Ils sont ignorés silencieusement par l'API quelle que soit la valeur transmise : Meta applique désormais automatiquement ses propres valeurs par défaut :

* **`action_report_time`** : Meta utilise désormais automatiquement `mixed` (basé sur l'impression pour les actions sur Meta, basé sur la conversion pour les actions hors Meta). Ce paramètre n'a plus aucun effet.
* **`use_unified_attribution_setting`** : Meta s'aligne désormais automatiquement sur les paramètres d'attribution de l'ensemble de publicités. Ce paramètre n'a plus aucun effet.

Ces paramètres ont été retirés des pre-built reports et de la configuration des rapports personnalisés de QUANTI:. Si vous avez des rapports personnalisés existants qui les incluaient, ils continuent de fonctionner : les paramètres sont simplement ignorés par l'API.
