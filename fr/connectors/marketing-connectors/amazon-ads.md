---
description: 'Connectez Amazon Ads à QUANTI: en suivant notre guide de configuration.'
---

# Amazon Ads

{% hint style="info" %}
Amazon Ads permet aux annonceurs de promouvoir leurs produits et leurs marques dans tout l'écosystème Amazon. QUANTI: se connecte à l'**Amazon Advertising API v3** et récupère les données de performance quotidiennes de quatre types de produits publicitaires : **Sponsored Products (SP)**, **Sponsored Brands (SB)**, **Sponsored Display (SD)** et **Sponsored Television (ST)**.
{% endhint %}

***

## Prérequis

* Un compte Amazon Advertising actif avec au moins un Ad Profile
* L'accès à l'Advertising API activé sur votre compte
* L'utilisateur qui autorise le connecteur doit disposer d'un accès **Administrator** ou **Manager** sur les profils à connecter

***

## Authentification

Amazon Ads utilise **OAuth 2.0**. Pendant la configuration du connecteur, vous êtes redirigé vers la page de connexion d'Amazon pour accorder à QUANTI: l'accès à vos données publicitaires. Seul le scope `advertising::campaign_management` est demandé.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Connectez votre compte Amazon Ads**

Cliquez sur **Connect** et connectez-vous à Amazon. Autorisez QUANTI: à accéder à vos données publicitaires. Vous êtes redirigé automatiquement une fois les autorisations accordées.
{% endstep %}

{% step %}
**Sélectionnez les Ad Profiles**

Choisissez les Ad Profiles (comptes publicitaires) que vous souhaitez synchroniser. Chaque profil correspond à une marketplace (par exemple amazon.fr, amazon.de). Vous pouvez sélectionner plusieurs profils.
{% endstep %}

{% step %}
**Sélectionnez les pre-built reports**

Choisissez les rapports à activer. Les rapports sont organisés par type de produit publicitaire : Sponsored Products, Sponsored Brands, Sponsored Display et Sponsored Television. Vous pouvez aussi activer les tables de dimensions (historique) pour enrichir les métadonnées de vos campagnes.
{% endstep %}

{% step %}
**Configurez la planification**

Définissez la fréquence de synchronisation, l'heure et la fenêtre de rattrapage (lookback window). Voir [Planification](#planification) pour plus de détails.
{% endstep %}
{% endstepper %}

***

## Modèle de données

```mermaid
erDiagram
    account_history {
        STRING profile_id PK
        STRING country_code PK
        STRING account_info_id PK
        STRING account_info_name PK
        STRING account_info_type PK
        STRING currency_code
        STRING timezone
        FLOAT daily_budget
    }

    sp_campaign_history {
        STRING campaign_id PK
        STRING extended_data_last_update_date_time PK
        STRING name
        STRING state
        STRING targeting_type
        FLOAT budget_budget
        STRING dynamic_bidding_strategy
    }
    sp_ad_group_history {
        STRING ad_group_id PK
        STRING campaign_id FK
        STRING name
        STRING state
        FLOAT default_bid
    }
    sp_keyword_history {
        STRING keyword_id PK
        STRING ad_group_id FK
        STRING keyword_text
        STRING match_type
        FLOAT bid
    }
    sp_product_ad_history {
        STRING ad_id PK
        STRING ad_group_id FK
        STRING asin
        STRING sku
        STRING state
    }
    sp_targeting_clause_history {
        STRING targeting_clause_id PK
        STRING ad_group_id FK
        STRING expression_type
        FLOAT bid
        STRING state
    }

    sp_campaign_report {
        DATE date PK
        STRING campaign_id PK
        INTEGER impressions
        INTEGER clicks
        FLOAT cost
        INTEGER purchases7d
        FLOAT sales7d
        FLOAT top_of_search_impression_share
    }
    sp_adgroup_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_group_id PK
        INTEGER impressions
        INTEGER clicks
        FLOAT cost
        INTEGER purchases7d
        FLOAT sales7d
    }
    sp_advertised_product_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_group_id PK
        STRING advertised_asin PK
        INTEGER impressions
        INTEGER clicks
        FLOAT cost
        INTEGER purchases7d
        FLOAT sales7d
    }
    sp_campaign_placement_report {
        DATE date PK
        STRING campaign_id PK
        STRING placement PK
        INTEGER impressions
        INTEGER clicks
        FLOAT cost
        INTEGER purchases7d
    }
    sp_search_term_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_group_id PK
        STRING keyword_id PK
        STRING search_term PK
        STRING match_type
        INTEGER impressions
        FLOAT cost
        FLOAT acos_clicks7d
        FLOAT roas_clicks7d
    }
    sp_targeting_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_group_id PK
        STRING targeting_id PK
        STRING targeting_expression
        INTEGER impressions
        FLOAT cost
        INTEGER purchases7d
    }
    sp_purchased_product_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_group_id PK
        STRING advertised_asin PK
        STRING purchased_asin PK
        INTEGER purchases7d
        FLOAT sales7d
    }
    sp_gross_and_invalids_report {
        DATE date PK
        STRING campaign_id PK
        INTEGER gross_impressions
        INTEGER gross_clicks
        INTEGER invalid_impressions
        INTEGER invalid_clicks
    }

    sb_campaign_history {
        STRING campaign_id PK
        STRING extended_data_last_update_date PK
        STRING name
        STRING state
        FLOAT budget
        STRING cost_type
        STRING goal
    }
    sb_ad_group_history {
        STRING ad_group_id PK
        STRING campaign_id FK
        STRING name
        STRING state
    }
    sb_keyword_history {
        STRING keyword_id PK
        STRING ad_group_id FK
        STRING keyword_text
        STRING match_type
        FLOAT bid
    }
    sb_ad_history {
        STRING ad_id PK
        STRING campaign_id FK
        STRING ad_group_id
        STRING state
    }
    sb_creative_history {
        STRING creative_id PK
        STRING campaign_id FK
        STRING headline
        STRING landing_page
    }

    sb_campaign_report {
        DATE date PK
        STRING campaign_id PK
        INTEGER impressions
        INTEGER clicks
        FLOAT cost
        INTEGER purchases
        FLOAT sales
        INTEGER new_to_brand_purchases
        FLOAT new_to_brand_sales
        FLOAT top_of_search_impression_share
        INTEGER video_complete_views
    }
    sb_adgroup_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_group_id PK
        INTEGER impressions
        INTEGER clicks
        FLOAT cost
        INTEGER purchases
        FLOAT sales
    }
    sb_ad_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_id PK
        INTEGER impressions
        INTEGER clicks
        FLOAT cost
        INTEGER purchases
        FLOAT sales
    }
    sb_campaign_placement_report {
        DATE date PK
        STRING campaign_id PK
        STRING placement PK
        INTEGER impressions
        INTEGER clicks
        FLOAT cost
        INTEGER purchases
    }
    sb_search_term_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_group_id PK
        STRING keyword_id PK
        STRING search_term PK
        INTEGER impressions
        FLOAT cost
        INTEGER purchases
        FLOAT sales
    }
    sb_targeting_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_group_id PK
        STRING targeting_id PK
        INTEGER impressions
        FLOAT cost
        INTEGER purchases
    }
    sb_purchased_product_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_group_id PK
        STRING advertised_asin PK
        STRING purchased_asin PK
        INTEGER purchases
        FLOAT sales
    }
    sb_gross_and_invalids_report {
        DATE date PK
        STRING campaign_id PK
        INTEGER gross_impressions
        INTEGER gross_clicks
        INTEGER invalid_impressions
        INTEGER invalid_clicks
    }

    sd_campaign_history {
        STRING campaign_id PK
        STRING name
        STRING state
        FLOAT budget
        STRING tactic
        STRING cost_type
    }
    sd_ad_group_history {
        STRING ad_group_id PK
        STRING campaign_id FK
        STRING name
        STRING state
        FLOAT default_bid
    }
    sd_product_ad_history {
        STRING ad_id PK
        STRING campaign_id FK
        STRING ad_group_id
        STRING asin
        STRING state
    }
    sd_targeting_history {
        STRING targeting_id PK
        STRING campaign_id FK
        STRING ad_group_id
        STRING expression
        FLOAT bid
    }

    sd_campaign_report {
        DATE date PK
        STRING campaign_id PK
        INTEGER impressions
        INTEGER clicks
        FLOAT cost
        FLOAT sales
        INTEGER purchases
        FLOAT sales_clicks
        INTEGER purchases_clicks
        INTEGER add_to_cart
        INTEGER new_to_brand_purchases
    }
    sd_advertised_product_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_group_id PK
        STRING advertised_asin PK
        INTEGER impressions
        INTEGER clicks
        FLOAT cost
        FLOAT sales
    }
    sd_campaign_target_report {
        DATE date PK
        STRING campaign_id PK
        STRING targeting_expression PK
        INTEGER impressions
        INTEGER clicks
        FLOAT cost
        FLOAT sales
    }
    sd_targeting_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_group_id PK
        STRING targeting_id PK
        INTEGER impressions
        FLOAT cost
        FLOAT sales
    }
    sd_purchased_product_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_group_id PK
        STRING advertised_asin PK
        STRING purchased_asin PK
        INTEGER purchases
        FLOAT sales
    }
    sd_gross_and_invalids_report {
        DATE date PK
        STRING campaign_id PK
        INTEGER gross_impressions
        INTEGER gross_clicks
        INTEGER invalid_impressions
        INTEGER invalid_clicks
    }

    st_campaign_history {
        STRING campaign_id PK
        STRING extended_data_last_update_date PK
        STRING name
        STRING state
        STRING cost_type
        STRING targeting_type
        FLOAT budget_settings_budget_budget_value_amount
    }
    st_ad_group_history {
        STRING ad_group_id PK
        STRING campaign_id FK
        STRING name
        STRING state
    }
    st_ad_history {
        STRING ad_id PK
        STRING campaign_id FK
        STRING ad_group_id
        STRING state
    }
    st_targeting_history {
        STRING targeting_id PK
        STRING campaign_id FK
        STRING ad_group_id
        STRING expression
    }

    st_campaign_report {
        DATE date PK
        STRING campaign_id PK
        INTEGER impressions
        INTEGER clicks
        FLOAT cost
        FLOAT cost_per_thousand_impressions
        INTEGER reach
        INTEGER household_reach
        FLOAT frequency_average
        INTEGER purchases
        FLOAT sales
        INTEGER new_to_brand_purchases
        FLOAT roas
    }
    st_adgroup_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_group_id PK
        INTEGER impressions
        INTEGER clicks
        FLOAT cost
        INTEGER reach
        INTEGER purchases
        FLOAT sales
    }
    st_targeting_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_group_id PK
        STRING targeting_id PK
        INTEGER impressions
        FLOAT cost
        INTEGER reach
        INTEGER purchases
    }

    sp_campaign_history ||--o{ sp_ad_group_history : "campaign_id"
    sp_campaign_history ||--o{ sp_campaign_report : "campaign_id"
    sp_campaign_history ||--o{ sp_campaign_placement_report : "campaign_id"
    sp_campaign_history ||--o{ sp_gross_and_invalids_report : "campaign_id"
    sp_ad_group_history ||--o{ sp_keyword_history : "ad_group_id"
    sp_ad_group_history ||--o{ sp_product_ad_history : "ad_group_id"
    sp_ad_group_history ||--o{ sp_targeting_clause_history : "ad_group_id"
    sp_ad_group_history ||--o{ sp_adgroup_report : "ad_group_id"
    sp_ad_group_history ||--o{ sp_advertised_product_report : "ad_group_id"
    sp_ad_group_history ||--o{ sp_search_term_report : "ad_group_id"
    sp_ad_group_history ||--o{ sp_targeting_report : "ad_group_id"
    sp_ad_group_history ||--o{ sp_purchased_product_report : "ad_group_id"

    sb_campaign_history ||--o{ sb_ad_group_history : "campaign_id"
    sb_campaign_history ||--o{ sb_ad_history : "campaign_id"
    sb_campaign_history ||--o{ sb_creative_history : "campaign_id"
    sb_campaign_history ||--o{ sb_campaign_report : "campaign_id"
    sb_campaign_history ||--o{ sb_campaign_placement_report : "campaign_id"
    sb_campaign_history ||--o{ sb_gross_and_invalids_report : "campaign_id"
    sb_ad_group_history ||--o{ sb_keyword_history : "ad_group_id"
    sb_ad_group_history ||--o{ sb_adgroup_report : "ad_group_id"
    sb_ad_group_history ||--o{ sb_search_term_report : "ad_group_id"
    sb_ad_group_history ||--o{ sb_targeting_report : "ad_group_id"
    sb_ad_group_history ||--o{ sb_purchased_product_report : "ad_group_id"
    sb_ad_history ||--o{ sb_ad_report : "ad_id"

    sd_campaign_history ||--o{ sd_ad_group_history : "campaign_id"
    sd_campaign_history ||--o{ sd_campaign_report : "campaign_id"
    sd_campaign_history ||--o{ sd_campaign_target_report : "campaign_id"
    sd_campaign_history ||--o{ sd_gross_and_invalids_report : "campaign_id"
    sd_ad_group_history ||--o{ sd_product_ad_history : "ad_group_id"
    sd_ad_group_history ||--o{ sd_targeting_history : "ad_group_id"
    sd_ad_group_history ||--o{ sd_advertised_product_report : "ad_group_id"
    sd_ad_group_history ||--o{ sd_targeting_report : "ad_group_id"
    sd_ad_group_history ||--o{ sd_purchased_product_report : "ad_group_id"

    st_campaign_history ||--o{ st_ad_group_history : "campaign_id"
    st_campaign_history ||--o{ st_campaign_report : "campaign_id"
    st_ad_group_history ||--o{ st_ad_history : "ad_group_id"
    st_ad_group_history ||--o{ st_targeting_history : "ad_group_id"
    st_ad_group_history ||--o{ st_adgroup_report : "ad_group_id"
    st_ad_group_history ||--o{ st_targeting_report : "ad_group_id"
```

<a href="https://dbdiagram.io/e/6acdf7d110dbb6efb5e263d6/6acdfa80e308025ea5dc51c3" class="button primary" data-icon="table-tree">Ouvrir dans dbdiagram</a>

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 44 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Account History

Profils (comptes) Amazon Advertising sélectionnés lors de la configuration du connecteur. Profils (comptes) Amazon Advertising sélectionnés lors de la configuration du connecteur.

Table: `account_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `profile_id` (clé) | STRING |  |
| `country_code` (clé) | STRING |  |
| `currency_code` (clé) | STRING | Devise utilisée pour toutes les valeurs monétaires des entités de ce profil. |
| `timezone` (clé) | STRING | Fuseau horaire utilisé pour toute la gestion des campagnes et tout le reporting basés sur des dates pour ce profil. |
| `account_info_marketplace_string_id` (clé) | STRING | Identifiant de la marketplace à laquelle le compte est associé. |
| `account_info_id` (clé) | STRING | Identifiant des vendeurs (sellers et vendors). Non unique : peut être identique d'une marketplace à l'autre. |
| `account_info_type` (clé) | STRING |  |
| `account_info_name` (clé) | STRING | Nom du compte. Actuellement non renseigné pour les vendeurs. |
| `account_info_sub_type` (clé) | STRING | Sous-type du compte. |
| `account_info_valid_payment_method` (clé) | STRING | Présent uniquement pour les vendors : indique si l'annonceur a configuré un moyen de paiement valide. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `daily_budget` | FLOAT | Budget quotidien du profil. S'applique aux campagnes Sponsored Products des comptes de type vendeur (seller) uniquement ; non pris en charge pour les comptes de type vendor. |

</details>

### SB Ad Group History

Historique des groupes d'annonces Sponsored Brands avec configuration, statut de diffusion et métadonnées. Historique des groupes d'annonces Sponsored Brands avec configuration, statut de diffusion et métadonnées.

Table: `sb_ad_group_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_group_id` (clé) | STRING | ID numérique unique du groupe d'annonces. |
| `extended_data_last_update_date` (clé) | STRING |  |
| `campaign_id` | STRING | ID associé à une campagne. |
| `name` | STRING | Nom du groupe d'annonces. |
| `state` | STRING |  |
| `extended_data_serving_status` | STRING |  |
| `extended_data_serving_status_details` | STRING | Motifs du statut de diffusion de l'entité. |
| `extended_data_creation_date` | STRING |  |

</details>

### SB Ad History

Historique des annonces Sponsored Brands avec configuration, propriétés de création, pages de destination et métadonnées. Historique des annonces Sponsored Brands avec configuration, propriétés de création, pages de destination et métadonnées.

Table: `sb_ad_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_id` (clé) | STRING | ID numérique unique de l'annonce. |
| `extended_data_last_update_date` (clé) | STRING |  |
| `campaign_id` | STRING | ID associé à une campagne. |
| `ad_group_id` | STRING | ID numérique unique du groupe d'annonces. |
| `name` | STRING | Nom de l'annonce. |
| `state` | STRING |  |
| `landing_page_page_type` | STRING | Type de page de destination : PRODUCT_LIST, STORE, CUSTOM_URL ou DETAIL_PAGE. |
| `landing_page_url` | STRING | URL de la page de destination. |
| `landing_page_asins` | STRING | Liste des ASIN de la page de destination lorsque le type de page de destination est PRODUCT_LIST. |
| `extended_data_serving_status` | STRING |  |
| `extended_data_serving_status_details` | STRING | Motifs du statut de diffusion de l'entité. |
| `extended_data_creation_date` | STRING |  |

</details>

### SB Campaign History

Historique des campagnes Sponsored Brands avec budget, stratégie d'enchères, objectifs et métadonnées. Historique des campagnes Sponsored Brands avec budget, stratégie d'enchères, objectifs et métadonnées.

Table: `sb_campaign_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING | ID associé à une campagne. |
| `extended_data_last_update_date` (clé) | STRING |  |
| `name` | STRING | Nom de la campagne. |
| `state` | STRING |  |
| `budget_type` | STRING |  |
| `start_date` | DATE | Date de début de la campagne, au format YYYY-MM-DD. |
| `end_date` | DATE | Date de fin de la campagne, au format YYYY-MM-DD. |
| `portfolio_id` | STRING | Portefeuille auquel la campagne est associée. |
| `brand_entity_id` | STRING | Identifiant de l'entité de marque. Requis uniquement pour les vendeurs ; récupérable avec GET /brands. |
| `is_multi_ad_groups_enabled` | STRING |  |
| `goal` | STRING | Type d'objectif qui aide à améliorer la performance de la campagne. PAGE_VISIT par défaut si aucun n'est sélectionné. |
| `product_location` | STRING |  |
| `cost_type` | STRING | Détermine comment la campagne enchérit et facture. `vCPM` (coût pour mille impressions visibles) ou `CPC` (coût par clic). |
| `targeted_pg_deal_id` | STRING |  |
| `smart_default` | STRING | Liste des options par défaut intelligentes de la campagne. |
| `site_restrictions` | STRING | Limite l'annonce à un site donné. Si non défini, les annonces de la campagne apparaissent sur Amazon. |
| `tags` | STRING |  |
| `bidding_bid_optimization` | STRING | Indique si l'optimisation automatique des enchères par emplacement est activée. Si true, Amazon définit automatiquement les ajustements par emplacement. |
| `bidding_shopper_cohort_bid_adjustments` | STRING | Ajustements d'enchère par cohorte d'acheteurs. |
| `bidding_bid_adjustments_by_placement` | STRING | Ajustements d'enchère au niveau de l'emplacement. Ne peuvent être définis que si bidOptimization vaut false. |
| `rule_based_budget_is_processing` | STRING |  |
| `rule_based_budget_applicable_rule_name` | STRING |  |
| `rule_based_budget_applicable_rule_id` | STRING |  |
| `extended_data_serving_status` | STRING |  |
| `extended_data_serving_status_details` | STRING | Motifs du statut de diffusion de l'entité. |
| `extended_data_creation_date` | STRING |  |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `budget` | FLOAT |  |
| `rule_based_budget_value` | FLOAT |  |

</details>

### SB Creative History

Historique des créations Sponsored Brands (asset, titre, logo de la marque, ASIN) avec adId pour clé. Issu de /sb/v4/ads/list pour éviter une itération par annonce. Historique des créations Sponsored Brands (asset, titre, logo de la marque, ASIN) avec adId pour clé. Issu de /sb/v4/ads/list pour éviter une itération par annonce.

Table: `sb_creative_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_id` (clé) | STRING | ID numérique unique de l'annonce. |
| `creative_type` | STRING | Type de création (par exemple image statique, tierce partie ou vidéo). |
| `creative_version` | STRING |  |
| `creative_status` | STRING |  |
| `creative_brand_name` | STRING | Nom de marque affiché dans le titre de l'annonce. |
| `creative_headline` | STRING | Texte du titre de la création. |
| `creative_original_headline` | STRING | Titre d'origine soumis par l'annonceur. |
| `creative_brand_logo_asset_id` | STRING | Identifiant de l'image du logo de la marque dans la bibliothèque d'assets du brand store. |
| `creative_brand_logo_url` | STRING |  |
| `creative_brand_logo_crop` | STRING |  |
| `creative_custom_image_asset_id` | STRING | Identifiant de l'image personnalisée dans la bibliothèque d'assets du Store. |
| `creative_custom_image_url` | STRING |  |
| `creative_custom_image_crop` | STRING |  |
| `creative_custom_images` | STRING | Images personnalisées associées à la création ; une collection facultative peut s'afficher en diaporama. |
| `creative_video_asset_ids` | STRING | ID des assets des vidéos de la création. |
| `creative_original_video_asset_ids` | STRING | ID des assets des vidéos originales soumises par l'annonceur. |
| `creative_asins` | STRING | Tableau d'ASIN associés à la création. |
| `creative_landing_page` | STRING |  |
| `creative_subpages` | STRING | Tableau de sous-pages. |
| `creative_consent_to_translate` | STRING | Si true, Amazon tente de traduire le titre et/ou la vidéo dans la langue par défaut de la marketplace lorsqu'ils ne sont pas dans cette langue. |
| `creative_creative_properties_to_optimize` | STRING | Si activé, Sponsored Brands optimise dynamiquement les propriétés de la création selon l'intention de recherche de l'acheteur. |

</details>

### SB Keyword History

Historique des mots-clés Sponsored Brands avec texte, types de correspondance, enchères et métadonnées. Historique des mots-clés Sponsored Brands avec texte, types de correspondance, enchères et métadonnées.

Table: `sb_keyword_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `keyword_id` (clé) | STRING | ID associé à un mot-clé ou à une expression de ciblage. |
| `ad_group_id` | STRING | ID numérique unique du groupe d'annonces. |
| `campaign_id` | STRING | ID associé à une campagne. |
| `keyword_text` | STRING | Texte du mot-clé. |
| `native_language_keyword` | STRING | Texte du mot-clé non localisé, dans la langue préférée de l'annonceur. |
| `match_type` | STRING | Type de correspondance du mot-clé utilisé dans l'enchère. Pour les mots-clés : BROAD, PHRASE ou EXACT. Pour les rapports Sponsored Products, `keywordType` peut aussi contenir le type d'expression de ciblage : TARGETING_EXPRESSION ou TARGETING_EXPRESSION_PREDEFINED. La console Amazon Ads affiche « - » à la place de `TARGETING_EXPRESSION` ou `TARGETING_EXPRESSION_PREDEFINED` dans les rapports qu'elle génère. |
| `state` | STRING |  |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `bid` | FLOAT |  |

</details>

### SD Ad Group History

Historique des groupes d'annonces Sponsored Display avec configuration, enchères par défaut et métadonnées. Historique des groupes d'annonces Sponsored Display avec configuration, enchères par défaut et métadonnées.

Table: `sd_ad_group_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_group_id` (clé) | STRING | ID numérique unique du groupe d'annonces. |
| `name` | STRING | Nom du groupe d'annonces. |
| `campaign_id` | STRING | ID associé à une campagne. |
| `bid_optimization` | STRING | Optimisation des enchères pour les groupes d'annonces Sponsored Display. Pour les campagnes `vCPM`, la valeur est toujours reach. Pour les campagnes `CPC`, la valeur est clicks ou conversions. |
| `state` | STRING |  |
| `tactic` | STRING |  |
| `creative_type` | STRING | Type de création (par exemple image statique, tierce partie ou vidéo). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `default_bid` | FLOAT | Enchère par défaut du groupe d'annonces, utilisée quand aucune enchère n'est spécifiée. |

</details>

### SD Campaign History

Historique des campagnes Sponsored Display avec configuration, budget, tactique et métadonnées. Historique des campagnes Sponsored Display avec configuration, budget, tactique et métadonnées.

Table: `sd_campaign_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING | ID associé à une campagne. |
| `name` | STRING | Nom de la campagne. |
| `state` | STRING |  |
| `budget_type` | STRING |  |
| `start_date` | DATE | Date de début de la campagne, au format YYYY-MM-DD. |
| `end_date` | DATE | Date de fin de la campagne, au format YYYY-MM-DD. |
| `cost_type` | STRING | Détermine comment la campagne enchérit et facture. `vCPM` (coût pour mille impressions visibles) ou `CPC` (coût par clic). |
| `portfolio_id` | STRING | Portefeuille auquel la campagne est associée. |
| `tactic` | STRING |  |
| `delivery_profile` | STRING |  |
| `rule_based_budget_is_processing` | STRING |  |
| `rule_based_budget_applicable_rule_name` | STRING |  |
| `rule_based_budget_applicable_rule_id` | STRING |  |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `budget` | FLOAT |  |
| `rule_based_budget_value` | FLOAT |  |

</details>

### SD Product Ad History

Historique des annonces produit Sponsored Display avec ASIN/SKU, pages de destination et métadonnées. Historique des annonces produit Sponsored Display avec ASIN/SKU, pages de destination et métadonnées.

Table: `sd_product_ad_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_id` (clé) | STRING | ID numérique unique de l'annonce. |
| `state` | STRING |  |
| `ad_group_id` | STRING | ID numérique unique du groupe d'annonces. |
| `campaign_id` | STRING | ID associé à une campagne. |
| `landing_page_url` | STRING | URL de la page de destination. |
| `landing_page_type` | STRING | Type de page de destination. Les types pris en charge sont PRODUCT_LIST, STORE, DETAIL_PAGE et CUSTOM_URL. |
| `ad_name` | STRING | Nom de l'annonce tel que saisi par l'annonceur. |
| `asin` | STRING | Bloc unique de lettres et/ou de chiffres identifiant tous les produits vendus sur Amazon. |
| `sku` | STRING | SKU associé au produit. Défini uniquement pour les comptes vendeur. |

</details>

### SD Targeting History

Historique des clauses de ciblage Sponsored Display avec expressions, enchères et métadonnées. Historique des clauses de ciblage Sponsored Display avec expressions, enchères et métadonnées.

Table: `sd_targeting_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `target_id` (clé) | STRING | Identifiant de la clause de ciblage. |
| `ad_group_id` | STRING | ID numérique unique du groupe d'annonces. |
| `campaign_id` | STRING | ID associé à une campagne. |
| `state` | STRING |  |
| `expression_type` | STRING | Type d'expression de la cible (par exemple PRODUCT_EXACT ou PRODUCT_SIMILAR pour les cibles produit). |
| `expression` | STRING | Expression de ciblage. |
| `resolved_expression` | STRING | Expression de ciblage résolue (lisible). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `bid` | FLOAT |  |

</details>

### SP Ad Group History

Historique des groupes d'annonces Sponsored Products avec configuration, enchères par défaut et métadonnées. Historique des groupes d'annonces Sponsored Products avec configuration, enchères par défaut et métadonnées.

Table: `sp_ad_group_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_group_id` (clé) | STRING | ID numérique unique du groupe d'annonces. |
| `extended_data_last_update_date_time` (clé) | STRING | Date et heure de la dernière mise à jour, au format ISO 8601. |
| `campaign_id` | STRING | ID associé à une campagne. |
| `name` | STRING | Nom du groupe d'annonces. |
| `state` | STRING |  |
| `global_ad_group_id` | STRING | Identifiant global du groupe d'annonces qui gère ce groupe d'annonces de marketplace. |
| `extended_data_creation_date_time` | STRING | Date et heure de création, au format ISO 8601. |
| `extended_data_serving_status` | STRING |  |
| `extended_data_serving_status_details` | STRING | Motifs du statut de diffusion de l'entité. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `default_bid` | FLOAT | Enchère par défaut du groupe d'annonces, utilisée quand aucune enchère n'est spécifiée. |

</details>

### SP Campaign History

Historique des campagnes Sponsored Products avec configuration, budget, stratégie d'enchères et métadonnées. Historique des campagnes Sponsored Products avec configuration, budget, stratégie d'enchères et métadonnées.

Table: `sp_campaign_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING | ID associé à une campagne. |
| `extended_data_last_update_date_time` (clé) | STRING | Date et heure de la dernière mise à jour, au format ISO 8601. |
| `name` | STRING | Nom de la campagne. |
| `portfolio_id` | STRING | Portefeuille auquel la campagne est associée. |
| `state` | STRING |  |
| `targeting_type` | STRING | Type de ciblage utilisé dans l'expression. |
| `start_date` | DATE | Date de début de la campagne, au format YYYY-MM-DD. |
| `end_date` | DATE | Date de fin de la campagne, au format YYYY-MM-DD. |
| `marketplace_budget_allocation` | STRING |  |
| `global_campaign_id` | STRING | Identifiant global de la campagne qui gère cette campagne de marketplace. |
| `auto_manage_campaign` | STRING |  |
| `budget_budget_type` | STRING | Type de budget de la campagne (DAILY). |
| `dynamic_bidding_strategy` | STRING | Stratégie d'enchères de la campagne : LEGACY_FOR_SALES, AUTO_FOR_SALES, MANUAL ou RULE_BASED. |
| `dynamic_bidding_placement_bidding` | STRING |  |
| `dynamic_bidding_shopper_cohort_bidding` | STRING | Contrôles d'ajustement d'enchère par cohorte d'acheteurs. |
| `off_amazon_settings_off_amazon_budget_control_strategy` | STRING |  |
| `extended_data_creation_date_time` | STRING | Date et heure de création, au format ISO 8601. |
| `extended_data_serving_status` | STRING |  |
| `extended_data_serving_status_details` | STRING | Motifs du statut de diffusion de l'entité. |
| `site_restrictions` | STRING | Limite l'annonce à un site donné. Si non défini, les annonces de la campagne apparaissent sur Amazon. |
| `tags` | STRING |  |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `budget_budget` | FLOAT |  |
| `budget_effective_budget` | FLOAT |  |

</details>

### SP Keyword History

Historique des mots-clés Sponsored Products avec texte, types de correspondance, enchères et métadonnées. Historique des mots-clés Sponsored Products avec texte, types de correspondance, enchères et métadonnées.

Table: `sp_keyword_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `keyword_id` (clé) | STRING | ID associé à un mot-clé ou à une expression de ciblage. |
| `extended_data_last_update_date_time` (clé) | STRING | Date et heure de la dernière mise à jour, au format ISO 8601. |
| `ad_group_id` | STRING | ID numérique unique du groupe d'annonces. |
| `campaign_id` | STRING | ID associé à une campagne. |
| `keyword_text` | STRING | Texte du mot-clé. |
| `match_type` | STRING | Type de correspondance du mot-clé utilisé dans l'enchère. Pour les mots-clés : BROAD, PHRASE ou EXACT. Pour les rapports Sponsored Products, `keywordType` peut aussi contenir le type d'expression de ciblage : TARGETING_EXPRESSION ou TARGETING_EXPRESSION_PREDEFINED. La console Amazon Ads affiche « - » à la place de `TARGETING_EXPRESSION` ou `TARGETING_EXPRESSION_PREDEFINED` dans les rapports qu'elle génère. |
| `state` | STRING |  |
| `native_language_keyword` | STRING | Texte du mot-clé non localisé, dans la langue préférée de l'annonceur. |
| `native_language_locale` | STRING | Préférence de langue de l'annonceur, par exemple zh_CN pour le chinois simplifié. |
| `global_keyword_id` | STRING | Identifiant global du mot-clé qui gère ce mot-clé de marketplace. |
| `extended_data_creation_date_time` | STRING | Date et heure de création, au format ISO 8601. |
| `extended_data_serving_status` | STRING |  |
| `extended_data_serving_status_details` | STRING | Motifs du statut de diffusion de l'entité. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `bid` | FLOAT |  |

</details>

### SP Product Ad History

Historique des annonces produit Sponsored Products avec associations ASIN/SKU, texte personnalisé et métadonnées. Historique des annonces produit Sponsored Products avec associations ASIN/SKU, texte personnalisé et métadonnées.

Table: `sp_product_ad_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_id` (clé) | STRING | ID numérique unique de l'annonce. |
| `extended_data_last_update_date_time` (clé) | STRING | Date et heure de la dernière mise à jour, au format ISO 8601. |
| `ad_group_id` | STRING | ID numérique unique du groupe d'annonces. |
| `campaign_id` | STRING | ID associé à une campagne. |
| `asin` | STRING | Bloc unique de lettres et/ou de chiffres identifiant tous les produits vendus sur Amazon. |
| `sku` | STRING | SKU associé au produit. Défini uniquement pour les comptes vendeur. |
| `custom_text` | STRING | Texte personnalisé associé à l'annonce. Défini uniquement pour les annonces à texte personnalisé. |
| `state` | STRING |  |
| `global_ad_id` | STRING | Identifiant global de l'annonce qui gère cette annonce de marketplace. |
| `global_store_setting_catalog_source_country_code` | STRING | Code pays de la marketplace source où le vendeur a référencé le produit. |
| `extended_data_creation_date_time` | STRING | Date et heure de création, au format ISO 8601. |
| `extended_data_serving_status` | STRING |  |
| `extended_data_serving_status_details` | STRING | Motifs du statut de diffusion de l'entité. |

</details>

### SP Targeting Clause History

Historique des clauses de ciblage Sponsored Products avec expressions, enchères et métadonnées. Historique des clauses de ciblage Sponsored Products avec expressions, enchères et métadonnées.

Table: `sp_targeting_clause_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `target_id` (clé) | STRING | Identifiant de la clause de ciblage. |
| `extended_data_last_update_date_time` (clé) | STRING | Date et heure de la dernière mise à jour, au format ISO 8601. |
| `ad_group_id` | STRING | ID numérique unique du groupe d'annonces. |
| `campaign_id` | STRING | ID associé à une campagne. |
| `expression_type` | STRING | Type d'expression de la cible (par exemple PRODUCT_EXACT ou PRODUCT_SIMILAR pour les cibles produit). |
| `state` | STRING |  |
| `expression` | STRING | Expression de ciblage. |
| `resolved_expression` | STRING | Expression de ciblage résolue (lisible). |
| `global_target_id` | STRING | Identifiant global de la cible qui gère cette cible de marketplace. |
| `extended_data_creation_date_time` | STRING | Date et heure de création, au format ISO 8601. |
| `extended_data_serving_status` | STRING |  |
| `extended_data_serving_status_details` | STRING | Motifs du statut de diffusion de l'entité. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `bid` | FLOAT |  |

</details>

### ST Ad Group History

Historique des groupes d'annonces Sponsored Television avec configuration, enchères par défaut et métadonnées. Historique des groupes d'annonces Sponsored Television avec configuration, enchères par défaut et métadonnées.

Table: `st_ad_group_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_group_id` (clé) | STRING | ID numérique unique du groupe d'annonces. |
| `extended_data_last_update_date` (clé) | STRING |  |
| `campaign_id` | STRING | ID associé à une campagne. |
| `full_funnel_campaign_id` | STRING |  |
| `name` | STRING | Nom du groupe d'annonces. |
| `state` | STRING |  |
| `extended_data_creation_date` | STRING |  |
| `extended_data_serving_status` | STRING |  |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `default_bid_bid` | FLOAT | Montant de l'enchère par défaut associée au groupe d'annonces. Utilisé si aucune enchère n'est spécifiée. |

</details>

### ST Ad History

Historique des annonces Sponsored Television avec configuration, pages de destination et métadonnées. Historique des annonces Sponsored Television avec configuration, pages de destination et métadonnées.

Table: `st_ad_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_id` (clé) | STRING | ID numérique unique de l'annonce. |
| `extended_data_last_update_date` (clé) | STRING |  |
| `campaign_id` | STRING | ID associé à une campagne. |
| `ad_group_id` | STRING | ID numérique unique du groupe d'annonces. |
| `full_funnel_campaign_id` | STRING |  |
| `ad_name` | STRING | Nom de l'annonce tel que saisi par l'annonceur. |
| `asin` | STRING | Bloc unique de lettres et/ou de chiffres identifiant tous les produits vendus sur Amazon. |
| `landing_page_type` | STRING | Type de page de destination. Les types pris en charge sont PRODUCT_LIST, STORE, DETAIL_PAGE et CUSTOM_URL. |
| `landing_page_value` | STRING | URL de la page de destination. |
| `state` | STRING |  |
| `extended_data_creation_date` | STRING |  |
| `extended_data_serving_status` | STRING |  |

</details>

### ST Campaign History

Historique des campagnes Sponsored Television avec budget, stratégie de ciblage et métadonnées. Historique des campagnes Sponsored Television avec budget, stratégie de ciblage et métadonnées.

Table: `st_campaign_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING | ID associé à une campagne. |
| `extended_data_last_update_date` (clé) | STRING |  |
| `name` | STRING | Nom de la campagne. |
| `state` | STRING |  |
| `budget_settings_budget_budget_value_amount` | FLOAT |  |
| `budget_settings_budget_budget_value_budget_currency_code` | STRING |  |
| `budget_settings_budget_recurrence_type` | STRING |  |
| `cost_type` | STRING | Détermine comment la campagne enchérit et facture. `vCPM` (coût pour mille impressions visibles) ou `CPC` (coût par clic). |
| `start_date` | DATE | Date de début de la campagne, au format YYYY-MM-DD. |
| `end_date` | DATE | Date de fin de la campagne, au format YYYY-MM-DD. |
| `targeting_type` | STRING | Type de ciblage utilisé dans l'expression. |
| `full_funnel_campaign_id` | STRING |  |
| `tags` | STRING |  |
| `extended_data_creation_date` | STRING |  |
| `extended_data_serving_status` | STRING |  |

</details>

### ST Targeting History

Historique des clauses de ciblage Sponsored Television avec expressions, enchères et métadonnées. Historique des clauses de ciblage Sponsored Television avec expressions, enchères et métadonnées.

Table: `st_targeting_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `target_id` (clé) | STRING | Identifiant de la clause de ciblage. |
| `extended_data_last_update_date` (clé) | STRING |  |
| `campaign_id` | STRING | ID associé à une campagne. |
| `ad_group_id` | STRING | ID numérique unique du groupe d'annonces. |
| `full_funnel_campaign_id` | STRING |  |
| `state` | STRING |  |
| `expression` | STRING | Expression de ciblage. |
| `resolved_expression` | STRING | Expression de ciblage résolue (lisible). |
| `extended_data_creation_date` | STRING |  |
| `extended_data_serving_status` | STRING |  |

</details>

## Tables de faits

### SB Ad Group Report

Métriques de performance Sponsored Brands au niveau du groupe d'annonces (API v3). Analyser la performance des groupes d'annonces Sponsored Brands avec l'ensemble des métriques v3.

Table: `sb_adgroup_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_group_id` (clé) | STRING | ID numérique unique du groupe d'annonces. |
| `campaign_id` (clé) | STRING | ID associé à une campagne. |
| `ad_group_name` | STRING | Nom du groupe d'annonces tel que saisi par l'annonceur. |
| `ad_status` | STRING | Statut du groupe d'annonces. |
| `campaign_budget_amount` | FLOAT | Budget total alloué à la campagne. |
| `campaign_budget_currency_code` | STRING | Code de la devise associée à la campagne. |
| `campaign_budget_type` | STRING | Type de budget : quotidien ou sur toute la durée. |
| `campaign_name` | STRING | Nom associé à une campagne. |
| `campaign_status` | STRING | Statut d'une campagne. |
| `cost_type` | STRING | Détermine comment la campagne enchérit et facture. `vCPM` (coût pour mille impressions visibles) ou `CPC` (coût par clic). |
| `date` (clé) | DATE | Date de l'activité publicitaire, au format AAAA-MM-JJ. |
| `end_date` | DATE | Jour de la ligne, même valeur que date : chaque ligne du rapport couvre un seul jour (YYYY-MM-DD). |
| `start_date` | DATE | Jour de la ligne, même valeur que date : chaque ligne du rapport couvre un seul jour (YYYY-MM-DD). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `add_to_cart` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits d'une marque, attribué à une vue ou un clic sur l'annonce. |
| `add_to_cart_clicks` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits d'une marque, attribué à un clic sur l'annonce. |
| `add_to_cart_rate` | FLOAT | Calculé en divisant addToCart par les impressions. |
| `add_to_list` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à une vue ou un clic sur l'annonce. Utiliser Total ATL pour voir toutes les conversions des produits de la marque. |
| `add_to_list_from_clicks` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à un clic sur l'annonce. |
| `branded_searches` | INTEGER | Nombre de recherches incluant le nom de votre marque, effectuées dans les 14 jours suivant un clic ou une vue d'annonce. |
| `branded_searches_clicks` | INTEGER | Nombre de recherches incluant le nom de votre marque, effectuées dans les 14 jours suivant un clic sur une annonce. |
| `clicks` | INTEGER | Nombre total de clics sur une annonce. |
| `cost` | FLOAT | Coût total des clics sur les annonces. |
| `detail_page_views` | INTEGER | Nombre de vues de pages produit survenues dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `detail_page_views_clicks` | INTEGER | Nombre de vues de pages produit survenues dans les 14 jours suivant un clic sur l'annonce. |
| `e_cp_add_to_cart` | FLOAT | Coût effectif par ajout au panier, calculé en divisant le coût par les ajouts au panier. |
| `impressions` | INTEGER | Nombre total d'impressions publicitaires. |
| `kindle_edition_normalized_pages_read14d` | INTEGER | Nombre de pages normalisées d'édition Kindle lues attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `kindle_edition_normalized_pages_royalties14d` | FLOAT | Redevances estimées des pages normalisées estimées de l'édition Kindle attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `new_to_brand_detail_page_view_rate` | FLOAT | Calculé en divisant newToBrandDetailPageViews par les impressions. |
| `new_to_brand_detail_page_views` | INTEGER | Nombre de nouvelles vues de page produit par des acheteurs n'ayant pas consulté de page produit d'un `ASIN` de la même marque au cours des 365 derniers jours et ayant cliqué sur une annonce ou vu une annonce. |
| `new_to_brand_detail_page_views_clicks` | INTEGER | Nombre de nouvelles vues de page produit par des acheteurs n'ayant pas consulté de page produit d'un `ASIN` de la même marque au cours des 365 derniers jours et ayant cliqué sur une annonce. |
| `new_to_brand_ecp_detail_page_view` | FLOAT | Coût effectif par vue de page produit nouveau client pour la marque (new-to-brand), calculé en divisant le coût par les vues de page produit new-to-brand. |
| `new_to_brand_purchases` | INTEGER | Nombre de premières commandes de produits de la marque sur une fenêtre de rattrapage d'un an, issues d'un clic ou d'une vue d'annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_purchases_clicks` | INTEGER | Nombre de premières commandes de produits de la marque sur une fenêtre de rattrapage d'un an, issues d'un clic sur une annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_purchases_percentage` | FLOAT | Pourcentage des commandes totales qui sont des commandes new-to-brand dans les 14 jours suivant un clic sur une annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_purchases_rate` | FLOAT | Pourcentage des commandes totales qui sont des commandes new-to-brand. Non disponible pour les vendors de livres. |
| `new_to_brand_sales` | FLOAT | Valeur totale des ventes à de nouveaux clients de la marque dans les 14 jours suivant un clic ou une vue sur l'annonce. Non disponible pour les vendeurs de livres. |
| `new_to_brand_sales_clicks` | FLOAT | Valeur totale des ventes à de nouveaux clients de la marque dans les 14 jours suivant un clic sur l'annonce. Non disponible pour les vendeurs de livres. |
| `new_to_brand_sales_percentage` | FLOAT | Part des ventes totales issue d'achats par de nouveaux clients de la marque dans les 14 jours suivant un clic sur l'annonce. Non disponible pour les vendeurs de livres. Identique à newToBrandSalesPercentage14d. |
| `new_to_brand_units_sold` | INTEGER | Nombre total d'unités attribuées commandées dans le cadre de ventes new-to-brand dans les 14 jours suivant un clic ou une vue d'annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_units_sold_clicks` | INTEGER | Nombre total d'unités attribuées commandées dans le cadre de ventes new-to-brand dans les 14 jours suivant un clic sur une annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_units_sold_percentage` | FLOAT | Pourcentage du total des unités attribuées commandées dans les 14 jours suivant un clic sur l'annonce qui relèvent d'un achat par un nouveau client de la marque. Non disponible pour les vendeurs de livres. Identique à newToBrandUnitsSoldPercentage14d. |
| `purchases` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `purchases_clicks` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic sur l'annonce. |
| `purchases_promoted` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic ou une vue sur l'annonce, pour lesquels le `SKU` acheté était le même que le `SKU` promu. Identique à purchasesSameSku14d. |
| `qualified_borrows` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `qualified_borrows_from_clicks` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `royalty_qualified_borrows` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `royalty_qualified_borrows_from_clicks` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont cliqué sur l'annonce, téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `sales` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `sales_clicks` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce. |
| `sales_promoted` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic ou une vue sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. Identique à attributedSales14dSameSKU. |
| `units_sold` | INTEGER | Nombre d'unités vendues attribuées dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `units_sold_clicks` | INTEGER | Nombre d'unités vendues attribuées dans les 14 jours suivant un clic sur l'annonce. |
| `video5_second_view_rate` | FLOAT | Pourcentage d'impressions où le client a regardé la vidéo en entier ou 5 secondes de la vidéo (selon ce qui est le plus court). Métrique propre aux vidéos Sponsored Brands et Sponsored Products. |
| `video5_second_views` | INTEGER | Nombre d'impressions où le client a regardé la vidéo en entier ou 5 secondes (selon ce qui est le plus court). Métrique propre aux vidéos Sponsored Brands et Sponsored Products. |
| `video_complete_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 100 %. |
| `video_first_quartile_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 25 %. |
| `video_midpoint_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 50 %. |
| `video_third_quartile_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 75 %. |
| `video_unmutes` | INTEGER | Nombre d'impressions où un client a réactivé le son de la vidéo. |
| `view_click_through_rate` | FLOAT | Taux de clic pour les vues (clics divisés par vues). |
| `viewability_rate` | FLOAT | Taux de vue (vtr). Vues divisées par les impressions. |
| `viewable_impressions` | INTEGER | Nombre d'impressions conformes à la norme de visibilité du Media Ratings Council (MRC). Détails sur la visibilité : https://advertising.amazon.com/library/guides/viewability. |

</details>

### SB Ad Report

Métriques de performance Sponsored Brands au niveau de l'annonce (API v3). Analyser la performance des annonces Sponsored Brands avec l'ensemble des métriques v3.

Table: `sb_ad_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_group_id` (clé) | STRING | ID numérique unique du groupe d'annonces. |
| `ad_id` (clé) | STRING | ID numérique unique de l'annonce. |
| `campaign_id` (clé) | STRING | ID associé à une campagne. |
| `ad_group_name` | STRING | Nom du groupe d'annonces tel que saisi par l'annonceur. |
| `campaign_budget_amount` | FLOAT | Budget total alloué à la campagne. |
| `campaign_budget_currency_code` | STRING | Code de la devise associée à la campagne. |
| `campaign_budget_type` | STRING | Type de budget : quotidien ou sur toute la durée. |
| `campaign_name` | STRING | Nom associé à une campagne. |
| `campaign_status` | STRING | Statut d'une campagne. |
| `cost_type` | STRING | Détermine comment la campagne enchérit et facture. `vCPM` (coût pour mille impressions visibles) ou `CPC` (coût par clic). |
| `date` (clé) | DATE | Date de l'activité publicitaire, au format AAAA-MM-JJ. |
| `end_date` | DATE | Jour de la ligne, même valeur que date : chaque ligne du rapport couvre un seul jour (YYYY-MM-DD). |
| `start_date` | DATE | Jour de la ligne, même valeur que date : chaque ligne du rapport couvre un seul jour (YYYY-MM-DD). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `add_to_cart` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits d'une marque, attribué à une vue ou un clic sur l'annonce. |
| `add_to_cart_clicks` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits d'une marque, attribué à un clic sur l'annonce. |
| `add_to_cart_rate` | FLOAT | Calculé en divisant addToCart par les impressions. |
| `add_to_list` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à une vue ou un clic sur l'annonce. Utiliser Total ATL pour voir toutes les conversions des produits de la marque. |
| `add_to_list_from_clicks` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à un clic sur l'annonce. |
| `branded_searches` | INTEGER | Nombre de recherches incluant le nom de votre marque, effectuées dans les 14 jours suivant un clic ou une vue d'annonce. |
| `branded_searches_clicks` | INTEGER | Nombre de recherches incluant le nom de votre marque, effectuées dans les 14 jours suivant un clic sur une annonce. |
| `clicks` | INTEGER | Nombre total de clics sur une annonce. |
| `cost` | FLOAT | Coût total des clics sur les annonces. |
| `detail_page_views` | INTEGER | Nombre de vues de pages produit survenues dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `detail_page_views_clicks` | INTEGER | Nombre de vues de pages produit survenues dans les 14 jours suivant un clic sur l'annonce. |
| `e_cp_add_to_cart` | FLOAT | Coût effectif par ajout au panier, calculé en divisant le coût par les ajouts au panier. |
| `impressions` | INTEGER | Nombre total d'impressions publicitaires. |
| `kindle_edition_normalized_pages_read14d` | INTEGER | Nombre de pages normalisées d'édition Kindle lues attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `kindle_edition_normalized_pages_royalties14d` | FLOAT | Redevances estimées des pages normalisées estimées de l'édition Kindle attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `new_to_brand_detail_page_view_rate` | FLOAT | Calculé en divisant newToBrandDetailPageViews par les impressions. |
| `new_to_brand_detail_page_views` | INTEGER | Nombre de nouvelles vues de page produit par des acheteurs n'ayant pas consulté de page produit d'un `ASIN` de la même marque au cours des 365 derniers jours et ayant cliqué sur une annonce ou vu une annonce. |
| `new_to_brand_detail_page_views_clicks` | INTEGER | Nombre de nouvelles vues de page produit par des acheteurs n'ayant pas consulté de page produit d'un `ASIN` de la même marque au cours des 365 derniers jours et ayant cliqué sur une annonce. |
| `new_to_brand_ecp_detail_page_view` | FLOAT | Coût effectif par vue de page produit nouveau client pour la marque (new-to-brand), calculé en divisant le coût par les vues de page produit new-to-brand. |
| `new_to_brand_purchases` | INTEGER | Nombre de premières commandes de produits de la marque sur une fenêtre de rattrapage d'un an, issues d'un clic ou d'une vue d'annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_purchases_clicks` | INTEGER | Nombre de premières commandes de produits de la marque sur une fenêtre de rattrapage d'un an, issues d'un clic sur une annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_purchases_percentage` | FLOAT | Pourcentage des commandes totales qui sont des commandes new-to-brand dans les 14 jours suivant un clic sur une annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_purchases_rate` | FLOAT | Pourcentage des commandes totales qui sont des commandes new-to-brand. Non disponible pour les vendors de livres. |
| `new_to_brand_sales` | FLOAT | Valeur totale des ventes à de nouveaux clients de la marque dans les 14 jours suivant un clic ou une vue sur l'annonce. Non disponible pour les vendeurs de livres. |
| `new_to_brand_sales_clicks` | FLOAT | Valeur totale des ventes à de nouveaux clients de la marque dans les 14 jours suivant un clic sur l'annonce. Non disponible pour les vendeurs de livres. |
| `new_to_brand_sales_percentage` | FLOAT | Part des ventes totales issue d'achats par de nouveaux clients de la marque dans les 14 jours suivant un clic sur l'annonce. Non disponible pour les vendeurs de livres. Identique à newToBrandSalesPercentage14d. |
| `new_to_brand_units_sold` | INTEGER | Nombre total d'unités attribuées commandées dans le cadre de ventes new-to-brand dans les 14 jours suivant un clic ou une vue d'annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_units_sold_clicks` | INTEGER | Nombre total d'unités attribuées commandées dans le cadre de ventes new-to-brand dans les 14 jours suivant un clic sur une annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_units_sold_percentage` | FLOAT | Pourcentage du total des unités attribuées commandées dans les 14 jours suivant un clic sur l'annonce qui relèvent d'un achat par un nouveau client de la marque. Non disponible pour les vendeurs de livres. Identique à newToBrandUnitsSoldPercentage14d. |
| `purchases` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `purchases_clicks` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic sur l'annonce. |
| `purchases_promoted` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic ou une vue sur l'annonce, pour lesquels le `SKU` acheté était le même que le `SKU` promu. Identique à purchasesSameSku14d. |
| `qualified_borrows` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `qualified_borrows_from_clicks` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `royalty_qualified_borrows` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `royalty_qualified_borrows_from_clicks` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont cliqué sur l'annonce, téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `sales` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `sales_clicks` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce. |
| `sales_promoted` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic ou une vue sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. Identique à attributedSales14dSameSKU. |
| `units_sold` | INTEGER | Nombre d'unités vendues attribuées dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `units_sold_clicks` | INTEGER | Nombre d'unités vendues attribuées dans les 14 jours suivant un clic sur l'annonce. |
| `video5_second_view_rate` | FLOAT | Pourcentage d'impressions où le client a regardé la vidéo en entier ou 5 secondes de la vidéo (selon ce qui est le plus court). Métrique propre aux vidéos Sponsored Brands et Sponsored Products. |
| `video5_second_views` | INTEGER | Nombre d'impressions où le client a regardé la vidéo en entier ou 5 secondes (selon ce qui est le plus court). Métrique propre aux vidéos Sponsored Brands et Sponsored Products. |
| `video_complete_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 100 %. |
| `video_first_quartile_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 25 %. |
| `video_midpoint_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 50 %. |
| `video_third_quartile_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 75 %. |
| `video_unmutes` | INTEGER | Nombre d'impressions où un client a réactivé le son de la vidéo. |
| `view_click_through_rate` | FLOAT | Taux de clic pour les vues (clics divisés par vues). |
| `viewability_rate` | FLOAT | Taux de vue (vtr). Vues divisées par les impressions. |
| `viewable_impressions` | INTEGER | Nombre d'impressions conformes à la norme de visibilité du Media Ratings Council (MRC). Détails sur la visibilité : https://advertising.amazon.com/library/guides/viewability. |

</details>

### SB Campaign Placement Report

Performances des campagnes Sponsored Brands ventilées par type d'emplacement publicitaire. Performances des campagnes Sponsored Brands ventilées par type d'emplacement publicitaire.

Table: `sb_campaign_placement_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_budget_currency_code` | STRING | Code de la devise associée à la campagne. |
| `campaign_budget_type` | STRING | Type de budget : quotidien ou sur toute la durée. |
| `campaign_id` (clé) | STRING | ID associé à une campagne. |
| `campaign_name` | STRING | Nom associé à une campagne. |
| `campaign_status` | STRING | Statut d'une campagne. |
| `cost_type` | STRING | Détermine comment la campagne enchérit et facture. `vCPM` (coût pour mille impressions visibles) ou `CPC` (coût par clic). |
| `date` (clé) | DATE | Date de l'activité publicitaire, au format AAAA-MM-JJ. |
| `placement_classification` (clé) | STRING | Emplacement dans la page où une annonce est apparue. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `add_to_cart` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits d'une marque, attribué à une vue ou un clic sur l'annonce. |
| `add_to_cart_clicks` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits d'une marque, attribué à un clic sur l'annonce. |
| `add_to_cart_rate` | FLOAT | Calculé en divisant addToCart par les impressions. |
| `add_to_list` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à une vue ou un clic sur l'annonce. Utiliser Total ATL pour voir toutes les conversions des produits de la marque. |
| `add_to_list_from_clicks` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à un clic sur l'annonce. |
| `qualified_borrows` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `qualified_borrows_from_clicks` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `royalty_qualified_borrows` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `royalty_qualified_borrows_from_clicks` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont cliqué sur l'annonce, téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `branded_searches` | INTEGER | Nombre de recherches incluant le nom de votre marque, effectuées dans les 14 jours suivant un clic ou une vue d'annonce. |
| `branded_searches_clicks` | INTEGER | Nombre de recherches incluant le nom de votre marque, effectuées dans les 14 jours suivant un clic sur une annonce. |
| `campaign_budget_amount` | FLOAT | Budget total alloué à la campagne. |
| `clicks` | INTEGER | Nombre total de clics sur une annonce. |
| `cost` | FLOAT | Coût total des clics sur les annonces. |
| `detail_page_views` | INTEGER | Nombre de vues de pages produit survenues dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `detail_page_views_clicks` | INTEGER | Nombre de vues de pages produit survenues dans les 14 jours suivant un clic sur l'annonce. |
| `e_cp_add_to_cart` | FLOAT | Coût effectif par ajout au panier, calculé en divisant le coût par les ajouts au panier. |
| `impressions` | INTEGER | Nombre total d'impressions publicitaires. |
| `kindle_edition_normalized_pages_read14d` | INTEGER | Nombre de pages normalisées d'édition Kindle lues attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `kindle_edition_normalized_pages_royalties14d` | FLOAT | Redevances estimées des pages normalisées estimées de l'édition Kindle attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `new_to_brand_detail_page_view_rate` | FLOAT | Calculé en divisant newToBrandDetailPageViews par les impressions. |
| `new_to_brand_detail_page_views` | INTEGER | Nombre de nouvelles vues de page produit par des acheteurs n'ayant pas consulté de page produit d'un `ASIN` de la même marque au cours des 365 derniers jours et ayant cliqué sur une annonce ou vu une annonce. |
| `new_to_brand_detail_page_views_clicks` | INTEGER | Nombre de nouvelles vues de page produit par des acheteurs n'ayant pas consulté de page produit d'un `ASIN` de la même marque au cours des 365 derniers jours et ayant cliqué sur une annonce. |
| `new_to_brand_ecp_detail_page_view` | FLOAT | Coût effectif par vue de page produit nouveau client pour la marque (new-to-brand), calculé en divisant le coût par les vues de page produit new-to-brand. |
| `new_to_brand_purchases` | INTEGER | Nombre de premières commandes de produits de la marque sur une fenêtre de rattrapage d'un an, issues d'un clic ou d'une vue d'annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_purchases_clicks` | INTEGER | Nombre de premières commandes de produits de la marque sur une fenêtre de rattrapage d'un an, issues d'un clic sur une annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_purchases_percentage` | FLOAT | Pourcentage des commandes totales qui sont des commandes new-to-brand dans les 14 jours suivant un clic sur une annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_purchases_rate` | FLOAT | Pourcentage des commandes totales qui sont des commandes new-to-brand. Non disponible pour les vendors de livres. |
| `new_to_brand_sales` | FLOAT | Valeur totale des ventes à de nouveaux clients de la marque dans les 14 jours suivant un clic ou une vue sur l'annonce. Non disponible pour les vendeurs de livres. |
| `new_to_brand_sales_clicks` | FLOAT | Valeur totale des ventes à de nouveaux clients de la marque dans les 14 jours suivant un clic sur l'annonce. Non disponible pour les vendeurs de livres. |
| `new_to_brand_sales_percentage` | FLOAT | Part des ventes totales issue d'achats par de nouveaux clients de la marque dans les 14 jours suivant un clic sur l'annonce. Non disponible pour les vendeurs de livres. Identique à newToBrandSalesPercentage14d. |
| `new_to_brand_units_sold` | INTEGER | Nombre total d'unités attribuées commandées dans le cadre de ventes new-to-brand dans les 14 jours suivant un clic ou une vue d'annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_units_sold_clicks` | INTEGER | Nombre total d'unités attribuées commandées dans le cadre de ventes new-to-brand dans les 14 jours suivant un clic sur une annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_units_sold_percentage` | FLOAT | Pourcentage du total des unités attribuées commandées dans les 14 jours suivant un clic sur l'annonce qui relèvent d'un achat par un nouveau client de la marque. Non disponible pour les vendeurs de livres. Identique à newToBrandUnitsSoldPercentage14d. |
| `purchases` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `purchases_clicks` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic sur l'annonce. |
| `purchases_promoted` | FLOAT | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic ou une vue sur l'annonce, pour lesquels le `SKU` acheté était le même que le `SKU` promu. Identique à purchasesSameSku14d. |
| `sales` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `sales_clicks` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce. |
| `sales_promoted` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic ou une vue sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. Identique à attributedSales14dSameSKU. |
| `units_sold` | INTEGER | Nombre d'unités vendues attribuées dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `units_sold_clicks` | INTEGER | Nombre d'unités vendues attribuées dans les 14 jours suivant un clic sur l'annonce. |
| `video5_second_view_rate` | FLOAT | Pourcentage d'impressions où le client a regardé la vidéo en entier ou 5 secondes de la vidéo (selon ce qui est le plus court). Métrique propre aux vidéos Sponsored Brands et Sponsored Products. |
| `video5_second_views` | INTEGER | Nombre d'impressions où le client a regardé la vidéo en entier ou 5 secondes (selon ce qui est le plus court). Métrique propre aux vidéos Sponsored Brands et Sponsored Products. |
| `video_complete_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 100 %. |
| `video_first_quartile_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 25 %. |
| `video_midpoint_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 50 %. |
| `video_third_quartile_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 75 %. |
| `video_unmutes` | INTEGER | Nombre d'impressions où un client a réactivé le son de la vidéo. |
| `viewability_rate` | FLOAT | Taux de vue (vtr). Vues divisées par les impressions. |
| `viewable_impressions` | INTEGER | Nombre d'impressions conformes à la norme de visibilité du Media Ratings Council (MRC). Détails sur la visibilité : https://advertising.amazon.com/library/guides/viewability. |
| `view_click_through_rate` | FLOAT | Taux de clic pour les vues (clics divisés par vues). |

</details>

### SB Campaign Report

Métriques de performance Sponsored Brands au niveau de la campagne (API v3). Analyser la performance des campagnes Sponsored Brands : impressions, clics, coût et ensemble des métriques v3.

Table: `sb_campaign_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING | ID associé à une campagne. |
| `campaign_budget_amount` | FLOAT | Budget total alloué à la campagne. |
| `campaign_budget_currency_code` | STRING | Code de la devise associée à la campagne. |
| `campaign_budget_type` | STRING | Type de budget : quotidien ou sur toute la durée. |
| `campaign_name` | STRING | Nom associé à une campagne. |
| `campaign_rule_based_budget_amount` | FLOAT | Valeur du budget basé sur des règles pour une campagne. |
| `campaign_status` | STRING | Statut d'une campagne. |
| `cost_type` | STRING | Détermine comment la campagne enchérit et facture. `vCPM` (coût pour mille impressions visibles) ou `CPC` (coût par clic). |
| `date` (clé) | DATE | Date de l'activité publicitaire, au format AAAA-MM-JJ. |
| `end_date` | DATE | Jour de la ligne, même valeur que date : chaque ligne du rapport couvre un seul jour (YYYY-MM-DD). |
| `start_date` | DATE | Jour de la ligne, même valeur que date : chaque ligne du rapport couvre un seul jour (YYYY-MM-DD). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `add_to_cart` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits d'une marque, attribué à une vue ou un clic sur l'annonce. |
| `add_to_cart_clicks` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits d'une marque, attribué à un clic sur l'annonce. |
| `add_to_cart_rate` | FLOAT | Calculé en divisant addToCart par les impressions. |
| `add_to_list` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à une vue ou un clic sur l'annonce. Utiliser Total ATL pour voir toutes les conversions des produits de la marque. |
| `add_to_list_from_clicks` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à un clic sur l'annonce. |
| `brand_store_page_view` | INTEGER | Nombre de pages de Brand Store vues et attribuées à vos annonces. |
| `branded_searches` | INTEGER | Nombre de recherches incluant le nom de votre marque, effectuées dans les 14 jours suivant un clic ou une vue d'annonce. |
| `branded_searches_clicks` | INTEGER | Nombre de recherches incluant le nom de votre marque, effectuées dans les 14 jours suivant un clic sur une annonce. |
| `clicks` | INTEGER | Nombre total de clics sur une annonce. |
| `cost` | FLOAT | Coût total des clics sur les annonces. |
| `detail_page_views` | INTEGER | Nombre de vues de pages produit survenues dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `detail_page_views_clicks` | INTEGER | Nombre de vues de pages produit survenues dans les 14 jours suivant un clic sur l'annonce. |
| `e_cp_add_to_cart` | FLOAT | Coût effectif par ajout au panier, calculé en divisant le coût par les ajouts au panier. |
| `impressions` | INTEGER | Nombre total d'impressions publicitaires. |
| `kindle_edition_normalized_pages_read14d` | INTEGER | Nombre de pages normalisées d'édition Kindle lues attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `kindle_edition_normalized_pages_royalties14d` | FLOAT | Redevances estimées des pages normalisées estimées de l'édition Kindle attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `long_term_roas` | FLOAT |  |
| `long_term_sales` | FLOAT |  |
| `new_to_brand_detail_page_view_rate` | FLOAT | Calculé en divisant newToBrandDetailPageViews par les impressions. |
| `new_to_brand_detail_page_views` | INTEGER | Nombre de nouvelles vues de page produit par des acheteurs n'ayant pas consulté de page produit d'un `ASIN` de la même marque au cours des 365 derniers jours et ayant cliqué sur une annonce ou vu une annonce. |
| `new_to_brand_detail_page_views_clicks` | INTEGER | Nombre de nouvelles vues de page produit par des acheteurs n'ayant pas consulté de page produit d'un `ASIN` de la même marque au cours des 365 derniers jours et ayant cliqué sur une annonce. |
| `new_to_brand_ecp_detail_page_view` | FLOAT | Coût effectif par vue de page produit nouveau client pour la marque (new-to-brand), calculé en divisant le coût par les vues de page produit new-to-brand. |
| `new_to_brand_purchases` | INTEGER | Nombre de premières commandes de produits de la marque sur une fenêtre de rattrapage d'un an, issues d'un clic ou d'une vue d'annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_purchases_clicks` | INTEGER | Nombre de premières commandes de produits de la marque sur une fenêtre de rattrapage d'un an, issues d'un clic sur une annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_purchases_percentage` | FLOAT | Pourcentage des commandes totales qui sont des commandes new-to-brand dans les 14 jours suivant un clic sur une annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_purchases_rate` | FLOAT | Pourcentage des commandes totales qui sont des commandes new-to-brand. Non disponible pour les vendors de livres. |
| `new_to_brand_sales` | FLOAT | Valeur totale des ventes à de nouveaux clients de la marque dans les 14 jours suivant un clic ou une vue sur l'annonce. Non disponible pour les vendeurs de livres. |
| `new_to_brand_sales_clicks` | FLOAT | Valeur totale des ventes à de nouveaux clients de la marque dans les 14 jours suivant un clic sur l'annonce. Non disponible pour les vendeurs de livres. |
| `new_to_brand_sales_percentage` | FLOAT | Part des ventes totales issue d'achats par de nouveaux clients de la marque dans les 14 jours suivant un clic sur l'annonce. Non disponible pour les vendeurs de livres. Identique à newToBrandSalesPercentage14d. |
| `new_to_brand_units_sold` | INTEGER | Nombre total d'unités attribuées commandées dans le cadre de ventes new-to-brand dans les 14 jours suivant un clic ou une vue d'annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_units_sold_clicks` | INTEGER | Nombre total d'unités attribuées commandées dans le cadre de ventes new-to-brand dans les 14 jours suivant un clic sur une annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_units_sold_percentage` | FLOAT | Pourcentage du total des unités attribuées commandées dans les 14 jours suivant un clic sur l'annonce qui relèvent d'un achat par un nouveau client de la marque. Non disponible pour les vendeurs de livres. Identique à newToBrandUnitsSoldPercentage14d. |
| `purchases` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `purchases_clicks` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic sur l'annonce. |
| `purchases_promoted` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic ou une vue sur l'annonce, pour lesquels le `SKU` acheté était le même que le `SKU` promu. Identique à purchasesSameSku14d. |
| `qualified_borrows` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `qualified_borrows_from_clicks` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `royalty_qualified_borrows` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `royalty_qualified_borrows_from_clicks` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont cliqué sur l'annonce, téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `sales` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `sales_clicks` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce. |
| `sales_promoted` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic ou une vue sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. Identique à attributedSales14dSameSKU. |
| `top_of_search_impression_share` | FLOAT | Pourcentage d'impressions en haut des résultats de recherche obtenues parmi toutes les impressions en haut des résultats de recherche éligibles sur une plage de dates donnée. Plusieurs facteurs déterminent l'éligibilité d'une impression, dont le statut de la campagne et le statut du ciblage. |
| `units_sold` | INTEGER | Nombre d'unités vendues attribuées dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `units_sold_clicks` | INTEGER | Nombre d'unités vendues attribuées dans les 14 jours suivant un clic sur l'annonce. |
| `video5_second_view_rate` | FLOAT | Pourcentage d'impressions où le client a regardé la vidéo en entier ou 5 secondes de la vidéo (selon ce qui est le plus court). Métrique propre aux vidéos Sponsored Brands et Sponsored Products. |
| `video5_second_views` | INTEGER | Nombre d'impressions où le client a regardé la vidéo en entier ou 5 secondes (selon ce qui est le plus court). Métrique propre aux vidéos Sponsored Brands et Sponsored Products. |
| `video_complete_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 100 %. |
| `video_first_quartile_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 25 %. |
| `video_midpoint_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 50 %. |
| `video_third_quartile_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 75 %. |
| `video_unmutes` | INTEGER | Nombre d'impressions où un client a réactivé le son de la vidéo. |
| `view_click_through_rate` | FLOAT | Taux de clic pour les vues (clics divisés par vues). |
| `viewability_rate` | FLOAT | Taux de vue (vtr). Vues divisées par les impressions. |
| `viewable_impressions` | INTEGER | Nombre d'impressions conformes à la norme de visibilité du Media Ratings Council (MRC). Détails sur la visibilité : https://advertising.amazon.com/library/guides/viewability. |

</details>

### SB Gross and Invalids Report

Métriques de trafic brut et invalide Sponsored Brands (API v3). Analyser les métriques de trafic brut et de trafic invalide Sponsored Brands par campagne.

Table: `sb_gross_and_invalids_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING | ID associé à une campagne. |
| `campaign_name` | STRING | Nom associé à une campagne. |
| `campaign_status` | STRING | Statut d'une campagne. |
| `date` (clé) | DATE | Date de l'activité publicitaire, au format AAAA-MM-JJ. |
| `start_date` | DATE | Jour de la ligne, même valeur que date : chaque ligne du rapport couvre un seul jour (YYYY-MM-DD). |
| `end_date` | DATE | Jour de la ligne, même valeur que date : chaque ligne du rapport couvre un seul jour (YYYY-MM-DD). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `gross_impressions` | INTEGER | Nombre total d'affichages de l'annonce. Cela inclut les impressions valides et invalides, comme les impressions potentiellement frauduleuses, non humaines et autrement illégitimes. |
| `impressions` | INTEGER | Nombre total d'impressions publicitaires. |
| `invalid_impressions` | INTEGER | Nombre d'impressions retirées par un filtre de qualité du trafic. Cela inclut le trafic potentiellement frauduleux, non humain et autrement illégitime. |
| `invalid_impression_rate` | FLOAT | Pourcentage d'impressions brutes retirées par le filtre de qualité du trafic. (Taux d'impressions invalides = impressions invalides / impressions brutes) |
| `gross_click_throughs` | INTEGER | Nombre total de clics sur l'annonce. Cela inclut les clics valides, potentiellement frauduleux, non humains et autrement illégitimes. |
| `clicks` | INTEGER | Nombre total de clics sur une annonce. |
| `invalid_click_throughs` | INTEGER | Clics retirés par le filtre de qualité du trafic. Cela inclut le trafic potentiellement frauduleux, non humain et tout autre trafic illégitime. |
| `invalid_click_through_rate` | FLOAT | Pourcentage de clics bruts retirés par le filtre de qualité du trafic. (Taux de clics invalides = clics invalides / clics bruts) |

</details>

### SB Purchased Product Report

Performances des produits achetés Sponsored Brands (API v3). Analyser la performance des produits achetés Sponsored Brands par ASIN.

Table: `sb_purchased_product_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_group_id` (clé) | STRING | ID numérique unique du groupe d'annonces. |
| `campaign_id` (clé) | STRING | ID associé à une campagne. |
| `purchased_asin` (clé) | STRING | `ASIN` ou ID d'offre du distributeur du produit acheté. Cette valeur peut différer en format et en longueur d'un `ASIN` standard de 10 caractères. |
| `ad_group_name` | STRING | Nom du groupe d'annonces tel que saisi par l'annonceur. |
| `attribution_type` | STRING | Indique si un achat est attribué à un produit promu ou à un effet de halo de la marque. |
| `budget_currency` | STRING |  |
| `campaign_budget_currency_code` | STRING | Code de la devise associée à la campagne. |
| `campaign_name` | STRING | Nom associé à une campagne. |
| `campaign_price_type_code` | STRING | Code du type de coût de la campagne. |
| `date` (clé) | DATE | Date de l'activité publicitaire, au format AAAA-MM-JJ. |
| `end_date` | DATE | Jour de la ligne, même valeur que date : chaque ligne du rapport couvre un seul jour (YYYY-MM-DD). |
| `product_category` | STRING | Catégorie à laquelle le produit est associé sur Amazon. |
| `product_name` | STRING | Nom du produit. |
| `start_date` | DATE | Jour de la ligne, même valeur que date : chaque ligne du rapport couvre un seul jour (YYYY-MM-DD). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `kindle_edition_normalized_pages_read14d` | INTEGER | Nombre de pages normalisées d'édition Kindle lues attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `kindle_edition_normalized_pages_royalties14d` | FLOAT | Redevances estimées des pages normalisées estimées de l'édition Kindle attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `new_to_brand_orders14d` | INTEGER |  |
| `new_to_brand_orders_percentage14d` | FLOAT |  |
| `new_to_brand_purchases14d` | INTEGER | Nombre de premières commandes de produits de la marque sur une fenêtre de rattrapage d'un an. Non disponible pour les vendors de livres. |
| `new_to_brand_purchases_percentage14d` | FLOAT | Pourcentage des commandes totales qui sont des commandes new-to-brand dans les 14 jours suivant un clic sur une annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_sales14d` | FLOAT | Valeur totale des ventes à de nouveaux clients de la marque dans les 14 jours suivant un clic sur l'annonce. Non disponible pour les vendeurs de livres. |
| `new_to_brand_sales_percentage14d` | FLOAT | Part des ventes totales issue d'achats par de nouveaux clients de la marque dans les 14 jours suivant un clic sur l'annonce. Non disponible pour les vendeurs de livres. Identique à newToBrandSalesPercentage. |
| `new_to_brand_units_sold14d` | INTEGER | Nombre total d'unités attribuées commandées dans le cadre de ventes new-to-brand dans les 14 jours suivant un clic ou une vue d'annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_units_sold_percentage14d` | FLOAT | Pourcentage du total des unités attribuées commandées dans les 14 jours suivant un clic sur l'annonce qui relèvent d'un achat par un nouveau client de la marque. Non disponible pour les vendeurs de livres. Identique à newToBrandUnitsSoldPercentage. |
| `orders14d` | INTEGER | Nombre de commandes des 14 derniers jours. Inclut les commandes attribuées aux clics et aux vues pour les campagnes `vCPM`, mais seulement les ventes attribuées aux clics pour les campagnes `CPC`. |
| `orders_clicks14d` | INTEGER | Nombre de commandes des 14 derniers jours attribuées à des clics sur l'annonce. |
| `sales14d` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce. Inclut les ventes attribuées aux clics et aux vues pour les campagnes `vCPM`, mais seulement les ventes attribuées aux clics pour les campagnes `CPC`. |
| `sales_clicks14d` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce. |
| `units_sold14d` | INTEGER | Nombre d'unités vendues attribuées, dans les 14 jours suivant un clic ou une vue. Valable uniquement pour les campagnes Sponsored Brands version 3, pas pour les campagnes Sponsored Brands vidéo ni multi-groupes d'annonces (version 4). Inclut les ventes attribuées aux clics et aux vues pour les campagnes `vCPM`, mais seulement celles attribuées aux clics pour les campagnes `CPC`. |
| `units_sold_clicks14d` | INTEGER | Nombre total d'unités vendues dans les 14 jours suivant un clic sur une annonce. |

</details>

### SB Search Term Report

Métriques de performance Sponsored Brands au niveau du terme de recherche (API v3). Analyser la performance des termes de recherche Sponsored Brands avec l'ensemble des métriques v3.

Table: `sb_search_term_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_group_id` (clé) | STRING | ID numérique unique du groupe d'annonces. |
| `campaign_id` (clé) | STRING | ID associé à une campagne. |
| `keyword_id` (clé) | STRING | ID associé à un mot-clé ou à une expression de ciblage. |
| `search_term` (clé) | STRING | Terme de recherche utilisé par le client. Identique à query. |
| `ad_group_name` | STRING | Nom du groupe d'annonces tel que saisi par l'annonceur. |
| `ad_keyword_status` | STRING | Statut actuel d'un mot-clé. |
| `campaign_budget_amount` | FLOAT | Budget total alloué à la campagne. |
| `campaign_budget_currency_code` | STRING | Code de la devise associée à la campagne. |
| `campaign_budget_type` | STRING | Type de budget : quotidien ou sur toute la durée. |
| `campaign_name` | STRING | Nom associé à une campagne. |
| `campaign_status` | STRING | Statut d'une campagne. |
| `cost_type` | STRING | Détermine comment la campagne enchérit et facture. `vCPM` (coût pour mille impressions visibles) ou `CPC` (coût par clic). |
| `date` (clé) | DATE | Date de l'activité publicitaire, au format AAAA-MM-JJ. |
| `end_date` | DATE | Jour de la ligne, même valeur que date : chaque ligne du rapport couvre un seul jour (YYYY-MM-DD). |
| `keyword_bid` | FLOAT | Enchère associée à un mot-clé ou à une expression de ciblage. |
| `keyword_text` | STRING | Texte du mot-clé. |
| `keyword_type` | STRING | Type de correspondance du mot-clé utilisé pour l'enchère. Pour les mots-clés, l'une des valeurs : BROAD, PHRASE ou EXACT. Pour les rapports Sponsored Products, keywordType peut aussi contenir le type d'expression de ciblage, l'une des valeurs : TARGETING_EXPRESSION ou TARGETING_EXPRESSION_PREDEFINED. |
| `match_type` | STRING | Type de correspondance du mot-clé utilisé dans l'enchère. Pour les mots-clés : BROAD, PHRASE ou EXACT. Pour les rapports Sponsored Products, `keywordType` peut aussi contenir le type d'expression de ciblage : TARGETING_EXPRESSION ou TARGETING_EXPRESSION_PREDEFINED. La console Amazon Ads affiche « - » à la place de `TARGETING_EXPRESSION` ou `TARGETING_EXPRESSION_PREDEFINED` dans les rapports qu'elle génère. |
| `start_date` | DATE | Jour de la ligne, même valeur que date : chaque ligne du rapport couvre un seul jour (YYYY-MM-DD). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `add_to_list` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à une vue ou un clic sur l'annonce. Utiliser Total ATL pour voir toutes les conversions des produits de la marque. |
| `add_to_list_from_clicks` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à un clic sur l'annonce. |
| `clicks` | INTEGER | Nombre total de clics sur une annonce. |
| `cost` | FLOAT | Coût total des clics sur les annonces. |
| `impressions` | INTEGER | Nombre total d'impressions publicitaires. |
| `kindle_edition_normalized_pages_read14d` | INTEGER | Nombre de pages normalisées d'édition Kindle lues attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `kindle_edition_normalized_pages_royalties14d` | FLOAT | Redevances estimées des pages normalisées estimées de l'édition Kindle attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `purchases` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `purchases_clicks` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic sur l'annonce. |
| `qualified_borrows` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `qualified_borrows_from_clicks` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `royalty_qualified_borrows` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `royalty_qualified_borrows_from_clicks` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont cliqué sur l'annonce, téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `sales` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `sales_clicks` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce. |
| `units_sold` | INTEGER | Nombre d'unités vendues attribuées dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `video5_second_view_rate` | FLOAT | Pourcentage d'impressions où le client a regardé la vidéo en entier ou 5 secondes de la vidéo (selon ce qui est le plus court). Métrique propre aux vidéos Sponsored Brands et Sponsored Products. |
| `video5_second_views` | INTEGER | Nombre d'impressions où le client a regardé la vidéo en entier ou 5 secondes (selon ce qui est le plus court). Métrique propre aux vidéos Sponsored Brands et Sponsored Products. |
| `video_complete_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 100 %. |
| `video_first_quartile_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 25 %. |
| `video_midpoint_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 50 %. |
| `video_third_quartile_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 75 %. |
| `video_unmutes` | INTEGER | Nombre d'impressions où un client a réactivé le son de la vidéo. |
| `view_click_through_rate` | FLOAT | Taux de clic pour les vues (clics divisés par vues). |
| `viewability_rate` | FLOAT | Taux de vue (vtr). Vues divisées par les impressions. |
| `viewable_impressions` | INTEGER | Nombre d'impressions conformes à la norme de visibilité du Media Ratings Council (MRC). Détails sur la visibilité : https://advertising.amazon.com/library/guides/viewability. |

</details>

### SB Targeting Report

Métriques de performance Sponsored Brands au niveau du ciblage (API v3). Analyser la performance du ciblage par mot-clé et par produit Sponsored Brands avec l'ensemble des métriques v3.

Table: `sb_targeting_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_group_id` (clé) | STRING | ID numérique unique du groupe d'annonces. |
| `campaign_id` (clé) | STRING | ID associé à une campagne. |
| `keyword_id` (clé) | STRING | ID associé à un mot-clé ou à une expression de ciblage. |
| `targeting_id` (clé) | STRING | Identifiant de l'expression de ciblage. |
| `ad_group_name` | STRING | Nom du groupe d'annonces tel que saisi par l'annonceur. |
| `ad_keyword_status` | STRING | Statut actuel d'un mot-clé. |
| `campaign_budget_amount` | FLOAT | Budget total alloué à la campagne. |
| `campaign_budget_currency_code` | STRING | Code de la devise associée à la campagne. |
| `campaign_budget_type` | STRING | Type de budget : quotidien ou sur toute la durée. |
| `campaign_name` | STRING | Nom associé à une campagne. |
| `campaign_status` | STRING | Statut d'une campagne. |
| `cost_type` | STRING | Détermine comment la campagne enchérit et facture. `vCPM` (coût pour mille impressions visibles) ou `CPC` (coût par clic). |
| `date` (clé) | DATE | Date de l'activité publicitaire, au format AAAA-MM-JJ. |
| `end_date` | DATE | Jour de la ligne, même valeur que date : chaque ligne du rapport couvre un seul jour (YYYY-MM-DD). |
| `keyword_bid` | FLOAT | Enchère associée à un mot-clé ou à une expression de ciblage. |
| `keyword_text` | STRING | Texte du mot-clé. |
| `keyword_type` | STRING | Type de correspondance du mot-clé utilisé pour l'enchère. Pour les mots-clés, l'une des valeurs : BROAD, PHRASE ou EXACT. Pour les rapports Sponsored Products, keywordType peut aussi contenir le type d'expression de ciblage, l'une des valeurs : TARGETING_EXPRESSION ou TARGETING_EXPRESSION_PREDEFINED. |
| `match_type` | STRING | Type de correspondance du mot-clé utilisé dans l'enchère. Pour les mots-clés : BROAD, PHRASE ou EXACT. Pour les rapports Sponsored Products, `keywordType` peut aussi contenir le type d'expression de ciblage : TARGETING_EXPRESSION ou TARGETING_EXPRESSION_PREDEFINED. La console Amazon Ads affiche « - » à la place de `TARGETING_EXPRESSION` ou `TARGETING_EXPRESSION_PREDEFINED` dans les rapports qu'elle génère. |
| `start_date` | DATE | Jour de la ligne, même valeur que date : chaque ligne du rapport couvre un seul jour (YYYY-MM-DD). |
| `targeting_expression` | STRING | Représentation sous forme de chaîne de l'objet expression utilisé dans la clause de ciblage. |
| `targeting_text` | STRING | Texte utilisé dans l'expression de ciblage. |
| `targeting_type` | STRING | Type de ciblage utilisé dans l'expression. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `add_to_cart` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits d'une marque, attribué à une vue ou un clic sur l'annonce. |
| `add_to_cart_clicks` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits d'une marque, attribué à un clic sur l'annonce. |
| `add_to_cart_rate` | FLOAT | Calculé en divisant addToCart par les impressions. |
| `add_to_list` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à une vue ou un clic sur l'annonce. Utiliser Total ATL pour voir toutes les conversions des produits de la marque. |
| `add_to_list_from_clicks` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à un clic sur l'annonce. |
| `branded_searches` | INTEGER | Nombre de recherches incluant le nom de votre marque, effectuées dans les 14 jours suivant un clic ou une vue d'annonce. |
| `branded_searches_clicks` | INTEGER | Nombre de recherches incluant le nom de votre marque, effectuées dans les 14 jours suivant un clic sur une annonce. |
| `clicks` | INTEGER | Nombre total de clics sur une annonce. |
| `cost` | FLOAT | Coût total des clics sur les annonces. |
| `detail_page_views` | INTEGER | Nombre de vues de pages produit survenues dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `detail_page_views_clicks` | INTEGER | Nombre de vues de pages produit survenues dans les 14 jours suivant un clic sur l'annonce. |
| `e_cp_add_to_cart` | FLOAT | Coût effectif par ajout au panier, calculé en divisant le coût par les ajouts au panier. |
| `impressions` | INTEGER | Nombre total d'impressions publicitaires. |
| `new_to_brand_detail_page_view_rate` | FLOAT | Calculé en divisant newToBrandDetailPageViews par les impressions. |
| `new_to_brand_detail_page_views` | INTEGER | Nombre de nouvelles vues de page produit par des acheteurs n'ayant pas consulté de page produit d'un `ASIN` de la même marque au cours des 365 derniers jours et ayant cliqué sur une annonce ou vu une annonce. |
| `new_to_brand_detail_page_views_clicks` | INTEGER | Nombre de nouvelles vues de page produit par des acheteurs n'ayant pas consulté de page produit d'un `ASIN` de la même marque au cours des 365 derniers jours et ayant cliqué sur une annonce. |
| `new_to_brand_ecp_detail_page_view` | FLOAT | Coût effectif par vue de page produit nouveau client pour la marque (new-to-brand), calculé en divisant le coût par les vues de page produit new-to-brand. |
| `new_to_brand_purchases` | INTEGER | Nombre de premières commandes de produits de la marque sur une fenêtre de rattrapage d'un an, issues d'un clic ou d'une vue d'annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_purchases_clicks` | INTEGER | Nombre de premières commandes de produits de la marque sur une fenêtre de rattrapage d'un an, issues d'un clic sur une annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_purchases_percentage` | FLOAT | Pourcentage des commandes totales qui sont des commandes new-to-brand dans les 14 jours suivant un clic sur une annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_purchases_rate` | FLOAT | Pourcentage des commandes totales qui sont des commandes new-to-brand. Non disponible pour les vendors de livres. |
| `new_to_brand_sales` | FLOAT | Valeur totale des ventes à de nouveaux clients de la marque dans les 14 jours suivant un clic ou une vue sur l'annonce. Non disponible pour les vendeurs de livres. |
| `new_to_brand_sales_clicks` | FLOAT | Valeur totale des ventes à de nouveaux clients de la marque dans les 14 jours suivant un clic sur l'annonce. Non disponible pour les vendeurs de livres. |
| `new_to_brand_sales_percentage` | FLOAT | Part des ventes totales issue d'achats par de nouveaux clients de la marque dans les 14 jours suivant un clic sur l'annonce. Non disponible pour les vendeurs de livres. Identique à newToBrandSalesPercentage14d. |
| `new_to_brand_units_sold` | INTEGER | Nombre total d'unités attribuées commandées dans le cadre de ventes new-to-brand dans les 14 jours suivant un clic ou une vue d'annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_units_sold_clicks` | INTEGER | Nombre total d'unités attribuées commandées dans le cadre de ventes new-to-brand dans les 14 jours suivant un clic sur une annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_units_sold_percentage` | FLOAT | Pourcentage du total des unités attribuées commandées dans les 14 jours suivant un clic sur l'annonce qui relèvent d'un achat par un nouveau client de la marque. Non disponible pour les vendeurs de livres. Identique à newToBrandUnitsSoldPercentage14d. |
| `purchases` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `purchases_clicks` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic sur l'annonce. |
| `purchases_promoted` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic ou une vue sur l'annonce, pour lesquels le `SKU` acheté était le même que le `SKU` promu. Identique à purchasesSameSku14d. |
| `qualified_borrows` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `qualified_borrows_from_clicks` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `royalty_qualified_borrows` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `royalty_qualified_borrows_from_clicks` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont cliqué sur l'annonce, téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `sales` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `sales_clicks` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce. |
| `sales_promoted` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic ou une vue sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. Identique à attributedSales14dSameSKU. |
| `top_of_search_impression_share` | FLOAT | Pourcentage d'impressions en haut des résultats de recherche obtenues parmi toutes les impressions en haut des résultats de recherche éligibles sur une plage de dates donnée. Plusieurs facteurs déterminent l'éligibilité d'une impression, dont le statut de la campagne et le statut du ciblage. |
| `units_sold` | INTEGER | Nombre d'unités vendues attribuées dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `units_sold_clicks` | INTEGER | Nombre d'unités vendues attribuées dans les 14 jours suivant un clic sur l'annonce. |
| `video5_second_view_rate` | FLOAT | Pourcentage d'impressions où le client a regardé la vidéo en entier ou 5 secondes de la vidéo (selon ce qui est le plus court). Métrique propre aux vidéos Sponsored Brands et Sponsored Products. |
| `video5_second_views` | INTEGER | Nombre d'impressions où le client a regardé la vidéo en entier ou 5 secondes (selon ce qui est le plus court). Métrique propre aux vidéos Sponsored Brands et Sponsored Products. |
| `video_complete_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 100 %. |
| `video_first_quartile_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 25 %. |
| `video_midpoint_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 50 %. |
| `video_third_quartile_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 75 %. |
| `video_unmutes` | INTEGER | Nombre d'impressions où un client a réactivé le son de la vidéo. |
| `view_click_through_rate` | FLOAT | Taux de clic pour les vues (clics divisés par vues). |
| `viewability_rate` | FLOAT | Taux de vue (vtr). Vues divisées par les impressions. |
| `viewable_impressions` | INTEGER | Nombre d'impressions conformes à la norme de visibilité du Media Ratings Council (MRC). Détails sur la visibilité : https://advertising.amazon.com/library/guides/viewability. |

</details>

### SD Advertised Product Report

Performances des produits annoncés Sponsored Display (API v3). Analyser la performance des produits promus Sponsored Display par ASIN.

Table: `sd_advertised_product_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport |
| `campaign_id` (clé) | STRING | ID de la campagne |
| `ad_group_id` (clé) | STRING | ID du groupe d'annonces |
| `ad_id` (clé) | STRING | ID de l'annonce |
| `advertised_asin` (clé) | STRING | ASIN promu |
| `ad_group_name` | STRING | Nom du groupe d'annonces tel que saisi par l'annonceur. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Total des impressions |
| `clicks` | INTEGER | Total des clics |
| `cost` | FLOAT | Coût total |
| `sales` | FLOAT | Total des ventes attribuées (post-view compris) |
| `purchases` | INTEGER | Total des achats attribués (post-view compris) |
| `add_to_cart` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits d'une marque, attribué à une vue ou un clic sur l'annonce. |
| `add_to_cart_clicks` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits d'une marque, attribué à un clic sur l'annonce. |
| `add_to_cart_rate` | FLOAT | Calculé en divisant addToCart par les impressions. |
| `add_to_cart_views` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits de la marque, attribué à une vue de l'annonce. |
| `add_to_list` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à une vue ou un clic sur l'annonce. Utiliser Total ATL pour voir toutes les conversions des produits de la marque. |
| `add_to_list_from_clicks` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à un clic sur l'annonce. |
| `add_to_list_from_views` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à une vue de l'annonce. |
| `qualified_borrows` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `qualified_borrows_from_clicks` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `qualified_borrows_from_views` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `royalty_qualified_borrows` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `royalty_qualified_borrows_from_clicks` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont cliqué sur l'annonce, téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `royalty_qualified_borrows_from_views` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont vu l'annonce, téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `branded_searches` | INTEGER | Nombre de recherches incluant le nom de votre marque, effectuées dans les 14 jours suivant un clic ou une vue d'annonce. |
| `branded_searches_clicks` | INTEGER | Nombre de recherches incluant le nom de votre marque, effectuées dans les 14 jours suivant un clic sur une annonce. |
| `branded_searches_views` | INTEGER | Nombre de fois où des acheteurs ont recherché une marque promue dans la campagne, attribué à une vue d'annonce. |
| `branded_search_rate` | FLOAT | Taux de recherches de marque rapporté au nombre d'impressions. (BS/Impressions) |
| `detail_page_views` | INTEGER | Nombre de vues de pages produit survenues dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `detail_page_views_clicks` | INTEGER | Nombre de vues de pages produit survenues dans les 14 jours suivant un clic sur l'annonce. |
| `e_cp_add_to_cart` | FLOAT | Coût effectif par ajout au panier, calculé en divisant le coût par les ajouts au panier. |
| `impressions_views` | INTEGER | Nombre d'impressions conformes à la norme de visibilité du Media Ratings Council (MRC). Détails sur la visibilité : https://advertising.amazon.com/library/guides/viewability. |
| `kindle_edition_normalized_pages_read` | INTEGER | Nombre de pages normalisées d'édition Kindle lues attribuées, dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `kindle_edition_normalized_pages_read_from_clicks` | INTEGER | Nombre de pages normalisées d'édition Kindle lues attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `kindle_edition_normalized_pages_read_from_views` | INTEGER |  |
| `kindle_edition_normalized_pages_royalties` | FLOAT | Redevances estimées des pages normalisées estimées de l'édition Kindle attribuées, dans les 14 jours suivant un clic ou une vue de l'annonce. |
| `kindle_edition_normalized_pages_royalties_from_clicks` | FLOAT | Redevances estimées des pages normalisées estimées de l'édition Kindle attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `kindle_edition_normalized_pages_royalties_from_views` | FLOAT | Redevances estimées des pages normalisées estimées de l'édition Kindle attribuées, dans les 14 jours suivant une vue de l'annonce. |
| `new_to_brand_purchases` | INTEGER | Nombre de premières commandes de produits de la marque sur une fenêtre de rattrapage d'un an, issues d'un clic ou d'une vue d'annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_purchases_clicks` | INTEGER | Nombre de premières commandes de produits de la marque sur une fenêtre de rattrapage d'un an, issues d'un clic sur une annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_sales_clicks` | FLOAT | Valeur totale des ventes à de nouveaux clients de la marque dans les 14 jours suivant un clic sur l'annonce. Non disponible pour les vendeurs de livres. |
| `new_to_brand_units_sold` | INTEGER | Nombre total d'unités attribuées commandées dans le cadre de ventes new-to-brand dans les 14 jours suivant un clic ou une vue d'annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_units_sold_clicks` | INTEGER | Nombre total d'unités attribuées commandées dans le cadre de ventes new-to-brand dans les 14 jours suivant un clic sur une annonce. Non disponible pour les vendors de livres. |
| `purchases_clicks` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic sur l'annonce. |
| `purchases_promoted_clicks` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic sur l'annonce, pour lesquels le `SKU` acheté était le même que le `SKU` promu. |
| `sales_clicks` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce. |
| `sales_promoted_clicks` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. |
| `units_sold` | INTEGER | Nombre d'unités vendues attribuées dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `units_sold_clicks` | INTEGER | Nombre d'unités vendues attribuées dans les 14 jours suivant un clic sur l'annonce. |
| `video_complete_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 100 %. |
| `video_first_quartile_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 25 %. |
| `video_midpoint_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 50 %. |
| `video_third_quartile_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 75 %. |
| `video_unmutes` | INTEGER | Nombre d'impressions où un client a réactivé le son de la vidéo. |
| `viewability_rate` | FLOAT | Taux de vue (vtr). Vues divisées par les impressions. |
| `view_click_through_rate` | FLOAT | Taux de clic pour les vues (clics divisés par vues). |

</details>

### SD Campaign Report

Métriques de performance Sponsored Display au niveau de la campagne (API v3). Analyser la performance des campagnes Sponsored Display : impressions, clics, coût et ventes attribuées.

Table: `sd_campaign_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport |
| `campaign_id` (clé) | STRING | ID de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `campaign_budget_currency_code` | STRING | Code de la devise associée à la campagne. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Total des impressions |
| `clicks` | INTEGER | Total des clics |
| `cost` | FLOAT | Coût total |
| `sales` | FLOAT | Total des ventes attribuées (post-view compris) |
| `purchases` | INTEGER | Total des achats attribués (post-view compris) |
| `sales_promoted_clicks` | FLOAT | Ventes de produits promus attribuées aux clics |
| `purchases_promoted_clicks` | INTEGER | Achats de produits promus attribués aux clics |
| `add_to_cart` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits d'une marque, attribué à une vue ou un clic sur l'annonce. |
| `add_to_cart_clicks` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits d'une marque, attribué à un clic sur l'annonce. |
| `add_to_cart_rate` | FLOAT | Calculé en divisant addToCart par les impressions. |
| `add_to_cart_views` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits de la marque, attribué à une vue de l'annonce. |
| `add_to_list` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à une vue ou un clic sur l'annonce. Utiliser Total ATL pour voir toutes les conversions des produits de la marque. |
| `add_to_list_from_clicks` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à un clic sur l'annonce. |
| `add_to_list_from_views` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à une vue de l'annonce. |
| `qualified_borrows` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `qualified_borrows_from_clicks` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `qualified_borrows_from_views` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `royalty_qualified_borrows` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `royalty_qualified_borrows_from_clicks` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont cliqué sur l'annonce, téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `royalty_qualified_borrows_from_views` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont vu l'annonce, téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `branded_searches` | INTEGER | Nombre de recherches incluant le nom de votre marque, effectuées dans les 14 jours suivant un clic ou une vue d'annonce. |
| `branded_searches_clicks` | INTEGER | Nombre de recherches incluant le nom de votre marque, effectuées dans les 14 jours suivant un clic sur une annonce. |
| `branded_searches_views` | INTEGER | Nombre de fois où des acheteurs ont recherché une marque promue dans la campagne, attribué à une vue d'annonce. |
| `branded_search_rate` | FLOAT | Taux de recherches de marque rapporté au nombre d'impressions. (BS/Impressions) |
| `detail_page_views` | INTEGER | Nombre de vues de pages produit survenues dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `detail_page_views_clicks` | INTEGER | Nombre de vues de pages produit survenues dans les 14 jours suivant un clic sur l'annonce. |
| `e_cp_add_to_cart` | FLOAT | Coût effectif par ajout au panier, calculé en divisant le coût par les ajouts au panier. |
| `e_cp_brand_search` | FLOAT | Coût effectif (moyen) d'acquisition d'une recherche de marque (Branded Search). |
| `impressions_views` | INTEGER | Nombre d'impressions conformes à la norme de visibilité du Media Ratings Council (MRC). Détails sur la visibilité : https://advertising.amazon.com/library/guides/viewability. |
| `kindle_edition_normalized_pages_read` | INTEGER | Nombre de pages normalisées d'édition Kindle lues attribuées, dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `kindle_edition_normalized_pages_read_from_clicks` | INTEGER | Nombre de pages normalisées d'édition Kindle lues attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `kindle_edition_normalized_pages_read_from_views` | INTEGER |  |
| `kindle_edition_normalized_pages_royalties` | FLOAT | Redevances estimées des pages normalisées estimées de l'édition Kindle attribuées, dans les 14 jours suivant un clic ou une vue de l'annonce. |
| `kindle_edition_normalized_pages_royalties_from_clicks` | FLOAT | Redevances estimées des pages normalisées estimées de l'édition Kindle attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `kindle_edition_normalized_pages_royalties_from_views` | FLOAT | Redevances estimées des pages normalisées estimées de l'édition Kindle attribuées, dans les 14 jours suivant une vue de l'annonce. |
| `new_to_brand_purchases` | INTEGER | Nombre de premières commandes de produits de la marque sur une fenêtre de rattrapage d'un an, issues d'un clic ou d'une vue d'annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_purchases_clicks` | INTEGER | Nombre de premières commandes de produits de la marque sur une fenêtre de rattrapage d'un an, issues d'un clic sur une annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_sales_clicks` | FLOAT | Valeur totale des ventes à de nouveaux clients de la marque dans les 14 jours suivant un clic sur l'annonce. Non disponible pour les vendeurs de livres. |
| `new_to_brand_units_sold` | INTEGER | Nombre total d'unités attribuées commandées dans le cadre de ventes new-to-brand dans les 14 jours suivant un clic ou une vue d'annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_units_sold_clicks` | INTEGER | Nombre total d'unités attribuées commandées dans le cadre de ventes new-to-brand dans les 14 jours suivant un clic sur une annonce. Non disponible pour les vendors de livres. |
| `purchases_clicks` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic sur l'annonce. |
| `sales_clicks` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce. |
| `units_sold` | INTEGER | Nombre d'unités vendues attribuées dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `units_sold_clicks` | INTEGER | Nombre d'unités vendues attribuées dans les 14 jours suivant un clic sur l'annonce. |
| `video_complete_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 100 %. |
| `video_first_quartile_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 25 %. |
| `video_midpoint_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 50 %. |
| `video_third_quartile_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 75 %. |
| `video_unmutes` | INTEGER | Nombre d'impressions où un client a réactivé le son de la vidéo. |
| `viewability_rate` | FLOAT | Taux de vue (vtr). Vues divisées par les impressions. |
| `view_click_through_rate` | FLOAT | Taux de clic pour les vues (clics divisés par vues). |

</details>

### SD Campaign Target Report

Performances des campagnes Sponsored Display ventilées par ASIN cible correspondant. Performances des campagnes Sponsored Display ventilées par ASIN cible correspondant.

Table: `sd_campaign_target_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_budget_currency_code` | STRING | Code de la devise associée à la campagne. |
| `campaign_id` (clé) | STRING | ID associé à une campagne. |
| `campaign_name` | STRING | Nom associé à une campagne. |
| `date` (clé) | DATE | Date de l'activité publicitaire, au format AAAA-MM-JJ. |
| `matched_target_asin` (clé) | STRING | `ASIN` associé à la page produit sur laquelle une annonce Sponsored Display est apparue. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `add_to_cart` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits d'une marque, attribué à une vue ou un clic sur l'annonce. |
| `add_to_cart_clicks` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits d'une marque, attribué à un clic sur l'annonce. |
| `add_to_cart_rate` | FLOAT | Calculé en divisant addToCart par les impressions. |
| `add_to_cart_views` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits de la marque, attribué à une vue de l'annonce. |
| `add_to_list` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à une vue ou un clic sur l'annonce. Utiliser Total ATL pour voir toutes les conversions des produits de la marque. |
| `add_to_list_from_clicks` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à un clic sur l'annonce. |
| `add_to_list_from_views` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à une vue de l'annonce. |
| `qualified_borrows` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `qualified_borrows_from_clicks` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `qualified_borrows_from_views` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `royalty_qualified_borrows` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `royalty_qualified_borrows_from_clicks` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont cliqué sur l'annonce, téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `royalty_qualified_borrows_from_views` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont vu l'annonce, téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `branded_searches` | INTEGER | Nombre de recherches incluant le nom de votre marque, effectuées dans les 14 jours suivant un clic ou une vue d'annonce. |
| `branded_searches_clicks` | INTEGER | Nombre de recherches incluant le nom de votre marque, effectuées dans les 14 jours suivant un clic sur une annonce. |
| `branded_searches_views` | INTEGER | Nombre de fois où des acheteurs ont recherché une marque promue dans la campagne, attribué à une vue d'annonce. |
| `branded_search_rate` | FLOAT | Taux de recherches de marque rapporté au nombre d'impressions. (BS/Impressions) |
| `clicks` | INTEGER | Nombre total de clics sur une annonce. |
| `cost` | FLOAT | Coût total des clics sur les annonces. |
| `detail_page_views` | INTEGER | Nombre de vues de pages produit survenues dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `detail_page_views_clicks` | INTEGER | Nombre de vues de pages produit survenues dans les 14 jours suivant un clic sur l'annonce. |
| `e_cp_add_to_cart` | FLOAT | Coût effectif par ajout au panier, calculé en divisant le coût par les ajouts au panier. |
| `e_cp_brand_search` | FLOAT | Coût effectif (moyen) d'acquisition d'une recherche de marque (Branded Search). |
| `impressions` | INTEGER | Nombre total d'impressions publicitaires. |
| `impressions_views` | INTEGER | Nombre d'impressions conformes à la norme de visibilité du Media Ratings Council (MRC). Détails sur la visibilité : https://advertising.amazon.com/library/guides/viewability. |
| `kindle_edition_normalized_pages_read` | INTEGER | Nombre de pages normalisées d'édition Kindle lues attribuées, dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `kindle_edition_normalized_pages_read_from_clicks` | INTEGER | Nombre de pages normalisées d'édition Kindle lues attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `kindle_edition_normalized_pages_read_from_views` | INTEGER |  |
| `kindle_edition_normalized_pages_royalties` | FLOAT | Redevances estimées des pages normalisées estimées de l'édition Kindle attribuées, dans les 14 jours suivant un clic ou une vue de l'annonce. |
| `kindle_edition_normalized_pages_royalties_from_clicks` | FLOAT | Redevances estimées des pages normalisées estimées de l'édition Kindle attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `kindle_edition_normalized_pages_royalties_from_views` | FLOAT | Redevances estimées des pages normalisées estimées de l'édition Kindle attribuées, dans les 14 jours suivant une vue de l'annonce. |
| `new_to_brand_purchases` | INTEGER | Nombre de premières commandes de produits de la marque sur une fenêtre de rattrapage d'un an, issues d'un clic ou d'une vue d'annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_purchases_clicks` | INTEGER | Nombre de premières commandes de produits de la marque sur une fenêtre de rattrapage d'un an, issues d'un clic sur une annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_sales_clicks` | FLOAT | Valeur totale des ventes à de nouveaux clients de la marque dans les 14 jours suivant un clic sur l'annonce. Non disponible pour les vendeurs de livres. |
| `new_to_brand_units_sold` | INTEGER | Nombre total d'unités attribuées commandées dans le cadre de ventes new-to-brand dans les 14 jours suivant un clic ou une vue d'annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_units_sold_clicks` | INTEGER | Nombre total d'unités attribuées commandées dans le cadre de ventes new-to-brand dans les 14 jours suivant un clic sur une annonce. Non disponible pour les vendors de livres. |
| `purchases` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `purchases_clicks` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic sur l'annonce. |
| `purchases_promoted_clicks` | FLOAT | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic sur l'annonce, pour lesquels le `SKU` acheté était le même que le `SKU` promu. |
| `sales` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `sales_clicks` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce. |
| `sales_promoted_clicks` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. |
| `units_sold` | INTEGER | Nombre d'unités vendues attribuées dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `units_sold_clicks` | INTEGER | Nombre d'unités vendues attribuées dans les 14 jours suivant un clic sur l'annonce. |
| `video_complete_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 100 %. |
| `video_first_quartile_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 25 %. |
| `video_midpoint_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 50 %. |
| `video_third_quartile_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 75 %. |
| `video_unmutes` | INTEGER | Nombre d'impressions où un client a réactivé le son de la vidéo. |
| `viewability_rate` | FLOAT | Taux de vue (vtr). Vues divisées par les impressions. |
| `view_click_through_rate` | FLOAT | Taux de clic pour les vues (clics divisés par vues). |

</details>

### SD Gross and Invalids Report

Métriques de trafic brut et invalide Sponsored Display (API v3). Analyser les métriques de trafic brut Sponsored Display.

Table: `sd_gross_and_invalids_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport |
| `campaign_id` (clé) | STRING | ID de la campagne |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Total des impressions |
| `clicks` | INTEGER | Total des clics |
| `gross_impressions` | INTEGER | Impressions brutes avant filtrage du trafic invalide |
| `gross_clicks` | INTEGER | Clics bruts avant filtrage du trafic invalide |
| `invalid_impressions` | INTEGER | Impressions invalides filtrées |
| `invalid_clicks` | INTEGER | Clics invalides filtrés |

</details>

### SD Purchased Product Report

Performances des produits achetés Sponsored Display (API v3). Analyser la performance des produits achetés Sponsored Display.

Table: `sd_purchased_product_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport |
| `campaign_id` (clé) | STRING | ID de la campagne |
| `ad_group_id` (clé) | STRING | ID du groupe d'annonces |
| `promoted_asin` (clé) | STRING | ASIN mis en avant dans la publicité |
| `purchased_asin` (clé) | STRING | ASIN acheté (effet de halo de la marque) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `sales_brand_halo` | FLOAT | Ventes par effet de halo de marque (ASIN non promus) |
| `conversions_brand_halo` | INTEGER | Conversions par effet de halo de marque (ASIN non promus) |

</details>

### SD Targeting Report

Métriques de performance du ciblage Sponsored Display (API v3). Analyser la performance du ciblage Sponsored Display.

Table: `sd_targeting_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport |
| `campaign_id` (clé) | STRING | ID de la campagne |
| `ad_group_id` (clé) | STRING | ID du groupe d'annonces |
| `targeting_id` (clé) | STRING | ID de la cible |
| `targeting_expression` | STRING | Expression de ciblage |
| `ad_group_name` | STRING | Nom du groupe d'annonces tel que saisi par l'annonceur. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Total des impressions |
| `clicks` | INTEGER | Total des clics |
| `cost` | FLOAT | Coût total |
| `sales` | FLOAT | Total des ventes attribuées (post-view compris) |
| `purchases` | INTEGER | Total des achats attribués (post-view compris) |
| `add_to_cart` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits d'une marque, attribué à une vue ou un clic sur l'annonce. |
| `add_to_cart_clicks` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits d'une marque, attribué à un clic sur l'annonce. |
| `add_to_cart_rate` | FLOAT | Calculé en divisant addToCart par les impressions. |
| `add_to_cart_views` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits de la marque, attribué à une vue de l'annonce. |
| `add_to_list` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à une vue ou un clic sur l'annonce. Utiliser Total ATL pour voir toutes les conversions des produits de la marque. |
| `add_to_list_from_clicks` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à un clic sur l'annonce. |
| `add_to_list_from_views` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à une vue de l'annonce. |
| `qualified_borrows` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `qualified_borrows_from_clicks` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `qualified_borrows_from_views` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `royalty_qualified_borrows` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `royalty_qualified_borrows_from_clicks` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont cliqué sur l'annonce, téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `royalty_qualified_borrows_from_views` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont vu l'annonce, téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `branded_searches` | INTEGER | Nombre de recherches incluant le nom de votre marque, effectuées dans les 14 jours suivant un clic ou une vue d'annonce. |
| `branded_searches_clicks` | INTEGER | Nombre de recherches incluant le nom de votre marque, effectuées dans les 14 jours suivant un clic sur une annonce. |
| `branded_searches_views` | INTEGER | Nombre de fois où des acheteurs ont recherché une marque promue dans la campagne, attribué à une vue d'annonce. |
| `branded_search_rate` | FLOAT | Taux de recherches de marque rapporté au nombre d'impressions. (BS/Impressions) |
| `detail_page_views` | INTEGER | Nombre de vues de pages produit survenues dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `detail_page_views_clicks` | INTEGER | Nombre de vues de pages produit survenues dans les 14 jours suivant un clic sur l'annonce. |
| `e_cp_add_to_cart` | FLOAT | Coût effectif par ajout au panier, calculé en divisant le coût par les ajouts au panier. |
| `e_cp_brand_search` | FLOAT | Coût effectif (moyen) d'acquisition d'une recherche de marque (Branded Search). |
| `impressions_views` | INTEGER | Nombre d'impressions conformes à la norme de visibilité du Media Ratings Council (MRC). Détails sur la visibilité : https://advertising.amazon.com/library/guides/viewability. |
| `kindle_edition_normalized_pages_read` | INTEGER | Nombre de pages normalisées d'édition Kindle lues attribuées, dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `kindle_edition_normalized_pages_read_from_clicks` | INTEGER | Nombre de pages normalisées d'édition Kindle lues attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `kindle_edition_normalized_pages_read_from_views` | INTEGER |  |
| `kindle_edition_normalized_pages_royalties` | FLOAT | Redevances estimées des pages normalisées estimées de l'édition Kindle attribuées, dans les 14 jours suivant un clic ou une vue de l'annonce. |
| `kindle_edition_normalized_pages_royalties_from_clicks` | FLOAT | Redevances estimées des pages normalisées estimées de l'édition Kindle attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `kindle_edition_normalized_pages_royalties_from_views` | FLOAT | Redevances estimées des pages normalisées estimées de l'édition Kindle attribuées, dans les 14 jours suivant une vue de l'annonce. |
| `new_to_brand_purchases` | INTEGER | Nombre de premières commandes de produits de la marque sur une fenêtre de rattrapage d'un an, issues d'un clic ou d'une vue d'annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_purchases_clicks` | INTEGER | Nombre de premières commandes de produits de la marque sur une fenêtre de rattrapage d'un an, issues d'un clic sur une annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_sales_clicks` | FLOAT | Valeur totale des ventes à de nouveaux clients de la marque dans les 14 jours suivant un clic sur l'annonce. Non disponible pour les vendeurs de livres. |
| `new_to_brand_units_sold` | INTEGER | Nombre total d'unités attribuées commandées dans le cadre de ventes new-to-brand dans les 14 jours suivant un clic ou une vue d'annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_units_sold_clicks` | INTEGER | Nombre total d'unités attribuées commandées dans le cadre de ventes new-to-brand dans les 14 jours suivant un clic sur une annonce. Non disponible pour les vendors de livres. |
| `purchases_clicks` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic sur l'annonce. |
| `purchases_promoted_clicks` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic sur l'annonce, pour lesquels le `SKU` acheté était le même que le `SKU` promu. |
| `sales_clicks` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce. |
| `sales_promoted_clicks` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. |
| `units_sold` | INTEGER | Nombre d'unités vendues attribuées dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `units_sold_clicks` | INTEGER | Nombre d'unités vendues attribuées dans les 14 jours suivant un clic sur l'annonce. |
| `video_complete_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 100 %. |
| `video_first_quartile_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 25 %. |
| `video_midpoint_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 50 %. |
| `video_third_quartile_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 75 %. |
| `video_unmutes` | INTEGER | Nombre d'impressions où un client a réactivé le son de la vidéo. |
| `viewability_rate` | FLOAT | Taux de vue (vtr). Vues divisées par les impressions. |
| `view_click_through_rate` | FLOAT | Taux de clic pour les vues (clics divisés par vues). |

</details>

### SP Ad Group Report

Métriques de performance Sponsored Products au niveau du groupe d'annonces (API v3). Analyser la performance des groupes d'annonces Sponsored Products : impressions, clics, coût et ventes attribuées.

Table: `sp_adgroup_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport |
| `campaign_id` (clé) | STRING | ID de la campagne |
| `ad_group_id` (clé) | STRING | ID du groupe d'annonces |
| `ad_group_name` | STRING | Nom du groupe d'annonces |
| `campaign_bidding_strategy` | STRING | Stratégie d'enchères associée à une campagne. |
| `campaign_name` | STRING | Nom associé à une campagne. |
| `campaign_status` | STRING | Statut d'une campagne. |
| `campaign_budget_amount` | FLOAT | Budget total alloué à la campagne. |
| `campaign_budget_type` | STRING | Type de budget : quotidien ou sur toute la durée. |
| `campaign_rule_based_budget_amount` | FLOAT | Valeur du budget basé sur des règles pour une campagne. |
| `campaign_applicable_budget_rule_id` | STRING | ID associé à la règle de budget active d'une campagne. |
| `campaign_applicable_budget_rule_name` | STRING | Nom associé à la règle de budget active d'une campagne. |
| `campaign_budget_currency_code` | STRING | Code de la devise associée à la campagne. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Total des impressions |
| `clicks` | INTEGER | Total des clics |
| `cost` | FLOAT | Coût total |
| `purchases7d` | INTEGER | Achats sous 7 jours |
| `sales7d` | FLOAT | Ventes sous 7 jours |
| `add_to_list` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à une vue ou un clic sur l'annonce. Utiliser Total ATL pour voir toutes les conversions des produits de la marque. |
| `qualified_borrows` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `royalty_qualified_borrows` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `purchases1d` | INTEGER | Nombre d'événements de conversion attribués survenus dans le jour suivant un clic sur l'annonce. |
| `purchases14d` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic sur l'annonce. |
| `purchases30d` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 30 jours suivant un clic sur l'annonce. |
| `purchases_same_sku1d` | INTEGER | Nombre d'événements de conversion attribués survenus dans le jour suivant un clic sur l'annonce, pour lesquels le `SKU` acheté était le même que le `SKU` promu. |
| `purchases_same_sku7d` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 7 jours suivant un clic sur l'annonce, pour lesquels le `SKU` acheté était le même que le `SKU` promu. |
| `purchases_same_sku14d` | INTEGER | Nombre d'événements de conversion attribués, survenus dans les 14 jours suivant un clic sur l'annonce, pour lesquels le `SKU` acheté est le `SKU` promu. Identique à purchasesPromoted. |
| `purchases_same_sku30d` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 30 jours suivant un clic sur l'annonce, pour lesquels le `SKU` acheté était le même que le `SKU` promu. |
| `units_sold_clicks1d` | INTEGER | Nombre total d'unités commandées dans le jour suivant un clic sur une annonce. |
| `units_sold_clicks7d` | INTEGER | Nombre total d'unités commandées dans les 7 jours suivant un clic sur une annonce. |
| `units_sold_clicks14d` | INTEGER | Nombre total d'unités vendues dans les 14 jours suivant un clic sur une annonce. |
| `units_sold_clicks30d` | INTEGER | Nombre total d'unités commandées dans les 30 jours suivant un clic sur une annonce. |
| `sales1d` | FLOAT | Valeur totale des ventes dans la journée suivant un clic sur l'annonce. |
| `sales14d` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce. Inclut les ventes attribuées aux clics et aux vues pour les campagnes `vCPM`, mais seulement les ventes attribuées aux clics pour les campagnes `CPC`. |
| `sales30d` | FLOAT | Valeur totale des ventes dans les 30 jours suivant un clic sur l'annonce. |
| `attributed_sales_same_sku1d` | FLOAT | Valeur totale des ventes dans la journée suivant un clic sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. |
| `attributed_sales_same_sku7d` | FLOAT | Valeur totale des ventes dans les 7 jours suivant un clic sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. |
| `attributed_sales_same_sku14d` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. |
| `attributed_sales_same_sku30d` | FLOAT | Valeur totale des ventes dans les 30 jours suivant un clic sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. |
| `units_sold_same_sku1d` | INTEGER | Nombre total d'unités commandées dans le jour suivant un clic sur une annonce, lorsque le `SKU` acheté était le même que le `SKU` annoncé. |
| `units_sold_same_sku7d` | INTEGER | Nombre total d'unités commandées dans les 7 jours suivant un clic sur une annonce, lorsque le `SKU` acheté était le même que le `SKU` annoncé. |
| `units_sold_same_sku14d` | INTEGER | Nombre total d'unités commandées dans les 14 jours suivant un clic sur une annonce, lorsque le `SKU` acheté était le même que le `SKU` annoncé. |
| `units_sold_same_sku30d` | INTEGER | Nombre total d'unités commandées dans les 30 jours suivant un clic sur une annonce, lorsque le `SKU` acheté était le même que le `SKU` annoncé. |
| `kindle_edition_normalized_pages_read14d` | INTEGER | Nombre de pages normalisées d'édition Kindle lues attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `kindle_edition_normalized_pages_royalties14d` | FLOAT | Redevances estimées des pages normalisées estimées de l'édition Kindle attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `cost_per_click` | FLOAT | Coût total divisé par le nombre total de clics. |
| `click_through_rate` | FLOAT | Clics divisés par impressions. |

</details>

### SP Advertised Product Report

Métriques de performance des produits annoncés Sponsored Products par ASIN. Métriques de performance des produits annoncés Sponsored Products par ASIN.

Table: `sp_advertised_product_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date de l'activité publicitaire, au format AAAA-MM-JJ. |
| `campaign_name` | STRING | Nom associé à une campagne. |
| `campaign_id` (clé) | STRING | ID associé à une campagne. |
| `ad_group_name` | STRING | Nom du groupe d'annonces tel que saisi par l'annonceur. |
| `ad_group_id` (clé) | STRING | ID numérique unique du groupe d'annonces. |
| `ad_id` | STRING | ID numérique unique de l'annonce. |
| `portfolio_id` | STRING | Portefeuille auquel la campagne est associée. |
| `campaign_budget_currency_code` | STRING | Code de la devise associée à la campagne. |
| `campaign_budget_type` | STRING | Type de budget : quotidien ou sur toute la durée. |
| `campaign_status` | STRING | Statut d'une campagne. |
| `advertised_asin` (clé) | STRING | `ASIN` ou ID d'offre du distributeur associé à un produit annoncé. Cette valeur peut différer en format et en longueur d'un `ASIN` standard de 10 caractères. |
| `advertised_sku` | STRING | `SKU` annoncé. Non disponible pour les vendors. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `add_to_list` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à une vue ou un clic sur l'annonce. Utiliser Total ATL pour voir toutes les conversions des produits de la marque. |
| `qualified_borrows` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `royalty_qualified_borrows` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `impressions` | INTEGER | Nombre total d'impressions publicitaires. |
| `clicks` | INTEGER | Nombre total de clics sur une annonce. |
| `cost_per_click` | FLOAT | Coût total divisé par le nombre total de clics. |
| `click_through_rate` | FLOAT | Clics divisés par impressions. |
| `cost` | FLOAT | Coût total des clics sur les annonces. |
| `campaign_budget_amount` | FLOAT | Budget total alloué à la campagne. |
| `purchases1d` | INTEGER | Nombre d'événements de conversion attribués survenus dans le jour suivant un clic sur l'annonce. |
| `purchases7d` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 7 jours suivant un clic sur l'annonce. |
| `purchases14d` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic sur l'annonce. |
| `purchases30d` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 30 jours suivant un clic sur l'annonce. |
| `purchases_same_sku1d` | INTEGER | Nombre d'événements de conversion attribués survenus dans le jour suivant un clic sur l'annonce, pour lesquels le `SKU` acheté était le même que le `SKU` promu. |
| `purchases_same_sku7d` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 7 jours suivant un clic sur l'annonce, pour lesquels le `SKU` acheté était le même que le `SKU` promu. |
| `purchases_same_sku14d` | INTEGER | Nombre d'événements de conversion attribués, survenus dans les 14 jours suivant un clic sur l'annonce, pour lesquels le `SKU` acheté est le `SKU` promu. Identique à purchasesPromoted. |
| `purchases_same_sku30d` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 30 jours suivant un clic sur l'annonce, pour lesquels le `SKU` acheté était le même que le `SKU` promu. |
| `units_sold_clicks1d` | INTEGER | Nombre total d'unités commandées dans le jour suivant un clic sur une annonce. |
| `units_sold_clicks7d` | INTEGER | Nombre total d'unités commandées dans les 7 jours suivant un clic sur une annonce. |
| `units_sold_clicks14d` | INTEGER | Nombre total d'unités vendues dans les 14 jours suivant un clic sur une annonce. |
| `units_sold_clicks30d` | INTEGER | Nombre total d'unités commandées dans les 30 jours suivant un clic sur une annonce. |
| `sales1d` | FLOAT | Valeur totale des ventes dans la journée suivant un clic sur l'annonce. |
| `sales7d` | FLOAT | Valeur totale des ventes dans les 7 jours suivant un clic sur l'annonce. |
| `sales14d` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce. Inclut les ventes attribuées aux clics et aux vues pour les campagnes `vCPM`, mais seulement les ventes attribuées aux clics pour les campagnes `CPC`. |
| `sales30d` | FLOAT | Valeur totale des ventes dans les 30 jours suivant un clic sur l'annonce. |
| `attributed_sales_same_sku1d` | FLOAT | Valeur totale des ventes dans la journée suivant un clic sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. |
| `attributed_sales_same_sku7d` | FLOAT | Valeur totale des ventes dans les 7 jours suivant un clic sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. |
| `attributed_sales_same_sku14d` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. |
| `attributed_sales_same_sku30d` | FLOAT | Valeur totale des ventes dans les 30 jours suivant un clic sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. |
| `sales_other_sku7d` | FLOAT | Valeur totale des ventes dans les 7 jours suivant un clic sur l'annonce, lorsque le `SKU` acheté est différent du `SKU` promu. |
| `units_sold_same_sku1d` | INTEGER | Nombre total d'unités commandées dans le jour suivant un clic sur une annonce, lorsque le `SKU` acheté était le même que le `SKU` annoncé. |
| `units_sold_same_sku7d` | INTEGER | Nombre total d'unités commandées dans les 7 jours suivant un clic sur une annonce, lorsque le `SKU` acheté était le même que le `SKU` annoncé. |
| `units_sold_same_sku14d` | INTEGER | Nombre total d'unités commandées dans les 14 jours suivant un clic sur une annonce, lorsque le `SKU` acheté était le même que le `SKU` annoncé. |
| `units_sold_same_sku30d` | INTEGER | Nombre total d'unités commandées dans les 30 jours suivant un clic sur une annonce, lorsque le `SKU` acheté était le même que le `SKU` annoncé. |
| `units_sold_other_sku7d` | INTEGER | Nombre total d'unités commandées dans les 7 jours suivant un clic sur une annonce, lorsque le `SKU` acheté était différent du `SKU` annoncé. |
| `kindle_edition_normalized_pages_read14d` | INTEGER | Nombre de pages normalisées d'édition Kindle lues attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `kindle_edition_normalized_pages_royalties14d` | FLOAT | Redevances estimées des pages normalisées estimées de l'édition Kindle attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `acos_clicks7d` | FLOAT | Coût publicitaire des ventes basé sur les achats effectués dans les 7 jours suivant un clic sur l'annonce. |
| `acos_clicks14d` | FLOAT | Coût publicitaire des ventes basé sur les achats effectués dans les 14 jours suivant un clic sur l'annonce. |
| `roas_clicks7d` | FLOAT | Retour sur dépenses publicitaires basé sur les achats réalisés dans les 7 jours suivant un clic sur l'annonce. |
| `roas_clicks14d` | FLOAT | Retour sur dépenses publicitaires basé sur les achats réalisés dans les 14 jours suivant un clic sur l'annonce. |

</details>

### SP Campaign Placement Report

Performances des campagnes Sponsored Products ventilées par emplacement publicitaire (Top of Search, Product Pages, Rest of Search). Performances des campagnes Sponsored Products ventilées par emplacement publicitaire (Top of Search, Product Pages, Rest of Search).

Table: `sp_campaign_placement_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date de l'activité publicitaire, au format AAAA-MM-JJ. |
| `campaign_bidding_strategy` | STRING | Stratégie d'enchères associée à une campagne. |
| `placement_classification` (clé) | STRING | Emplacement dans la page où une annonce est apparue. |
| `campaign_name` | STRING | Nom associé à une campagne. |
| `campaign_id` (clé) | STRING | ID associé à une campagne. |
| `campaign_status` | STRING | Statut d'une campagne. |
| `campaign_budget_type` | STRING | Type de budget : quotidien ou sur toute la durée. |
| `campaign_applicable_budget_rule_id` | STRING | ID associé à la règle de budget active d'une campagne. |
| `campaign_applicable_budget_rule_name` | STRING | Nom associé à la règle de budget active d'une campagne. |
| `campaign_budget_currency_code` | STRING | Code de la devise associée à la campagne. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre total d'impressions publicitaires. |
| `add_to_list` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à une vue ou un clic sur l'annonce. Utiliser Total ATL pour voir toutes les conversions des produits de la marque. |
| `qualified_borrows` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `royalty_qualified_borrows` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `clicks` | INTEGER | Nombre total de clics sur une annonce. |
| `cost` | FLOAT | Coût total des clics sur les annonces. |
| `purchases1d` | INTEGER | Nombre d'événements de conversion attribués survenus dans le jour suivant un clic sur l'annonce. |
| `purchases7d` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 7 jours suivant un clic sur l'annonce. |
| `purchases14d` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic sur l'annonce. |
| `purchases30d` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 30 jours suivant un clic sur l'annonce. |
| `purchases_same_sku1d` | INTEGER | Nombre d'événements de conversion attribués survenus dans le jour suivant un clic sur l'annonce, pour lesquels le `SKU` acheté était le même que le `SKU` promu. |
| `purchases_same_sku7d` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 7 jours suivant un clic sur l'annonce, pour lesquels le `SKU` acheté était le même que le `SKU` promu. |
| `purchases_same_sku14d` | INTEGER | Nombre d'événements de conversion attribués, survenus dans les 14 jours suivant un clic sur l'annonce, pour lesquels le `SKU` acheté est le `SKU` promu. Identique à purchasesPromoted. |
| `purchases_same_sku30d` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 30 jours suivant un clic sur l'annonce, pour lesquels le `SKU` acheté était le même que le `SKU` promu. |
| `units_sold_clicks1d` | INTEGER | Nombre total d'unités commandées dans le jour suivant un clic sur une annonce. |
| `units_sold_clicks7d` | INTEGER | Nombre total d'unités commandées dans les 7 jours suivant un clic sur une annonce. |
| `units_sold_clicks14d` | INTEGER | Nombre total d'unités vendues dans les 14 jours suivant un clic sur une annonce. |
| `units_sold_clicks30d` | INTEGER | Nombre total d'unités commandées dans les 30 jours suivant un clic sur une annonce. |
| `sales1d` | FLOAT | Valeur totale des ventes dans la journée suivant un clic sur l'annonce. |
| `sales7d` | FLOAT | Valeur totale des ventes dans les 7 jours suivant un clic sur l'annonce. |
| `sales14d` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce. Inclut les ventes attribuées aux clics et aux vues pour les campagnes `vCPM`, mais seulement les ventes attribuées aux clics pour les campagnes `CPC`. |
| `sales30d` | FLOAT | Valeur totale des ventes dans les 30 jours suivant un clic sur l'annonce. |
| `attributed_sales_same_sku1d` | FLOAT | Valeur totale des ventes dans la journée suivant un clic sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. |
| `attributed_sales_same_sku7d` | FLOAT | Valeur totale des ventes dans les 7 jours suivant un clic sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. |
| `attributed_sales_same_sku14d` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. |
| `attributed_sales_same_sku30d` | FLOAT | Valeur totale des ventes dans les 30 jours suivant un clic sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. |
| `units_sold_same_sku1d` | INTEGER | Nombre total d'unités commandées dans le jour suivant un clic sur une annonce, lorsque le `SKU` acheté était le même que le `SKU` annoncé. |
| `units_sold_same_sku7d` | INTEGER | Nombre total d'unités commandées dans les 7 jours suivant un clic sur une annonce, lorsque le `SKU` acheté était le même que le `SKU` annoncé. |
| `units_sold_same_sku14d` | INTEGER | Nombre total d'unités commandées dans les 14 jours suivant un clic sur une annonce, lorsque le `SKU` acheté était le même que le `SKU` annoncé. |
| `units_sold_same_sku30d` | INTEGER | Nombre total d'unités commandées dans les 30 jours suivant un clic sur une annonce, lorsque le `SKU` acheté était le même que le `SKU` annoncé. |
| `kindle_edition_normalized_pages_read14d` | INTEGER | Nombre de pages normalisées d'édition Kindle lues attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `kindle_edition_normalized_pages_royalties14d` | FLOAT | Redevances estimées des pages normalisées estimées de l'édition Kindle attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `cost_per_click` | FLOAT | Coût total divisé par le nombre total de clics. |
| `click_through_rate` | FLOAT | Clics divisés par impressions. |
| `campaign_budget_amount` | FLOAT | Budget total alloué à la campagne. |
| `campaign_rule_based_budget_amount` | FLOAT | Valeur du budget basé sur des règles pour une campagne. |
| `top_of_search_impression_share` | FLOAT | Pourcentage d'impressions en haut des résultats de recherche obtenues parmi toutes les impressions en haut des résultats de recherche éligibles sur une plage de dates donnée. Plusieurs facteurs déterminent l'éligibilité d'une impression, dont le statut de la campagne et le statut du ciblage. |

</details>

### SP Campaign Report

Métriques de performance Sponsored Products au niveau de la campagne (API v3). Analyser la performance des campagnes Sponsored Products : impressions, clics, coût et ventes attribuées.

Table: `sp_campaign_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport |
| `campaign_id` (clé) | STRING | ID de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `campaign_status` | STRING | Statut de la campagne |
| `campaign_budget_amount` | FLOAT | Budget de la campagne |
| `campaign_budget_type` | STRING | Type de budget |
| `campaign_budget_currency_code` | STRING | Code de la devise |
| `campaign_bidding_strategy` | STRING | Stratégie d'enchères associée à une campagne. |
| `campaign_applicable_budget_rule_id` | STRING | ID associé à la règle de budget active d'une campagne. |
| `campaign_applicable_budget_rule_name` | STRING | Nom associé à la règle de budget active d'une campagne. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Total des impressions |
| `clicks` | INTEGER | Total des clics |
| `cost` | FLOAT | Coût total |
| `cost_per_click` | FLOAT | Coût par clic |
| `click_through_rate` | FLOAT | Taux de clic |
| `purchases7d` | INTEGER | Achats sous 7 jours |
| `purchases14d` | INTEGER | Achats sous 14 jours |
| `sales7d` | FLOAT | Ventes sous 7 jours |
| `sales14d` | FLOAT | Ventes sous 14 jours |
| `units_sold_clicks7d` | INTEGER | Unités vendues suite à des clics dans les 7 jours |
| `top_of_search_impression_share` | FLOAT | Part d'impressions en haut des résultats de recherche |
| `add_to_list` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à une vue ou un clic sur l'annonce. Utiliser Total ATL pour voir toutes les conversions des produits de la marque. |
| `qualified_borrows` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `royalty_qualified_borrows` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `purchases1d` | INTEGER | Nombre d'événements de conversion attribués survenus dans le jour suivant un clic sur l'annonce. |
| `purchases30d` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 30 jours suivant un clic sur l'annonce. |
| `purchases_same_sku1d` | INTEGER | Nombre d'événements de conversion attribués survenus dans le jour suivant un clic sur l'annonce, pour lesquels le `SKU` acheté était le même que le `SKU` promu. |
| `purchases_same_sku7d` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 7 jours suivant un clic sur l'annonce, pour lesquels le `SKU` acheté était le même que le `SKU` promu. |
| `purchases_same_sku14d` | INTEGER | Nombre d'événements de conversion attribués, survenus dans les 14 jours suivant un clic sur l'annonce, pour lesquels le `SKU` acheté est le `SKU` promu. Identique à purchasesPromoted. |
| `purchases_same_sku30d` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 30 jours suivant un clic sur l'annonce, pour lesquels le `SKU` acheté était le même que le `SKU` promu. |
| `units_sold_clicks1d` | INTEGER | Nombre total d'unités commandées dans le jour suivant un clic sur une annonce. |
| `units_sold_clicks14d` | INTEGER | Nombre total d'unités vendues dans les 14 jours suivant un clic sur une annonce. |
| `units_sold_clicks30d` | INTEGER | Nombre total d'unités commandées dans les 30 jours suivant un clic sur une annonce. |
| `sales1d` | FLOAT | Valeur totale des ventes dans la journée suivant un clic sur l'annonce. |
| `sales30d` | FLOAT | Valeur totale des ventes dans les 30 jours suivant un clic sur l'annonce. |
| `attributed_sales_same_sku1d` | FLOAT | Valeur totale des ventes dans la journée suivant un clic sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. |
| `attributed_sales_same_sku7d` | FLOAT | Valeur totale des ventes dans les 7 jours suivant un clic sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. |
| `attributed_sales_same_sku14d` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. |
| `attributed_sales_same_sku30d` | FLOAT | Valeur totale des ventes dans les 30 jours suivant un clic sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. |
| `units_sold_same_sku1d` | INTEGER | Nombre total d'unités commandées dans le jour suivant un clic sur une annonce, lorsque le `SKU` acheté était le même que le `SKU` annoncé. |
| `units_sold_same_sku7d` | INTEGER | Nombre total d'unités commandées dans les 7 jours suivant un clic sur une annonce, lorsque le `SKU` acheté était le même que le `SKU` annoncé. |
| `units_sold_same_sku14d` | INTEGER | Nombre total d'unités commandées dans les 14 jours suivant un clic sur une annonce, lorsque le `SKU` acheté était le même que le `SKU` annoncé. |
| `units_sold_same_sku30d` | INTEGER | Nombre total d'unités commandées dans les 30 jours suivant un clic sur une annonce, lorsque le `SKU` acheté était le même que le `SKU` annoncé. |
| `kindle_edition_normalized_pages_read14d` | INTEGER | Nombre de pages normalisées d'édition Kindle lues attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `kindle_edition_normalized_pages_royalties14d` | FLOAT | Redevances estimées des pages normalisées estimées de l'édition Kindle attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `campaign_rule_based_budget_amount` | FLOAT | Valeur du budget basé sur des règles pour une campagne. |

</details>

### SP Gross and Invalids Report

Métriques de trafic brut et invalide Sponsored Products (API v3). Analyser les métriques de trafic brut et de trafic invalide Sponsored Products.

Table: `sp_gross_and_invalids_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport |
| `campaign_id` (clé) | STRING | ID de la campagne |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `gross_impressions` | INTEGER | Impressions brutes avant filtrage du trafic invalide |
| `gross_clicks` | INTEGER | Clics bruts avant filtrage du trafic invalide |
| `invalid_impressions` | INTEGER | Impressions invalides filtrées |
| `invalid_clicks` | INTEGER | Clics invalides filtrés |

</details>

### SP Purchased Product Report

Performances des produits achetés Sponsored Products (API v3). Analyser la performance des produits achetés Sponsored Products par ASIN.

Table: `sp_purchased_product_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport |
| `campaign_id` (clé) | STRING | ID de la campagne |
| `ad_group_id` (clé) | STRING | ID du groupe d'annonces |
| `keyword_id` (clé) | STRING | ID du mot-clé |
| `advertised_asin` (clé) | STRING | ASIN promu |
| `purchased_asin` (clé) | STRING | ASIN acheté |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `purchases7d` | INTEGER | Achats sous 7 jours |
| `sales7d` | FLOAT | Ventes sous 7 jours |
| `units_sold_clicks7d` | INTEGER | Unités vendues suite à des clics dans les 7 jours |

</details>

### SP Search Term Report

Performances Sponsored Products par terme de recherche client (API v3). Analyser la performance Sponsored Products par terme de recherche client.

Table: `sp_search_term_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport |
| `campaign_id` (clé) | STRING | ID de la campagne |
| `ad_group_id` (clé) | STRING | ID du groupe d'annonces |
| `keyword_id` (clé) | STRING | ID du mot-clé |
| `search_term` (clé) | STRING | Terme de recherche du client |
| `campaign_name` | STRING | Nom associé à une campagne. |
| `campaign_status` | STRING | Statut d'une campagne. |
| `campaign_budget_amount` | FLOAT | Budget total alloué à la campagne. |
| `campaign_budget_type` | STRING | Type de budget : quotidien ou sur toute la durée. |
| `campaign_budget_currency_code` | STRING | Code de la devise associée à la campagne. |
| `ad_group_name` | STRING | Nom du groupe d'annonces tel que saisi par l'annonceur. |
| `match_type` | STRING | Type de correspondance du mot-clé utilisé dans l'enchère. Pour les mots-clés : BROAD, PHRASE ou EXACT. Pour les rapports Sponsored Products, `keywordType` peut aussi contenir le type d'expression de ciblage : TARGETING_EXPRESSION ou TARGETING_EXPRESSION_PREDEFINED. La console Amazon Ads affiche « - » à la place de `TARGETING_EXPRESSION` ou `TARGETING_EXPRESSION_PREDEFINED` dans les rapports qu'elle génère. |
| `keyword` | STRING | Texte du mot-clé ou représentation de l'expression de ciblage (pour Sponsored Products). Pour les rapports de ciblage Sponsored Products, la même valeur est renvoyée dans la métrique targeting. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Total des impressions |
| `clicks` | INTEGER | Total des clics |
| `cost` | FLOAT | Coût total |
| `purchases7d` | INTEGER | Achats sous 7 jours |
| `sales7d` | FLOAT | Ventes sous 7 jours |
| `cost_per_click` | FLOAT | Coût total divisé par le nombre total de clics. |
| `click_through_rate` | FLOAT | Clics divisés par impressions. |
| `purchases1d` | INTEGER | Nombre d'événements de conversion attribués survenus dans le jour suivant un clic sur l'annonce. |
| `purchases14d` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic sur l'annonce. |
| `purchases30d` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 30 jours suivant un clic sur l'annonce. |
| `purchases_same_sku1d` | INTEGER | Nombre d'événements de conversion attribués survenus dans le jour suivant un clic sur l'annonce, pour lesquels le `SKU` acheté était le même que le `SKU` promu. |
| `purchases_same_sku7d` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 7 jours suivant un clic sur l'annonce, pour lesquels le `SKU` acheté était le même que le `SKU` promu. |
| `purchases_same_sku14d` | INTEGER | Nombre d'événements de conversion attribués, survenus dans les 14 jours suivant un clic sur l'annonce, pour lesquels le `SKU` acheté est le `SKU` promu. Identique à purchasesPromoted. |
| `purchases_same_sku30d` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 30 jours suivant un clic sur l'annonce, pour lesquels le `SKU` acheté était le même que le `SKU` promu. |
| `units_sold_clicks1d` | INTEGER | Nombre total d'unités commandées dans le jour suivant un clic sur une annonce. |
| `units_sold_clicks14d` | INTEGER | Nombre total d'unités vendues dans les 14 jours suivant un clic sur une annonce. |
| `units_sold_clicks30d` | INTEGER | Nombre total d'unités commandées dans les 30 jours suivant un clic sur une annonce. |
| `sales1d` | FLOAT | Valeur totale des ventes dans la journée suivant un clic sur l'annonce. |
| `sales14d` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce. Inclut les ventes attribuées aux clics et aux vues pour les campagnes `vCPM`, mais seulement les ventes attribuées aux clics pour les campagnes `CPC`. |
| `sales30d` | FLOAT | Valeur totale des ventes dans les 30 jours suivant un clic sur l'annonce. |
| `attributed_sales_same_sku1d` | FLOAT | Valeur totale des ventes dans la journée suivant un clic sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. |
| `attributed_sales_same_sku7d` | FLOAT | Valeur totale des ventes dans les 7 jours suivant un clic sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. |
| `attributed_sales_same_sku14d` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. |
| `attributed_sales_same_sku30d` | FLOAT | Valeur totale des ventes dans les 30 jours suivant un clic sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. |
| `sales_other_sku7d` | FLOAT | Valeur totale des ventes dans les 7 jours suivant un clic sur l'annonce, lorsque le `SKU` acheté est différent du `SKU` promu. |
| `units_sold_same_sku1d` | INTEGER | Nombre total d'unités commandées dans le jour suivant un clic sur une annonce, lorsque le `SKU` acheté était le même que le `SKU` annoncé. |
| `units_sold_same_sku7d` | INTEGER | Nombre total d'unités commandées dans les 7 jours suivant un clic sur une annonce, lorsque le `SKU` acheté était le même que le `SKU` annoncé. |
| `units_sold_same_sku14d` | INTEGER | Nombre total d'unités commandées dans les 14 jours suivant un clic sur une annonce, lorsque le `SKU` acheté était le même que le `SKU` annoncé. |
| `units_sold_same_sku30d` | INTEGER | Nombre total d'unités commandées dans les 30 jours suivant un clic sur une annonce, lorsque le `SKU` acheté était le même que le `SKU` annoncé. |
| `units_sold_other_sku7d` | INTEGER | Nombre total d'unités commandées dans les 7 jours suivant un clic sur une annonce, lorsque le `SKU` acheté était différent du `SKU` annoncé. |
| `kindle_edition_normalized_pages_read14d` | INTEGER | Nombre de pages normalisées d'édition Kindle lues attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `kindle_edition_normalized_pages_royalties14d` | FLOAT | Redevances estimées des pages normalisées estimées de l'édition Kindle attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `add_to_list` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à une vue ou un clic sur l'annonce. Utiliser Total ATL pour voir toutes les conversions des produits de la marque. |
| `qualified_borrows` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `royalty_qualified_borrows` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `acos_clicks7d` | FLOAT | Coût publicitaire des ventes basé sur les achats effectués dans les 7 jours suivant un clic sur l'annonce. |
| `acos_clicks14d` | FLOAT | Coût publicitaire des ventes basé sur les achats effectués dans les 14 jours suivant un clic sur l'annonce. |
| `roas_clicks7d` | FLOAT | Retour sur dépenses publicitaires basé sur les achats réalisés dans les 7 jours suivant un clic sur l'annonce. |
| `roas_clicks14d` | FLOAT | Retour sur dépenses publicitaires basé sur les achats réalisés dans les 14 jours suivant un clic sur l'annonce. |

</details>

### SP Targeting Report

Performances Sponsored Products par expression de ciblage (API v3). Analyser la performance Sponsored Products par expression de ciblage.

Table: `sp_targeting_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport |
| `campaign_id` (clé) | STRING | ID de la campagne |
| `ad_group_id` (clé) | STRING | ID du groupe d'annonces |
| `keyword_id` (clé) | STRING | ID du mot-clé |
| `keyword` | STRING | Texte du mot-clé |
| `match_type` (clé) | STRING | Type de correspondance |
| `targeting` (clé) | STRING | Expression de ciblage |
| `campaign_name` | STRING | Nom associé à une campagne. |
| `campaign_status` | STRING | Statut d'une campagne. |
| `campaign_budget_amount` | FLOAT | Budget total alloué à la campagne. |
| `campaign_budget_type` | STRING | Type de budget : quotidien ou sur toute la durée. |
| `campaign_budget_currency_code` | STRING | Code de la devise associée à la campagne. |
| `ad_group_name` | STRING | Nom du groupe d'annonces tel que saisi par l'annonceur. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Total des impressions |
| `clicks` | INTEGER | Total des clics |
| `cost` | FLOAT | Coût total |
| `purchases7d` | INTEGER | Achats sous 7 jours |
| `sales7d` | FLOAT | Ventes sous 7 jours |
| `cost_per_click` | FLOAT | Coût total divisé par le nombre total de clics. |
| `click_through_rate` | FLOAT | Clics divisés par impressions. |
| `purchases1d` | INTEGER | Nombre d'événements de conversion attribués survenus dans le jour suivant un clic sur l'annonce. |
| `purchases14d` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic sur l'annonce. |
| `purchases30d` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 30 jours suivant un clic sur l'annonce. |
| `purchases_same_sku1d` | INTEGER | Nombre d'événements de conversion attribués survenus dans le jour suivant un clic sur l'annonce, pour lesquels le `SKU` acheté était le même que le `SKU` promu. |
| `purchases_same_sku7d` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 7 jours suivant un clic sur l'annonce, pour lesquels le `SKU` acheté était le même que le `SKU` promu. |
| `purchases_same_sku14d` | INTEGER | Nombre d'événements de conversion attribués, survenus dans les 14 jours suivant un clic sur l'annonce, pour lesquels le `SKU` acheté est le `SKU` promu. Identique à purchasesPromoted. |
| `purchases_same_sku30d` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 30 jours suivant un clic sur l'annonce, pour lesquels le `SKU` acheté était le même que le `SKU` promu. |
| `units_sold_clicks1d` | INTEGER | Nombre total d'unités commandées dans le jour suivant un clic sur une annonce. |
| `units_sold_clicks14d` | INTEGER | Nombre total d'unités vendues dans les 14 jours suivant un clic sur une annonce. |
| `units_sold_clicks30d` | INTEGER | Nombre total d'unités commandées dans les 30 jours suivant un clic sur une annonce. |
| `sales1d` | FLOAT | Valeur totale des ventes dans la journée suivant un clic sur l'annonce. |
| `sales14d` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce. Inclut les ventes attribuées aux clics et aux vues pour les campagnes `vCPM`, mais seulement les ventes attribuées aux clics pour les campagnes `CPC`. |
| `sales30d` | FLOAT | Valeur totale des ventes dans les 30 jours suivant un clic sur l'annonce. |
| `attributed_sales_same_sku1d` | FLOAT | Valeur totale des ventes dans la journée suivant un clic sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. |
| `attributed_sales_same_sku7d` | FLOAT | Valeur totale des ventes dans les 7 jours suivant un clic sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. |
| `attributed_sales_same_sku14d` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. |
| `attributed_sales_same_sku30d` | FLOAT | Valeur totale des ventes dans les 30 jours suivant un clic sur l'annonce, lorsque le `SKU` acheté est le même que le `SKU` promu. |
| `sales_other_sku7d` | FLOAT | Valeur totale des ventes dans les 7 jours suivant un clic sur l'annonce, lorsque le `SKU` acheté est différent du `SKU` promu. |
| `units_sold_same_sku1d` | INTEGER | Nombre total d'unités commandées dans le jour suivant un clic sur une annonce, lorsque le `SKU` acheté était le même que le `SKU` annoncé. |
| `units_sold_same_sku7d` | INTEGER | Nombre total d'unités commandées dans les 7 jours suivant un clic sur une annonce, lorsque le `SKU` acheté était le même que le `SKU` annoncé. |
| `units_sold_same_sku14d` | INTEGER | Nombre total d'unités commandées dans les 14 jours suivant un clic sur une annonce, lorsque le `SKU` acheté était le même que le `SKU` annoncé. |
| `units_sold_same_sku30d` | INTEGER | Nombre total d'unités commandées dans les 30 jours suivant un clic sur une annonce, lorsque le `SKU` acheté était le même que le `SKU` annoncé. |
| `units_sold_other_sku7d` | INTEGER | Nombre total d'unités commandées dans les 7 jours suivant un clic sur une annonce, lorsque le `SKU` acheté était différent du `SKU` annoncé. |
| `kindle_edition_normalized_pages_read14d` | INTEGER | Nombre de pages normalisées d'édition Kindle lues attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `kindle_edition_normalized_pages_royalties14d` | FLOAT | Redevances estimées des pages normalisées estimées de l'édition Kindle attribuées, dans les 14 jours suivant un clic sur l'annonce. |
| `add_to_list` | INTEGER | Nombre de fois où des acheteurs ont ajouté un produit promu à une liste d'envies, une liste de cadeaux ou une liste de naissance ou de mariage, attribué à une vue ou un clic sur l'annonce. Utiliser Total ATL pour voir toutes les conversions des produits de la marque. |
| `qualified_borrows` | INTEGER | Nombre d'utilisateurs Kindle Unlimited ayant téléchargé le livre suite à l'exposition à l'annonce, pendant la fenêtre d'attribution, et en ayant lu un pourcentage dans cette fenêtre, ce qui déclenche le versement d'une redevance. Ne concerne que les annonceurs de livres. |
| `royalty_qualified_borrows` | INTEGER | Paiement de redevances estimé attribué aux utilisateurs Kindle Unlimited qui ont téléchargé le livre suite à l'exposition à l'annonce pendant la fenêtre d'attribution et en ont lu un certain pourcentage dans cette fenêtre, déclenchant une redevance. Pertinent pour les annonceurs de livres uniquement. |
| `acos_clicks7d` | FLOAT | Coût publicitaire des ventes basé sur les achats effectués dans les 7 jours suivant un clic sur l'annonce. |
| `acos_clicks14d` | FLOAT | Coût publicitaire des ventes basé sur les achats effectués dans les 14 jours suivant un clic sur l'annonce. |
| `roas_clicks7d` | FLOAT | Retour sur dépenses publicitaires basé sur les achats réalisés dans les 7 jours suivant un clic sur l'annonce. |
| `roas_clicks14d` | FLOAT | Retour sur dépenses publicitaires basé sur les achats réalisés dans les 14 jours suivant un clic sur l'annonce. |

</details>

### ST Ad Group Report

Métriques de performance Sponsored Television au niveau du groupe d'annonces. Métriques de performance Sponsored Television au niveau du groupe d'annonces.

Table: `st_adgroup_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date de l'activité publicitaire, au format AAAA-MM-JJ. |
| `portfolio_id` | STRING | Portefeuille auquel la campagne est associée. |
| `ad_group_name` | STRING | Nom du groupe d'annonces tel que saisi par l'annonceur. |
| `ad_group_id` (clé) | STRING | ID numérique unique du groupe d'annonces. |
| `ad_status` | STRING | Statut du groupe d'annonces. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `add_to_cart` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits d'une marque, attribué à une vue ou un clic sur l'annonce. |
| `add_to_cart_clicks` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits d'une marque, attribué à un clic sur l'annonce. |
| `add_to_cart_views` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits de la marque, attribué à une vue de l'annonce. |
| `branded_searches` | INTEGER | Nombre de recherches incluant le nom de votre marque, effectuées dans les 14 jours suivant un clic ou une vue d'annonce. |
| `branded_searches_clicks` | INTEGER | Nombre de recherches incluant le nom de votre marque, effectuées dans les 14 jours suivant un clic sur une annonce. |
| `branded_searches_views` | INTEGER | Nombre de fois où des acheteurs ont recherché une marque promue dans la campagne, attribué à une vue d'annonce. |
| `clicks` | INTEGER | Nombre total de clics sur une annonce. |
| `click_through_rate` | FLOAT | Clics divisés par impressions. |
| `cost` | FLOAT | Coût total des clics sur les annonces. |
| `cost_per_thousand_impressions` | FLOAT | Coût pour mille impressions. |
| `detail_page_views` | INTEGER | Nombre de vues de pages produit survenues dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `detail_page_views_clicks` | INTEGER | Nombre de vues de pages produit survenues dans les 14 jours suivant un clic sur l'annonce. |
| `detail_page_views_views` | INTEGER |  |
| `frequency_average` | FLOAT | Nombre moyen de fois où une annonce est diffusée auprès d'un individu/appareil/compte unique, calculé soit quotidiennement, soit sur les 6 derniers mois, selon l'unité de temps choisie (Daily ou Summary). |
| `household_frequency_average` | FLOAT | Nombre moyen de fois où une annonce est diffusée auprès d'un foyer, calculé soit quotidiennement, soit sur les 6 derniers mois, selon l'unité de temps choisie (Daily ou Summary). |
| `household_reach` | INTEGER | Nombre de foyers uniques auprès desquels une impression d'annonce est diffusée, compté soit quotidiennement, soit sur les 6 derniers mois, selon l'unité de temps choisie (Daily ou Summary). |
| `impressions` | INTEGER | Nombre total d'impressions publicitaires. |
| `new_to_brand_detail_page_view_clicks` | INTEGER | Nombre de vues de pages produit par de nouveaux clients de la marque, pour tous les produits de la marque, attribuées à un clic sur l'annonce. |
| `new_to_brand_detail_page_views` | INTEGER | Nombre de nouvelles vues de page produit par des acheteurs n'ayant pas consulté de page produit d'un `ASIN` de la même marque au cours des 365 derniers jours et ayant cliqué sur une annonce ou vu une annonce. |
| `new_to_brand_detail_page_view_views` | INTEGER | Nombre de vues de pages produit par de nouveaux clients de la marque, pour tous les produits de la marque, attribuées à une vue de l'annonce |
| `new_to_brand_purchases` | INTEGER | Nombre de premières commandes de produits de la marque sur une fenêtre de rattrapage d'un an, issues d'un clic ou d'une vue d'annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_purchases_clicks` | INTEGER | Nombre de premières commandes de produits de la marque sur une fenêtre de rattrapage d'un an, issues d'un clic sur une annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_purchases_views` | INTEGER | Nombre d'achats par de nouveaux clients de la marque attribués à une vue de l'annonce. |
| `new_to_brand_sales` | FLOAT | Valeur totale des ventes à de nouveaux clients de la marque dans les 14 jours suivant un clic ou une vue sur l'annonce. Non disponible pour les vendeurs de livres. |
| `new_to_brand_sales_clicks` | FLOAT | Valeur totale des ventes à de nouveaux clients de la marque dans les 14 jours suivant un clic sur l'annonce. Non disponible pour les vendeurs de livres. |
| `new_to_brand_sales_views` | FLOAT | Valeur totale des ventes à de nouveaux clients de la marque dans les 14 jours suivant une vue de l'annonce. |
| `purchases` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `purchases_clicks` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic sur l'annonce. |
| `purchases_views` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant une vue de l'annonce. |
| `reach` | INTEGER | Nombre d'utilisateurs uniques exposés aux annonces, compté soit quotidiennement, soit sur les 6 derniers mois, selon l'unité de temps choisie (Daily ou Summary) |
| `roas` | FLOAT | Retour sur dépenses publicitaires. |
| `sales` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `sales_clicks` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce. |
| `sales_views` | FLOAT | Valeur totale des ventes dans les 14 jours suivant une vue de l'annonce. |
| `units_sold` | INTEGER | Nombre d'unités vendues attribuées dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `units_sold_clicks` | INTEGER | Nombre d'unités vendues attribuées dans les 14 jours suivant un clic sur l'annonce. |
| `units_sold_views` | INTEGER | Nombre d'unités vendues attribuées dans les 14 jours suivant une vue de l'annonce. |
| `video_complete_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 100 %. |
| `video_first_quartile_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 25 %. |
| `video_midpoint_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 50 %. |
| `video_third_quartile_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 75 %. |

</details>

### ST Campaign Report

Métriques de performance Sponsored Television au niveau de la campagne. Métriques de performance Sponsored Television au niveau de la campagne.

Table: `st_campaign_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date de l'activité publicitaire, au format AAAA-MM-JJ. |
| `portfolio_id` | STRING | Portefeuille auquel la campagne est associée. |
| `campaign_name` | STRING | Nom associé à une campagne. |
| `campaign_id` (clé) | STRING | ID associé à une campagne. |
| `campaign_status` | STRING | Statut d'une campagne. |
| `campaign_budget_amount` | FLOAT | Budget total alloué à la campagne. |
| `campaign_budget_type` | STRING | Type de budget : quotidien ou sur toute la durée. |
| `campaign_budget_currency_code` | STRING | Code de la devise associée à la campagne. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `add_to_cart` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits d'une marque, attribué à une vue ou un clic sur l'annonce. |
| `add_to_cart_clicks` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits d'une marque, attribué à un clic sur l'annonce. |
| `add_to_cart_views` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits de la marque, attribué à une vue de l'annonce. |
| `branded_searches` | INTEGER | Nombre de recherches incluant le nom de votre marque, effectuées dans les 14 jours suivant un clic ou une vue d'annonce. |
| `branded_searches_clicks` | INTEGER | Nombre de recherches incluant le nom de votre marque, effectuées dans les 14 jours suivant un clic sur une annonce. |
| `branded_searches_views` | INTEGER | Nombre de fois où des acheteurs ont recherché une marque promue dans la campagne, attribué à une vue d'annonce. |
| `clicks` | INTEGER | Nombre total de clics sur une annonce. |
| `click_through_rate` | FLOAT | Clics divisés par impressions. |
| `cost` | FLOAT | Coût total des clics sur les annonces. |
| `cost_per_thousand_impressions` | FLOAT | Coût pour mille impressions. |
| `detail_page_views` | INTEGER | Nombre de vues de pages produit survenues dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `detail_page_views_clicks` | INTEGER | Nombre de vues de pages produit survenues dans les 14 jours suivant un clic sur l'annonce. |
| `detail_page_views_views` | INTEGER |  |
| `frequency_average` | FLOAT | Nombre moyen de fois où une annonce est diffusée auprès d'un individu/appareil/compte unique, calculé soit quotidiennement, soit sur les 6 derniers mois, selon l'unité de temps choisie (Daily ou Summary). |
| `household_frequency_average` | FLOAT | Nombre moyen de fois où une annonce est diffusée auprès d'un foyer, calculé soit quotidiennement, soit sur les 6 derniers mois, selon l'unité de temps choisie (Daily ou Summary). |
| `household_reach` | INTEGER | Nombre de foyers uniques auprès desquels une impression d'annonce est diffusée, compté soit quotidiennement, soit sur les 6 derniers mois, selon l'unité de temps choisie (Daily ou Summary). |
| `impressions` | INTEGER | Nombre total d'impressions publicitaires. |
| `new_to_brand_detail_page_view_clicks` | INTEGER | Nombre de vues de pages produit par de nouveaux clients de la marque, pour tous les produits de la marque, attribuées à un clic sur l'annonce. |
| `new_to_brand_detail_page_views` | INTEGER | Nombre de nouvelles vues de page produit par des acheteurs n'ayant pas consulté de page produit d'un `ASIN` de la même marque au cours des 365 derniers jours et ayant cliqué sur une annonce ou vu une annonce. |
| `new_to_brand_detail_page_view_views` | INTEGER | Nombre de vues de pages produit par de nouveaux clients de la marque, pour tous les produits de la marque, attribuées à une vue de l'annonce |
| `new_to_brand_purchases` | INTEGER | Nombre de premières commandes de produits de la marque sur une fenêtre de rattrapage d'un an, issues d'un clic ou d'une vue d'annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_purchases_clicks` | INTEGER | Nombre de premières commandes de produits de la marque sur une fenêtre de rattrapage d'un an, issues d'un clic sur une annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_purchases_views` | INTEGER | Nombre d'achats par de nouveaux clients de la marque attribués à une vue de l'annonce. |
| `new_to_brand_sales` | FLOAT | Valeur totale des ventes à de nouveaux clients de la marque dans les 14 jours suivant un clic ou une vue sur l'annonce. Non disponible pour les vendeurs de livres. |
| `new_to_brand_sales_clicks` | FLOAT | Valeur totale des ventes à de nouveaux clients de la marque dans les 14 jours suivant un clic sur l'annonce. Non disponible pour les vendeurs de livres. |
| `new_to_brand_sales_views` | FLOAT | Valeur totale des ventes à de nouveaux clients de la marque dans les 14 jours suivant une vue de l'annonce. |
| `purchases` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `purchases_clicks` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic sur l'annonce. |
| `purchases_views` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant une vue de l'annonce. |
| `reach` | INTEGER | Nombre d'utilisateurs uniques exposés aux annonces, compté soit quotidiennement, soit sur les 6 derniers mois, selon l'unité de temps choisie (Daily ou Summary) |
| `roas` | FLOAT | Retour sur dépenses publicitaires. |
| `sales` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `sales_clicks` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce. |
| `sales_views` | FLOAT | Valeur totale des ventes dans les 14 jours suivant une vue de l'annonce. |
| `units_sold` | INTEGER | Nombre d'unités vendues attribuées dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `units_sold_clicks` | INTEGER | Nombre d'unités vendues attribuées dans les 14 jours suivant un clic sur l'annonce. |
| `units_sold_views` | INTEGER | Nombre d'unités vendues attribuées dans les 14 jours suivant une vue de l'annonce. |
| `video_complete_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 100 %. |
| `video_first_quartile_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 25 %. |
| `video_midpoint_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 50 %. |
| `video_third_quartile_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 75 %. |
| `long_term_sales` | FLOAT |  |
| `long_term_roas` | FLOAT |  |

</details>

### ST Targeting Report

Métriques de performance Sponsored Television par expression de ciblage, mots-clés compris. Métriques de performance Sponsored Television par expression de ciblage, mots-clés compris.

Table: `st_targeting_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date de l'activité publicitaire, au format AAAA-MM-JJ. |
| `keyword` | STRING | Texte du mot-clé ou représentation de l'expression de ciblage (pour Sponsored Products). Pour les rapports de ciblage Sponsored Products, la même valeur est renvoyée dans la métrique targeting. |
| `keyword_id` (clé) | STRING | ID associé à un mot-clé ou à une expression de ciblage. |
| `keyword_type` | STRING | Type de correspondance du mot-clé utilisé pour l'enchère. Pour les mots-clés, l'une des valeurs : BROAD, PHRASE ou EXACT. Pour les rapports Sponsored Products, keywordType peut aussi contenir le type d'expression de ciblage, l'une des valeurs : TARGETING_EXPRESSION ou TARGETING_EXPRESSION_PREDEFINED. |
| `match_type` | STRING | Type de correspondance du mot-clé utilisé dans l'enchère. Pour les mots-clés : BROAD, PHRASE ou EXACT. Pour les rapports Sponsored Products, `keywordType` peut aussi contenir le type d'expression de ciblage : TARGETING_EXPRESSION ou TARGETING_EXPRESSION_PREDEFINED. La console Amazon Ads affiche « - » à la place de `TARGETING_EXPRESSION` ou `TARGETING_EXPRESSION_PREDEFINED` dans les rapports qu'elle génère. |
| `portfolio_id` | STRING | Portefeuille auquel la campagne est associée. |
| `targeting_text` (clé) | STRING | Texte utilisé dans l'expression de ciblage. |
| `ad_keyword_status` | STRING | Statut actuel d'un mot-clé. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `add_to_cart` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits d'une marque, attribué à une vue ou un clic sur l'annonce. |
| `add_to_cart_clicks` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits d'une marque, attribué à un clic sur l'annonce. |
| `add_to_cart_views` | INTEGER | Nombre de fois où des acheteurs ont ajouté au panier des produits de la marque, attribué à une vue de l'annonce. |
| `branded_searches` | INTEGER | Nombre de recherches incluant le nom de votre marque, effectuées dans les 14 jours suivant un clic ou une vue d'annonce. |
| `branded_searches_clicks` | INTEGER | Nombre de recherches incluant le nom de votre marque, effectuées dans les 14 jours suivant un clic sur une annonce. |
| `branded_searches_views` | INTEGER | Nombre de fois où des acheteurs ont recherché une marque promue dans la campagne, attribué à une vue d'annonce. |
| `clicks` | INTEGER | Nombre total de clics sur une annonce. |
| `click_through_rate` | FLOAT | Clics divisés par impressions. |
| `cost` | FLOAT | Coût total des clics sur les annonces. |
| `cost_per_thousand_impressions` | FLOAT | Coût pour mille impressions. |
| `detail_page_views` | INTEGER | Nombre de vues de pages produit survenues dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `detail_page_views_clicks` | INTEGER | Nombre de vues de pages produit survenues dans les 14 jours suivant un clic sur l'annonce. |
| `detail_page_views_views` | INTEGER |  |
| `impressions` | INTEGER | Nombre total d'impressions publicitaires. |
| `keyword_bid` | FLOAT | Enchère associée à un mot-clé ou à une expression de ciblage. |
| `new_to_brand_detail_page_view_clicks` | INTEGER | Nombre de vues de pages produit par de nouveaux clients de la marque, pour tous les produits de la marque, attribuées à un clic sur l'annonce. |
| `new_to_brand_detail_page_views` | INTEGER | Nombre de nouvelles vues de page produit par des acheteurs n'ayant pas consulté de page produit d'un `ASIN` de la même marque au cours des 365 derniers jours et ayant cliqué sur une annonce ou vu une annonce. |
| `new_to_brand_detail_page_view_views` | INTEGER | Nombre de vues de pages produit par de nouveaux clients de la marque, pour tous les produits de la marque, attribuées à une vue de l'annonce |
| `new_to_brand_purchases` | INTEGER | Nombre de premières commandes de produits de la marque sur une fenêtre de rattrapage d'un an, issues d'un clic ou d'une vue d'annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_purchases_clicks` | INTEGER | Nombre de premières commandes de produits de la marque sur une fenêtre de rattrapage d'un an, issues d'un clic sur une annonce. Non disponible pour les vendors de livres. |
| `new_to_brand_purchases_views` | INTEGER | Nombre d'achats par de nouveaux clients de la marque attribués à une vue de l'annonce. |
| `new_to_brand_sales` | FLOAT | Valeur totale des ventes à de nouveaux clients de la marque dans les 14 jours suivant un clic ou une vue sur l'annonce. Non disponible pour les vendeurs de livres. |
| `new_to_brand_sales_clicks` | FLOAT | Valeur totale des ventes à de nouveaux clients de la marque dans les 14 jours suivant un clic sur l'annonce. Non disponible pour les vendeurs de livres. |
| `new_to_brand_sales_views` | FLOAT | Valeur totale des ventes à de nouveaux clients de la marque dans les 14 jours suivant une vue de l'annonce. |
| `purchases` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `purchases_clicks` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant un clic sur l'annonce. |
| `purchases_views` | INTEGER | Nombre d'événements de conversion attribués survenus dans les 14 jours suivant une vue de l'annonce. |
| `roas` | FLOAT | Retour sur dépenses publicitaires. |
| `sales` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `sales_clicks` | FLOAT | Valeur totale des ventes dans les 14 jours suivant un clic sur l'annonce. |
| `sales_views` | FLOAT | Valeur totale des ventes dans les 14 jours suivant une vue de l'annonce. |
| `units_sold` | INTEGER | Nombre d'unités vendues attribuées dans les 14 jours suivant un clic ou une vue sur l'annonce. |
| `units_sold_clicks` | INTEGER | Nombre d'unités vendues attribuées dans les 14 jours suivant un clic sur l'annonce. |
| `units_sold_views` | INTEGER | Nombre d'unités vendues attribuées dans les 14 jours suivant une vue de l'annonce. |
| `video_complete_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 100 %. |
| `video_first_quartile_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 25 %. |
| `video_midpoint_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 50 %. |
| `video_third_quartile_views` | INTEGER | Nombre d'impressions où la vidéo a été vue à 75 %. |

</details>

<!-- End of the pre-built reports -->

## Planification

| Paramètre | Par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne |
| **Heure de synchronisation** | 3 h 00 | N'importe quelle heure |
| **Fenêtre de rattrapage** | 5 jours | 1, 3, 5, 7, 14, 30 jours |
| **Chargement de l'historique** | Jusqu'à 60 jours | Jusqu'à 60 jours |

{% hint style="info" %}
Les rapports Amazon Ads ont un **délai de mise à disposition des données de 2 jours** au minimum. Les fenêtres d'attribution (en particulier 14d et 30d) peuvent continuer à être mises à jour après la synchronisation initiale. La fenêtre de rattrapage garantit que les conversions tardives sont récupérées lors des exécutions suivantes.
{% endhint %}

***

## Notes

* **Ad Profile = compte publicitaire :** chaque Amazon Advertising Profile correspond à une marketplace. La consolidation entre marketplaces nécessite une jointure sur `profile_id` depuis `account_history`.
* **Fenêtres d'attribution :** les rapports SP proposent des fenêtres 1d/7d/14d/30d. Utilisez `purchases7d` et `sales7d` comme métriques de conversion standard pour la plupart des analyses.
* **New-to-Brand (NTB) :** disponible pour SB, SD et ST. Les métriques NTB comptent les conversions de clients qui n'ont pas acheté auprès de votre marque au cours des 12 derniers mois.
* **Attribution à la vue :** SD et ST incluent des variantes de métriques `_views` pour les impressions qui ont conduit à des conversions sans clic.
* **Rapports Gross and Invalids :** disponibles pour SP, SB et SD. Utilisez-les pour auditer la qualité du trafic et confirmer que les métriques rapportées excluent l'activité invalide.
