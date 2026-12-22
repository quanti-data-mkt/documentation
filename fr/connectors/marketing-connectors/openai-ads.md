---
description: 'Connectez OpenAI Ads (ChatGPT Ads) à QUANTI: en suivant notre guide de configuration.'
---

# OpenAI Ads

{% hint style="info" %}
Ce connecteur récupère vos données **ChatGPT Ads** depuis OpenAI Ads Manager, via l'[API OpenAI Ads](https://developers.openai.com/ads). Il s'authentifie avec une clé API Ads Manager.
{% endhint %}

<a href="https://dbdiagram.io/d/[OpenAi-Ads]-6b0855db4af980b2fb9c018d" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Vue d'ensemble

Le connecteur OpenAI Ads charge dans votre data warehouse la structure de vos campagnes ChatGPT (campagnes, groupes d'annonces, annonces) et leur performance quotidienne, pour que vous puissiez analyser ChatGPT aux côtés de vos autres canaux publicitaires.

Les données sont réparties en deux types :

* **Tables de configuration** : campagnes, groupes d'annonces, annonces, audiences personnalisées, flux de produits et le compte publicitaire lui-même. Une nouvelle ligne est ajoutée chaque fois qu'un objet change (`updated_at`).
* **Tables de statistiques** : métriques de diffusion quotidiennes (impressions, clics, dépenses) et conversions attribuées, au niveau du compte, de la campagne, du groupe d'annonces et de l'annonce, avec des ventilations optionnelles par pays, appareil, plateforme ou produit.

***

## Prérequis

* Un compte **OpenAI Ads Manager** actif ([ads.openai.com](https://ads.openai.com))
* Une **clé API Ads Manager**

***

## Authentification

Générez la clé API dans Ads Manager : **ads.openai.com > Settings > API Keys**.

{% hint style="warning" %}
La clé API Ads Manager n'est **pas** votre clé API de la plateforme OpenAI (celle utilisée pour l'API OpenAI). Les clés Ads Manager commencent par `sk-ads-`.
{% endhint %}

Une clé API donne accès à **un seul compte publicitaire**. Pour synchroniser plusieurs comptes publicitaires, créez un connecteur par compte, chacun avec sa propre clé.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Saisissez votre clé API**

Collez la clé API Ads Manager générée dans la section précédente.
{% endstep %}

{% step %}
**Sélectionnez vos pre-built reports**

Choisissez les pre-built reports à activer. Consultez la section [Pre-built reports](#pre-built-reports) pour une description de chaque table.
{% endstep %}

{% step %}
**Nommez votre connecteur**

Donnez au connecteur un nom unique au sein de votre projet QUANTI:, puis cliquez sur **Create**.
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 26 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

{% hint style="info" %}
Les montants sont exprimés dans la devise du compte publicitaire (`ad_account.currency_code`). Les champs qui se terminent par `_micros` sont en micros : divisez par 1 000 000 pour obtenir le montant réel.
{% endhint %}

{% hint style="info" %}
Les tables de conversions ne sont alimentées que si le suivi des conversions (Measurement Pixel ou Conversions API) est configuré dans Ads Manager.
{% endhint %}

## Tables de dimensions

### Ad Account

Table de dimensions du compte publicitaire : devise, fuseau horaire et statut de revue de la marque.

Table: `ad_account`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID du compte publicitaire |
| `name` | STRING | Raison sociale (conservée pour compatibilité) |
| `legal_name` | STRING | Raison sociale |
| `account_name` | STRING | Nom interne du compte affiché dans le Gestionnaire de publicités |
| `brand_name` | STRING | Nom public de l'annonceur affiché dans les annonces |
| `url` | STRING | URL de destination principale de l'annonceur |
| `status` | STRING | Statut du compte publicitaire |
| `timezone` | STRING | Fuseau horaire du compte publicitaire (dates de toutes les tables de statistiques) |
| `currency_code` | STRING | Devise du compte publicitaire, ISO 4217 (unité de tous les montants) |
| `review_status` | STRING | Statut d'examen de la marque (approved = le compte peut diffuser) |

</details>

### Ad Groups

Table de dimensions de la configuration des groupes d'annonces : enchères, indices de contexte et ciblage produit.

Table: `ad_groups`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID du groupe d'annonces |
| `campaign_id` | STRING | ID de la campagne parente |
| `name` | STRING | Nom du groupe d'annonces |
| `description` | STRING | Description du groupe d'annonces |
| `status` | STRING | Statut du groupe d'annonces (actif, en pause, archivé) |
| `context_hints` | STRING | Mots-clés indicatifs d'audience/emplacement (tableau JSON, sérialisé en chaîne) |
| `bidding_config_billing_event_type` | STRING | Type d'événement de facturation (impression, clic) |
| `bidding_config_max_bid_micros` | INTEGER | Enchère maximale, en micros de la devise du compte |
| `bidding_config_custom_audience_bid_multipliers` | STRING | Multiplicateurs d'enchère par audience (tableau JSON, sérialisé en chaîne) |
| `product_set_product_feed_id` | STRING | ID du flux produits utilisé par ce groupe d'annonces, le cas échéant (hérite du flux de la campagne si vide) |
| `product_set_filters` | STRING | Règles de filtrage des produits appliquées au flux (tableau JSON, sérialisé en chaîne) |
| `created_at` | TIMESTAMP | Horodatage de création |
| `updated_at` (clé) | TIMESTAMP | Horodatage de la dernière mise à jour |

</details>

### Ads

Table de dimensions de la configuration au niveau de l'annonce et du contenu créatif.

Table: `ads`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID de l'annonce |
| `ad_group_id` | STRING | ID du groupe d'annonces parent |
| `name` | STRING | Nom de l'annonce |
| `status` | STRING | Statut de l'annonce (active, en pause, archivée) |
| `creative_type` | STRING | Format de la création (ex. chat_card) |
| `creative_title` | STRING | Titre de la création |
| `creative_body` | STRING | Corps de texte de la création |
| `creative_target_url` | STRING | URL de la page de destination de la création |
| `creative_file_id` | STRING | ID du fichier de l'élément de création importé |
| `created_at` | TIMESTAMP | Horodatage de création |
| `updated_at` (clé) | TIMESTAMP | Horodatage de la dernière mise à jour |

</details>

### Campaigns

Table de dimensions de la configuration des campagnes : budget, enchères, calendrier et ciblage.

Table: `campaigns`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID de la campagne |
| `name` | STRING | Nom de la campagne |
| `description` | STRING | Description de la campagne |
| `status` | STRING | Statut de la campagne (active, en pause, archivée) |
| `start_time` | TIMESTAMP | Heure de début de diffusion |
| `end_time` | TIMESTAMP | Heure de fin de diffusion |
| `bidding_type` | STRING | Objectif d'optimisation (impressions, clics, conversions) |
| `mode` | STRING | Modificateur du mode de campagne (par ex. product_feed), null pour les campagnes standard |
| `budget_lifetime_spend_limit_micros` | INTEGER | Limite de dépenses sur toute la durée, en micros de la devise du compte |
| `conversion_event_setting_ids` | STRING | ID des paramètres d'événements de conversion connectés (tableau JSON, sérialisé en chaîne) |
| `targeting_locations_include` | STRING | Ciblage géographique inclus (tableau JSON, sérialisé en chaîne) |
| `targeting_platforms_included` | STRING | Ciblage par plateforme inclus (tableau JSON, sérialisé en chaîne) |
| `targeting_custom_audiences_ids` | STRING | ID des audiences personnalisées incluses (tableau JSON, sérialisé en chaîne) |
| `targeting_excluded_custom_audiences_ids` | STRING | ID des audiences personnalisées exclues (tableau JSON, sérialisé en chaîne) |
| `created_at` | TIMESTAMP | Horodatage de création |
| `updated_at` (clé) | TIMESTAMP | Horodatage de la dernière mise à jour |

</details>

### Custom Audiences

Table de dimensions des audiences personnalisées disponibles pour le ciblage des campagnes/groupes d'annonces.

Table: `custom_audiences`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID de l'audience personnalisée |
| `name` | STRING | Nom de l'audience personnalisée |
| `created_at` | TIMESTAMP | Horodatage de création |
| `updated_at` (clé) | TIMESTAMP | Horodatage de la dernière mise à jour |

</details>

### Product Feeds

Table de dimensions des flux produits marchands utilisés par les campagnes de flux produits.

Table: `product_feeds`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID du flux produits |
| `name` | STRING | Nom du flux produits |
| `status` | STRING | Statut du flux produits |
| `created_at` | TIMESTAMP | Horodatage de création |
| `updated_at` (clé) | TIMESTAMP | Horodatage de la dernière mise à jour |

</details>

## Tables de faits

### Account Conversion Stats

Totaux quotidiens des conversions attribuées (après clic et après vue) au niveau ad_account.

Table: `ad_account_conversion_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du compartiment quotidien du rapport (UTC) |
| `ad_account_id` (clé) | STRING | ID du compte OpenAI Ads |
| `ad_account_name` | STRING | Nom du compte OpenAI Ads |
| `order_created_attributed_sales_currency` | STRING | Devise des ventes attribuées |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `conversions` | INTEGER | Total des conversions attribuées (le post-clic prime sur le post-view) |
| `click_through_conversions` | INTEGER | Conversions attribuées à un clic, dans la fenêtre d'attribution après clic configurée |
| `view_through_conversions` | INTEGER | Conversions attribuées à une vue seule, dans la fenêtre fixe d'attribution après vue de 1 jour (complémentaires, non additionnées aux conversions) |
| `order_created_attributed_sales` | FLOAT | Valeur order_created attribuée |

</details>

### Account Stats

Performance de diffusion quotidienne (impressions, clics, dépenses, ctr, cpc, cpm) au niveau ad_account.

Table: `ad_account_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du compartiment quotidien du rapport (UTC) |
| `ad_account_id` (clé) | STRING | ID du compte OpenAI Ads |
| `ad_account_name` | STRING | Nom du compte OpenAI Ads |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions d'annonces délivrées |
| `clicks` | INTEGER | Nombre de clics sur l'annonce |
| `spend` | FLOAT | Montant dépensé, dans la devise du compte publicitaire |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |
| `cpc` | FLOAT | Coût moyen par clic |
| `cpm` | FLOAT | Coût moyen pour 1 000 impressions |
| `conversions` | INTEGER | Conversions d'objectif attribuées (après clic + après vue) |
| `cpa` | FLOAT | Dépenses divisées par les conversions, dans la devise du compte |
| `post_click_cvr` | FLOAT | Conversions après clic divisées par les clics (ratio) |
| `order_created_attributed_sales` | FLOAT | Valeur order_created attribuée, dans la devise du compte |
| `order_created_roas` | FLOAT | Valeur d'achat attribuée divisée par les dépenses |

</details>

### Account Stats by Country

Performance de diffusion quotidienne (impressions, clics, dépenses, ctr, cpc, cpm) au niveau ad_account, ventilée par pays.

Table: `ad_account_stats_by_country`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du compartiment quotidien du rapport (UTC) |
| `ad_account_id` (clé) | STRING | ID du compte OpenAI Ads |
| `ad_account_name` | STRING | Nom du compte OpenAI Ads |
| `country_name` (clé) | STRING | Ventilation par pays de cette ligne |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions d'annonces délivrées |
| `clicks` | INTEGER | Nombre de clics sur l'annonce |
| `spend` | FLOAT | Montant dépensé, dans la devise du compte publicitaire |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |
| `cpc` | FLOAT | Coût moyen par clic |
| `cpm` | FLOAT | Coût moyen pour 1 000 impressions |

</details>

### Ad Conversion Stats

Totaux quotidiens des conversions attribuées (après clic et après vue) au niveau de l'annonce.

Table: `ad_conversion_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du compartiment quotidien du rapport (UTC) |
| `campaign_id` (clé) | STRING | ID de la campagne parente |
| `ad_group_id` (clé) | STRING | ID du groupe d'annonces parent |
| `ad_id` (clé) | STRING | ID de l'annonce |
| `ad_name` | STRING | Nom de l'annonce |
| `ad_status` | STRING | Statut de l'annonce (active, en pause, archivée) |
| `order_created_attributed_sales_currency` | STRING | Devise des ventes attribuées |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `conversions` | INTEGER | Total des conversions attribuées (le post-clic prime sur le post-view) |
| `click_through_conversions` | INTEGER | Conversions attribuées à un clic, dans la fenêtre d'attribution après clic configurée |
| `view_through_conversions` | INTEGER | Conversions attribuées à une vue seule, dans la fenêtre fixe d'attribution après vue de 1 jour (complémentaires, non additionnées aux conversions) |
| `order_created_attributed_sales` | FLOAT | Valeur order_created attribuée |

</details>

### Ad Group Conversion Stats

Totaux quotidiens des conversions attribuées (après clic et après vue) au niveau ad_group.

Table: `ad_group_conversion_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du compartiment quotidien du rapport (UTC) |
| `campaign_id` (clé) | STRING | ID de la campagne parente |
| `ad_group_id` (clé) | STRING | ID du groupe d'annonces |
| `ad_group_name` | STRING | Nom du groupe d'annonces |
| `ad_group_status` | STRING | Statut du groupe d'annonces (actif, en pause, archivé) |
| `order_created_attributed_sales_currency` | STRING | Devise des ventes attribuées |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `conversions` | INTEGER | Total des conversions attribuées (le post-clic prime sur le post-view) |
| `click_through_conversions` | INTEGER | Conversions attribuées à un clic, dans la fenêtre d'attribution après clic configurée |
| `view_through_conversions` | INTEGER | Conversions attribuées à une vue seule, dans la fenêtre fixe d'attribution après vue de 1 jour (complémentaires, non additionnées aux conversions) |
| `order_created_attributed_sales` | FLOAT | Valeur order_created attribuée |

</details>

### Ad Group Stats

Performance de diffusion quotidienne (impressions, clics, dépenses, ctr, cpc, cpm) au niveau ad_group.

Table: `ad_group_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du compartiment quotidien du rapport (UTC) |
| `campaign_id` (clé) | STRING | ID de la campagne parente |
| `ad_group_id` (clé) | STRING | ID du groupe d'annonces |
| `ad_group_name` | STRING | Nom du groupe d'annonces |
| `ad_group_status` | STRING | Statut du groupe d'annonces (actif, en pause, archivé) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions d'annonces délivrées |
| `clicks` | INTEGER | Nombre de clics sur l'annonce |
| `spend` | FLOAT | Montant dépensé, dans la devise du compte publicitaire |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |
| `cpc` | FLOAT | Coût moyen par clic |
| `cpm` | FLOAT | Coût moyen pour 1 000 impressions |
| `conversions` | INTEGER | Conversions d'objectif attribuées (après clic + après vue) |
| `cpa` | FLOAT | Dépenses divisées par les conversions, dans la devise du compte |
| `post_click_cvr` | FLOAT | Conversions après clic divisées par les clics (ratio) |
| `order_created_attributed_sales` | FLOAT | Valeur order_created attribuée, dans la devise du compte |
| `order_created_roas` | FLOAT | Valeur d'achat attribuée divisée par les dépenses |

</details>

### Ad Group Stats by Device

Performance de diffusion quotidienne (impressions, clics, dépenses, ctr, cpc, cpm) au niveau ad_group, ventilée par appareil.

Table: `ad_group_stats_by_device`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du compartiment quotidien du rapport (UTC) |
| `campaign_id` (clé) | STRING | ID de la campagne parente |
| `ad_group_id` (clé) | STRING | ID du groupe d'annonces |
| `ad_group_name` | STRING | Nom du groupe d'annonces |
| `ad_group_status` | STRING | Statut du groupe d'annonces (actif, en pause, archivé) |
| `device_type` (clé) | STRING | Ventilation par type d'appareil de cette ligne |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions d'annonces délivrées |
| `clicks` | INTEGER | Nombre de clics sur l'annonce |
| `spend` | FLOAT | Montant dépensé, dans la devise du compte publicitaire |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |
| `cpc` | FLOAT | Coût moyen par clic |
| `cpm` | FLOAT | Coût moyen pour 1 000 impressions |

</details>

### Ad Group Stats by Platform

Performance de diffusion quotidienne (impressions, clics, dépenses, ctr, cpc, cpm) au niveau ad_group, ventilée par plateforme.

Table: `ad_group_stats_by_platform`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du compartiment quotidien du rapport (UTC) |
| `campaign_id` (clé) | STRING | ID de la campagne parente |
| `ad_group_id` (clé) | STRING | ID du groupe d'annonces |
| `ad_group_name` | STRING | Nom du groupe d'annonces |
| `ad_group_status` | STRING | Statut du groupe d'annonces (actif, en pause, archivé) |
| `platform` (clé) | STRING | Ventilation par plateforme de diffusion : android_app, android_web, desktop_web, ios_app, ios_web, web |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions d'annonces délivrées |
| `clicks` | INTEGER | Nombre de clics sur l'annonce |
| `spend` | FLOAT | Montant dépensé, dans la devise du compte publicitaire |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |
| `cpc` | FLOAT | Coût moyen par clic |
| `cpm` | FLOAT | Coût moyen pour 1 000 impressions |

</details>

### Ad Group Stats by Product

Performance de diffusion quotidienne (impressions, clics, dépenses, ctr, cpc, cpm) au niveau ad_group, ventilée par produit.

Table: `ad_group_stats_by_product`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du compartiment quotidien du rapport (UTC) |
| `campaign_id` (clé) | STRING | ID de la campagne parente |
| `ad_group_id` (clé) | STRING | ID du groupe d'annonces |
| `ad_group_name` | STRING | Nom du groupe d'annonces |
| `ad_group_status` | STRING | Statut du groupe d'annonces (actif, en pause, archivé) |
| `product_feed_id` (clé) | STRING | ID du flux produits (jointure avec la table de dimensions product_feeds) |
| `product_item_id` (clé) | STRING | ID de l'article du catalogue marchand pour cette ligne |
| `product_title` | STRING | Titre du produit |
| `product_brand` | STRING | Marque du produit |
| `product_price` | FLOAT | Prix du produit tel qu'indiqué dans le flux, montant seul (devise dans product_currency) |
| `product_currency` | STRING | Code de la devise de product_price (ex. EUR) |
| `product_availability` | STRING | Statut de disponibilité du produit dans le flux |
| `product_target_url` | STRING | URL de la page de destination du produit |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions d'annonces délivrées |
| `clicks` | INTEGER | Nombre de clics sur l'annonce |
| `spend` | FLOAT | Montant dépensé, dans la devise du compte publicitaire |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |
| `cpc` | FLOAT | Coût moyen par clic |
| `cpm` | FLOAT | Coût moyen pour 1 000 impressions |

</details>

### Ad Stats

Performance de diffusion quotidienne (impressions, clics, dépenses, ctr, cpc, cpm) au niveau de l'annonce.

Table: `ad_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du compartiment quotidien du rapport (UTC) |
| `campaign_id` (clé) | STRING | ID de la campagne parente |
| `ad_group_id` (clé) | STRING | ID du groupe d'annonces parent |
| `ad_id` (clé) | STRING | ID de l'annonce |
| `ad_name` | STRING | Nom de l'annonce |
| `ad_status` | STRING | Statut de l'annonce (active, en pause, archivée) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions d'annonces délivrées |
| `clicks` | INTEGER | Nombre de clics sur l'annonce |
| `spend` | FLOAT | Montant dépensé, dans la devise du compte publicitaire |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |
| `cpc` | FLOAT | Coût moyen par clic |
| `cpm` | FLOAT | Coût moyen pour 1 000 impressions |
| `conversions` | INTEGER | Conversions d'objectif attribuées (après clic + après vue) |
| `cpa` | FLOAT | Dépenses divisées par les conversions, dans la devise du compte |
| `post_click_cvr` | FLOAT | Conversions après clic divisées par les clics (ratio) |
| `order_created_attributed_sales` | FLOAT | Valeur order_created attribuée, dans la devise du compte |
| `order_created_roas` | FLOAT | Valeur d'achat attribuée divisée par les dépenses |

</details>

### Ad Stats by Country

Performance de diffusion quotidienne (impressions, clics, dépenses, ctr, cpc, cpm) au niveau de l'annonce, ventilée par pays.

Table: `ad_stats_by_country`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du compartiment quotidien du rapport (UTC) |
| `campaign_id` (clé) | STRING | ID de la campagne parente |
| `ad_group_id` (clé) | STRING | ID du groupe d'annonces parent |
| `ad_id` (clé) | STRING | ID de l'annonce |
| `ad_name` | STRING | Nom de l'annonce |
| `ad_status` | STRING | Statut de l'annonce (active, en pause, archivée) |
| `country_name` (clé) | STRING | Ventilation par pays de cette ligne |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions d'annonces délivrées |
| `clicks` | INTEGER | Nombre de clics sur l'annonce |
| `spend` | FLOAT | Montant dépensé, dans la devise du compte publicitaire |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |
| `cpc` | FLOAT | Coût moyen par clic |
| `cpm` | FLOAT | Coût moyen pour 1 000 impressions |

</details>

### Ad Stats by Device

Performance de diffusion quotidienne (impressions, clics, dépenses, ctr, cpc, cpm) au niveau de l'annonce, ventilée par appareil.

Table: `ad_stats_by_device`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du compartiment quotidien du rapport (UTC) |
| `campaign_id` (clé) | STRING | ID de la campagne parente |
| `ad_group_id` (clé) | STRING | ID du groupe d'annonces parent |
| `ad_id` (clé) | STRING | ID de l'annonce |
| `ad_name` | STRING | Nom de l'annonce |
| `ad_status` | STRING | Statut de l'annonce (active, en pause, archivée) |
| `device_type` (clé) | STRING | Ventilation par type d'appareil de cette ligne |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions d'annonces délivrées |
| `clicks` | INTEGER | Nombre de clics sur l'annonce |
| `spend` | FLOAT | Montant dépensé, dans la devise du compte publicitaire |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |
| `cpc` | FLOAT | Coût moyen par clic |
| `cpm` | FLOAT | Coût moyen pour 1 000 impressions |

</details>

### Ad Stats by Platform

Performance de diffusion quotidienne (impressions, clics, dépenses, ctr, cpc, cpm) au niveau de l'annonce, ventilée par plateforme.

Table: `ad_stats_by_platform`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du compartiment quotidien du rapport (UTC) |
| `campaign_id` (clé) | STRING | ID de la campagne parente |
| `ad_group_id` (clé) | STRING | ID du groupe d'annonces parent |
| `ad_id` (clé) | STRING | ID de l'annonce |
| `ad_name` | STRING | Nom de l'annonce |
| `ad_status` | STRING | Statut de l'annonce (active, en pause, archivée) |
| `platform` (clé) | STRING | Ventilation par plateforme de diffusion : android_app, android_web, desktop_web, ios_app, ios_web, web |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions d'annonces délivrées |
| `clicks` | INTEGER | Nombre de clics sur l'annonce |
| `spend` | FLOAT | Montant dépensé, dans la devise du compte publicitaire |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |
| `cpc` | FLOAT | Coût moyen par clic |
| `cpm` | FLOAT | Coût moyen pour 1 000 impressions |

</details>

### Ad Stats by Product

Performance de diffusion quotidienne (impressions, clics, dépenses, ctr, cpc, cpm) au niveau de l'annonce, ventilée par produit.

Table: `ad_stats_by_product`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du compartiment quotidien du rapport (UTC) |
| `campaign_id` (clé) | STRING | ID de la campagne parente |
| `ad_group_id` (clé) | STRING | ID du groupe d'annonces parent |
| `ad_id` (clé) | STRING | ID de l'annonce |
| `ad_name` | STRING | Nom de l'annonce |
| `ad_status` | STRING | Statut de l'annonce (active, en pause, archivée) |
| `product_feed_id` (clé) | STRING | ID du flux produits (jointure avec la table de dimensions product_feeds) |
| `product_item_id` (clé) | STRING | ID de l'article du catalogue marchand pour cette ligne |
| `product_title` | STRING | Titre du produit |
| `product_brand` | STRING | Marque du produit |
| `product_price` | FLOAT | Prix du produit tel qu'indiqué dans le flux, montant seul (devise dans product_currency) |
| `product_currency` | STRING | Code de la devise de product_price (ex. EUR) |
| `product_availability` | STRING | Statut de disponibilité du produit dans le flux |
| `product_target_url` | STRING | URL de la page de destination du produit |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions d'annonces délivrées |
| `clicks` | INTEGER | Nombre de clics sur l'annonce |
| `spend` | FLOAT | Montant dépensé, dans la devise du compte publicitaire |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |
| `cpc` | FLOAT | Coût moyen par clic |
| `cpm` | FLOAT | Coût moyen pour 1 000 impressions |

</details>

### Campaign Conversion Stats

Totaux quotidiens des conversions attribuées (après clic et après vue) au niveau de la campagne.

Table: `campaign_conversion_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du compartiment quotidien du rapport (UTC) |
| `campaign_id` (clé) | STRING | ID de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `campaign_status` | STRING | Statut de la campagne (active, en pause, archivée) |
| `order_created_attributed_sales_currency` | STRING | Devise des ventes attribuées |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `conversions` | INTEGER | Total des conversions attribuées (le post-clic prime sur le post-view) |
| `click_through_conversions` | INTEGER | Conversions attribuées à un clic, dans la fenêtre d'attribution après clic configurée |
| `view_through_conversions` | INTEGER | Conversions attribuées à une vue seule, dans la fenêtre fixe d'attribution après vue de 1 jour (complémentaires, non additionnées aux conversions) |
| `order_created_attributed_sales` | FLOAT | Valeur order_created attribuée |

</details>

### Campaign Stats

Performance de diffusion quotidienne (impressions, clics, dépenses, ctr, cpc, cpm) au niveau de la campagne.

Table: `campaign_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du compartiment quotidien du rapport (UTC) |
| `campaign_id` (clé) | STRING | ID de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `campaign_status` | STRING | Statut de la campagne (active, en pause, archivée) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions d'annonces délivrées |
| `clicks` | INTEGER | Nombre de clics sur l'annonce |
| `spend` | FLOAT | Montant dépensé, dans la devise du compte publicitaire |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |
| `cpc` | FLOAT | Coût moyen par clic |
| `cpm` | FLOAT | Coût moyen pour 1 000 impressions |
| `conversions` | INTEGER | Conversions d'objectif attribuées (après clic + après vue) |
| `cpa` | FLOAT | Dépenses divisées par les conversions, dans la devise du compte |
| `post_click_cvr` | FLOAT | Conversions après clic divisées par les clics (ratio) |
| `order_created_attributed_sales` | FLOAT | Valeur order_created attribuée, dans la devise du compte |
| `order_created_roas` | FLOAT | Valeur d'achat attribuée divisée par les dépenses |

</details>

### Campaign Stats by Country

Performance de diffusion quotidienne (impressions, clics, dépenses, ctr, cpc, cpm) au niveau de la campagne, ventilée par pays.

Table: `campaign_stats_by_country`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du compartiment quotidien du rapport (UTC) |
| `campaign_id` (clé) | STRING | ID de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `campaign_status` | STRING | Statut de la campagne (active, en pause, archivée) |
| `country_name` (clé) | STRING | Ventilation par pays de cette ligne |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions d'annonces délivrées |
| `clicks` | INTEGER | Nombre de clics sur l'annonce |
| `spend` | FLOAT | Montant dépensé, dans la devise du compte publicitaire |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |
| `cpc` | FLOAT | Coût moyen par clic |
| `cpm` | FLOAT | Coût moyen pour 1 000 impressions |

</details>

### Campaign Stats by Device

Performance de diffusion quotidienne (impressions, clics, dépenses, ctr, cpc, cpm) au niveau de la campagne, ventilée par appareil.

Table: `campaign_stats_by_device`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du compartiment quotidien du rapport (UTC) |
| `campaign_id` (clé) | STRING | ID de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `campaign_status` | STRING | Statut de la campagne (active, en pause, archivée) |
| `device_type` (clé) | STRING | Ventilation par type d'appareil de cette ligne |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions d'annonces délivrées |
| `clicks` | INTEGER | Nombre de clics sur l'annonce |
| `spend` | FLOAT | Montant dépensé, dans la devise du compte publicitaire |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |
| `cpc` | FLOAT | Coût moyen par clic |
| `cpm` | FLOAT | Coût moyen pour 1 000 impressions |

</details>

### Campaign Stats by Platform

Performance de diffusion quotidienne (impressions, clics, dépenses, ctr, cpc, cpm) au niveau de la campagne, ventilée par plateforme.

Table: `campaign_stats_by_platform`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du compartiment quotidien du rapport (UTC) |
| `campaign_id` (clé) | STRING | ID de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `campaign_status` | STRING | Statut de la campagne (active, en pause, archivée) |
| `platform` (clé) | STRING | Ventilation par plateforme de diffusion : android_app, android_web, desktop_web, ios_app, ios_web, web |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions d'annonces délivrées |
| `clicks` | INTEGER | Nombre de clics sur l'annonce |
| `spend` | FLOAT | Montant dépensé, dans la devise du compte publicitaire |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |
| `cpc` | FLOAT | Coût moyen par clic |
| `cpm` | FLOAT | Coût moyen pour 1 000 impressions |

</details>

### Campaign Stats by Product

Performance de diffusion quotidienne (impressions, clics, dépenses, ctr, cpc, cpm) au niveau de la campagne, ventilée par produit.

Table: `campaign_stats_by_product`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du compartiment quotidien du rapport (UTC) |
| `campaign_id` (clé) | STRING | ID de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `campaign_status` | STRING | Statut de la campagne (active, en pause, archivée) |
| `product_feed_id` (clé) | STRING | ID du flux produits (jointure avec la table de dimensions product_feeds) |
| `product_item_id` (clé) | STRING | ID de l'article du catalogue marchand pour cette ligne |
| `product_title` | STRING | Titre du produit |
| `product_brand` | STRING | Marque du produit |
| `product_price` | FLOAT | Prix du produit tel qu'indiqué dans le flux, montant seul (devise dans product_currency) |
| `product_currency` | STRING | Code de la devise de product_price (ex. EUR) |
| `product_availability` | STRING | Statut de disponibilité du produit dans le flux |
| `product_target_url` | STRING | URL de la page de destination du produit |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions d'annonces délivrées |
| `clicks` | INTEGER | Nombre de clics sur l'annonce |
| `spend` | FLOAT | Montant dépensé, dans la devise du compte publicitaire |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |
| `cpc` | FLOAT | Coût moyen par clic |
| `cpm` | FLOAT | Coût moyen pour 1 000 impressions |

</details>

<!-- End of the pre-built reports -->

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne |
| **Heure de synchronisation** | 3 h 00 | - |
| **Fenêtre de rattrapage** | 30 jours | 7, 14, 30 jours |
| **Chargement de l'historique** | - | 3, 6, 12 mois ou dates personnalisées (jusqu'à 365 jours) |

{% hint style="info" %}
Les tables de statistiques utilisent une stratégie **delete-insert** : chaque exécution supprime et recharge tous les jours de la fenêtre de rattrapage (lookback window), ce qui permet de récupérer les conversions tardives. Les tables de configuration sont en **append-only** : une nouvelle ligne est ajoutée lorsqu'un objet change.
{% endhint %}

***

## Dépannage

<details>

<summary>Erreur d'authentification (401)</summary>

Vérifiez que vous avez utilisé une clé API **Ads Manager** (`sk-ads-…`), et non une clé de la plateforme OpenAI. Si la clé a été supprimée ou régénérée dans Ads Manager, mettez-la à jour dans l'onglet **Settings** du connecteur.

</details>

<details>

<summary>Les tables de conversions sont vides</summary>

Les conversions n'apparaissent qu'une fois qu'un événement de conversion est configuré dans Ads Manager (Measurement Pixel ou Conversions API) et rattaché à vos campagnes.

</details>

<details>

<summary>Les tables par produit sont vides</summary>

Les tables `*_stats_by_product` et `product_feeds` ne contiennent des données que pour les campagnes diffusées en mode **product feed**. Elles restent vides pour les campagnes standard.

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support de QUANTI: à l'adresse support@quanti.io ou consultez notre documentation sur https://www.quanti.io/learn/fr

</details>
