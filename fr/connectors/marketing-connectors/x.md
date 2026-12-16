---
description: 'Connectez X Ads à QUANTI: en suivant notre guide de configuration.'
---

# X Ads

{% hint style="info" %}
Ce connecteur est actuellement en **bêta**. Il utilise la [X Ads API v12](https://developer.x.com/en/docs/x-ads-api) via OAuth 1.0a.
{% endhint %}

<a href="https://dbdiagram.io/e/6a9ab9a550ad2c46dc403b31/6a9ab9b95450bea1beef25a1" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Vue d'ensemble

Le connecteur X Ads récupère les données de gestion des campagnes et les statistiques de performance de votre compte X Ads dans votre data warehouse. Il couvre toute la hiérarchie publicitaire, de la configuration du compte jusqu'à chaque tweet sponsorisé, ainsi que le contenu des tweets et les ressources média.

Les données se répartissent en deux types :

* **Tables d'historique** (SCD Type 2) : elles enregistrent chaque modification des campagnes, des groupes d'annonces, des créations et des paramètres du compte au fil du temps, en ajoutant une nouvelle ligne à chaque changement de `updated_at`.
* **Tables de statistiques** : métriques de performance quotidiennes au niveau de la campagne, du line item et du tweet sponsorisé, actualisées avec une fenêtre de rattrapage (lookback window) configurable.

***

## Prérequis

* Un **compte X Ads** actif
* Un accès au compte en tant que **Account Admin** ou supérieur

Aucune application développeur ni clé API n'est nécessaire : l'authentification se fait via OAuth 1.0a, directement dans le parcours de configuration.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Connectez votre compte X**

Cliquez sur **Connect with X** et autorisez QUANTI: à accéder à votre compte X Ads. Vous êtes redirigé vers X pour approuver la connexion, puis ramené dans QUANTI:.
{% endstep %}

{% step %}
**Sélectionnez vos comptes publicitaires**

Choisissez un ou plusieurs comptes X Ads à synchroniser. Chaque compte sélectionné est synchronisé indépendamment.
{% endstep %}

{% step %}
**Sélectionnez vos pre-built reports**

Choisissez les pre-built reports à activer. Vous pouvez activer tous les rapports ou sélectionner uniquement ceux qui correspondent à votre cas d'usage. Consultez la section [Pre-built reports](#pre-built-reports) pour une description de chaque table.
{% endstep %}

{% step %}
**Nommez votre connecteur**

Donnez au connecteur un nom unique au sein de votre projet QUANTI:, puis cliquez sur **Create**.
{% endstep %}
{% endstepper %}

***

## Pre-built reports

Le connecteur fournit **16 tables pre-built** organisées en quatre groupes : compte et médias, structure des campagnes, métriques de performance et contenu des tweets.

### Modèle de données

👉 [Ouvrir le diagramme interactif sur dbdiagram.io](https://dbdiagram.io/e/6a9ab9a550ad2c46dc403b31/6a9ab9b95450bea1beef25a1)

```mermaid
erDiagram
    account_history {
        string account_id PK
        timestamp updated_at PK
        string name
        string timezone
        string approval_status
        string industry_type
    }
    account_media_history {
        string account_id PK
        string account_media_id PK
        timestamp updated_at PK
        string media_key
        string creative_type
    }
    media_library {
        string account_id PK
        string media_key PK
        string media_type
        string media_status
        timestamp created_at
    }
    campaign_history {
        string account_id PK
        string campaign_id PK
        timestamp updated_at PK
        string name
        string entity_status
        int daily_budget_amount_local_micro
        string currency
    }
    campaign_stats {
        date date PK
        string account_id PK
        string campaign_id PK
        string placement PK
        int impressions
        int clicks
        int billed_charge_local_micro
    }
    line_item_history {
        string account_id PK
        string line_item_id PK
        timestamp updated_at PK
        string campaign_id
        string name
        string entity_status
        string bid_strategy
        int bid_amount_local_micro
    }
    line_item_stats {
        date date PK
        string account_id PK
        string line_item_id PK
        string placement PK
        string campaign_id
        int impressions
        int clicks
        int billed_charge_local_micro
    }
    media_creative_history {
        string account_id PK
        string media_creative_id PK
        timestamp updated_at PK
        string line_item_id
        string account_media_id
        string entity_status
    }
    promoted_tweet_history {
        string account_id PK
        string promoted_tweet_id PK
        timestamp updated_at PK
        string tweet_id
        string line_item_id
        string entity_status
        string approval_status
    }
    promoted_tweet_stats {
        date date PK
        string account_id PK
        string promoted_tweet_id PK
        string placement PK
        string tweet_id
        string line_item_id
        int impressions
        int clicks
        int billed_charge_local_micro
    }
    tweet {
        string account_id PK
        string tweet_id PK
        string full_text
        string lang
        string tweet_type
        boolean nullcast
        timestamp created_at
    }
    tweet_hashtag {
        string account_id PK
        string tweet_id PK
        string text PK
    }
    tweet_media {
        string account_id PK
        string tweet_id PK
        string media_id PK
        string media_type
        string media_url_https
    }
    tweet_symbol {
        string account_id PK
        string tweet_id PK
        string text PK
    }
    tweet_url {
        string account_id PK
        string tweet_id PK
        string url PK
        string expanded_url
    }
    tweet_user_mention {
        string account_id PK
        string tweet_id PK
        string user_id PK
        string screen_name
    }

    account_history ||--o{ campaign_history : "account_id"
    account_history ||--o{ account_media_history : "account_id"
    account_media_history }o--o{ media_library : "media_key"
    campaign_history ||--o{ campaign_stats : "campaign_id"
    campaign_history ||--o{ line_item_history : "campaign_id"
    line_item_history ||--o{ line_item_stats : "line_item_id"
    line_item_history ||--o{ media_creative_history : "line_item_id"
    line_item_history ||--o{ promoted_tweet_history : "line_item_id"
    media_creative_history }o--o{ account_media_history : "account_media_id"
    promoted_tweet_history ||--o{ promoted_tweet_stats : "promoted_tweet_id"
    promoted_tweet_history }o--|| tweet : "tweet_id"
    tweet ||--o{ tweet_hashtag : "tweet_id"
    tweet ||--o{ tweet_media : "tweet_id"
    tweet ||--o{ tweet_symbol : "tweet_id"
    tweet ||--o{ tweet_url : "tweet_id"
    tweet ||--o{ tweet_user_mention : "tweet_id"
```

### Compte et médias

| Table | Description |
|---|---|
| `account_history` | Paramètres et configuration du compte, en SCD Type 2 sur `updated_at`. Suit le nom, le fuseau horaire, le statut d'approbation et le secteur d'activité. |
| `account_media_history` | Ressources média au niveau du compte (preroll/interstitial), en SCD Type 2 sur `updated_at`. |
| `media_library` | Catalogue de toutes les ressources média (images, vidéos, GIF) du compte, actualisé à chaque exécution. Peut être joint aux tweets et aux créations via `media_key`. |

### Structure des campagnes

| Table | Description |
|---|---|
| `campaign_history` | Paramètres, budget et statut des campagnes, en SCD Type 2 sur `updated_at`. Suit les changements de budget, les mises en pause et les modifications de calendrier. |
| `line_item_history` | Ciblage, enchères et statut des groupes d'annonces, en SCD Type 2 sur `updated_at`. Inclut la stratégie d'enchères, les emplacements et l'objectif. |
| `media_creative_history` | Associations entre les line items et les ressources média du compte, en SCD Type 2 sur `updated_at`. |
| `promoted_tweet_history` | Associations des tweets sponsorisés et leur statut de diffusion et d'approbation, en SCD Type 2 sur `updated_at`. |

### Métriques de performance

Les tables de statistiques fournissent des **métriques quotidiennes** segmentées par `placement` (`ALL_ON_TWITTER` ou `PUBLISHER_NETWORK`).

| Table | Description |
|---|---|
| `campaign_stats` | Métriques quotidiennes au niveau de la campagne. Clé : `date` + `account_id` + `campaign_id` + `placement`. |
| `line_item_stats` | Métriques quotidiennes au niveau du groupe d'annonces. Clé : `date` + `account_id` + `line_item_id` + `placement`. |
| `promoted_tweet_stats` | Métriques quotidiennes au niveau du tweet sponsorisé. Clé : `date` + `account_id` + `promoted_tweet_id` + `placement`. |

Toutes les tables de statistiques partagent le même jeu de métriques :

| Métrique | Description |
|---|---|
| `impressions` | Nombre de fois où l'annonce a été affichée |
| `engagements` | Nombre total d'interactions |
| `clicks` | Nombre total de clics |
| `url_clicks` | Clics sur les URL de l'annonce |
| `card_engagements` | Interactions avec la carte associée |
| `likes` | Nombre de mentions J'aime |
| `replies` | Nombre de réponses |
| `retweets` | Nombre de retweets |
| `follows` | Nouveaux abonnés gagnés grâce à l'annonce |
| `profile_visits` | Visites du profil de l'annonceur |
| `hashtag_clicks` | Clics sur les hashtags de l'annonce |
| `billed_engagements` | Actions d'engagement facturables |
| `billed_charge_local_micro` | Dépense totale en devise locale (en micros : divisez par 1 000 000 pour obtenir le montant réel) |
| `video_total_views` | Vues vidéo MRC (≥50 % visible pendant 2 s) |
| `video_3s100pct_views` | Vues 100 % visibles d'une durée ≥3 s |
| `video_views_25` / `_50` / `_75` / `_100` | Vues atteignant 25 %, 50 %, 75 %, 100 % de la vidéo |
| `video_content_starts` | Nombre de démarrages du contenu vidéo |
| `video_6s_views` | Vues d'une durée ≥6 s |

### Contenu des tweets

| Table | Description |
|---|---|
| `tweet` | Contenu et métadonnées de tous les tweets (organiques et sponsorisés). Les entités sont dénormalisées dans des tables enfants. |
| `tweet_hashtag` | Hashtags extraits des entités du tweet, une ligne par hashtag et par tweet. |
| `tweet_media` | Ressources média jointes aux tweets, une ligne par média et par tweet. |
| `tweet_symbol` | Cashtags extraits des entités du tweet, une ligne par cashtag et par tweet. |
| `tweet_url` | URL extraites des entités du tweet, une ligne par URL et par tweet. |
| `tweet_user_mention` | Mentions d'utilisateurs extraites des entités du tweet, une ligne par mention et par tweet. |

***

<a href="https://dbdiagram.io/e/6a9ab9a550ad2c46dc403b31/6a9ab9b95450bea1beef25a1" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Planification

| Paramètre | Options |
|---|---|
| **Fréquence** | Quotidienne (recommandée) ou hebdomadaire |
| **Fenêtre de rattrapage** | 1, 3, 7, 14 ou 30 jours |
| **Chargement de l'historique** | Jusqu'à 730 jours (≈2 ans) |

{% hint style="info" %}
Les tables de statistiques utilisent une stratégie **delete-insert** sur la fenêtre de rattrapage : chaque exécution supprime et recharge la période sélectionnée pour tenir compte des remontées tardives de X. Les tables d'historique (de dimensions) utilisent une insertion **append-only** basée sur `updated_at`.
{% endhint %}

***

## Dépannage

<details>

<summary>L'autorisation OAuth échoue ou expire</summary>

Les jetons OAuth 1.0a de X n'expirent pas automatiquement, mais ils peuvent être révoqués par l'utilisateur ou par X (par exemple après un changement de mot de passe). Si le connecteur signale une erreur d'authentification, reconnectez votre compte X depuis l'onglet **Settings** du connecteur.

</details>

<details>

<summary>Certaines tables pre-built sont vides après la première exécution</summary>

Certaines tables (par exemple `tweet_hashtag`, `tweet_symbol`) ne contiennent des données que si les entités correspondantes existent dans vos tweets sponsorisés. Une table vide pour un compte tout juste connecté est normale si aucun contenu de ce type n'a été sponsorisé.

</details>

<details>

<summary>Les statistiques diffèrent de celles de l'interface X Ads</summary>

X applique des corrections d'attribution tardives sur une fenêtre de 30 jours. Utilisez une fenêtre de rattrapage d'au moins 7 jours pour capter ces ajustements. Pour les comparaisons d'un mois sur l'autre, une fenêtre de rattrapage de 30 jours est recommandée.

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support QUANTI: à l'adresse support@quanti.io ou consultez notre documentation sur https://docs.quanti.io

</details>
