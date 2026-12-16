---
description: 'Connectez Instagram Business à QUANTI: en suivant notre guide de configuration.'
---

# Instagram Business

<a href="https://dbdiagram.io/e/69443544e4bb1dd3a996a990/69443574e4bb1dd3a996ae40" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Avant de connecter Instagram Business à QUANTI:, vérifiez que vous disposez des éléments suivants :

* **Compte Instagram Business ou Creator** : votre profil Instagram doit être converti en compte Business ou Creator. Les comptes personnels ne sont pas pris en charge.
* **Liaison à une Page Facebook** : votre compte Instagram doit être lié à une Page Facebook.
* **Accès à Facebook Business Manager** : vous devez disposer des droits d'administrateur sur la Page Facebook connectée à votre compte Instagram.
* **Contenu publié** : votre profil doit contenir des médias publiés pour récupérer les insights sur les médias et les commentaires.

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Autorisez votre connexion Facebook

* Cliquez sur **Continue with Facebook** (Instagram Business s'appuie sur l'authentification de Facebook)
* Vous êtes redirigé vers la page d'autorisation de Facebook
* Connectez-vous avec le compte Facebook qui gère votre Page Instagram Business
* Passez en revue et acceptez les autorisations demandées pour l'accès aux données Instagram
{% endstep %}

{% step %}
#### Sélectionnez votre ou vos comptes Instagram Business

* QUANTI: liste les comptes Instagram Business liés aux Pages Facebook que vous gérez
* Sélectionnez le ou les comptes que vous souhaitez connecter (plusieurs comptes peuvent être synchronisés par le même connecteur)
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

* Passez en revue les pre-built reports disponibles (voir la section ci-dessous pour le détail)
* Tous les rapports sont sélectionnés par défaut : désélectionnez ceux dont vous n'avez pas besoin
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### Informations du connecteur

* **Connector Name** : définissez un nom unique pour votre connecteur
* **Dataset ID** : indiquez l'ID du dataset BigQuery dans lequel les tables seront créées
  * Le dataset est créé automatiquement s'il n'existe pas
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### Finalisez la configuration

* Définissez une fréquence de synchronisation (quotidienne, hebdomadaire ou mensuelle) et une fenêtre de rattrapage (lookback window) de 1, 3, 5, 7, 14 ou 30 jours (7 jours par défaut)
* Pour la première synchronisation, vous disposez des options suivantes :
  * Activer la synchronisation automatique pour les synchronisations récurrentes en cliquant sur l'interrupteur
  * Lancer une récupération de l'historique : options rapides de 3, 6 ou 12 mois, ou une plage de dates personnalisée allant jusqu'à 730 jours
  * Lancer immédiatement une synchronisation manuelle en cliquant sur **Sync now**
* Attendez la fin de la synchronisation, puis vérifiez dans votre data warehouse que les tables sont alimentées
{% endstep %}
{% endstepper %}

***

## Pre-built reports

* **lifetime\_user\_history** : profil du compte et instantané des abonnés. Dimensions : instagram\_id, username, name, biography, website, profile\_picture\_url. Métriques : followers\_count, follows\_count, media\_count.
* **media\_history** : historique des médias publiés avec leurs métadonnées. Dimensions : media\_id, caption, media\_type (IMAGE, VIDEO, CAROUSEL\_ALBUM), media\_product\_type (FEED, REELS), media\_url, thumbnail\_url, permalink, timestamp. Métriques : like\_count, comments\_count.
* **lifetime\_media\_insights** : métriques d'engagement cumulées depuis la publication pour chaque média. Dimension : media\_id. Métriques : reach, total\_interactions, saved, likes, comments, shares, views.
* **daily\_user\_insights** : insights quotidiens au niveau du compte, une ligne par jour. Dimension : date. Métriques : reach, profile\_views, website\_clicks, follower\_count, total\_interactions, views.
* **media\_comments** : commentaires collectés sur les médias publiés. Dimensions : comment\_id, media\_id, text, timestamp, username, hidden. Métrique : like\_count.

***

```mermaid
erDiagram
    lifetime_user_history {
        TIMESTAMP _quanti_loaded_at PK
        STRING    instagram_id     PK
        STRING    username
        STRING    name
        STRING    biography
        STRING    website
        STRING    profile_picture_url
        INTEGER   followers_count
        INTEGER   follows_count
        INTEGER   media_count
    }
    media_history {
        TIMESTAMP _quanti_loaded_at PK
        STRING    media_id         PK
        STRING    caption
        STRING    media_type
        STRING    media_product_type
        STRING    media_url
        STRING    thumbnail_url
        STRING    permalink
        TIMESTAMP timestamp
        INTEGER   like_count
        INTEGER   comments_count
    }
    lifetime_media_insights {
        TIMESTAMP _quanti_loaded_at PK
        STRING    media_id         PK
        INTEGER   reach
        INTEGER   total_interactions
        INTEGER   saved
        INTEGER   likes
        INTEGER   comments
        INTEGER   shares
        INTEGER   views
    }
    daily_user_insights {
        STRING  _quanti_ad_account
        DATE    _quanti_date PK
        STRING  _quanti_id
        DATE    date         PK
        INTEGER reach
        INTEGER profile_views
        INTEGER website_clicks
        INTEGER follower_count
        INTEGER total_interactions
        INTEGER views
    }
    media_comments {
        TIMESTAMP _quanti_loaded_at PK
        STRING    comment_id       PK
        STRING    media_id
        STRING    text
        TIMESTAMP timestamp
        STRING    username
        INTEGER   like_count
        BOOLEAN   hidden
    }

    media_history ||--o{ lifetime_media_insights : "media_id"
    media_history ||--o{ media_comments           : "media_id"
```

***

<a href="https://dbdiagram.io/e/69443544e4bb1dd3a996a990/69443574e4bb1dd3a996ae40" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Notes

* **Actualisation des données** : les synchronisations s'exécutent tous les jours (par défaut), toutes les semaines ou tous les mois, avec une fenêtre de rattrapage par défaut de 7 jours pour capter les ajustements rétroactifs des métriques.
* **Données historiques** : la récupération de l'historique est possible jusqu'à **730 jours** (~24 mois). Les insights des médias ne sont récupérables que pour les médias publiés au cours des 2 dernières années, en raison des limites de l'Instagram Graph API.
* **Métrique `views`** : depuis le 21 avril 2025, Instagram a regroupé `impressions`, `plays` et `video_views` en une seule métrique `views`, disponible pour les médias FEED, REELS et STORY. `impressions` et `video_views` ne sont plus collectées, car elles sont dépréciées dans la Graph API.
* **`total_interactions`** : remplace la métrique dépréciée `engagement` et agrège les mentions J'aime, les commentaires, les enregistrements et les partages.
* **Délai des métriques** : certains insights peuvent mettre jusqu'à 48 heures à être disponibles via l'Instagram Graph API.
* **Horodatages** : les horodatages renvoyés par l'API sont normalisés au format RFC3339 (par exemple `2024-11-15T10:30:00Z`).
* **Rapports personnalisés** : ce connecteur ne prend pas en charge les requêtes personnalisées. Seuls les pre-built reports ci-dessus sont disponibles.

***

## Dépannage

<details>

<summary>Problèmes de connexion</summary>

* Vérifiez que votre compte Instagram est converti en compte Business ou Creator
* Assurez-vous que votre compte Instagram est correctement lié à une Page Facebook
* Vérifiez que vous disposez des droits d'administrateur sur la Page Facebook connectée à votre compte Instagram
* Vérifiez que les autorisations de l'API n'ont pas été révoquées dans les paramètres de votre compte Facebook

</details>

<details>

<summary>Données manquantes</summary>

* Les insights des médias ne sont disponibles que pour les médias publiés au cours des 2 dernières années
* La récupération de l'historique au-delà de 730 jours n'est pas prise en charge par l'Instagram Graph API
* `impressions` et `video_views` sont dépréciées et n'apparaîtront dans aucune table : utilisez `reach` et `views` à la place
* Certaines métriques peuvent mettre jusqu'à 48 heures à apparaître après la publication

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support QUANTI: à l'adresse [support@quanti.io](mailto:support@quanti.io) ou consultez notre documentation complète sur [https://docs.quanti.io](https://docs.quanti.io/)

</details>
