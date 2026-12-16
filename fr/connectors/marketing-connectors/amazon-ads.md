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

## Rapports disponibles

Amazon Ads propose **44 pre-built reports** répartis en deux catégories :

* **Tables d'historique** (`isDimension: true`, insertion `merge`) : instantanés de la configuration des entités (campagnes, groupes d'annonces, mots-clés, annonces, créations, ciblage)
* **Rapports de performance** (`isDimension: false`, `delete_insert` par `_quanti_ad_account` + `_quanti_date`) : métriques quotidiennes ventilées selon différentes granularités

> **Fenêtres d'attribution (SP) :** les métriques de performance sont disponibles pour des fenêtres d'attribution au clic de 1, 7, 14 et 30 jours (suffixes `1d`, `7d`, `14d`, `30d`).

***

### Compte

#### account\_history

| Colonne | Type | Description |
|---|---|---|
| `profile_id` | STRING | Identifiant de l'Ad Profile (PK) |
| `country_code` | STRING | Code pays de la marketplace (PK) |
| `currency_code` | STRING | Devise du compte |
| `daily_budget` | FLOAT | Budget quotidien du profil |
| `timezone` | STRING | Fuseau horaire du compte |
| `account_info_marketplace_string_id` | STRING | Identifiant textuel de la marketplace (PK) |
| `account_info_id` | STRING | Identifiant du compte annonceur (PK) |
| `account_info_type` | STRING | Type de compte (vendor, seller…) |
| `account_info_name` | STRING | Nom du compte (PK) |
| `account_info_sub_type` | STRING | Sous-type de compte (PK) |
| `account_info_valid_payment_method` | STRING | Statut du moyen de paiement (PK) |

***

### Sponsored Products (SP)

#### Tables d'historique

| Table | Description |
|---|---|
| `sp_campaign_history` | Campagnes SP : budget, stratégie d'enchères, état, type de ciblage, dates |
| `sp_ad_group_history` | Groupes d'annonces SP : configuration, enchère par défaut, état |
| `sp_keyword_history` | Mots-clés SP : texte, type de correspondance, enchère, état |
| `sp_product_ad_history` | Annonces produit SP : ASIN, SKU, état |
| `sp_targeting_clause_history` | Clauses de ciblage SP : type d'expression, enchère, état |

#### Rapports de performance

**sp\_campaign\_report** : au niveau campagne, regroupé par `campaign`

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date du rapport (PK) |
| `campaign_id` | STRING | Identifiant de la campagne (PK) |
| `campaign_name` | STRING | Nom de la campagne |
| `impressions` | INTEGER | Nombre total d'impressions |
| `clicks` | INTEGER | Nombre total de clics |
| `cost` | FLOAT | Dépenses totales |
| `purchases1d` / `7d` / `14d` / `30d` | INTEGER | Achats par fenêtre d'attribution |
| `sales1d` / `7d` / `14d` / `30d` | FLOAT | Ventes attribuées |
| `units_sold_clicks1d` / `7d` / `14d` / `30d` | INTEGER | Unités vendues à la suite de clics |
| `top_of_search_impression_share` | FLOAT | Part d'impressions en haut des résultats de recherche |

**sp\_adgroup\_report** : au niveau groupe d'annonces, regroupé par `campaign` + `adGroup`

**sp\_advertised\_product\_report** : par ASIN/SKU promu, regroupé par `advertiser`

**sp\_campaign\_placement\_report** : par emplacement (Top of Search, Rest of Search, Product Pages)

**sp\_search\_term\_report** : par terme de recherche du client

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date du rapport (PK) |
| `campaign_id` | STRING | Identifiant de la campagne (PK) |
| `ad_group_id` | STRING | Identifiant du groupe d'annonces (PK) |
| `keyword_id` | STRING | Identifiant du mot-clé (PK) |
| `search_term` | STRING | Terme de recherche du client (PK) |
| `keyword` | STRING | Texte du mot-clé correspondant |
| `match_type` | STRING | exact / phrase / broad |
| `impressions` | INTEGER | Nombre total d'impressions |
| `clicks` | INTEGER | Nombre total de clics |
| `cost` | FLOAT | Dépenses totales |
| `purchases1d` / `7d` / `14d` / `30d` | INTEGER | Achats par fenêtre d'attribution |
| `sales1d` / `7d` / `14d` / `30d` | FLOAT | Ventes attribuées |
| `acos_clicks7d` / `14d` | FLOAT | ACoS |
| `roas_clicks7d` / `14d` | FLOAT | RoAS |

**sp\_targeting\_report** : par clause de ciblage

**sp\_purchased\_product\_report** : ventes croisées par ASIN acheté

**sp\_gross\_and\_invalids\_report** : métriques de trafic invalide

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date du rapport (PK) |
| `campaign_id` | STRING | Identifiant de la campagne (PK) |
| `gross_impressions` | INTEGER | Impressions brutes avant filtrage |
| `gross_clicks` | INTEGER | Clics bruts avant filtrage |
| `invalid_impressions` | INTEGER | Impressions invalides filtrées |
| `invalid_clicks` | INTEGER | Clics invalides filtrés |

***

### Sponsored Brands (SB)

#### Tables d'historique

| Table | Description |
|---|---|
| `sb_campaign_history` | Campagnes SB : budget, statut, type de coût, ciblage |
| `sb_ad_group_history` | Groupes d'annonces SB : configuration et statut |
| `sb_keyword_history` | Mots-clés SB : texte, type de correspondance, enchère |
| `sb_ad_history` | Annonces SB : création associée, statut |
| `sb_creative_history` | Créations SB : page de destination, logo de la marque, titre |

#### Rapports de performance

**sb\_campaign\_report** : au niveau campagne

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date du rapport (PK) |
| `campaign_id` | STRING | Identifiant de la campagne (PK) |
| `impressions` | INTEGER | Nombre total d'impressions |
| `clicks` | INTEGER | Nombre total de clics |
| `cost` | FLOAT | Dépenses totales |
| `purchases` | INTEGER | Achats attribués |
| `sales` | FLOAT | Ventes attribuées |
| `new_to_brand_purchases` | INTEGER | Achats new-to-brand |
| `new_to_brand_sales` | FLOAT | Ventes new-to-brand |
| `new_to_brand_purchases_percentage` | FLOAT | % des achats qui sont NTB |
| `video_complete_views` | INTEGER | Vidéos vues en entier |
| `top_of_search_impression_share` | FLOAT | Part d'impressions en haut des résultats de recherche |

**sb\_adgroup\_report** : au niveau groupe d'annonces

**sb\_ad\_report** : au niveau annonce

**sb\_campaign\_placement\_report** : par emplacement

**sb\_search\_term\_report** : par terme de recherche du client

**sb\_targeting\_report** : par clause de ciblage

**sb\_purchased\_product\_report** : ventes croisées par ASIN acheté

**sb\_gross\_and\_invalids\_report** : métriques de trafic invalide

***

### Sponsored Display (SD)

#### Tables d'historique

| Table | Description |
|---|---|
| `sd_campaign_history` | Campagnes SD : budget, tactique, état |
| `sd_ad_group_history` | Groupes d'annonces SD : enchère, tactique, objectif d'optimisation |
| `sd_product_ad_history` | Annonces produit SD : ASIN, état |
| `sd_targeting_history` | Expressions de ciblage SD : audience, contextuel |

#### Rapports de performance

> SD prend en charge l'attribution au clic et l'attribution à la vue. Les métriques portent respectivement les suffixes `_clicks` et `_views`.

**sd\_campaign\_report** : au niveau campagne

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date du rapport (PK) |
| `campaign_id` | STRING | Identifiant de la campagne (PK) |
| `impressions` | INTEGER | Nombre total d'impressions |
| `clicks` | INTEGER | Nombre total de clics |
| `cost` | FLOAT | Dépenses totales |
| `sales` | FLOAT | Ventes attribuées (clic + vue) |
| `purchases` | INTEGER | Achats attribués |
| `sales_clicks` | FLOAT | Ventes attribuées aux clics |
| `purchases_clicks` | INTEGER | Achats attribués aux clics |
| `new_to_brand_purchases` | INTEGER | Achats NTB |
| `new_to_brand_sales_clicks` | FLOAT | Ventes NTB issues de clics |
| `add_to_cart` | INTEGER | Événements d'ajout au panier |
| `detail_page_views` | INTEGER | Vues de pages produit |

**sd\_advertised\_product\_report** : par ASIN promu

**sd\_campaign\_target\_report** : par expression de ciblage

**sd\_targeting\_report** : au niveau groupe d'annonces × ciblage

**sd\_purchased\_product\_report** : ventes croisées par ASIN acheté

**sd\_gross\_and\_invalids\_report** : métriques de trafic invalide

***

### Sponsored Television (ST)

#### Tables d'historique

| Table | Description |
|---|---|
| `st_campaign_history` | Campagnes ST : budget, statut, ciblage |
| `st_ad_group_history` | Groupes d'annonces ST : configuration et budget |
| `st_ad_history` | Annonces ST : création associée, état |
| `st_targeting_history` | Ciblage ST : segments d'audience |

#### Rapports de performance

> ST prend en charge l'attribution au clic et l'attribution à la vue. Les métriques propres à la TV comprennent `reach`, `household_reach`, `frequency_average` et `cost_per_thousand_impressions`.

**st\_campaign\_report** : au niveau campagne

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date du rapport (PK) |
| `campaign_id` | STRING | Identifiant de la campagne (PK) |
| `impressions` | INTEGER | Nombre total d'impressions |
| `clicks` | INTEGER | Nombre total de clics |
| `cost` | FLOAT | Dépenses totales |
| `cost_per_thousand_impressions` | FLOAT | CPM |
| `reach` | INTEGER | Couverture unique |
| `household_reach` | INTEGER | Couverture unique en foyers |
| `frequency_average` | FLOAT | Fréquence moyenne par utilisateur |
| `purchases` | INTEGER | Achats attribués |
| `sales` | FLOAT | Ventes attribuées |
| `new_to_brand_purchases` | INTEGER | Achats NTB |
| `new_to_brand_sales` | FLOAT | Ventes NTB |
| `video_complete_views` | INTEGER | Vidéos vues en entier |

**st\_adgroup\_report** : au niveau groupe d'annonces

**st\_targeting\_report** : par segment de ciblage

***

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
