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

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 5 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Lifetime media insights

Insights cumulés de chaque média (reach, total_interactions, saves, likes, comments, shares, views).

Table: `lifetime_media_insights`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `media_id` (clé) | STRING | Identifiant unique de l'objet média. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `reach` (clé) | INTEGER | Nombre de comptes uniques ayant vu le média au moins une fois. Estimé. |
| `total_interactions` (clé) | INTEGER | J'aime, enregistrements, commentaires et partages du média, moins les « je n'aime plus », les retraits d'enregistrement et les commentaires supprimés. |
| `saved` (clé) | INTEGER | Nombre de fois où un utilisateur Instagram a enregistré le média. |
| `likes` (clé) | INTEGER | Nombre de j'aime sur le média. |
| `comments` (clé) | INTEGER | Nombre de commentaires sur le média. |
| `shares` (clé) | INTEGER | Nombre de partages du reel. |
| `views` (clé) | INTEGER | Nombre total de lectures du média sur Instagram. |

</details>

### Lifetime user history

Instantané quotidien des métriques du compte Instagram (abonnés, nombre de médias, informations du profil).

Table: `lifetime_user_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `instagram_id` (clé) | STRING | ID de l'utilisateur Instagram (propre à l'application). |
| `username` (clé) | STRING | Nom d'utilisateur Instagram du compte. |
| `name` (clé) | STRING | Nom du profil Instagram. |
| `biography` (clé) | STRING | Texte de la bio du profil. |
| `website` (clé) | STRING | URL du site web indiquée sur le profil. |
| `profile_picture_url` (clé) | STRING | URL de la photo de profil. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `followers_count` (clé) | INTEGER | Nombre total d'utilisateurs Instagram qui suivent le compte. |
| `follows_count` (clé) | INTEGER | Nombre total d'utilisateurs Instagram suivis par le compte. |
| `media_count` (clé) | INTEGER | Nombre total de médias publiés sur le compte. |

</details>

### Media comments

Commentaires sur les médias publiés.

Table: `media_comments`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `comment_id` (clé) | STRING | ID du commentaire. |
| `media_id` (clé) | STRING | Identifiant unique de l'objet média sur lequel le commentaire a été publié. |
| `text` (clé) | STRING | Contenu du commentaire. |
| `timestamp` (clé) | TIMESTAMP | Date et heure ISO 8601 de création du commentaire. |
| `username` (clé) | STRING | Nom d'utilisateur Instagram (identifiant) de l'auteur du commentaire. |
| `hidden` (clé) | BOOLEAN | True si le commentaire est masqué, false sinon. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `like_count` (clé) | INTEGER | Nombre de J'aime sur le commentaire. |

</details>

### Media history

Historique des médias publiés avec métadonnées (type, légende, permalien, engagement).

Table: `media_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `media_id` (clé) | STRING | Identifiant unique de l'objet média. |
| `caption` (clé) | STRING | Légende texte du média. |
| `media_type` (clé) | STRING | Format du média : CAROUSEL_ALBUM, IMAGE ou VIDEO. |
| `media_product_type` (clé) | STRING | Surface sur laquelle le média est publié : AD, FEED, STORY ou REELS. |
| `media_url` (clé) | STRING | Lien vers le fichier média. |
| `thumbnail_url` (clé) | STRING | URL d'une image d'aperçu, disponible uniquement pour les médias VIDEO. |
| `permalink` (clé) | STRING | URL permanente du média. |
| `timestamp` (clé) | TIMESTAMP | Horodatage ISO 8601 de création du média (UTC par défaut). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `like_count` (clé) | INTEGER | Nombre de J'aime sur le média, J'aime sur les réponses aux commentaires compris. Peut être absent si le propriétaire a masqué le nombre de J'aime. |
| `comments_count` (clé) | INTEGER | Nombre de commentaires sur le média, réponses aux commentaires comprises. |

</details>

## Tables de faits

### Daily user insights

Métriques Insights quotidiennes de l'utilisateur (couverture, vues du profil, clics vers le site, nombre d'abonnés, total des interactions, vues).

Table: `daily_user_insights`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date à laquelle s'applique la valeur de la métrique. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `reach` | INTEGER | Nombre de comptes uniques ayant vu votre contenu au moins une fois, y compris dans des annonces. Estimé. |
| `profile_views` | INTEGER |  |
| `website_clicks` | INTEGER |  |
| `follower_count` | INTEGER |  |
| `total_interactions` | INTEGER | Total des interactions sur les publications, stories, reels, vidéos et vidéos en direct, interactions sur le contenu boosté comprises. |
| `views` | INTEGER | Nombre de fois où votre contenu (reels, publications, stories) a été lu ou affiché. |

</details>

<!-- End of the pre-built reports -->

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

Contactez le support QUANTI: à l'adresse [support@quanti.io](mailto:support@quanti.io) ou consultez notre documentation complète sur [www.quanti.io/learn/fr](https://www.quanti.io/learn/fr)

</details>
