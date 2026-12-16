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

## Pre-built reports

Le connecteur fournit **27 tables pre-built** organisées en trois groupes : configuration, performance de diffusion et conversions.

### Modèle de données

👉 [Ouvrir le diagramme interactif sur dbdiagram.io](https://dbdiagram.io/d/[OpenAi-Ads]-6b0855db4af980b2fb9c018d)

```mermaid
erDiagram
    ad_account {
        string id PK
        string account_name
        string brand_name
        string timezone
        string currency_code
        string review_status
    }
    campaigns {
        string id PK
        timestamp updated_at PK
        string name
        string status
        string bidding_type
        string mode
        int budget_lifetime_spend_limit_micros
    }
    ad_groups {
        string id PK
        timestamp updated_at PK
        string campaign_id FK
        string name
        string status
        int bidding_config_max_bid_micros
        string product_set_product_feed_id FK
    }
    ads {
        string id PK
        timestamp updated_at PK
        string ad_group_id FK
        string name
        string status
        string creative_type
        string creative_title
    }
    product_feeds {
        string id PK
        timestamp updated_at PK
        string name
        string status
    }
    custom_audiences {
        string id PK
        timestamp updated_at PK
        string name
    }
    campaign_stats {
        date date PK
        string campaign_id PK
        int impressions
        int clicks
        float spend
        int conversions
    }
    ad_group_stats {
        date date PK
        string campaign_id PK
        string ad_group_id PK
        int impressions
        int clicks
        float spend
        int conversions
    }
    ad_stats {
        date date PK
        string campaign_id PK
        string ad_group_id PK
        string ad_id PK
        int impressions
        int clicks
        float spend
        int conversions
    }
    campaign_stats_by_product {
        date date PK
        string campaign_id PK
        string product_feed_id PK
        string product_item_id PK
        int impressions
        int clicks
        float spend
    }

    campaigns ||--o{ ad_groups : "campaign_id"
    ad_groups ||--o{ ads : "ad_group_id"
    product_feeds ||--o{ ad_groups : "product_set_product_feed_id"
    campaigns ||--o{ campaign_stats : "campaign_id"
    ad_groups ||--o{ ad_group_stats : "ad_group_id"
    ads ||--o{ ad_stats : "ad_id"
    product_feeds ||--o{ campaign_stats_by_product : "product_feed_id"
```

{% hint style="info" %}
Les montants sont exprimés dans la devise du compte publicitaire (`ad_account.currency_code`). Les champs qui se terminent par `_micros` sont en micros : divisez par 1 000 000 pour obtenir le montant réel.
{% endhint %}

### Configuration

| Table | Description |
|---|---|
| `ad_account` | Paramètres du compte publicitaire : noms, URL de destination, statut, fuseau horaire, devise et statut de validation de la marque. Clé : `id`. |
| `campaigns` | Configuration des campagnes : statut, calendrier, objectif d'optimisation (`bidding_type`), mode (`product_feed` ou standard), budget total, ciblage par zone géographique, plateforme et audience. Clé : `id` + `updated_at`. |
| `ad_groups` | Configuration des groupes d'annonces : statut, indications de contexte, événement de facturation, enchère maximale, multiplicateurs d'enchère par audience, flux de produits et filtres. Clé : `id` + `updated_at`. |
| `ads` | Configuration des annonces et contenu créatif : format (par exemple `chat_card`), titre, corps, URL de la page de destination. Clé : `id` + `updated_at`. |
| `custom_audiences` | Audiences personnalisées disponibles pour le ciblage. Clé : `id` + `updated_at`. |
| `product_feeds` | Flux de produits marchands utilisés par les campagnes à flux de produits. Clé : `id` + `updated_at`. |

Les champs de ciblage et de filtre qui contiennent des listes (par exemple `targeting_locations_include`, `context_hints`, `product_set_filters`) sont stockés sous la forme d'un tableau JSON sérialisé en chaîne de caractères.

### Performance de diffusion

Métriques quotidiennes, une ligne par jour et par objet. Les tables avec une ventilation ajoutent une colonne à la clé.

| Table | Niveau | Ventilation |
|---|---|---|
| `ad_account_stats` | Compte publicitaire | Aucune |
| `ad_account_stats_by_country` | Compte publicitaire | `country_name` |
| `campaign_stats` | Campagne | Aucune |
| `campaign_stats_by_country` | Campagne | `country_name` |
| `campaign_stats_by_device` | Campagne | `device_type` |
| `campaign_stats_by_platform` | Campagne | `platform` |
| `campaign_stats_by_product` | Campagne | `product_feed_id` + `product_item_id` |
| `ad_group_stats` | Groupe d'annonces | Aucune |
| `ad_group_stats_by_device` | Groupe d'annonces | `device_type` |
| `ad_group_stats_by_platform` | Groupe d'annonces | `platform` |
| `ad_group_stats_by_product` | Groupe d'annonces | `product_feed_id` + `product_item_id` |
| `ad_stats` | Annonce | Aucune |
| `ad_stats_by_country` | Annonce | `country_name` |
| `ad_stats_by_device` | Annonce | `device_type` |
| `ad_stats_by_platform` | Annonce | `platform` |
| `ad_stats_by_product` | Annonce | `product_feed_id` + `product_item_id` |

L'API OpenAI Ads ne renvoie qu'une seule ventilation par rapport, c'est pourquoi chaque ventilation fait l'objet d'une table distincte.

Valeurs de `platform` : `android_app`, `android_web`, `desktop_web`, `ios_app`, `ios_web`, `web`. Utilisez-la pour comparer les applications ChatGPT et le web.

Les tables par produit incluent aussi les informations produit issues du flux : `product_title`, `product_brand`, `product_price`, `product_availability`, `product_target_url`.

Toutes les tables de diffusion partagent ces métriques :

| Métrique | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions d'annonces diffusées |
| `clicks` | INTEGER | Nombre de clics sur l'annonce |
| `spend` | FLOAT | Montant dépensé, dans la devise du compte publicitaire |
| `ctr` | FLOAT | Taux de clics (clics / impressions) |
| `cpc` | FLOAT | Coût moyen par clic |
| `cpm` | FLOAT | Coût moyen pour 1 000 impressions |

Les tables sans ventilation (`ad_account_stats`, `campaign_stats`, `ad_group_stats`, `ad_stats`) ajoutent des métriques de conversion :

| Métrique | Type | Description |
|---|---|---|
| `conversions` | INTEGER | Conversions d'objectif attribuées |
| `cpa` | FLOAT | Dépenses divisées par les conversions, dans la devise du compte |
| `post_click_cvr` | FLOAT | Conversions après clic divisées par les clics |
| `order_created_attributed_sales` | FLOAT | Valeur des achats attribués (`order_created`), dans la devise du compte |
| `order_created_roas` | FLOAT | Valeur des achats attribués divisée par les dépenses |

### Conversions

Conversions attribuées quotidiennes, réparties entre conversions après clic et conversions après affichage.

| Table | Niveau | Clé |
|---|---|---|
| `ad_account_conversion_stats` | Compte publicitaire | `date` + `ad_account_id` |
| `campaign_conversion_stats` | Campagne | `date` + `campaign_id` |
| `ad_group_conversion_stats` | Groupe d'annonces | `date` + `campaign_id` + `ad_group_id` |
| `ad_conversion_stats` | Annonce | `date` + `campaign_id` + `ad_group_id` + `ad_id` |

| Métrique | Type | Description |
|---|---|---|
| `conversions` | INTEGER | Total des conversions attribuées. Lorsqu'une conversion est éligible aux deux, le clic l'emporte sur l'affichage. |
| `click_through_conversions` | INTEGER | Conversions attribuées à un clic, dans la fenêtre d'attribution au clic définie dans Ads Manager |
| `view_through_conversions` | INTEGER | Conversions attribuées à un affichage seul, dans une fenêtre fixe de 1 jour. Non additionnées dans `conversions`. |
| `order_created_attributed_sales` | FLOAT | Valeur des achats attribués (`order_created`) |
| `order_created_attributed_sales_currency` | STRING | Devise des ventes attribuées |

{% hint style="info" %}
Les tables de conversions ne sont alimentées que si le suivi des conversions (Measurement Pixel ou Conversions API) est configuré dans Ads Manager.
{% endhint %}

***

<a href="https://dbdiagram.io/d/[OpenAi-Ads]-6b0855db4af980b2fb9c018d" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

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

Contactez le support de QUANTI: à l'adresse support@quanti.io ou consultez notre documentation sur https://docs.quanti.io

</details>
