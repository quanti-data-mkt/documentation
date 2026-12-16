---
description: 'Connectez Taboola à QUANTI: en suivant notre guide de configuration.'
---

# Taboola

<a href="https://dbdiagram.io/e/68d2990c7c85fb9961f96134/68d299e47c85fb9961f98ba6" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## <mark style="background-color:blue;">Prérequis</mark>

La connexion de Taboola à QUANTI: nécessite l'accès à un compte [Taboola](https://authentication.taboola.com/authentication/login) ainsi qu'un Client ID et un Secret ID, que vous ne pouvez obtenir qu'en contactant votre Account Manager Taboola.

***

## <mark style="background-color:blue;">Instructions de configuration</mark>

1. Connectez votre compte Taboola pour permettre à QUANTI: d'accéder à vos données
2. Informations du connecteur
   1. Connector Name : donnez un nom à votre connecteur. Il doit être unique.
   2. Dataset ID : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
3. Sélectionnez les comptes à synchroniser.
4. Sélectionnez les requêtes : vous pouvez sélectionner les requêtes prédéfinies que vous souhaitez synchroniser.

***

## <mark style="background-color:blue;">Pre-built reports</mark>

* **account\_history** : contient l'historique des comptes publicitaires, avec leurs configurations et leur statut d'activité.
* **campaign\_history** : suit le cycle de vie et la configuration des campagnes publicitaires au fil du temps.
* **campaign\_site\_day\_report** : fournit un aperçu quotidien de la performance des campagnes selon les sites et les périodes.
* **campaign\_item\_report** : performance quotidienne par élément sponsorisé (article), avec l'URL de destination, la vignette et le fournisseur de contenu.
* **user\_segment\_report** : performance quotidienne des campagnes ventilée par segment d'audience tiers (Marketplace Audiences).

***

## <mark style="background-color:blue;">Schéma des données</mark>

### Dimensions

#### `account_history`

```mermaid
erDiagram
    account_history {
        timestamp _quanti_loaded_at PK
        int id PK
        string account_id PK
        boolean is_active
        string language
        string name
        string parent_network
        string timezone
        string type
    }
```

#### `campaign_history`

```mermaid
erDiagram
    campaign_history {
        timestamp _quanti_loaded_at PK
        string account_id PK
        int id PK
        string approval_state
        float cpc
        string daily_ad_delivery_model
        float daily_cap
        date end_date
        boolean is_active
        string name
        float spending_limit
        string spending_limit_model
        float spent
        date start_date
        string status
        string tracking_code
        string traffic_allocation_mode
    }
```

### Rapports

#### `campaign_site_day_report`

```mermaid
erDiagram
    campaign_site_day_report {
        timestamp _quanti_date PK
        int campaign_id PK
        string site PK
        string campaign_name
        string site_name
        int impressions
        int visible_impressions
        int clicks
        float spent
        float ctr
        float vctr
        float cpc
        float cpm
        float vcpm
        float cpa
        float roas
        float conversions_value
        string currency
        string timezone
    }
```

#### `campaign_item_report`

```mermaid
erDiagram
    campaign_item_report {
        timestamp _quanti_date PK
        int campaign_id PK
        string item_id PK
        string campaign_name
        string item_name
        string url
        string thumbnail_url
        string content_provider
        int impressions
        int visible_impressions
        int clicks
        float spent
        float conversions_value
        float ctr
        float vctr
        float cpc
        float cpm
        float vcpm
        float cpa
        float cvr
        float roas
        string currency
    }
```

#### `user_segment_report`

```mermaid
erDiagram
    user_segment_report {
        timestamp _quanti_date PK
        int campaign_id PK
        string data_partner_audience_id PK
        string partner_name
        string audience_name
        string audience_description
        int impressions
        int visible_impressions
        int clicks
        float spent
        float conversions_value
        float ctr
        float vctr
        float cpc
        float cpm
        float vcpm
        float cpa
        float cvr
        float roas
        string currency
        string timezone
    }
```

***

<a href="https://dbdiagram.io/e/68d2990c7c85fb9961f96134/68d299e47c85fb9961f98ba6" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>
