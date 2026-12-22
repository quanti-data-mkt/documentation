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

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 16 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Account History

Historique des paramètres et de la configuration des comptes X Ads. Une nouvelle ligne est enregistrée à chaque changement de updated_at (SCD Type 2). Suivre l'évolution dans le temps de la configuration du compte (nom, fuseau horaire, statut d'approbation, secteur).

Table: `account_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` (clé) | STRING | Identifiant unique du compte X Ads |
| `updated_at` (clé) | TIMESTAMP | Date de dernière mise à jour du compte (champ clé pour l'historisation) |
| `name` | STRING | Nom d'affichage du compte |
| `business_name` | STRING | Raison sociale associée au compte |
| `timezone` | STRING | Fuseau horaire du compte (par ex. America/Los_Angeles) |
| `timezone_switch_at` | TIMESTAMP | Date du dernier changement de fuseau horaire |
| `created_at` | TIMESTAMP | Date de création du compte |
| `approval_status` | STRING | Statut d'approbation du compte (par ex. ACCEPTED) |
| `deleted` | BOOLEAN | Indique si le compte a été supprimé |
| `business_id` | STRING | ID de l'entité commerciale associée |
| `industry_type` | STRING | Catégorie sectorielle du compte |

</details>

### Account Media History

Historique des médias au niveau du compte (preroll/interstitiel), SCD Type 2 sur updated_at. Suivre dans le temps les éléments de création du compte.

Table: `account_media_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` (clé) | STRING | ID du compte X Ads (injecté) |
| `account_media_id` (clé) | STRING | ID de l'objet média du compte |
| `updated_at` (clé) | TIMESTAMP | Date de dernière mise à jour (clé d'historisation) |
| `media_key` | STRING | Clé média de l'asset de bibliothèque associé (normalisée depuis video_id) |
| `creative_type` | STRING | Type de format de la création |
| `deleted` | BOOLEAN | Indique si supprimé |
| `created_at` | TIMESTAMP | Date de création |

</details>

### Campaign History

Historique des paramètres, du budget et du statut des campagnes (SCD Type 2 sur updated_at). Suivre l'évolution des campagnes : changements de budget, pauses, modifications du calendrier.

Table: `campaign_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` (clé) | STRING | ID du compte X Ads (injecté) |
| `campaign_id` (clé) | STRING | ID de la campagne (base 36) |
| `updated_at` (clé) | TIMESTAMP | Date de dernière mise à jour (clé d'historisation) |
| `name` | STRING | Nom d'affichage de la campagne |
| `entity_status` | STRING | Statut défini par l'annonceur |
| `effective_status` | STRING | Statut de diffusion effectif |
| `servable` | BOOLEAN | Indique si la campagne peut être diffusée |
| `funding_instrument_id` | STRING | ID de l'instrument de financement |
| `daily_budget_amount_local_micro` | INTEGER | Budget quotidien en micros |
| `total_budget_amount_local_micro` | INTEGER | Plafond du budget total en micros |
| `standard_delivery` | BOOLEAN | Rythme de diffusion uniforme activé |
| `start_time` | TIMESTAMP | Date de début programmée |
| `end_time` | TIMESTAMP | Date de fin programmée (null = sans fin) |
| `duration_in_days` | INTEGER | Durée en jours |
| `frequency_cap` | INTEGER | Nombre maximal d'affichages d'une annonce à un utilisateur |
| `purchase_order_number` | STRING | Référence de l'insertion order |
| `currency` | STRING | Code devise ISO 4217 |
| `created_at` | TIMESTAMP | Date de création |
| `deleted` | BOOLEAN | Indique si supprimé |

</details>

### Line Item History

Historique du ciblage, des enchères et du statut des groupes d'annonces (SCD Type 2 sur updated_at). Suivre dans le temps les changements de ciblage et de stratégie d'enchères.

Table: `line_item_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` (clé) | STRING | ID du compte X Ads (injecté) |
| `line_item_id` (clé) | STRING | ID du line item (base 36) |
| `updated_at` (clé) | TIMESTAMP | Date de dernière mise à jour (clé d'historisation) |
| `campaign_id` | STRING | ID de la campagne parente |
| `name` | STRING | Nom d'affichage du line item |
| `entity_status` | STRING | Statut défini par l'annonceur |
| `product_type` | STRING | Type de produit promu |
| `objective` | STRING | Objectif de la campagne |
| `placements` | STRING | Tableau JSON des emplacements |
| `bid_type` | STRING | Type d'enchère (ancien) |
| `bid_strategy` | STRING | Stratégie d'enchères |
| `bid_amount_local_micro` | INTEGER | Montant de l'enchère en micros |
| `automatically_select_bid` | BOOLEAN | Sélection automatique de l'enchère |
| `charge_by` | STRING | Événement de facturation |
| `bid_unit` | STRING | Unité utilisée pour les enchères |
| `optimization` | STRING | Stratégie d'optimisation de la diffusion |
| `total_budget_amount_local_micro` | INTEGER | Plafond du budget total en micros |
| `start_time` | TIMESTAMP | Date de début programmée |
| `end_time` | TIMESTAMP | Date de fin programmée (null = sans fin) |
| `duration_in_days` | INTEGER | Durée en jours |
| `frequency_cap` | INTEGER | Nombre maximal d'affichages d'une annonce à un utilisateur |
| `categories` | STRING | Tableau JSON des codes de catégorie IAB |
| `advertiser_domain` | STRING | Domaine du site web de l'annonceur |
| `primary_web_event_tag` | STRING | ID de la balise d'événement web principale |
| `ios_app_store_identifier` | STRING | ID App Store iOS (MAP) |
| `android_app_store_identifier` | STRING | ID de l'application Android (MAP) |
| `currency` | STRING | Code devise ISO 4217 |
| `created_at` | TIMESTAMP | Date de création |
| `deleted` | BOOLEAN | Indique si supprimé |

</details>

### Media Creative History

Historique des associations entre line items et médias du compte (SCD Type 2 sur updated_at). Reconstituer les créations actives par line item dans le temps.

Table: `media_creative_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` (clé) | STRING | ID du compte X Ads (injecté) |
| `media_creative_id` (clé) | STRING | ID de l'association média-création |
| `updated_at` (clé) | TIMESTAMP | Date de dernière mise à jour (clé d'historisation) |
| `line_item_id` | STRING | ID du line item associé |
| `account_media_id` | STRING | ID de l'asset média du compte utilisé comme création |
| `entity_status` | STRING | Statut de diffusion |
| `approval_status` | STRING | Statut de l'avis |
| `deleted` | BOOLEAN | Indique si supprimé |
| `created_at` | TIMESTAMP | Date de création |

</details>

### Media Library

Catalogue de tous les assets média (images, vidéos, GIF) du compte (état actuel). Référentiel des médias du compte, joignable aux tweets et aux créations.

Table: `media_library`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` (clé) | STRING | ID du compte X Ads (injecté) |
| `media_key` (clé) | STRING | ID unique de l'élément média (type_prefix_media_id) |
| `name` | STRING | Nom défini par l'utilisateur |
| `file_name` | STRING | Nom du fichier d'origine |
| `description` | STRING | Description définie par l'utilisateur |
| `title` | STRING | Titre défini par l'utilisateur |
| `media_type` | STRING | Type de média (VIDEO, IMAGE, GIF) |
| `media_category` | STRING | Catégorie du média (par ex. TWEET_IMAGE), pas renseignée sur tous les assets |
| `media_url` | STRING | URL publique du média |
| `media_status` | STRING | Statut du traitement |
| `tweeted` | BOOLEAN | Utilisé dans au moins un tweet |
| `deleted` | BOOLEAN | Indique si supprimé |
| `duration` | INTEGER | Durée en ms (null pour les images) |
| `aspect_ratio` | STRING | Format d'image (vidéos/GIF) |
| `original_width` | INTEGER | Largeur de la source en pixels (champ d'API non documenté, renvoyé en pratique) |
| `original_height` | INTEGER | Hauteur de la source en pixels (champ d'API non documenté, renvoyé en pratique) |
| `poster_media_key` | STRING | Clé média de la miniature de la vidéo |
| `poster_media_url` | STRING | URL publique de la miniature de la vidéo |
| `created_at` | TIMESTAMP | Date d'ajout à la bibliothèque |
| `updated_at` | TIMESTAMP | Date de dernière mise à jour |

</details>

### Promoted Tweet History

Historique des tweets sponsorisés et de leur statut (SCD Type 2 sur updated_at). Suivre quels tweets ont été sponsorisés, dans quels groupes d'annonces et avec quel statut.

Table: `promoted_tweet_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` (clé) | STRING | ID du compte X Ads (injecté) |
| `promoted_tweet_id` (clé) | STRING | ID d'association du tweet promu (base 36) |
| `updated_at` (clé) | TIMESTAMP | Date de dernière mise à jour (clé d'historisation) |
| `tweet_id` | STRING | ID du tweet sous-jacent (post X) |
| `line_item_id` | STRING | ID de la line item parente |
| `entity_status` | STRING | Statut de diffusion |
| `approval_status` | STRING | Statut d'approbation de l'avis |
| `created_at` | TIMESTAMP | Date de création de l'association |
| `deleted` | BOOLEAN | Indique si dissocié |

</details>

### Tweet

Contenu et métadonnées de tous les tweets (organiques et sponsorisés). Entités dénormalisées dans des tables enfants. Analyser le contenu des tweets sponsorisés sur X Ads.

Table: `tweet`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` (clé) | STRING | ID du compte X Ads (injecté) |
| `tweet_id` (clé) | STRING | ID du tweet (post X) |
| `full_text` | STRING | Contenu texte complet |
| `lang` | STRING | Langue (ISO 639-1) |
| `tweet_type` | STRING | PUBLISHED, SCHEDULED, DRAFT |
| `nullcast` | BOOLEAN | Promu uniquement (absent du fil organique) |
| `source` | STRING | Application cliente utilisée |
| `favorite_count` | INTEGER | Nombre de j'aime |
| `retweet_count` | INTEGER | Nombre de retweets |
| `conversation_settings` | STRING | Qui peut répondre |
| `in_reply_to_status_id` | STRING | ID du tweet auquel il répond |
| `in_reply_to_user_id` | STRING | ID de l'utilisateur auquel le tweet répond |
| `in_reply_to_screen_name` | STRING | Nom d'utilisateur auquel le tweet répond |
| `created_at` | TIMESTAMP | Date de création du tweet |

</details>

### Tweet Hashtag

Hashtags extraits des entités des tweets (une ligne par hashtag). Analyser les hashtags utilisés dans les tweets sponsorisés.

Table: `tweet_hashtag`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` (clé) | STRING | ID du compte X Ads (injecté) |
| `tweet_id` (clé) | STRING | ID du tweet parent |
| `text` (clé) | STRING | Texte du hashtag sans # |

</details>

### Tweet Media

Médias joints aux tweets, extraits des entités (une ligne par média). Analyser les médias joints aux tweets sponsorisés.

Table: `tweet_media`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` (clé) | STRING | ID du compte X Ads (injecté) |
| `tweet_id` (clé) | STRING | ID du tweet parent |
| `media_id` (clé) | STRING | ID de l'asset média |
| `media_url_https` | STRING | URL HTTPS du média |
| `media_type` | STRING | photo, video, animated_gif |
| `width` | INTEGER | Largeur en pixels |
| `height` | INTEGER | Hauteur en pixels |

</details>

### Tweet Symbol

Cashtags extraits des entités des tweets (une ligne par symbole). Analyser les cashtags utilisés dans les tweets sponsorisés.

Table: `tweet_symbol`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` (clé) | STRING | ID du compte X Ads (injecté) |
| `tweet_id` (clé) | STRING | ID du tweet parent |
| `text` (clé) | STRING | Symbole du cashtag sans $ |

</details>

### Tweet URL

URL extraites des entités du tweet (une ligne par URL). Analyser les liens des tweets sponsorisés.

Table: `tweet_url`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` (clé) | STRING | ID du compte X Ads (injecté) |
| `tweet_id` (clé) | STRING | ID du tweet parent |
| `url` (clé) | STRING | URL raccourcie t.co |
| `expanded_url` | STRING | URL de destination entièrement résolue |
| `display_url` | STRING | URL lisible pour l'affichage |

</details>

### Tweet User Mention

Mentions d'utilisateurs extraites des entités du tweet (une ligne par mention). Analyser les comptes mentionnés dans les tweets sponsorisés.

Table: `tweet_user_mention`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` (clé) | STRING | ID du compte X Ads (injecté) |
| `tweet_id` (clé) | STRING | ID du tweet parent |
| `user_id` (clé) | STRING | ID de l'utilisateur mentionné |
| `name` | STRING | Nom d'affichage de l'utilisateur mentionné |
| `screen_name` | STRING | @handle de l'utilisateur mentionné |

</details>

## Tables de faits

### Campaign Stats

Métriques quotidiennes de performance au niveau de la campagne (analytics asynchrones). Analyser la performance quotidienne des campagnes.

Table: `campaign_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date des métriques |
| `account_id` (clé) | STRING | ID du compte X Ads (injecté) |
| `campaign_id` (clé) | STRING | campaign_id (issu du job) |
| `placement` (clé) | STRING | Emplacement (ALL_ON_TWITTER, PUBLISHER_NETWORK) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'affichages de l'annonce |
| `engagements` | INTEGER | Nombre total d'interactions |
| `clicks` | INTEGER | Nombre total de clics |
| `url_clicks` | INTEGER | Nombre de clics sur les URL de l'annonce |
| `card_engagements` | INTEGER | Interactions avec la carte jointe |
| `likes` | INTEGER | Nombre de j'aime (favoris) |
| `replies` | INTEGER | Nombre de réponses |
| `retweets` | INTEGER | Nombre de retweets |
| `follows` | INTEGER | Nouveaux abonnés gagnés grâce à l'annonce |
| `profile_visits` | INTEGER | Visites du profil de l'annonceur |
| `hashtag_clicks` | INTEGER | Clics sur les hashtags de l'annonce |
| `billed_engagements` | INTEGER | Nombre d'actions d'engagement facturables |
| `billed_charge_local_micro` | INTEGER | Dépenses totales en devise locale, en micros |
| `video_total_views` | INTEGER | Vues de vidéo (>=50 % visible pendant 2 s, MRC) |
| `video_3s100pct_views` | INTEGER | Vues de vidéo (100 % visible pendant >=3 s) |
| `video_views_25` | INTEGER | Vues jusqu'à 25 % de la vidéo |
| `video_views_50` | INTEGER | Vues jusqu'à 50 % de la vidéo |
| `video_views_75` | INTEGER | Vues jusqu'à 75 % de la vidéo |
| `video_views_100` | INTEGER | Vues jusqu'à 100 % de la vidéo |
| `video_content_starts` | INTEGER | Nombre de démarrages du contenu vidéo |
| `video_6s_views` | INTEGER | Vues de vidéo d'au moins 6 s |

</details>

### Line Item Stats

Métriques quotidiennes de performance au niveau de la ligne de commande (analytics asynchrones). Analyser la performance quotidienne des line items.

Table: `line_item_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date des métriques |
| `account_id` (clé) | STRING | ID du compte X Ads (injecté) |
| `line_item_id` (clé) | STRING | line_item_id (issu du job) |
| `placement` (clé) | STRING | Emplacement (ALL_ON_TWITTER, PUBLISHER_NETWORK) |
| `campaign_id` | STRING | ID de la campagne parente (enrichi depuis line_item_history) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'affichages de l'annonce |
| `engagements` | INTEGER | Nombre total d'interactions |
| `clicks` | INTEGER | Nombre total de clics |
| `url_clicks` | INTEGER | Nombre de clics sur les URL de l'annonce |
| `card_engagements` | INTEGER | Interactions avec la carte jointe |
| `likes` | INTEGER | Nombre de j'aime (favoris) |
| `replies` | INTEGER | Nombre de réponses |
| `retweets` | INTEGER | Nombre de retweets |
| `follows` | INTEGER | Nouveaux abonnés gagnés grâce à l'annonce |
| `profile_visits` | INTEGER | Visites du profil de l'annonceur |
| `hashtag_clicks` | INTEGER | Clics sur les hashtags de l'annonce |
| `billed_engagements` | INTEGER | Nombre d'actions d'engagement facturables |
| `billed_charge_local_micro` | INTEGER | Dépenses totales en devise locale, en micros |
| `video_total_views` | INTEGER | Vues de vidéo (>=50 % visible pendant 2 s, MRC) |
| `video_3s100pct_views` | INTEGER | Vues de vidéo (100 % visible pendant >=3 s) |
| `video_views_25` | INTEGER | Vues jusqu'à 25 % de la vidéo |
| `video_views_50` | INTEGER | Vues jusqu'à 50 % de la vidéo |
| `video_views_75` | INTEGER | Vues jusqu'à 75 % de la vidéo |
| `video_views_100` | INTEGER | Vues jusqu'à 100 % de la vidéo |
| `video_content_starts` | INTEGER | Nombre de démarrages du contenu vidéo |
| `video_6s_views` | INTEGER | Vues de vidéo d'au moins 6 s |

</details>

### Promoted Tweet Stats

Métriques quotidiennes de performance au niveau du tweet promu (analytics asynchrones). Analyser la performance quotidienne des tweets sponsorisés.

Table: `promoted_tweet_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date des métriques |
| `account_id` (clé) | STRING | ID du compte X Ads (injecté) |
| `promoted_tweet_id` (clé) | STRING | promoted_tweet_id (issu du job) |
| `placement` (clé) | STRING | Emplacement (ALL_ON_TWITTER, PUBLISHER_NETWORK) |
| `tweet_id` | STRING | ID du tweet sous-jacent (enrichi) |
| `line_item_id` | STRING | ID de la line item parente (enrichi) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'affichages de l'annonce |
| `engagements` | INTEGER | Nombre total d'interactions |
| `clicks` | INTEGER | Nombre total de clics |
| `url_clicks` | INTEGER | Nombre de clics sur les URL de l'annonce |
| `card_engagements` | INTEGER | Interactions avec la carte jointe |
| `likes` | INTEGER | Nombre de j'aime (favoris) |
| `replies` | INTEGER | Nombre de réponses |
| `retweets` | INTEGER | Nombre de retweets |
| `follows` | INTEGER | Nouveaux abonnés gagnés grâce à l'annonce |
| `profile_visits` | INTEGER | Visites du profil de l'annonceur |
| `hashtag_clicks` | INTEGER | Clics sur les hashtags de l'annonce |
| `billed_engagements` | INTEGER | Nombre d'actions d'engagement facturables |
| `billed_charge_local_micro` | INTEGER | Dépenses totales en devise locale, en micros |
| `video_total_views` | INTEGER | Vues de vidéo (>=50 % visible pendant 2 s, MRC) |
| `video_3s100pct_views` | INTEGER | Vues de vidéo (100 % visible pendant >=3 s) |
| `video_views_25` | INTEGER | Vues jusqu'à 25 % de la vidéo |
| `video_views_50` | INTEGER | Vues jusqu'à 50 % de la vidéo |
| `video_views_75` | INTEGER | Vues jusqu'à 75 % de la vidéo |
| `video_views_100` | INTEGER | Vues jusqu'à 100 % de la vidéo |
| `video_content_starts` | INTEGER | Nombre de démarrages du contenu vidéo |
| `video_6s_views` | INTEGER | Vues de vidéo d'au moins 6 s |

</details>

<!-- End of the pre-built reports -->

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

Contactez le support QUANTI: à l'adresse support@quanti.io ou consultez notre documentation sur https://www.quanti.io/learn/fr

</details>
