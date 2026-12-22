---
description: 'Connectez YouTube Analytics à QUANTI: en suivant notre guide de configuration.'
---

# YouTube Analytics

{% hint style="info" %}
Le connecteur YouTube Analytics synchronise la performance organique de vos chaînes et vidéos YouTube : vues, durée de visionnage, engagement, audience, sources de trafic, couverture et playlists. Il combine la **YouTube Reporting API** (rapports quotidiens en masse) et la **YouTube Data API v3** (métadonnées des vidéos, des chaînes et des playlists).
{% endhint %}

***

## Prérequis

* Un compte Google ayant accès à une chaîne YouTube ou à un Content Owner
* L'API YouTube Analytics & Reporting activée dans la [Google Cloud Console](https://console.cloud.google.com/)

***

## Authentification

YouTube Analytics utilise **OAuth 2.0**. Vous vous authentifiez directement avec votre compte Google pendant la configuration du connecteur.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Connectez votre compte Google**

Cliquez sur **Connect with Google** et autorisez QUANTI: à accéder à vos données YouTube Analytics. Sélectionnez le compte Google associé à votre chaîne YouTube ou à votre Content Owner.
{% endstep %}

{% step %}
**Sélectionnez votre compte YouTube**

Choisissez la ou les chaînes, ou le ou les Content Owners, que vous souhaitez synchroniser. Chaque compte correspond à une connexion QUANTI:.
{% endstep %}

{% step %}
**Choisissez vos rapports**

Sélectionnez les types de rapports à inclure. Consultez [Rapports disponibles](#rapports-disponibles) pour la liste complète. Vous pouvez à tout moment ajouter ou retirer des rapports par la suite.
{% endstep %}

{% step %}
**Configurez la planification**

Définissez votre fréquence de synchronisation et votre fenêtre de rattrapage (lookback window), puis cliquez sur **Create**. Consultez [Planification](#planification) pour les valeurs par défaut.
{% endstep %}
{% endstepper %}

***

## Modèle de données

Le connecteur charge des **tables de métadonnées** (actualisées chaque jour via la YouTube Data API v3) et des **tables analytiques** (rapports quotidiens en masse issus de la YouTube Reporting API).

Les trois tables de métadonnées sont les tables de dimensions principales. Les tables analytiques y font référence via `channel_id`, `video_id` et `playlist_id`.

```mermaid
erDiagram
    channel {
        STRING   id PK "quantiId"
        STRING   snippet_title
        STRING   snippet_description
        STRING   snippet_country
        STRING   snippet_custom_url
        DATETIME snippet_published_at
        BOOLEAN  statistics_hidden_subscriber_count
        INTEGER  statistics_subscriber_count
        INTEGER  statistics_video_count
        INTEGER  statistics_view_count
        STRING   status
        STRING   topic_details
    }
    video {
        STRING   id PK "quantiId"
        STRING   snippet_channel_id FK
        STRING   snippet_title
        STRING   snippet_description
        DATETIME snippet_published_at
        STRING   content_details_duration
        STRING   content_details_definition
        STRING   content_details_caption
        BOOLEAN  content_details_licensed_content
        STRING   privacy_status
        STRING   upload_status
        BOOLEAN  status_made_for_kids
        BOOLEAN  status_embeddable
        INTEGER  statistics_view_count
        INTEGER  statistics_like_count
        INTEGER  statistics_dislike_count
        INTEGER  statistics_comment_count
        INTEGER  statistics_favorite_count
    }
    playlist {
        STRING   id PK "quantiId"
        STRING   snippet_channel_id FK
        STRING   snippet_title
        STRING   snippet_description
        DATETIME snippet_published_at
        INTEGER  content_details_item_count
        STRING   privacy_status
    }
    audience_retention {
        DATE   date PK
        STRING video_id PK
        FLOAT  elapsed_video_time_ratio PK
        FLOAT  audience_watch_ratio
        FLOAT  relative_retention_performance
    }
    channel_annotations_a1 {
        DATE    date PK
        STRING  channel_id PK
        STRING  video_id PK
        STRING  live_or_on_demand PK
        STRING  subscribed_status PK
        STRING  country_code PK
        STRING  annotation_type PK
        STRING  annotation_id PK
        INTEGER annotation_impressions
        INTEGER annotation_clicks
        FLOAT   annotation_click_through_rate
    }
    channel_basic_a3 {
        DATE    date PK
        STRING  channel_id PK
        STRING  video_id PK
        STRING  live_or_on_demand PK
        STRING  subscribed_status PK
        STRING  country_code PK
        INTEGER views
        FLOAT   watch_time_minutes
        INTEGER likes
        INTEGER comments
        INTEGER subscribers_gained
    }
    channel_cards_a1 {
        DATE    date PK
        STRING  channel_id PK
        STRING  video_id PK
        STRING  live_or_on_demand PK
        STRING  subscribed_status PK
        STRING  country_code PK
        STRING  card_type PK
        STRING  card_id PK
        INTEGER card_impressions
        INTEGER card_clicks
        FLOAT   card_click_rate
    }
    channel_combined_a3 {
        DATE    date PK
        STRING  channel_id PK
        STRING  video_id PK
        STRING  playback_location_type PK
        STRING  traffic_source_type PK
        STRING  device_type PK
        STRING  operating_system PK
        INTEGER views
        FLOAT   watch_time_minutes
        INTEGER engaged_views
    }
    channel_demographics_a1 {
        DATE   date PK
        STRING channel_id PK
        STRING video_id PK
        STRING live_or_on_demand PK
        STRING subscribed_status PK
        STRING country_code PK
        STRING age_group PK
        STRING gender PK
        FLOAT  views_percentage
    }
    channel_device_os_a3 {
        DATE    date PK
        STRING  channel_id PK
        STRING  video_id PK
        STRING  live_or_on_demand PK
        STRING  subscribed_status PK
        STRING  country_code PK
        STRING  device_type PK
        STRING  operating_system PK
        INTEGER views
        FLOAT   watch_time_minutes
        INTEGER engaged_views
    }
    channel_end_screens_a1 {
        DATE    date PK
        STRING  channel_id PK
        STRING  video_id PK
        STRING  live_or_on_demand PK
        STRING  subscribed_status PK
        STRING  country_code PK
        STRING  end_screen_element_type PK
        STRING  end_screen_element_id PK
        INTEGER end_screen_element_impressions
        INTEGER end_screen_element_clicks
        FLOAT   end_screen_element_click_rate
    }
    channel_playback_location_a3 {
        DATE    date PK
        STRING  channel_id PK
        STRING  video_id PK
        STRING  live_or_on_demand PK
        STRING  subscribed_status PK
        STRING  country_code PK
        STRING  playback_location_type PK
        STRING  playback_location_detail PK
        INTEGER views
        FLOAT   watch_time_minutes
        INTEGER engaged_views
    }
    channel_province_a3 {
        DATE    date PK
        STRING  channel_id PK
        STRING  video_id PK
        STRING  live_or_on_demand PK
        STRING  subscribed_status PK
        STRING  country_code PK
        STRING  province_code PK
        INTEGER views
        FLOAT   watch_time_minutes
        INTEGER subscribers_gained
    }
    channel_reach_basic_a1 {
        DATE    date PK
        STRING  channel_id PK
        STRING  video_id PK
        INTEGER video_thumbnail_impressions
        FLOAT   video_thumbnail_impressions_ctr
    }
    channel_reach_combined_a1 {
        DATE    date PK
        STRING  channel_id PK
        STRING  video_id PK
        STRING  traffic_source_type PK
        STRING  traffic_source_detail PK
        STRING  operating_system PK
        STRING  device_type PK
        INTEGER video_thumbnail_impressions
        FLOAT   video_thumbnail_impressions_ctr
    }
    channel_sharing_service_a1 {
        DATE    date PK
        STRING  channel_id PK
        STRING  video_id PK
        STRING  live_or_on_demand PK
        STRING  subscribed_status PK
        STRING  country_code PK
        STRING  sharing_service PK
        INTEGER shares
    }
    channel_subtitles_a3 {
        DATE    date PK
        STRING  channel_id PK
        STRING  video_id PK
        STRING  subtitle_language PK
        STRING  subtitle_language_autotranslated PK
        INTEGER views
        FLOAT   watch_time_minutes
        INTEGER engaged_views
    }
    channel_traffic_source_a3 {
        DATE    date PK
        STRING  channel_id PK
        STRING  video_id PK
        STRING  live_or_on_demand PK
        STRING  subscribed_status PK
        STRING  country_code PK
        STRING  traffic_source_type PK
        STRING  traffic_source_detail PK
        INTEGER views
        FLOAT   watch_time_minutes
        INTEGER engaged_views
    }
    playlist_basic_a2 {
        DATE    date PK
        STRING  channel_id PK
        STRING  playlist_id PK
        STRING  video_id PK
        INTEGER views
        INTEGER playlist_starts
    }
    playlist_combined_a2 {
        DATE    date PK
        STRING  channel_id PK
        STRING  playlist_id PK
        STRING  video_id PK
        STRING  playback_location_type PK
        STRING  traffic_source_type PK
        STRING  device_type PK
        STRING  operating_system PK
        INTEGER views
        INTEGER playlist_starts
    }
    playlist_device_os_a2 {
        DATE    date PK
        STRING  channel_id PK
        STRING  playlist_id PK
        STRING  video_id PK
        STRING  device_type PK
        STRING  operating_system PK
        INTEGER views
        INTEGER playlist_starts
    }
    playlist_playback_location_a2 {
        DATE    date PK
        STRING  channel_id PK
        STRING  playlist_id PK
        STRING  video_id PK
        STRING  playback_location_type PK
        STRING  playback_location_detail PK
        INTEGER views
        INTEGER playlist_starts
    }
    playlist_province_a2 {
        DATE    date PK
        STRING  channel_id PK
        STRING  playlist_id PK
        STRING  video_id PK
        STRING  live_or_on_demand PK
        STRING  subscribed_status PK
        STRING  country_code PK
        STRING  province_code PK
        INTEGER views
        INTEGER playlist_starts
    }
    playlist_traffic_source_a2 {
        DATE    date PK
        STRING  channel_id PK
        STRING  playlist_id PK
        STRING  video_id PK
        STRING  traffic_source_type PK
        STRING  traffic_source_detail PK
        INTEGER views
        INTEGER playlist_starts
    }

    channel  ||--o{ video                         : "id = snippet_channel_id"
    channel  ||--o{ playlist                      : "id = snippet_channel_id"
    channel  ||--o{ channel_annotations_a1        : "id = channel_id"
    channel  ||--o{ channel_basic_a3              : "id = channel_id"
    channel  ||--o{ channel_cards_a1              : "id = channel_id"
    channel  ||--o{ channel_combined_a3           : "id = channel_id"
    channel  ||--o{ channel_demographics_a1       : "id = channel_id"
    channel  ||--o{ channel_device_os_a3          : "id = channel_id"
    channel  ||--o{ channel_end_screens_a1        : "id = channel_id"
    channel  ||--o{ channel_playback_location_a3  : "id = channel_id"
    channel  ||--o{ channel_province_a3           : "id = channel_id"
    channel  ||--o{ channel_reach_basic_a1        : "id = channel_id"
    channel  ||--o{ channel_reach_combined_a1     : "id = channel_id"
    channel  ||--o{ channel_sharing_service_a1    : "id = channel_id"
    channel  ||--o{ channel_subtitles_a3          : "id = channel_id"
    channel  ||--o{ channel_traffic_source_a3     : "id = channel_id"
    channel  ||--o{ playlist_basic_a2             : "id = channel_id"
    channel  ||--o{ playlist_combined_a2          : "id = channel_id"
    channel  ||--o{ playlist_device_os_a2         : "id = channel_id"
    channel  ||--o{ playlist_playback_location_a2 : "id = channel_id"
    channel  ||--o{ playlist_province_a2          : "id = channel_id"
    channel  ||--o{ playlist_traffic_source_a2    : "id = channel_id"
    video    ||--o{ audience_retention            : "id = video_id"
    video    ||--o{ channel_annotations_a1        : "id = video_id"
    video    ||--o{ channel_basic_a3              : "id = video_id"
    video    ||--o{ channel_cards_a1              : "id = video_id"
    video    ||--o{ channel_combined_a3           : "id = video_id"
    video    ||--o{ channel_demographics_a1       : "id = video_id"
    video    ||--o{ channel_device_os_a3          : "id = video_id"
    video    ||--o{ channel_end_screens_a1        : "id = video_id"
    video    ||--o{ channel_playback_location_a3  : "id = video_id"
    video    ||--o{ channel_province_a3           : "id = video_id"
    video    ||--o{ channel_reach_basic_a1        : "id = video_id"
    video    ||--o{ channel_reach_combined_a1     : "id = video_id"
    video    ||--o{ channel_sharing_service_a1    : "id = video_id"
    video    ||--o{ channel_subtitles_a3          : "id = video_id"
    video    ||--o{ channel_traffic_source_a3     : "id = video_id"
    video    ||--o{ playlist_basic_a2             : "id = video_id"
    video    ||--o{ playlist_combined_a2          : "id = video_id"
    video    ||--o{ playlist_device_os_a2         : "id = video_id"
    video    ||--o{ playlist_playback_location_a2 : "id = video_id"
    video    ||--o{ playlist_province_a2          : "id = video_id"
    video    ||--o{ playlist_traffic_source_a2    : "id = video_id"
    playlist ||--o{ playlist_basic_a2             : "id = playlist_id"
    playlist ||--o{ playlist_combined_a2          : "id = playlist_id"
    playlist ||--o{ playlist_device_os_a2         : "id = playlist_id"
    playlist ||--o{ playlist_playback_location_a2 : "id = playlist_id"
    playlist ||--o{ playlist_province_a2          : "id = playlist_id"
    playlist ||--o{ playlist_traffic_source_a2    : "id = playlist_id"
```

<a href="https://dbdiagram.io/e/6ac360a70f25a52d018da819/6ac3b5ebabcc87fb7af6e31c" class="button primary" data-icon="table-tree">Ouvrir dans dbdiagram</a>

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 64 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Channel (metadata)

Métadonnées des chaînes YouTube (Data API v3). Métadonnées des chaînes YouTube (Data API v3).

Table: `channel`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID utilisé par YouTube pour identifier la ressource de façon unique. |
| `branding_settings` | STRING | Paramètres de personnalisation de la chaîne (titre, description et mots-clés de la page de la chaîne, langue par défaut, pays, bannière). |
| `content_details_likes` | STRING | ID de la playlist contenant les vidéos aimées de la chaîne. |
| `content_details_uploads` | STRING | ID de la playlist contenant les vidéos mises en ligne par la chaîne. |
| `content_owner_details` | STRING | Détails du lien avec le propriétaire de contenu, visibles uniquement par le partenaire YouTube ayant lié la chaîne à un Content Manager (ID contentOwner et timeLinked). |
| `etag` | STRING | Etag (identifiant de version) de la ressource. |
| `kind` | STRING | Type de ressource, par exemple youtube#channel, youtube#video ou youtube#playlist. |
| `localizations` | STRING | Titres et descriptions traduits de la ressource, indexés par code de langue BCP-47. |
| `snippet_country` | STRING | Pays auquel la chaîne est associée. |
| `snippet_custom_url` | STRING | URL personnalisée de la chaîne. |
| `snippet_default_language` | STRING | Langue du titre et de la description de la ressource. |
| `snippet_description` | STRING | Description de la ressource. |
| `snippet_localized` | STRING | Titre et description dans la langue demandée, ou métadonnées dans la langue par défaut si aucune version localisée n'existe. En lecture seule. |
| `snippet_published_at` | DATETIME | Date et heure de création de la ressource (chaîne, playlist) ou de sa mise en public (vidéo), au format ISO 8601. |
| `snippet_thumbnails` | STRING | Table des miniatures de la ressource, indexée par taille, chacune avec URL, largeur et hauteur. |
| `snippet_title` | STRING | Titre de la ressource. |
| `statistics_hidden_subscriber_count` | BOOLEAN | Indique si le nombre d'abonnés de la chaîne est masqué au public. |
| `statistics_subscriber_count` | INTEGER | Nombre d'abonnés de la chaîne, arrondi à l'inférieur à trois chiffres significatifs. |
| `statistics_video_count` | INTEGER | Nombre de vidéos publiques sur la chaîne. |
| `statistics_view_count` | INTEGER | Total des vues sur l'ensemble des vidéos de la chaîne. |
| `status` | STRING | Informations de confidentialité et d'audience de la chaîne (privacyStatus, isLinked, longUploadsStatus, madeForKids, selfDeclaredMadeForKids). |
| `topic_details` | STRING | Thèmes associés à la chaîne (topicIds et URL Wikipedia des topicCategories). |

</details>

### Content Owner - Daily Active Claims (content_owner_active_claims_a3)

Revendications actives quotidiennes d'un Content Owner. Nécessite un Content Owner (renseigner content_owner_id). Schéma au mieux (ERD Fivetran), à valider avec un compte Content Owner. Revendications actives quotidiennes.

Table: `content_owner_active_claims_a3`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `asset_id` (clé) | STRING | ID d'un asset dans le système Content ID de YouTube, qui représente la propriété intellectuelle d'un ayant droit. |
| `claim_id` (clé) | STRING | ID de la revendication YouTube. |
| `custom_id` (clé) | STRING | Identifiant unique de l'asset chez le fournisseur de métadonnées, par exemple un ID interne ou un ISRC. |
| `reference_id` | STRING | ID de référence généré par YouTube pour une revendication ; vide pour les mises en ligne des partenaires. |
| `reference_video_id` | STRING | ID de la vidéo YouTube d'une référence créée à partir d'une vidéo. |
| `asset_policy_id` | STRING | ID unique de la règle du propriétaire (API uniquement). |
| `claim_policy_id` | STRING | ID unique de la règle de revendication appliquée (API uniquement). |
| `report_start_time` | STRING |  |
| `album` | STRING | Album d'un enregistrement sonore. |
| `artist` | STRING | Artiste associé à l'asset. |
| `asset_labels` | STRING | Libellés de catégorie personnalisés attachés à l'élément, utilisés pour regrouper, rechercher et filtrer. |
| `asset_policy_block` | STRING | Codes à deux lettres des territoires où la règle du propriétaire est Block. |
| `asset_policy_monetize` | STRING | Codes des territoires où la règle du propriétaire est Monetize. |
| `asset_policy_track` | STRING | Codes des territoires où la règle du propriétaire est Track. |
| `asset_title` | STRING | Titre de l'asset. |
| `channel_display_name` | STRING | Nom d'affichage de la chaîne qui a mis en ligne. |
| `claim_created_date` | STRING | Date de création de la revendication. |
| `claim_origin` | STRING | Mode de création de la revendication (par ex. Audio Match, Video Match, Web Upload, Content ID API). |
| `claim_policy_block` | STRING | Codes à deux lettres des territoires où la règle de revendication est Block. |
| `claim_policy_monetize` | STRING | Codes des territoires où la règle de revendication est Monetize. |
| `claim_policy_track` | STRING | Codes des territoires où la règle de revendication est Track. |
| `claim_status` | STRING | Statut de la revendication : ACTIVE, INACTIVE ou PENDING. |
| `claim_status_detail` | STRING | Détail du statut de la revendication, comme CLOSED_MANUALLY. |
| `claim_type` | STRING | Partie audio, audiovisuelle ou visuelle du contenu revendiqué. |
| `content_type` | STRING | Source de la vidéo revendiquée : Partner-provided, Premium UGC ou UGC. |
| `director` | STRING | Réalisateur de l'élément. |
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `episode_number` | INTEGER | Numéro de l'épisode. |
| `episode_title` | STRING | Titre d'un épisode de série ou de film. |
| `grid` | STRING | Global Release Identifier (18 caractères alphanumériques). |
| `hfa_song_code` | STRING | Code de composition Harry Fox Agency à six caractères. |
| `is_shorts_eligible` | BOOLEAN | Indique si la vidéo est éligible aux Shorts. |
| `isrc` | STRING | International Standard Recording Code (12 caractères alphanumériques). |
| `iswc` | STRING | International Standard Musical Work Code (une lettre T suivie de 10 chiffres). |
| `longest_match` | STRING | Plus longue portion correspondante de la revendication. |
| `matching_duration` | INTEGER | Durée totale de correspondance de la revendication. |
| `record_label` | STRING | Label musical issu des métadonnées de l'asset (partenaires musicaux uniquement). |
| `release_date` | STRING | Date de sortie issue des métadonnées de l'asset (partenaires TV et cinéma uniquement). |
| `season` | STRING | Numéro de saison d'un épisode TV. |
| `tms` | STRING | ID Tribune Media Systems d'un film ou d'un épisode (12 à 14 caractères). |
| `upc` | STRING | Universal Product Code ; identifiant facultatif de l'élément. |
| `uploader` | STRING | Propriétaire de contenu ayant mis en ligne la vidéo. |
| `video_duration_sec` | INTEGER | Durée de la vidéo, en secondes. |
| `video_matching_length` | INTEGER | Durée totale de correspondance dans la vidéo revendiquée. |
| `video_title` | STRING | Titre de la vidéo. |
| `video_upload_date` | STRING | Date de publication de la vidéo revendiquée. |

</details>

### Content Owner - Daily Asset Report (content_owner_asset_a3)

Rapport quotidien des éléments pour un Content Owner. Nécessite un Content Owner (renseigner content_owner_id). Schéma au mieux (ERD Fivetran), à valider avec un compte Content Owner. Rapport quotidien des éléments.

Table: `content_owner_asset_a3`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `asset_id` (clé) | STRING | ID d'un asset dans le système Content ID de YouTube, qui représente la propriété intellectuelle d'un ayant droit. |
| `custom_id` (clé) | STRING | Identifiant unique de l'asset chez le fournisseur de métadonnées, par exemple un ID interne ou un ISRC. |
| `active_reference_id` | STRING | ID généré par YouTube de la référence active liée. |
| `constituent_asset_id` | STRING | ID de l'asset avant une fusion. |
| `inactive_reference_id` | STRING | ID généré par YouTube de la référence inactive liée. |
| `report_start_time` | STRING |  |
| `active_claims` | STRING | Nombre de revendications actives. |
| `approx_daily_engaged_views` | INTEGER | Vues engagées quotidiennes approximatives de l'asset. |
| `approx_daily_views` | INTEGER | Vues quotidiennes moyennes de l'asset. |
| `asset_labels` | STRING | Libellés de catégorie personnalisés attachés à l'élément, utilisés pour regrouper, rechercher et filtrer. |
| `asset_type` | STRING | Type d'élément : Art Track, Composition, Movie, Music Video, Sound Recording, Television episode ou Web. |
| `conflicting_country_code` | STRING | Codes ISO des territoires en conflit de propriété. |
| `conflicting_owner` | STRING | ID partenaires des propriétaires en conflit. |
| `display_isrc` | STRING | ISRC affiché pour l'asset. |
| `episode_title` | STRING | Titre d'un épisode de série ou de film. |
| `is_merged` | BOOLEAN | Indique si l'élément a été créé par une fusion d'éléments. |
| `match_policy` | STRING | Règle de correspondance appliquée à l'asset. |
| `metadata_origination` | STRING | Source des métadonnées de l'asset. |
| `other_isrc` | STRING | ISRC fourni par un autre partenaire. |
| `ownership` | STRING | Propriétaire de l'asset par territoire. |
| `season` | STRING | Numéro de saison d'un épisode TV. |
| `sr_approx_daily_engaged_views` | INTEGER | Vues engagées quotidiennes approximatives de l'enregistrement sonore. |
| `tms` | STRING | ID Tribune Media Systems d'un film ou d'un épisode (12 à 14 caractères). |
| `your_isrc` | STRING | ISRC fourni pour l'asset par le partenaire déclarant. |

</details>

### Content Owner - Daily Video Metadata (content_owner_video_metadata_a4)

Métadonnées quotidiennes des vidéos pour un Content Owner. Nécessite un Content Owner (renseigner content_owner_id). Schéma au mieux (ERD Fivetran), à valider avec un compte Content Owner. Métadonnées quotidiennes des vidéos.

Table: `content_owner_video_metadata_a4`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `asset_id` (clé) | STRING | ID d'un asset dans le système Content ID de YouTube, qui représente la propriété intellectuelle d'un ayant droit. |
| `claim_id` (clé) | STRING | ID de la revendication YouTube. |
| `custom_id` (clé) | STRING | Identifiant unique de l'asset chez le fournisseur de métadonnées, par exemple un ID interne ou un ISRC. |
| `report_start_time` | STRING |  |
| `category` | STRING | Genre de la vidéo, sous forme d'ID de catégorie de vidéo YouTube. |
| `channel_display_name` | STRING | Nom d'affichage de la chaîne qui a mis en ligne. |
| `claim_origin` | STRING | Mode de création de la revendication (par ex. Audio Match, Video Match, Web Upload, Content ID API). |
| `claimed_by_this_owner` | BOOLEAN | Indique si le propriétaire du rapport a une revendication active, propre ou tierce, sur la vidéo. |
| `comments` | STRING | Nombre de commentaires d'utilisateurs. |
| `comments_allowed` | BOOLEAN | Indique si les commentaires sont activés sur la vidéo. |
| `content_type` | STRING | Source de la vidéo revendiquée : Partner-provided, Premium UGC ou UGC. |
| `display_ads_enabled` | BOOLEAN | Indique si des annonces tierces s'affichent sur la vidéo. |
| `effective_policy` | STRING | Règle d'utilisation appliquée dans les territoires du propriétaire. |
| `eidr` | STRING | ID EIDR d'un film ou d'un épisode. |
| `embedding_allowed` | BOOLEAN | Indique si la vidéo peut être intégrée sur des sites tiers. |
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `in_video_ads_enabled` | BOOLEAN | Indique si les annonces intégrées à la vidéo sont activées. |
| `is_made_for_kids_effective_setting` | BOOLEAN | Réglage Made For Kids effectif de la vidéo. |
| `is_made_for_kids_modifiable` | BOOLEAN | Indique si l'utilisateur peut modifier le paramètre Made For Kids. |
| `is_made_for_kids_user_selection` | BOOLEAN | Indique si l'utilisateur a désigné la vidéo comme Made For Kids. |
| `isrc` | STRING | International Standard Recording Code (12 caractères alphanumériques). |
| `long_nonskippable_video_ads_enabled` | BOOLEAN | Obsolète ; toujours No. |
| `midrolls_enabled` | BOOLEAN | Indique si des annonces mid-roll peuvent être diffusées ; contenu sous licence uniquement. |
| `nonskippable_video_ads_enabled` | BOOLEAN | Indique si des annonces InStream tierces non désactivables sont diffusées. |
| `offweb_syndicatable` | BOOLEAN | Indique si la vidéo peut être affichée en dehors du navigateur. |
| `other_owners_claiming` | STRING | Noms des autres propriétaires revendiquant la vidéo. |
| `overlay_ads_enabled` | BOOLEAN | Indique si des annonces en superposition sont diffusées, affichées sur la vidéo après 10 secondes. |
| `postrolls_enabled` | BOOLEAN | Indique si des annonces post-roll peuvent être diffusées après la vidéo ou le stream. |
| `prerolls_enabled` | BOOLEAN | Indique si des annonces pre-roll peuvent être diffusées avant la vidéo ou le stream. |
| `ratings_allowed` | BOOLEAN | Indique si les évaluations sont activées sur la vidéo. |
| `skippable_video_ads_enabled` | BOOLEAN | Indique si les annonces InStream désactivables sont activées ; les spectateurs peuvent les passer après 5 secondes. |
| `sponsored_cards_enabled` | BOOLEAN | Indique si les fiches produits sponsorisés sont activées. |
| `third_party_ads_enabled` | BOOLEAN | Indique si les annonces tierces sont activées. |
| `third_party_video_id` | STRING | ID de vidéo fourni par le partenaire pour le ciblage publicitaire. |
| `time_published` | STRING | Date et heure de publication ; vide pour les vidéos privées ou non répertoriées qui n'ont jamais été publiques. |
| `time_uploaded` | STRING | Date et heure de mise en ligne. |
| `upload_source` | STRING | Méthode utilisée pour mettre en ligne la vidéo. |
| `video_length` | INTEGER | Durée de la vidéo, en secondes. |
| `video_privacy_status` | STRING | Statut de confidentialité de la vidéo : public, private ou unlisted. |
| `video_title` | STRING | Titre de la vidéo. |
| `video_url` | STRING | URL YouTube de la vidéo. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |

</details>

### Playlist (metadata)

Métadonnées des playlists YouTube (Data API v3). Métadonnées des playlists YouTube (Data API v3).

Table: `playlist`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID utilisé par YouTube pour identifier la ressource de façon unique. |
| `snippet_channel_id` | STRING | ID de la chaîne qui a publié la ressource. |
| `content_details_item_count` | INTEGER | Nombre de vidéos dans la playlist. |
| `etag` | STRING | Etag (identifiant de version) de la ressource. |
| `kind` | STRING | Type de ressource, par exemple youtube#channel, youtube#video ou youtube#playlist. |
| `localizations` | STRING | Titres et descriptions traduits de la ressource, indexés par code de langue BCP-47. |
| `player_embed_html` | STRING | Balise iframe qui intègre un lecteur pour la vidéo ou la playlist. |
| `privacy_status` | STRING | Statut de confidentialité : private, public ou unlisted. |
| `snippet_channel_title` | STRING | Titre de la chaîne à laquelle appartient la ressource. |
| `snippet_default_language` | STRING | Langue du titre et de la description de la ressource. |
| `snippet_description` | STRING | Description de la ressource. |
| `snippet_localized` | STRING | Titre et description dans la langue demandée, ou métadonnées dans la langue par défaut si aucune version localisée n'existe. En lecture seule. |
| `snippet_published_at` | DATETIME | Date et heure de création de la ressource (chaîne, playlist) ou de sa mise en public (vidéo), au format ISO 8601. |
| `snippet_thumbnails` | STRING | Table des miniatures de la ressource, indexée par taille, chacune avec URL, largeur et hauteur. |
| `snippet_title` | STRING | Titre de la ressource. |

</details>

### Video (metadata)

Métadonnées des vidéos YouTube (Data API v3). Métadonnées des vidéos YouTube (Data API v3).

Table: `video`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID utilisé par YouTube pour identifier la ressource de façon unique. |
| `snippet_channel_id` | STRING | ID de la chaîne qui a publié la ressource. |
| `content_details_caption` | STRING | Indique si des sous-titres sont disponibles pour la vidéo. |
| `content_details_definition` | STRING | Indique si la vidéo est disponible en HD ou en SD. |
| `content_details_dimension` | STRING | Indique si la vidéo est disponible en 3D ou en 2D. |
| `content_details_duration` | STRING | Durée de la vidéo au format de durée ISO 8601. |
| `content_details_has_custom_thumbnail` | BOOLEAN | Indique si l'auteur de la mise en ligne a fourni une miniature personnalisée (visible uniquement par lui). |
| `content_details_licensed_content` | BOOLEAN | Indique si la vidéo est un contenu sous licence revendiqué par un partenaire de contenu. |
| `content_details_projection` | STRING | Format de projection de la vidéo : rectangular ou 360. |
| `content_details_region_restriction` | STRING | Pays où la vidéo est autorisée ou bloquée. |
| `etag` | STRING | Etag (identifiant de version) de la ressource. |
| `kind` | STRING | Type de ressource, par exemple youtube#channel, youtube#video ou youtube#playlist. |
| `player_embed_height` | INTEGER | Hauteur du lecteur intégré ; renvoyée uniquement si maxHeight ou maxWidth est demandé. |
| `player_embed_html` | STRING | Balise iframe qui intègre un lecteur pour la vidéo ou la playlist. |
| `player_embed_width` | INTEGER | Largeur du lecteur intégré ; renvoyée uniquement quand maxHeight ou maxWidth est demandé. |
| `privacy_status` | STRING | Statut de confidentialité : private, public ou unlisted. |
| `snippet_category_id` | STRING | ID de catégorie de la vidéo. |
| `snippet_channel_title` | STRING | Titre de la chaîne à laquelle appartient la ressource. |
| `snippet_default_audio_language` | STRING | Langue de la piste audio par défaut de la vidéo. |
| `snippet_default_language` | STRING | Langue du titre et de la description de la ressource. |
| `snippet_description` | STRING | Description de la ressource. |
| `snippet_live_broadcast_content` | STRING | Indique si la vidéo est une diffusion en direct, une diffusion à venir, ou ni l'un ni l'autre (none). |
| `snippet_localized` | STRING | Titre et description dans la langue demandée, ou métadonnées dans la langue par défaut si aucune version localisée n'existe. En lecture seule. |
| `snippet_published_at` | DATETIME | Date et heure de création de la ressource (chaîne, playlist) ou de sa mise en public (vidéo), au format ISO 8601. |
| `snippet_tags` | STRING | Liste des tags de mots-clés associés à la vidéo. |
| `snippet_thumbnails` | STRING | Table des miniatures de la ressource, indexée par taille, chacune avec URL, largeur et hauteur. |
| `snippet_title` | STRING | Titre de la ressource. |
| `statistics_comment_count` | INTEGER | Nombre de commentaires sur la vidéo. |
| `statistics_dislike_count` | INTEGER | Nombre de « je n'aime pas » sur la vidéo ; renvoyé uniquement au propriétaire de la vidéo. |
| `statistics_favorite_count` | INTEGER | Obsolète ; toujours 0. |
| `statistics_like_count` | INTEGER | Nombre d'utilisateurs ayant aimé la vidéo. |
| `statistics_view_count` | INTEGER | Nombre de vues de la vidéo. |
| `status_embeddable` | BOOLEAN | Indique si la vidéo peut être intégrée sur un autre site web. |
| `status_failure_reason` | STRING | Motif de l'échec de la mise en ligne ; présent uniquement en cas d'échec. |
| `status_license` | STRING | Licence de la vidéo : creativeCommon ou youtube. |
| `status_made_for_kids` | BOOLEAN | Indique si la vidéo est considérée comme destinée aux enfants. |
| `status_public_stats_viewable` | BOOLEAN | Indique si les statistiques détaillées de la page de lecture sont publiques. |
| `status_publish_at` | DATETIME | Heure de publication programmée d'une vidéo privée. |
| `status_rejection_reason` | STRING | Motif du refus de la mise en ligne par YouTube ; présent uniquement en cas de refus. |
| `status_self_declared_made_for_kids` | BOOLEAN | Désignation de la vidéo comme destinée aux enfants par son propriétaire. |
| `upload_status` | STRING | État de mise en ligne de la vidéo : deleted, failed, processed, rejected ou uploaded. |

</details>

## Tables de faits

### Audience Retention

Courbe de fidélisation de l'audience par vidéo selon la part de durée écoulée (requête ciblée de l'API YouTube Analytics). Courbe sur toute la durée de vie, capturée à chaque exécution. Analyser à quel moment les spectateurs décrochent dans les vidéos.

Table: `audience_retention`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `elapsed_video_time_ratio` (clé) | FLOAT | Part de la vidéo écoulée pour les valeurs de métriques correspondantes, en ratio de la durée de la vidéo. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `audience_watch_ratio` | FLOAT | Ratio entre le nombre de fois où une portion de la vidéo a été regardée et le total des vues de la vidéo. |
| `relative_retention_performance` | FLOAT | Capacité de la vidéo à retenir les spectateurs pendant la lecture, par rapport à d'autres vidéos YouTube de durée similaire. |

</details>

### Channel Playlist - Combined (playlist_combined_a2)

Table de reporting YouTube Analytics - Channel Playlist - Combined. Rapport YouTube Analytics : Channel Playlist - Combined.

Table: `playlist_combined_a2`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `playlist_id` (clé) | STRING | ID de la playlist YouTube, correspondant à l'id d'une ressource playlist dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `live_or_on_demand` | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `playback_location_type` (clé) | STRING | Type de page ou d'application où l'activité a eu lieu (par exemple page de lecture, lecteur intégré, page de chaîne, résultats de recherche, flux Shorts). |
| `traffic_source_type` (clé) | STRING | Manière dont les spectateurs ont accédé au contenu (par ex. accès direct, recherche YouTube, vidéos suggérées, sites externes, playlists, écrans de fin). |
| `device_type` (clé) | STRING | Format physique de l'appareil (par ex. ordinateur, TV, console de jeu, téléphone mobile, tablette). |
| `operating_system` (clé) | STRING | Plateforme logicielle de l'appareil (par ex. Windows, Android, iOS, Macintosh). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `playlist_starts` | INTEGER | Nombre de fois où des spectateurs ont lancé la lecture d'une playlist. |
| `playlist_saves_added` | INTEGER | Nombre de fois où des utilisateurs ont enregistré une playlist (valeur absolue). |
| `playlist_saves_removed` | INTEGER | Nombre de fois où des utilisateurs ont retiré une playlist de leurs listes enregistrées (valeur absolue). |

</details>

### Channel Playlist - Device Type and OS (playlist_device_os_a2)

Table de reporting YouTube Analytics - Channel Playlist - Device Type and OS. Rapport YouTube Analytics : Channel Playlist - Device Type and OS.

Table: `playlist_device_os_a2`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `playlist_id` (clé) | STRING | ID de la playlist YouTube, correspondant à l'id d'une ressource playlist dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `live_or_on_demand` | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `device_type` (clé) | STRING | Format physique de l'appareil (par ex. ordinateur, TV, console de jeu, téléphone mobile, tablette). |
| `operating_system` (clé) | STRING | Plateforme logicielle de l'appareil (par ex. Windows, Android, iOS, Macintosh). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `playlist_starts` | INTEGER | Nombre de fois où des spectateurs ont lancé la lecture d'une playlist. |
| `playlist_saves_added` | INTEGER | Nombre de fois où des utilisateurs ont enregistré une playlist (valeur absolue). |
| `playlist_saves_removed` | INTEGER | Nombre de fois où des utilisateurs ont retiré une playlist de leurs listes enregistrées (valeur absolue). |

</details>

### Channel Playlist - Playback Locations (playlist_playback_location_a2)

Table de reporting YouTube Analytics - Channel Playlist - Playback Locations. Rapport YouTube Analytics : Channel Playlist - Playback Locations.

Table: `playlist_playback_location_a2`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `playlist_id` (clé) | STRING | ID de la playlist YouTube, correspondant à l'id d'une ressource playlist dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `live_or_on_demand` | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `playback_location_type` (clé) | STRING | Type de page ou d'application où l'activité a eu lieu (par exemple page de lecture, lecteur intégré, page de chaîne, résultats de recherche, flux Shorts). |
| `playback_location_detail` (clé) | STRING | URL ou application où la lecture a eu lieu. Renseigné uniquement pour une lecture dans un lecteur intégré, vide sinon. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `playlist_starts` | INTEGER | Nombre de fois où des spectateurs ont lancé la lecture d'une playlist. |
| `playlist_saves_added` | INTEGER | Nombre de fois où des utilisateurs ont enregistré une playlist (valeur absolue). |
| `playlist_saves_removed` | INTEGER | Nombre de fois où des utilisateurs ont retiré une playlist de leurs listes enregistrées (valeur absolue). |

</details>

### Channel Playlist - Traffic Sources (playlist_traffic_source_a2)

Table de reporting YouTube Analytics - Channel Playlist - Traffic Sources. Rapport YouTube Analytics : Channel Playlist - Traffic Sources.

Table: `playlist_traffic_source_a2`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `playlist_id` (clé) | STRING | ID de la playlist YouTube, correspondant à l'id d'une ressource playlist dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `live_or_on_demand` | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `traffic_source_type` (clé) | STRING | Manière dont les spectateurs ont accédé au contenu (par ex. accès direct, recherche YouTube, vidéos suggérées, sites externes, playlists, écrans de fin). |
| `traffic_source_detail` (clé) | STRING | Détail supplémentaire pour certains types de sources de trafic, ex. format d'annonce, fonctionnalité YouTube, chaîne ou ID de vidéo référent, terme de recherche ou page externe. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `playlist_starts` | INTEGER | Nombre de fois où des spectateurs ont lancé la lecture d'une playlist. |
| `playlist_saves_added` | INTEGER | Nombre de fois où des utilisateurs ont enregistré une playlist (valeur absolue). |
| `playlist_saves_removed` | INTEGER | Nombre de fois où des utilisateurs ont retiré une playlist de leurs listes enregistrées (valeur absolue). |

</details>

### Channel Playlist - User Activity (playlist_basic_a2)

Table de reporting YouTube Analytics - Channel Playlist - User Activity. Rapport YouTube Analytics : Channel Playlist - User Activity.

Table: `playlist_basic_a2`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `playlist_id` (clé) | STRING | ID de la playlist YouTube, correspondant à l'id d'une ressource playlist dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `live_or_on_demand` (clé) | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` (clé) | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` (clé) | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `playlist_starts` | INTEGER | Nombre de fois où des spectateurs ont lancé la lecture d'une playlist. |
| `playlist_saves_added` | INTEGER | Nombre de fois où des utilisateurs ont enregistré une playlist (valeur absolue). |
| `playlist_saves_removed` | INTEGER | Nombre de fois où des utilisateurs ont retiré une playlist de leurs listes enregistrées (valeur absolue). |

</details>

### Channel Playlist - User Activity by Province (playlist_province_a2)

Table de reporting YouTube Analytics - Channel Playlist - User Activity by Province. Rapport YouTube Analytics : Channel Playlist - User Activity by Province.

Table: `playlist_province_a2`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `playlist_id` (clé) | STRING | ID de la playlist YouTube, correspondant à l'id d'une ressource playlist dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `live_or_on_demand` (clé) | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` (clé) | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` (clé) | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `province_code` (clé) | STRING | État américain ou D.C. associé aux métriques de la ligne, en code ISO 3166-2 (par exemple US-MI). US-ZZ signifie que l'État n'a pas pu être identifié. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `playlist_starts` | INTEGER | Nombre de fois où des spectateurs ont lancé la lecture d'une playlist. |
| `playlist_saves_added` | INTEGER | Nombre de fois où des utilisateurs ont enregistré une playlist (valeur absolue). |
| `playlist_saves_removed` | INTEGER | Nombre de fois où des utilisateurs ont retiré une playlist de leurs listes enregistrées (valeur absolue). |

</details>

### Channel Reach - Basic (channel_reach_basic_a1)

Table de reporting YouTube Analytics - Channel Reach - Basic. Rapport YouTube Analytics : Channel Reach - Basic.

Table: `channel_reach_basic_a1`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `video_thumbnail_impressions` | INTEGER | Nombre d'affichages des miniatures de vidéos (à l'écran plus d'une seconde et visibles à au moins 50 %). |
| `video_thumbnail_impressions_ctr` | FLOAT | Clics sur la miniature divisés par les impressions de la miniature, en pourcentage. |

</details>

### Channel Reach - Combined (channel_reach_combined_a1)

Table de reporting YouTube Analytics - Channel Reach - Combined. Rapport YouTube Analytics : Channel Reach - Combined.

Table: `channel_reach_combined_a1`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `traffic_source_type` (clé) | STRING | Manière dont les spectateurs ont accédé au contenu (par ex. accès direct, recherche YouTube, vidéos suggérées, sites externes, playlists, écrans de fin). |
| `traffic_source_detail` (clé) | STRING | Détail supplémentaire pour certains types de sources de trafic, ex. format d'annonce, fonctionnalité YouTube, chaîne ou ID de vidéo référent, terme de recherche ou page externe. |
| `operating_system` (clé) | STRING | Plateforme logicielle de l'appareil (par ex. Windows, Android, iOS, Macintosh). |
| `device_type` (clé) | STRING | Format physique de l'appareil (par ex. ordinateur, TV, console de jeu, téléphone mobile, tablette). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `video_thumbnail_impressions` | INTEGER | Nombre d'affichages des miniatures de vidéos (à l'écran plus d'une seconde et visibles à au moins 50 %). |
| `video_thumbnail_impressions_ctr` | FLOAT | Clics sur la miniature divisés par les impressions de la miniature, en pourcentage. |

</details>

### Channel Video - Annotations (channel_annotations_a1)

Table de reporting YouTube Analytics - Channel Video - Annotations. Rapport YouTube Analytics : Channel Video - Annotations.

Table: `channel_annotations_a1`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `live_or_on_demand` (clé) | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` (clé) | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` (clé) | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `annotation_type` (clé) | STRING | Mode d'affichage de l'annotation (par ex. note, spotlight, titre, bulle, libellé, call-to-action). |
| `annotation_id` (clé) | STRING | ID unique YouTube d'une annotation. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `annotation_click_through_rate` | FLOAT | Clics sur les annotations divisés par les impressions d'annotations cliquables. |
| `annotation_close_rate` | FLOAT | Fermetures d'annotations divisées par le total des impressions d'annotations. |
| `annotation_impressions` | INTEGER | Nombre total d'impressions des annotations. |
| `annotation_clickable_impressions` | INTEGER | Nombre d'impressions d'annotations cliquables. |
| `annotation_closable_impressions` | INTEGER | Nombre d'impressions d'annotations pouvant être fermées. |
| `annotation_clicks` | INTEGER | Nombre d'annotations cliquées. |
| `annotation_closes` | INTEGER | Nombre d'annotations fermées. |

</details>

### Channel Video - Cards (channel_cards_a1)

Table de reporting YouTube Analytics - Channel Video - Cards. Rapport YouTube Analytics : Channel Video - Cards.

Table: `channel_cards_a1`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `live_or_on_demand` (clé) | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` (clé) | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` (clé) | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `card_type` (clé) | STRING | Type de fiche affichée (par exemple lien, vidéo, playlist, chaîne). |
| `card_id` (clé) | STRING | ID unique YouTube d'une fiche. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `card_click_rate` | FLOAT | Clics sur les fiches divisés par les impressions de fiches. |
| `card_teaser_click_rate` | FLOAT | Clics sur les teasers de fiches divisés par les impressions de teasers de fiches. |
| `card_impressions` | INTEGER | Nombre d'affichages des fiches. Une impression par fiche à l'ouverture du panneau des fiches. |
| `card_teaser_impressions` | INTEGER | Nombre d'affichages des teasers de fiches. Une vue peut produire plusieurs impressions. |
| `card_clicks` | INTEGER | Nombre de clics sur les fiches. |
| `card_teaser_clicks` | INTEGER | Nombre de clics sur les teasers de fiches. Les clics sur l'icône sont comptés pour le dernier teaser affiché. |

</details>

### Channel Video - Combined (channel_combined_a3)

Table de reporting YouTube Analytics - Channel Video - Combined. Rapport YouTube Analytics : Channel Video - Combined.

Table: `channel_combined_a3`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `live_or_on_demand` | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `playback_location_type` (clé) | STRING | Type de page ou d'application où l'activité a eu lieu (par exemple page de lecture, lecteur intégré, page de chaîne, résultats de recherche, flux Shorts). |
| `traffic_source_type` (clé) | STRING | Manière dont les spectateurs ont accédé au contenu (par ex. accès direct, recherche YouTube, vidéos suggérées, sites externes, playlists, écrans de fin). |
| `device_type` (clé) | STRING | Format physique de l'appareil (par ex. ordinateur, TV, console de jeu, téléphone mobile, tablette). |
| `operating_system` (clé) | STRING | Plateforme logicielle de l'appareil (par ex. Windows, Android, iOS, Macintosh). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `average_view_duration_percentage` | FLOAT | Pourcentage moyen de la vidéo regardé par lecture. |
| `red_views` | INTEGER | Nombre de vues par des membres YouTube Premium. |
| `red_watch_time_minutes` | FLOAT | Minutes de visionnage des membres YouTube Premium. |

</details>

### Channel Video - Content Sharing by Platform (channel_sharing_service_a1)

Table de reporting YouTube Analytics - Channel Video - Content Sharing by Platform. Rapport YouTube Analytics : Channel Video - Content Sharing by Platform.

Table: `channel_sharing_service_a1`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `live_or_on_demand` (clé) | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` (clé) | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` (clé) | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `sharing_service` (clé) | STRING | Service utilisé pour partager la vidéo via le bouton Partager ou le lecteur de YouTube (code numérique du service). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `shares` | INTEGER | Nombre de fois où des utilisateurs ont partagé la vidéo avec le bouton Partager. |

</details>

### Channel Video - Device Type and OS (channel_device_os_a3)

Table de reporting YouTube Analytics - Channel Video - Device Type and OS. Rapport YouTube Analytics : Channel Video - Device Type and OS.

Table: `channel_device_os_a3`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `live_or_on_demand` (clé) | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` (clé) | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` (clé) | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `device_type` (clé) | STRING | Format physique de l'appareil (par ex. ordinateur, TV, console de jeu, téléphone mobile, tablette). |
| `operating_system` (clé) | STRING | Plateforme logicielle de l'appareil (par ex. Windows, Android, iOS, Macintosh). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `average_view_duration_percentage` | FLOAT | Pourcentage moyen de la vidéo regardé par lecture. |
| `red_views` | INTEGER | Nombre de vues par des membres YouTube Premium. |
| `red_watch_time_minutes` | FLOAT | Minutes de visionnage des membres YouTube Premium. |

</details>

### Channel Video - End Screens (channel_end_screens_a1)

Table de reporting YouTube Analytics - Channel Video - End Screens. Rapport YouTube Analytics : Channel Video - End Screens.

Table: `channel_end_screens_a1`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `live_or_on_demand` (clé) | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` (clé) | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` (clé) | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `end_screen_element_type` (clé) | STRING | Type d'élément d'écran de fin affiché (par exemple vidéo, playlist, site web, chaîne, abonnement). |
| `end_screen_element_id` (clé) | STRING | ID unique YouTube d'un élément d'écran de fin. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `end_screen_element_clicks` | INTEGER | Nombre de clics sur les éléments de l'écran de fin. |
| `end_screen_element_impressions` | INTEGER | Nombre d'affichages des éléments de l'écran de fin. |
| `end_screen_element_click_rate` | FLOAT | Clics sur les éléments d'écran de fin divisés par les impressions des éléments d'écran de fin. |

</details>

### Channel Video - Playback Locations (channel_playback_location_a3)

Table de reporting YouTube Analytics - Channel Video - Playback Locations. Rapport YouTube Analytics : Channel Video - Playback Locations.

Table: `channel_playback_location_a3`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `live_or_on_demand` (clé) | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` (clé) | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` (clé) | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `playback_location_type` (clé) | STRING | Type de page ou d'application où l'activité a eu lieu (par exemple page de lecture, lecteur intégré, page de chaîne, résultats de recherche, flux Shorts). |
| `playback_location_detail` (clé) | STRING | URL ou application où la lecture a eu lieu. Renseigné uniquement pour une lecture dans un lecteur intégré, vide sinon. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `average_view_duration_percentage` | FLOAT | Pourcentage moyen de la vidéo regardé par lecture. |
| `red_views` | INTEGER | Nombre de vues par des membres YouTube Premium. |
| `red_watch_time_minutes` | FLOAT | Minutes de visionnage des membres YouTube Premium. |

</details>

### Channel Video - Subtitles (channel_subtitles_a3)

Table de reporting YouTube Analytics - Channel Video - Subtitles. Rapport YouTube Analytics : Channel Video - Subtitles.

Table: `channel_subtitles_a3`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `live_or_on_demand` | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `subtitle_language` (clé) | STRING | Langue des sous-titres activée pendant la plus grande partie d'une vue. |
| `subtitle_language_autotranslated` (clé) | STRING | Langue des sous-titres traduits automatiquement activée pendant la plus grande partie d'une vue. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `average_view_duration_percentage` | FLOAT | Pourcentage moyen de la vidéo regardé par lecture. |
| `red_views` | INTEGER | Nombre de vues par des membres YouTube Premium. |
| `red_watch_time_minutes` | FLOAT | Minutes de visionnage des membres YouTube Premium. |

</details>

### Channel Video - Traffic Sources (channel_traffic_source_a3)

Table de reporting YouTube Analytics - Channel Video - Traffic Sources. Rapport YouTube Analytics : Channel Video - Traffic Sources.

Table: `channel_traffic_source_a3`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `live_or_on_demand` (clé) | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` (clé) | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` (clé) | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `traffic_source_type` (clé) | STRING | Manière dont les spectateurs ont accédé au contenu (par ex. accès direct, recherche YouTube, vidéos suggérées, sites externes, playlists, écrans de fin). |
| `traffic_source_detail` (clé) | STRING | Détail supplémentaire pour certains types de sources de trafic, ex. format d'annonce, fonctionnalité YouTube, chaîne ou ID de vidéo référent, terme de recherche ou page externe. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `average_view_duration_percentage` | FLOAT | Pourcentage moyen de la vidéo regardé par lecture. |
| `red_views` | INTEGER | Nombre de vues par des membres YouTube Premium. |
| `red_watch_time_minutes` | FLOAT | Minutes de visionnage des membres YouTube Premium. |

</details>

### Channel Video - User Activity (channel_basic_a3)

Table de reporting YouTube Analytics - Channel Video - User Activity. Rapport YouTube Analytics : Channel Video - User Activity.

Table: `channel_basic_a3`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `live_or_on_demand` (clé) | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` (clé) | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` (clé) | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `comments` | INTEGER | Nombre de commentaires d'utilisateurs. |
| `likes` | INTEGER | Nombre d'évaluations positives. |
| `dislikes` | INTEGER | Nombre d'évaluations négatives. |
| `shares` | INTEGER | Nombre de fois où des utilisateurs ont partagé la vidéo avec le bouton Partager. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `average_view_duration_percentage` | FLOAT | Pourcentage moyen de la vidéo regardé par lecture. |
| `subscribers_gained` | INTEGER | Nombre d'abonnements d'utilisateurs à la chaîne. |
| `subscribers_lost` | INTEGER | Nombre de désabonnements d'utilisateurs de la chaîne. |
| `red_views` | INTEGER | Nombre de vues par des membres YouTube Premium. |
| `red_watch_time_minutes` | FLOAT | Minutes de visionnage des membres YouTube Premium. |

</details>

### Channel Video - User Activity by Province (channel_province_a3)

Table de reporting YouTube Analytics - Channel Video - User Activity by Province. Rapport YouTube Analytics : Channel Video - User Activity by Province.

Table: `channel_province_a3`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `live_or_on_demand` (clé) | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` (clé) | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` (clé) | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `province_code` (clé) | STRING | État américain ou D.C. associé aux métriques de la ligne, en code ISO 3166-2 (par exemple US-MI). US-ZZ signifie que l'État n'a pas pu être identifié. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `comments` | INTEGER | Nombre de commentaires d'utilisateurs. |
| `likes` | INTEGER | Nombre d'évaluations positives. |
| `dislikes` | INTEGER | Nombre d'évaluations négatives. |
| `shares` | INTEGER | Nombre de fois où des utilisateurs ont partagé la vidéo avec le bouton Partager. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `average_view_duration_percentage` | FLOAT | Pourcentage moyen de la vidéo regardé par lecture. |
| `subscribers_gained` | INTEGER | Nombre d'abonnements d'utilisateurs à la chaîne. |
| `subscribers_lost` | INTEGER | Nombre de désabonnements d'utilisateurs de la chaîne. |
| `red_views` | INTEGER | Nombre de vues par des membres YouTube Premium. |
| `red_watch_time_minutes` | FLOAT | Minutes de visionnage des membres YouTube Premium. |

</details>

### Channel Video - Viewer Demographics (channel_demographics_a1)

Table de reporting YouTube Analytics - Channel Video - Viewer Demographics. Rapport YouTube Analytics : Channel Video - Viewer Demographics.

Table: `channel_demographics_a1`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `live_or_on_demand` (clé) | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` (clé) | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` (clé) | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `age_group` (clé) | STRING | Tranche d'âge des spectateurs connectés (AGE_13_17, AGE_18_24, AGE_25_34, AGE_35_44, AGE_45_54, AGE_55_64, AGE_65_). |
| `gender` (clé) | STRING | Genre des spectateurs connectés : FEMALE, MALE ou GENDER_OTHER. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `views_percentage` | FLOAT | Pourcentage de spectateurs connectés pendant le visionnage. |

</details>

### Content Owner - Ad Rates (content_owner_ad_rates_a1)

Table de reporting YouTube Analytics - Content Owner - Ad Rates. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner - Ad Rates.

Table: `content_owner_ad_rates_a1`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `claimed_status` (clé) | STRING | Indique que la ligne ne contient que des métriques de contenu revendiqué. La seule valeur valide est claimed. |
| `uploader_type` (clé) | STRING | Indique si les métriques portent sur du contenu mis en ligne par le propriétaire du contenu (self) ou par des tiers (thirdParty). |
| `country_code` (clé) | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `ad_type` (clé) | STRING | Type d'annonce diffusée pendant la lecture (par exemple vidéo désactivable, display, vidéo non désactivable, bumper ; aux enchères ou réservée). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `estimated_youtube_ad_revenue` | FLOAT | Revenus publicitaires bruts estimés des annonces vendues par Google ou par les partenaires DoubleClick, avant déduction du partage des revenus (USD). |
| `ad_impressions` | INTEGER | Nombre d'impressions d'annonces vérifiées diffusées. |
| `estimated_cpm` | FLOAT | Revenus bruts estimés pour mille impressions d'annonces (USD). |

</details>

### Content Owner - Daily Ad Revenue per Asset (content_owner_asset_ad_revenue_raw_a1)

Revenus publicitaires quotidiens par élément pour un Content Owner. Nécessite un Content Owner (renseigner content_owner_id). Schéma au mieux (ERD Fivetran), à valider avec un compte Content Owner. Revenus publicitaires quotidiens par élément.

Table: `content_owner_asset_ad_revenue_raw_a1`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `asset_id` (clé) | STRING | ID d'un asset dans le système Content ID de YouTube, qui représente la propriété intellectuelle d'un ayant droit. |
| `country_code` (clé) | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `asset_channel_id` | STRING | ID de la chaîne YouTube propriétaire de la vidéo mise en ligne par le partenaire et revendiquée par l'élément. |
| `administer_publish_rights` | STRING | True ou False ; indique si le label perçoit et gère les droits d'édition pour les propriétaires des compositions. |
| `album` | STRING | Album d'un enregistrement sonore. |
| `artist` | STRING | Artiste associé à l'asset. |
| `asset_labels` | STRING | Libellés de catégorie personnalisés attachés à l'élément, utilisés pour regrouper, rechercher et filtrer. |
| `asset_title` | STRING | Titre de l'asset. |
| `asset_type` | STRING | Type d'élément : Art Track, Composition, Movie, Music Video, Sound Recording, Television episode ou Web. |
| `custom_id` | STRING | Identifiant unique de l'asset chez le fournisseur de métadonnées, par exemple un ID interne ou un ISRC. |
| `director` | STRING | Réalisateur de l'élément. |
| `eidr` | STRING | ID EIDR d'un film ou d'un épisode. |
| `episode_number` | INTEGER | Numéro de l'épisode. |
| `episode_title` | STRING | Titre d'un épisode de série ou de film. |
| `grid` | STRING | Global Release Identifier (18 caractères alphanumériques). |
| `hfa_song_code` | STRING | Code de composition Harry Fox Agency à six caractères. |
| `isrc` | STRING | International Standard Recording Code (12 caractères alphanumériques). |
| `iswc` | STRING | International Standard Musical Work Code (une lettre T suivie de 10 chiffres). |
| `label` | STRING | Label musical ayant publié l'enregistrement. |
| `season` | STRING | Numéro de saison d'un épisode TV. |
| `studio` | STRING | Studio associé à l'asset. |
| `tms` | STRING | ID Tribune Media Systems d'un film ou d'un épisode (12 à 14 caractères). |
| `upc` | STRING | Universal Product Code ; identifiant facultatif de l'élément. |
| `writers` | STRING | Liste des auteurs de la composition, séparés par des barres verticales. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `owned_views` | INTEGER | Vues engagées de contenu détenu sous une règle de monétisation ou de suivi. |
| `partner_revenue` | FLOAT | Revenus publicitaires du partenaire après partage des revenus (USD). |
| `partner_revenue_auction` | FLOAT | Revenus du partenaire issus des annonces AdSense vendues aux enchères. |
| `partner_revenue_partner_sold_partner_served` | FLOAT | Revenus du partenaire issus des annonces qu'il a vendues et diffusées sur ses propres serveurs publicitaires. |
| `partner_revenue_partner_sold_youtube_served` | FLOAT | Revenus du partenaire issus des annonces vendues par le partenaire et diffusées par YouTube (DFP), après partage. |
| `partner_revenue_reserved` | FLOAT | Revenus du partenaire issus des annonces vendues sur réservation (DCLK et autres sources vendues par YouTube), après partage. |
| `youtube_revenue_split` | FLOAT | Revenus publicitaires YouTube totaux du contenu avant partage des revenus. |
| `youtube_revenue_split_auction` | FLOAT | Revenus AdSense totaux vendus aux enchères avant partage des revenus. |
| `youtube_revenue_split_partner_sold_partner_served` | FLOAT | Revenus totaux vendus et diffusés par le partenaire avant partage des revenus. |
| `youtube_revenue_split_partner_sold_youtube_served` | FLOAT | Revenus DFP totaux (vendus par le partenaire, diffusés par YouTube) avant partage des revenus. |
| `youtube_revenue_split_reserved` | FLOAT | Revenus totaux vendus en réservation (DCLK et autres sources vendues par YouTube) avant partage des revenus. |

</details>

### Content Owner - Daily Ad Revenue per Video (content_owner_ad_revenue_raw_a1)

Revenus publicitaires quotidiens par vidéo pour un Content Owner. Nécessite un Content Owner (renseigner content_owner_id). Schéma au mieux (ERD Fivetran), à valider avec un compte Content Owner. Revenus publicitaires quotidiens par vidéo.

Table: `content_owner_ad_revenue_raw_a1`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `country_code` (clé) | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `category` | STRING | Genre de la vidéo, sous forme d'ID de catégorie de vidéo YouTube. |
| `channel_display_name` | STRING | Nom d'affichage de la chaîne qui a mis en ligne. |
| `content_type` | STRING | Source de la vidéo revendiquée : Partner-provided, Premium UGC ou UGC. |
| `uploader` | STRING | Propriétaire de contenu ayant mis en ligne la vidéo. |
| `video_duration_sec` | INTEGER | Durée de la vidéo, en secondes. |
| `video_title` | STRING | Titre de la vidéo. |
| `policy` | STRING | Règle d'utilisation appliquée : monetize ou track. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `owned_views` | INTEGER | Vues engagées de contenu détenu sous une règle de monétisation ou de suivi. |
| `partner_revenue` | FLOAT | Revenus publicitaires du partenaire après partage des revenus (USD). |
| `partner_revenue_auction` | FLOAT | Revenus du partenaire issus des annonces AdSense vendues aux enchères. |
| `partner_revenue_partner_sold_partner_served` | FLOAT | Revenus du partenaire issus des annonces qu'il a vendues et diffusées sur ses propres serveurs publicitaires. |
| `partner_revenue_partner_sold_youtube_served` | FLOAT | Revenus du partenaire issus des annonces vendues par le partenaire et diffusées par YouTube (DFP), après partage. |
| `partner_revenue_reserved` | FLOAT | Revenus du partenaire issus des annonces vendues sur réservation (DCLK et autres sources vendues par YouTube), après partage. |
| `youtube_revenue_split` | FLOAT | Revenus publicitaires YouTube totaux du contenu avant partage des revenus. |
| `youtube_revenue_split_auction` | FLOAT | Revenus AdSense totaux vendus aux enchères avant partage des revenus. |
| `youtube_revenue_split_partner_sold_partner_served` | FLOAT | Revenus totaux vendus et diffusés par le partenaire avant partage des revenus. |
| `youtube_revenue_split_partner_sold_youtube_served` | FLOAT | Revenus DFP totaux (vendus par le partenaire, diffusés par YouTube) avant partage des revenus. |
| `youtube_revenue_split_reserved` | FLOAT | Revenus totaux vendus en réservation (DCLK et autres sources vendues par YouTube) avant partage des revenus. |

</details>

### Content Owner - Estimated Asset Revenue (content_owner_asset_estimated_revenue_a1)

Table de reporting YouTube Analytics - Content Owner - Estimated Asset Revenue. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner - Estimated Asset Revenue.

Table: `content_owner_asset_estimated_revenue_a1`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `asset_id` (clé) | STRING | ID d'un asset dans le système Content ID de YouTube, qui représente la propriété intellectuelle d'un ayant droit. |
| `claimed_status` (clé) | STRING | Indique que la ligne ne contient que des métriques de contenu revendiqué. La seule valeur valide est claimed. |
| `uploader_type` (clé) | STRING | Indique si les métriques portent sur du contenu mis en ligne par le propriétaire du contenu (self) ou par des tiers (thirdParty). |
| `country_code` (clé) | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `estimated_partner_revenue` | FLOAT | Revenus nets estimés de toutes les sources publicitaires vendues par Google et des sources non publicitaires (USD). |
| `estimated_partner_ad_revenue` | FLOAT | Revenus nets estimés des sources publicitaires vendues par Google (USD). |
| `estimated_partner_ad_auction_revenue` | FLOAT | Revenus publicitaires nets estimés vendus aux enchères via AdSense (USD). |
| `estimated_partner_ad_reserved_revenue` | FLOAT | Revenus publicitaires nets estimés vendus en réservation via DoubleClick et d'autres sources vendues par YouTube (USD). |
| `estimated_partner_red_revenue` | FLOAT | Revenus nets estimés des abonnements YouTube Premium (USD). |
| `estimated_partner_transaction_revenue` | FLOAT | Revenus estimés des transactions comme le contenu payant et le Fan Funding, moins les remboursements facturés par les partenaires (USD). |

</details>

### Content Owner - Estimated Video Revenue (content_owner_estimated_revenue_a1)

Table de reporting YouTube Analytics - Content Owner - Estimated Video Revenue. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner - Estimated Video Revenue.

Table: `content_owner_estimated_revenue_a1`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `claimed_status` (clé) | STRING | Indique que la ligne ne contient que des métriques de contenu revendiqué. La seule valeur valide est claimed. |
| `uploader_type` (clé) | STRING | Indique si les métriques portent sur du contenu mis en ligne par le propriétaire du contenu (self) ou par des tiers (thirdParty). |
| `country_code` (clé) | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `estimated_partner_revenue` | FLOAT | Revenus nets estimés de toutes les sources publicitaires vendues par Google et des sources non publicitaires (USD). |
| `estimated_partner_ad_revenue` | FLOAT | Revenus nets estimés des sources publicitaires vendues par Google (USD). |
| `estimated_partner_ad_auction_revenue` | FLOAT | Revenus publicitaires nets estimés vendus aux enchères via AdSense (USD). |
| `estimated_partner_ad_reserved_revenue` | FLOAT | Revenus publicitaires nets estimés vendus en réservation via DoubleClick et d'autres sources vendues par YouTube (USD). |
| `estimated_youtube_ad_revenue` | FLOAT | Revenus publicitaires bruts estimés des annonces vendues par Google ou par les partenaires DoubleClick, avant déduction du partage des revenus (USD). |
| `estimated_monetized_playbacks` | INTEGER | Nombre de lectures au cours desquelles au moins une impression d'annonce a été diffusée. |
| `estimated_playback_based_cpm` | FLOAT | Revenus bruts estimés pour mille lectures (USD). |
| `ad_impressions` | INTEGER | Nombre d'impressions d'annonces vérifiées diffusées. |
| `estimated_cpm` | FLOAT | Revenus bruts estimés pour mille impressions d'annonces (USD). |
| `estimated_partner_red_revenue` | FLOAT | Revenus nets estimés des abonnements YouTube Premium (USD). |
| `estimated_partner_transaction_revenue` | FLOAT | Revenus estimés des transactions comme le contenu payant et le Fan Funding, moins les remboursements facturés par les partenaires (USD). |

</details>

### Content Owner - Monthly Non-Music Asset Subscription Revenue (content_owner_non_music_asset_red_revenue_raw_a1)

Chiffre d'affaires mensuel des abonnements (YouTube Premium) pour les assets non musicaux d'un Content Owner. Nécessite un Content Owner (renseigner content_owner_id). Schéma établi au mieux (ERD Fivetran), à valider avec un compte Content Owner. Chiffre d'affaires mensuel des abonnements pour les assets non musicaux.

Table: `content_owner_non_music_asset_red_revenue_raw_a1`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `asset_id` (clé) | STRING | ID d'un asset dans le système Content ID de YouTube, qui représente la propriété intellectuelle d'un ayant droit. |
| `country` (clé) | STRING | Pays où l'activité a eu lieu. |
| `custom_id` | STRING | Identifiant unique de l'asset chez le fournisseur de métadonnées, par exemple un ID interne ou un ISRC. |
| `asset_labels` | STRING | Libellés de catégorie personnalisés attachés à l'élément, utilisés pour regrouper, rechercher et filtrer. |
| `asset_title` | STRING | Titre de l'asset. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `owned_watchtime` | FLOAT |  |
| `partner_revenue` | FLOAT | Revenus publicitaires du partenaire après partage des revenus (USD). |

</details>

### Content Owner Asset - Annotations (content_owner_asset_annotations_a1)

Table de reporting YouTube Analytics - Content Owner Asset - Annotations. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Asset - Annotations.

Table: `content_owner_asset_annotations_a1`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `asset_id` (clé) | STRING | ID d'un asset dans le système Content ID de YouTube, qui représente la propriété intellectuelle d'un ayant droit. |
| `claimed_status` (clé) | STRING | Indique que la ligne ne contient que des métriques de contenu revendiqué. La seule valeur valide est claimed. |
| `uploader_type` (clé) | STRING | Indique si les métriques portent sur du contenu mis en ligne par le propriétaire du contenu (self) ou par des tiers (thirdParty). |
| `live_or_on_demand` (clé) | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` (clé) | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` (clé) | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `annotation_type` (clé) | STRING | Mode d'affichage de l'annotation (par ex. note, spotlight, titre, bulle, libellé, call-to-action). |
| `annotation_title` (clé) | STRING | Titre de l'annotation. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `annotation_click_through_rate` | FLOAT | Clics sur les annotations divisés par les impressions d'annotations cliquables. |
| `annotation_close_rate` | FLOAT | Fermetures d'annotations divisées par le total des impressions d'annotations. |
| `annotation_impressions` | INTEGER | Nombre total d'impressions des annotations. |
| `annotation_clickable_impressions` | INTEGER | Nombre d'impressions d'annotations cliquables. |
| `annotation_closable_impressions` | INTEGER | Nombre d'impressions d'annotations pouvant être fermées. |
| `annotation_clicks` | INTEGER | Nombre d'annotations cliquées. |
| `annotation_closes` | INTEGER | Nombre d'annotations fermées. |

</details>

### Content Owner Asset - Cards (content_owner_asset_cards_a1)

Table de reporting YouTube Analytics - Content Owner Asset - Cards. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Asset - Cards.

Table: `content_owner_asset_cards_a1`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `asset_id` (clé) | STRING | ID d'un asset dans le système Content ID de YouTube, qui représente la propriété intellectuelle d'un ayant droit. |
| `claimed_status` (clé) | STRING | Indique que la ligne ne contient que des métriques de contenu revendiqué. La seule valeur valide est claimed. |
| `uploader_type` (clé) | STRING | Indique si les métriques portent sur du contenu mis en ligne par le propriétaire du contenu (self) ou par des tiers (thirdParty). |
| `live_or_on_demand` (clé) | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` (clé) | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` (clé) | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `card_type` (clé) | STRING | Type de fiche affichée (par exemple lien, vidéo, playlist, chaîne). |
| `card_id` (clé) | STRING | ID unique YouTube d'une fiche. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `card_click_rate` | FLOAT | Clics sur les fiches divisés par les impressions de fiches. |
| `card_teaser_click_rate` | FLOAT | Clics sur les teasers de fiches divisés par les impressions de teasers de fiches. |
| `card_impressions` | INTEGER | Nombre d'affichages des fiches. Une impression par fiche à l'ouverture du panneau des fiches. |
| `card_teaser_impressions` | INTEGER | Nombre d'affichages des teasers de fiches. Une vue peut produire plusieurs impressions. |
| `card_clicks` | INTEGER | Nombre de clics sur les fiches. |
| `card_teaser_clicks` | INTEGER | Nombre de clics sur les teasers de fiches. Les clics sur l'icône sont comptés pour le dernier teaser affiché. |

</details>

### Content Owner Asset - Combined (content_owner_asset_combined_a3)

Table de reporting YouTube Analytics - Content Owner Asset - Combined. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Asset - Combined.

Table: `content_owner_asset_combined_a3`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `asset_id` (clé) | STRING | ID d'un asset dans le système Content ID de YouTube, qui représente la propriété intellectuelle d'un ayant droit. |
| `claimed_status` | STRING | Indique que la ligne ne contient que des métriques de contenu revendiqué. La seule valeur valide est claimed. |
| `uploader_type` | STRING | Indique si les métriques portent sur du contenu mis en ligne par le propriétaire du contenu (self) ou par des tiers (thirdParty). |
| `live_or_on_demand` | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `playback_location_type` (clé) | STRING | Type de page ou d'application où l'activité a eu lieu (par exemple page de lecture, lecteur intégré, page de chaîne, résultats de recherche, flux Shorts). |
| `traffic_source_type` (clé) | STRING | Manière dont les spectateurs ont accédé au contenu (par ex. accès direct, recherche YouTube, vidéos suggérées, sites externes, playlists, écrans de fin). |
| `device_type` (clé) | STRING | Format physique de l'appareil (par ex. ordinateur, TV, console de jeu, téléphone mobile, tablette). |
| `operating_system` (clé) | STRING | Plateforme logicielle de l'appareil (par ex. Windows, Android, iOS, Macintosh). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `comments` | INTEGER | Nombre de commentaires d'utilisateurs. |
| `likes` | INTEGER | Nombre d'évaluations positives. |
| `dislikes` | INTEGER | Nombre d'évaluations négatives. |
| `shares` | INTEGER | Nombre de fois où des utilisateurs ont partagé la vidéo avec le bouton Partager. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `average_view_duration_percentage` | FLOAT | Pourcentage moyen de la vidéo regardé par lecture. |
| `subscribers_gained` | INTEGER | Nombre d'abonnements d'utilisateurs à la chaîne. |
| `subscribers_lost` | INTEGER | Nombre de désabonnements d'utilisateurs de la chaîne. |
| `videos_added_to_playlists` | INTEGER | Nombre d'ajouts de vidéos à une playlist, y compris À regarder plus tard (valeur absolue). |
| `videos_removed_from_playlists` | INTEGER | Nombre de retraits de vidéos d'une playlist, y compris À regarder plus tard (valeur absolue). |
| `red_views` | INTEGER | Nombre de vues par des membres YouTube Premium. |
| `red_watch_time_minutes` | FLOAT | Minutes de visionnage des membres YouTube Premium. |

</details>

### Content Owner Asset - Content Sharing by Platform (content_owner_asset_sharing_service_a1)

Table de reporting YouTube Analytics - Content Owner Asset - Content Sharing by Platform. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Asset - Content Sharing by Platform.

Table: `content_owner_asset_sharing_service_a1`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `asset_id` (clé) | STRING | ID d'un asset dans le système Content ID de YouTube, qui représente la propriété intellectuelle d'un ayant droit. |
| `claimed_status` | STRING | Indique que la ligne ne contient que des métriques de contenu revendiqué. La seule valeur valide est claimed. |
| `uploader_type` | STRING | Indique si les métriques portent sur du contenu mis en ligne par le propriétaire du contenu (self) ou par des tiers (thirdParty). |
| `live_or_on_demand` | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `sharing_service` (clé) | STRING | Service utilisé pour partager la vidéo via le bouton Partager ou le lecteur de YouTube (code numérique du service). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `shares` | INTEGER | Nombre de fois où des utilisateurs ont partagé la vidéo avec le bouton Partager. |

</details>

### Content Owner Asset - Device Type and OS (content_owner_asset_device_os_a3)

Table de reporting YouTube Analytics - Content Owner Asset - Device Type and OS. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Asset - Device Type and OS.

Table: `content_owner_asset_device_os_a3`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `asset_id` (clé) | STRING | ID d'un asset dans le système Content ID de YouTube, qui représente la propriété intellectuelle d'un ayant droit. |
| `claimed_status` | STRING | Indique que la ligne ne contient que des métriques de contenu revendiqué. La seule valeur valide est claimed. |
| `uploader_type` | STRING | Indique si les métriques portent sur du contenu mis en ligne par le propriétaire du contenu (self) ou par des tiers (thirdParty). |
| `live_or_on_demand` | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `device_type` (clé) | STRING | Format physique de l'appareil (par ex. ordinateur, TV, console de jeu, téléphone mobile, tablette). |
| `operating_system` (clé) | STRING | Plateforme logicielle de l'appareil (par ex. Windows, Android, iOS, Macintosh). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `comments` | INTEGER | Nombre de commentaires d'utilisateurs. |
| `likes` | INTEGER | Nombre d'évaluations positives. |
| `dislikes` | INTEGER | Nombre d'évaluations négatives. |
| `shares` | INTEGER | Nombre de fois où des utilisateurs ont partagé la vidéo avec le bouton Partager. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `average_view_duration_percentage` | FLOAT | Pourcentage moyen de la vidéo regardé par lecture. |
| `subscribers_gained` | INTEGER | Nombre d'abonnements d'utilisateurs à la chaîne. |
| `subscribers_lost` | INTEGER | Nombre de désabonnements d'utilisateurs de la chaîne. |
| `videos_added_to_playlists` | INTEGER | Nombre d'ajouts de vidéos à une playlist, y compris À regarder plus tard (valeur absolue). |
| `videos_removed_from_playlists` | INTEGER | Nombre de retraits de vidéos d'une playlist, y compris À regarder plus tard (valeur absolue). |
| `red_views` | INTEGER | Nombre de vues par des membres YouTube Premium. |
| `red_watch_time_minutes` | FLOAT | Minutes de visionnage des membres YouTube Premium. |

</details>

### Content Owner Asset - End Screens (content_owner_asset_end_screens_a1)

Table de reporting YouTube Analytics - Content Owner Asset - End Screens. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Asset - End Screens.

Table: `content_owner_asset_end_screens_a1`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `asset_id` (clé) | STRING | ID d'un asset dans le système Content ID de YouTube, qui représente la propriété intellectuelle d'un ayant droit. |
| `claimed_status` (clé) | STRING | Indique que la ligne ne contient que des métriques de contenu revendiqué. La seule valeur valide est claimed. |
| `uploader_type` (clé) | STRING | Indique si les métriques portent sur du contenu mis en ligne par le propriétaire du contenu (self) ou par des tiers (thirdParty). |
| `live_or_on_demand` (clé) | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` (clé) | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` (clé) | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `end_screen_element_type` (clé) | STRING | Type d'élément d'écran de fin affiché (par exemple vidéo, playlist, site web, chaîne, abonnement). |
| `end_screen_element_id` (clé) | STRING | ID unique YouTube d'un élément d'écran de fin. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `end_screen_element_clicks` | INTEGER | Nombre de clics sur les éléments de l'écran de fin. |
| `end_screen_element_impressions` | INTEGER | Nombre d'affichages des éléments de l'écran de fin. |
| `end_screen_element_click_rate` | FLOAT | Clics sur les éléments d'écran de fin divisés par les impressions des éléments d'écran de fin. |

</details>

### Content Owner Asset - Traffic Sources (content_owner_asset_traffic_source_a3)

Table de reporting YouTube Analytics - Content Owner Asset - Traffic Sources. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Asset - Traffic Sources.

Table: `content_owner_asset_traffic_source_a3`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `asset_id` (clé) | STRING | ID d'un asset dans le système Content ID de YouTube, qui représente la propriété intellectuelle d'un ayant droit. |
| `claimed_status` | STRING | Indique que la ligne ne contient que des métriques de contenu revendiqué. La seule valeur valide est claimed. |
| `uploader_type` | STRING | Indique si les métriques portent sur du contenu mis en ligne par le propriétaire du contenu (self) ou par des tiers (thirdParty). |
| `live_or_on_demand` | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `traffic_source_type` (clé) | STRING | Manière dont les spectateurs ont accédé au contenu (par ex. accès direct, recherche YouTube, vidéos suggérées, sites externes, playlists, écrans de fin). |
| `traffic_source_detail` (clé) | STRING | Détail supplémentaire pour certains types de sources de trafic, ex. format d'annonce, fonctionnalité YouTube, chaîne ou ID de vidéo référent, terme de recherche ou page externe. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `comments` | INTEGER | Nombre de commentaires d'utilisateurs. |
| `likes` | INTEGER | Nombre d'évaluations positives. |
| `dislikes` | INTEGER | Nombre d'évaluations négatives. |
| `shares` | INTEGER | Nombre de fois où des utilisateurs ont partagé la vidéo avec le bouton Partager. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `average_view_duration_percentage` | FLOAT | Pourcentage moyen de la vidéo regardé par lecture. |
| `subscribers_gained` | INTEGER | Nombre d'abonnements d'utilisateurs à la chaîne. |
| `subscribers_lost` | INTEGER | Nombre de désabonnements d'utilisateurs de la chaîne. |
| `videos_added_to_playlists` | INTEGER | Nombre d'ajouts de vidéos à une playlist, y compris À regarder plus tard (valeur absolue). |
| `videos_removed_from_playlists` | INTEGER | Nombre de retraits de vidéos d'une playlist, y compris À regarder plus tard (valeur absolue). |
| `red_views` | INTEGER | Nombre de vues par des membres YouTube Premium. |
| `red_watch_time_minutes` | FLOAT | Minutes de visionnage des membres YouTube Premium. |

</details>

### Content Owner Asset - User Activity (content_owner_asset_basic_a3)

Table de reporting YouTube Analytics - Content Owner Asset - User Activity. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Asset - User Activity.

Table: `content_owner_asset_basic_a3`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `asset_id` (clé) | STRING | ID d'un asset dans le système Content ID de YouTube, qui représente la propriété intellectuelle d'un ayant droit. |
| `claimed_status` (clé) | STRING | Indique que la ligne ne contient que des métriques de contenu revendiqué. La seule valeur valide est claimed. |
| `uploader_type` (clé) | STRING | Indique si les métriques portent sur du contenu mis en ligne par le propriétaire du contenu (self) ou par des tiers (thirdParty). |
| `live_or_on_demand` (clé) | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` (clé) | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` (clé) | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `comments` | INTEGER | Nombre de commentaires d'utilisateurs. |
| `likes` | INTEGER | Nombre d'évaluations positives. |
| `dislikes` | INTEGER | Nombre d'évaluations négatives. |
| `shares` | INTEGER | Nombre de fois où des utilisateurs ont partagé la vidéo avec le bouton Partager. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `average_view_duration_percentage` | FLOAT | Pourcentage moyen de la vidéo regardé par lecture. |
| `subscribers_gained` | INTEGER | Nombre d'abonnements d'utilisateurs à la chaîne. |
| `subscribers_lost` | INTEGER | Nombre de désabonnements d'utilisateurs de la chaîne. |
| `videos_added_to_playlists` | INTEGER | Nombre d'ajouts de vidéos à une playlist, y compris À regarder plus tard (valeur absolue). |
| `videos_removed_from_playlists` | INTEGER | Nombre de retraits de vidéos d'une playlist, y compris À regarder plus tard (valeur absolue). |
| `red_views` | INTEGER | Nombre de vues par des membres YouTube Premium. |
| `red_watch_time_minutes` | FLOAT | Minutes de visionnage des membres YouTube Premium. |

</details>

### Content Owner Asset - User Activity by Province (content_owner_asset_province_a3)

Table de reporting YouTube Analytics - Content Owner Asset - User Activity by Province. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Asset - User Activity by Province.

Table: `content_owner_asset_province_a3`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `asset_id` (clé) | STRING | ID d'un asset dans le système Content ID de YouTube, qui représente la propriété intellectuelle d'un ayant droit. |
| `claimed_status` | STRING | Indique que la ligne ne contient que des métriques de contenu revendiqué. La seule valeur valide est claimed. |
| `uploader_type` | STRING | Indique si les métriques portent sur du contenu mis en ligne par le propriétaire du contenu (self) ou par des tiers (thirdParty). |
| `live_or_on_demand` | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `province_code` (clé) | STRING | État américain ou D.C. associé aux métriques de la ligne, en code ISO 3166-2 (par exemple US-MI). US-ZZ signifie que l'État n'a pas pu être identifié. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `comments` | INTEGER | Nombre de commentaires d'utilisateurs. |
| `likes` | INTEGER | Nombre d'évaluations positives. |
| `dislikes` | INTEGER | Nombre d'évaluations négatives. |
| `shares` | INTEGER | Nombre de fois où des utilisateurs ont partagé la vidéo avec le bouton Partager. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `average_view_duration_percentage` | FLOAT | Pourcentage moyen de la vidéo regardé par lecture. |
| `subscribers_gained` | INTEGER | Nombre d'abonnements d'utilisateurs à la chaîne. |
| `subscribers_lost` | INTEGER | Nombre de désabonnements d'utilisateurs de la chaîne. |
| `videos_added_to_playlists` | INTEGER | Nombre d'ajouts de vidéos à une playlist, y compris À regarder plus tard (valeur absolue). |
| `videos_removed_from_playlists` | INTEGER | Nombre de retraits de vidéos d'une playlist, y compris À regarder plus tard (valeur absolue). |
| `red_views` | INTEGER | Nombre de vues par des membres YouTube Premium. |
| `red_watch_time_minutes` | FLOAT | Minutes de visionnage des membres YouTube Premium. |

</details>

### Content Owner Asset - Video Playback Locations (content_owner_asset_playback_location_a3)

Table de reporting YouTube Analytics - Content Owner Asset - Video Playback Locations. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Asset - Video Playback Locations.

Table: `content_owner_asset_playback_location_a3`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `asset_id` (clé) | STRING | ID d'un asset dans le système Content ID de YouTube, qui représente la propriété intellectuelle d'un ayant droit. |
| `claimed_status` | STRING | Indique que la ligne ne contient que des métriques de contenu revendiqué. La seule valeur valide est claimed. |
| `uploader_type` | STRING | Indique si les métriques portent sur du contenu mis en ligne par le propriétaire du contenu (self) ou par des tiers (thirdParty). |
| `live_or_on_demand` | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `playback_location_type` (clé) | STRING | Type de page ou d'application où l'activité a eu lieu (par exemple page de lecture, lecteur intégré, page de chaîne, résultats de recherche, flux Shorts). |
| `playback_location_detail` (clé) | STRING | URL ou application où la lecture a eu lieu. Renseigné uniquement pour une lecture dans un lecteur intégré, vide sinon. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `comments` | INTEGER | Nombre de commentaires d'utilisateurs. |
| `likes` | INTEGER | Nombre d'évaluations positives. |
| `dislikes` | INTEGER | Nombre d'évaluations négatives. |
| `shares` | INTEGER | Nombre de fois où des utilisateurs ont partagé la vidéo avec le bouton Partager. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `average_view_duration_percentage` | FLOAT | Pourcentage moyen de la vidéo regardé par lecture. |
| `subscribers_gained` | INTEGER | Nombre d'abonnements d'utilisateurs à la chaîne. |
| `subscribers_lost` | INTEGER | Nombre de désabonnements d'utilisateurs de la chaîne. |
| `videos_added_to_playlists` | INTEGER | Nombre d'ajouts de vidéos à une playlist, y compris À regarder plus tard (valeur absolue). |
| `videos_removed_from_playlists` | INTEGER | Nombre de retraits de vidéos d'une playlist, y compris À regarder plus tard (valeur absolue). |
| `red_views` | INTEGER | Nombre de vues par des membres YouTube Premium. |
| `red_watch_time_minutes` | FLOAT | Minutes de visionnage des membres YouTube Premium. |

</details>

### Content Owner Asset - Viewer Demographics (content_owner_asset_demographics_a1)

Table de reporting YouTube Analytics - Content Owner Asset - Viewer Demographics. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Asset - Viewer Demographics.

Table: `content_owner_asset_demographics_a1`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `asset_id` (clé) | STRING | ID d'un asset dans le système Content ID de YouTube, qui représente la propriété intellectuelle d'un ayant droit. |
| `claimed_status` | STRING | Indique que la ligne ne contient que des métriques de contenu revendiqué. La seule valeur valide est claimed. |
| `uploader_type` | STRING | Indique si les métriques portent sur du contenu mis en ligne par le propriétaire du contenu (self) ou par des tiers (thirdParty). |
| `live_or_on_demand` | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `age_group` (clé) | STRING | Tranche d'âge des spectateurs connectés (AGE_13_17, AGE_18_24, AGE_25_34, AGE_35_44, AGE_45_54, AGE_55_64, AGE_65_). |
| `gender` (clé) | STRING | Genre des spectateurs connectés : FEMALE, MALE ou GENDER_OTHER. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `views_percentage` | FLOAT | Pourcentage de spectateurs connectés pendant le visionnage. |

</details>

### Content Owner Playlist - Combined (content_owner_playlist_combined_a2)

Table de reporting YouTube Analytics - Content Owner Playlist - Combined. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Playlist - Combined.

Table: `content_owner_playlist_combined_a2`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `playlist_id` (clé) | STRING | ID de la playlist YouTube, correspondant à l'id d'une ressource playlist dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `live_or_on_demand` | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `playback_location_type` (clé) | STRING | Type de page ou d'application où l'activité a eu lieu (par exemple page de lecture, lecteur intégré, page de chaîne, résultats de recherche, flux Shorts). |
| `traffic_source_type` (clé) | STRING | Manière dont les spectateurs ont accédé au contenu (par ex. accès direct, recherche YouTube, vidéos suggérées, sites externes, playlists, écrans de fin). |
| `device_type` (clé) | STRING | Format physique de l'appareil (par ex. ordinateur, TV, console de jeu, téléphone mobile, tablette). |
| `operating_system` (clé) | STRING | Plateforme logicielle de l'appareil (par ex. Windows, Android, iOS, Macintosh). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `playlist_starts` | INTEGER | Nombre de fois où des spectateurs ont lancé la lecture d'une playlist. |
| `playlist_saves_added` | INTEGER | Nombre de fois où des utilisateurs ont enregistré une playlist (valeur absolue). |
| `playlist_saves_removed` | INTEGER | Nombre de fois où des utilisateurs ont retiré une playlist de leurs listes enregistrées (valeur absolue). |

</details>

### Content Owner Playlist - Device Type and OS (content_owner_playlist_device_os_a2)

Table de reporting YouTube Analytics - Content Owner Playlist - Device Type and OS. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Playlist - Device Type and OS.

Table: `content_owner_playlist_device_os_a2`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `playlist_id` (clé) | STRING | ID de la playlist YouTube, correspondant à l'id d'une ressource playlist dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `live_or_on_demand` | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `device_type` (clé) | STRING | Format physique de l'appareil (par ex. ordinateur, TV, console de jeu, téléphone mobile, tablette). |
| `operating_system` (clé) | STRING | Plateforme logicielle de l'appareil (par ex. Windows, Android, iOS, Macintosh). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `playlist_starts` | INTEGER | Nombre de fois où des spectateurs ont lancé la lecture d'une playlist. |
| `playlist_saves_added` | INTEGER | Nombre de fois où des utilisateurs ont enregistré une playlist (valeur absolue). |
| `playlist_saves_removed` | INTEGER | Nombre de fois où des utilisateurs ont retiré une playlist de leurs listes enregistrées (valeur absolue). |

</details>

### Content Owner Playlist - Playback Locations (content_owner_playlist_playback_location_a2)

Table de reporting YouTube Analytics - Content Owner Playlist - Playback Locations. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Playlist - Playback Locations.

Table: `content_owner_playlist_playback_location_a2`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `playlist_id` (clé) | STRING | ID de la playlist YouTube, correspondant à l'id d'une ressource playlist dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `live_or_on_demand` | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `playback_location_type` (clé) | STRING | Type de page ou d'application où l'activité a eu lieu (par exemple page de lecture, lecteur intégré, page de chaîne, résultats de recherche, flux Shorts). |
| `playback_location_detail` (clé) | STRING | URL ou application où la lecture a eu lieu. Renseigné uniquement pour une lecture dans un lecteur intégré, vide sinon. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `playlist_starts` | INTEGER | Nombre de fois où des spectateurs ont lancé la lecture d'une playlist. |
| `playlist_saves_added` | INTEGER | Nombre de fois où des utilisateurs ont enregistré une playlist (valeur absolue). |
| `playlist_saves_removed` | INTEGER | Nombre de fois où des utilisateurs ont retiré une playlist de leurs listes enregistrées (valeur absolue). |

</details>

### Content Owner Playlist - Traffic Sources (content_owner_playlist_traffic_source_a2)

Table de reporting YouTube Analytics - Content Owner Playlist - Traffic Sources. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Playlist - Traffic Sources.

Table: `content_owner_playlist_traffic_source_a2`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `playlist_id` (clé) | STRING | ID de la playlist YouTube, correspondant à l'id d'une ressource playlist dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `live_or_on_demand` | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `traffic_source_type` (clé) | STRING | Manière dont les spectateurs ont accédé au contenu (par ex. accès direct, recherche YouTube, vidéos suggérées, sites externes, playlists, écrans de fin). |
| `traffic_source_detail` (clé) | STRING | Détail supplémentaire pour certains types de sources de trafic, ex. format d'annonce, fonctionnalité YouTube, chaîne ou ID de vidéo référent, terme de recherche ou page externe. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `playlist_starts` | INTEGER | Nombre de fois où des spectateurs ont lancé la lecture d'une playlist. |
| `playlist_saves_added` | INTEGER | Nombre de fois où des utilisateurs ont enregistré une playlist (valeur absolue). |
| `playlist_saves_removed` | INTEGER | Nombre de fois où des utilisateurs ont retiré une playlist de leurs listes enregistrées (valeur absolue). |

</details>

### Content Owner Playlist - User Activity (content_owner_playlist_basic_a2)

Table de reporting YouTube Analytics - Content Owner Playlist - User Activity. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Playlist - User Activity.

Table: `content_owner_playlist_basic_a2`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `playlist_id` (clé) | STRING | ID de la playlist YouTube, correspondant à l'id d'une ressource playlist dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `live_or_on_demand` | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `playlist_starts` | INTEGER | Nombre de fois où des spectateurs ont lancé la lecture d'une playlist. |
| `playlist_saves_added` | INTEGER | Nombre de fois où des utilisateurs ont enregistré une playlist (valeur absolue). |
| `playlist_saves_removed` | INTEGER | Nombre de fois où des utilisateurs ont retiré une playlist de leurs listes enregistrées (valeur absolue). |

</details>

### Content Owner Playlist - User Activity by Province (content_owner_playlist_province_a2)

Table de reporting YouTube Analytics - Content Owner Playlist - User Activity by Province. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Playlist - User Activity by Province.

Table: `content_owner_playlist_province_a2`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `playlist_id` (clé) | STRING | ID de la playlist YouTube, correspondant à l'id d'une ressource playlist dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `live_or_on_demand` | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `province_code` (clé) | STRING | État américain ou D.C. associé aux métriques de la ligne, en code ISO 3166-2 (par exemple US-MI). US-ZZ signifie que l'État n'a pas pu être identifié. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `playlist_starts` | INTEGER | Nombre de fois où des spectateurs ont lancé la lecture d'une playlist. |
| `playlist_saves_added` | INTEGER | Nombre de fois où des utilisateurs ont enregistré une playlist (valeur absolue). |
| `playlist_saves_removed` | INTEGER | Nombre de fois où des utilisateurs ont retiré une playlist de leurs listes enregistrées (valeur absolue). |

</details>

### Content Owner Reach - Basic (content_owner_reach_basic_a1)

Table de reporting YouTube Analytics - Content Owner Reach - Basic. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Reach - Basic.

Table: `content_owner_reach_basic_a1`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `video_thumbnail_impressions` | INTEGER | Nombre d'affichages des miniatures de vidéos (à l'écran plus d'une seconde et visibles à au moins 50 %). |
| `video_thumbnail_impressions_ctr` | FLOAT | Clics sur la miniature divisés par les impressions de la miniature, en pourcentage. |

</details>

### Content Owner Reach - Combined (content_owner_reach_combined_a1)

Table de reporting YouTube Analytics - Content Owner Reach - Combined. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Reach - Combined.

Table: `content_owner_reach_combined_a1`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `traffic_source_type` (clé) | STRING | Manière dont les spectateurs ont accédé au contenu (par ex. accès direct, recherche YouTube, vidéos suggérées, sites externes, playlists, écrans de fin). |
| `traffic_source_detail` (clé) | STRING | Détail supplémentaire pour certains types de sources de trafic, ex. format d'annonce, fonctionnalité YouTube, chaîne ou ID de vidéo référent, terme de recherche ou page externe. |
| `operating_system` (clé) | STRING | Plateforme logicielle de l'appareil (par ex. Windows, Android, iOS, Macintosh). |
| `device_type` (clé) | STRING | Format physique de l'appareil (par ex. ordinateur, TV, console de jeu, téléphone mobile, tablette). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `video_thumbnail_impressions` | INTEGER | Nombre d'affichages des miniatures de vidéos (à l'écran plus d'une seconde et visibles à au moins 50 %). |
| `video_thumbnail_impressions_ctr` | FLOAT | Clics sur la miniature divisés par les impressions de la miniature, en pourcentage. |

</details>

### Content Owner Video - Annotations (content_owner_annotations_a1)

Table de reporting YouTube Analytics - Content Owner Video - Annotations. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Video - Annotations.

Table: `content_owner_annotations_a1`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `claimed_status` (clé) | STRING | Indique que la ligne ne contient que des métriques de contenu revendiqué. La seule valeur valide est claimed. |
| `uploader_type` (clé) | STRING | Indique si les métriques portent sur du contenu mis en ligne par le propriétaire du contenu (self) ou par des tiers (thirdParty). |
| `live_or_on_demand` (clé) | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` (clé) | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` (clé) | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `annotation_type` (clé) | STRING | Mode d'affichage de l'annotation (par ex. note, spotlight, titre, bulle, libellé, call-to-action). |
| `annotation_id` (clé) | STRING | ID unique YouTube d'une annotation. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `annotation_click_through_rate` | FLOAT | Clics sur les annotations divisés par les impressions d'annotations cliquables. |
| `annotation_close_rate` | FLOAT | Fermetures d'annotations divisées par le total des impressions d'annotations. |
| `annotation_impressions` | INTEGER | Nombre total d'impressions des annotations. |
| `annotation_clickable_impressions` | INTEGER | Nombre d'impressions d'annotations cliquables. |
| `annotation_closable_impressions` | INTEGER | Nombre d'impressions d'annotations pouvant être fermées. |
| `annotation_clicks` | INTEGER | Nombre d'annotations cliquées. |
| `annotation_closes` | INTEGER | Nombre d'annotations fermées. |

</details>

### Content Owner Video - Cards (content_owner_cards_a1)

Table de reporting YouTube Analytics - Content Owner Video - Cards. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Video - Cards.

Table: `content_owner_cards_a1`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `claimed_status` (clé) | STRING | Indique que la ligne ne contient que des métriques de contenu revendiqué. La seule valeur valide est claimed. |
| `uploader_type` (clé) | STRING | Indique si les métriques portent sur du contenu mis en ligne par le propriétaire du contenu (self) ou par des tiers (thirdParty). |
| `live_or_on_demand` (clé) | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` (clé) | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` (clé) | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `card_type` (clé) | STRING | Type de fiche affichée (par exemple lien, vidéo, playlist, chaîne). |
| `card_id` (clé) | STRING | ID unique YouTube d'une fiche. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `card_click_rate` | FLOAT | Clics sur les fiches divisés par les impressions de fiches. |
| `card_teaser_click_rate` | FLOAT | Clics sur les teasers de fiches divisés par les impressions de teasers de fiches. |
| `card_impressions` | INTEGER | Nombre d'affichages des fiches. Une impression par fiche à l'ouverture du panneau des fiches. |
| `card_teaser_impressions` | INTEGER | Nombre d'affichages des teasers de fiches. Une vue peut produire plusieurs impressions. |
| `card_clicks` | INTEGER | Nombre de clics sur les fiches. |
| `card_teaser_clicks` | INTEGER | Nombre de clics sur les teasers de fiches. Les clics sur l'icône sont comptés pour le dernier teaser affiché. |

</details>

### Content Owner Video - Combined (content_owner_combined_a3)

Table de reporting YouTube Analytics - Content Owner Video - Combined. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Video - Combined.

Table: `content_owner_combined_a3`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `claimed_status` | STRING | Indique que la ligne ne contient que des métriques de contenu revendiqué. La seule valeur valide est claimed. |
| `uploader_type` | STRING | Indique si les métriques portent sur du contenu mis en ligne par le propriétaire du contenu (self) ou par des tiers (thirdParty). |
| `live_or_on_demand` | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `playback_location_type` (clé) | STRING | Type de page ou d'application où l'activité a eu lieu (par exemple page de lecture, lecteur intégré, page de chaîne, résultats de recherche, flux Shorts). |
| `traffic_source_type` (clé) | STRING | Manière dont les spectateurs ont accédé au contenu (par ex. accès direct, recherche YouTube, vidéos suggérées, sites externes, playlists, écrans de fin). |
| `device_type` (clé) | STRING | Format physique de l'appareil (par ex. ordinateur, TV, console de jeu, téléphone mobile, tablette). |
| `operating_system` (clé) | STRING | Plateforme logicielle de l'appareil (par ex. Windows, Android, iOS, Macintosh). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `average_view_duration_percentage` | FLOAT | Pourcentage moyen de la vidéo regardé par lecture. |
| `red_views` | INTEGER | Nombre de vues par des membres YouTube Premium. |
| `red_watch_time_minutes` | FLOAT | Minutes de visionnage des membres YouTube Premium. |

</details>

### Content Owner Video - Content Sharing by Platform (content_owner_sharing_service_a1)

Table de reporting YouTube Analytics - Content Owner Video - Content Sharing by Platform. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Video - Content Sharing by Platform.

Table: `content_owner_sharing_service_a1`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `claimed_status` | STRING | Indique que la ligne ne contient que des métriques de contenu revendiqué. La seule valeur valide est claimed. |
| `uploader_type` | STRING | Indique si les métriques portent sur du contenu mis en ligne par le propriétaire du contenu (self) ou par des tiers (thirdParty). |
| `live_or_on_demand` | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `sharing_service` (clé) | STRING | Service utilisé pour partager la vidéo via le bouton Partager ou le lecteur de YouTube (code numérique du service). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `shares` | INTEGER | Nombre de fois où des utilisateurs ont partagé la vidéo avec le bouton Partager. |

</details>

### Content Owner Video - Device Type and OS (content_owner_device_os_a3)

Table de reporting YouTube Analytics - Content Owner Video - Device Type and OS. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Video - Device Type and OS.

Table: `content_owner_device_os_a3`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `claimed_status` (clé) | STRING | Indique que la ligne ne contient que des métriques de contenu revendiqué. La seule valeur valide est claimed. |
| `uploader_type` (clé) | STRING | Indique si les métriques portent sur du contenu mis en ligne par le propriétaire du contenu (self) ou par des tiers (thirdParty). |
| `live_or_on_demand` | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `device_type` (clé) | STRING | Format physique de l'appareil (par ex. ordinateur, TV, console de jeu, téléphone mobile, tablette). |
| `operating_system` (clé) | STRING | Plateforme logicielle de l'appareil (par ex. Windows, Android, iOS, Macintosh). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `average_view_duration_percentage` | FLOAT | Pourcentage moyen de la vidéo regardé par lecture. |
| `red_views` | INTEGER | Nombre de vues par des membres YouTube Premium. |
| `red_watch_time_minutes` | FLOAT | Minutes de visionnage des membres YouTube Premium. |

</details>

### Content Owner Video - End Screens (content_owner_end_screens_a1)

Table de reporting YouTube Analytics - Content Owner Video - End Screens. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Video - End Screens.

Table: `content_owner_end_screens_a1`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `claimed_status` (clé) | STRING | Indique que la ligne ne contient que des métriques de contenu revendiqué. La seule valeur valide est claimed. |
| `uploader_type` (clé) | STRING | Indique si les métriques portent sur du contenu mis en ligne par le propriétaire du contenu (self) ou par des tiers (thirdParty). |
| `live_or_on_demand` (clé) | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` (clé) | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` (clé) | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `end_screen_element_type` (clé) | STRING | Type d'élément d'écran de fin affiché (par exemple vidéo, playlist, site web, chaîne, abonnement). |
| `end_screen_element_id` (clé) | STRING | ID unique YouTube d'un élément d'écran de fin. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `end_screen_element_clicks` | INTEGER | Nombre de clics sur les éléments de l'écran de fin. |
| `end_screen_element_impressions` | INTEGER | Nombre d'affichages des éléments de l'écran de fin. |
| `end_screen_element_click_rate` | FLOAT | Clics sur les éléments d'écran de fin divisés par les impressions des éléments d'écran de fin. |

</details>

### Content Owner Video - Playback Locations (content_owner_playback_location_a3)

Table de reporting YouTube Analytics - Content Owner Video - Playback Locations. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Video - Playback Locations.

Table: `content_owner_playback_location_a3`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `claimed_status` (clé) | STRING | Indique que la ligne ne contient que des métriques de contenu revendiqué. La seule valeur valide est claimed. |
| `uploader_type` (clé) | STRING | Indique si les métriques portent sur du contenu mis en ligne par le propriétaire du contenu (self) ou par des tiers (thirdParty). |
| `live_or_on_demand` | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `playback_location_type` (clé) | STRING | Type de page ou d'application où l'activité a eu lieu (par exemple page de lecture, lecteur intégré, page de chaîne, résultats de recherche, flux Shorts). |
| `playback_location_detail` (clé) | STRING | URL ou application où la lecture a eu lieu. Renseigné uniquement pour une lecture dans un lecteur intégré, vide sinon. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `average_view_duration_percentage` | FLOAT | Pourcentage moyen de la vidéo regardé par lecture. |
| `red_views` | INTEGER | Nombre de vues par des membres YouTube Premium. |
| `red_watch_time_minutes` | FLOAT | Minutes de visionnage des membres YouTube Premium. |

</details>

### Content Owner Video - Subtitles (content_owner_subtitles_a3)

Table de reporting YouTube Analytics - Content Owner Video - Subtitles. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Video - Subtitles.

Table: `content_owner_subtitles_a3`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `claimed_status` | STRING | Indique que la ligne ne contient que des métriques de contenu revendiqué. La seule valeur valide est claimed. |
| `uploader_type` | STRING | Indique si les métriques portent sur du contenu mis en ligne par le propriétaire du contenu (self) ou par des tiers (thirdParty). |
| `live_or_on_demand` | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `subtitle_language` (clé) | STRING | Langue des sous-titres activée pendant la plus grande partie d'une vue. |
| `subtitle_language_autotranslated` (clé) | STRING | Langue des sous-titres traduits automatiquement activée pendant la plus grande partie d'une vue. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `average_view_duration_percentage` | FLOAT | Pourcentage moyen de la vidéo regardé par lecture. |
| `red_views` | INTEGER | Nombre de vues par des membres YouTube Premium. |
| `red_watch_time_minutes` | FLOAT | Minutes de visionnage des membres YouTube Premium. |

</details>

### Content Owner Video - Traffic Sources (content_owner_traffic_source_a3)

Table de reporting YouTube Analytics - Content Owner Video - Traffic Sources. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Video - Traffic Sources.

Table: `content_owner_traffic_source_a3`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `claimed_status` (clé) | STRING | Indique que la ligne ne contient que des métriques de contenu revendiqué. La seule valeur valide est claimed. |
| `uploader_type` (clé) | STRING | Indique si les métriques portent sur du contenu mis en ligne par le propriétaire du contenu (self) ou par des tiers (thirdParty). |
| `live_or_on_demand` | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `traffic_source_type` (clé) | STRING | Manière dont les spectateurs ont accédé au contenu (par ex. accès direct, recherche YouTube, vidéos suggérées, sites externes, playlists, écrans de fin). |
| `traffic_source_detail` (clé) | STRING | Détail supplémentaire pour certains types de sources de trafic, ex. format d'annonce, fonctionnalité YouTube, chaîne ou ID de vidéo référent, terme de recherche ou page externe. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `average_view_duration_percentage` | FLOAT | Pourcentage moyen de la vidéo regardé par lecture. |
| `red_views` | INTEGER | Nombre de vues par des membres YouTube Premium. |
| `red_watch_time_minutes` | FLOAT | Minutes de visionnage des membres YouTube Premium. |

</details>

### Content Owner Video - User Activity (content_owner_basic_a4)

Table de reporting YouTube Analytics - Content Owner Video - User Activity. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Video - User Activity.

Table: `content_owner_basic_a4`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `claimed_status` (clé) | STRING | Indique que la ligne ne contient que des métriques de contenu revendiqué. La seule valeur valide est claimed. |
| `uploader_type` (clé) | STRING | Indique si les métriques portent sur du contenu mis en ligne par le propriétaire du contenu (self) ou par des tiers (thirdParty). |
| `live_or_on_demand` (clé) | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` (clé) | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` (clé) | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `comments` | INTEGER | Nombre de commentaires d'utilisateurs. |
| `likes` | INTEGER | Nombre d'évaluations positives. |
| `dislikes` | INTEGER | Nombre d'évaluations négatives. |
| `shares` | INTEGER | Nombre de fois où des utilisateurs ont partagé la vidéo avec le bouton Partager. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `average_view_duration_percentage` | FLOAT | Pourcentage moyen de la vidéo regardé par lecture. |
| `subscribers_gained` | INTEGER | Nombre d'abonnements d'utilisateurs à la chaîne. |
| `subscribers_lost` | INTEGER | Nombre de désabonnements d'utilisateurs de la chaîne. |
| `videos_added_to_playlists` | INTEGER | Nombre d'ajouts de vidéos à une playlist, y compris À regarder plus tard (valeur absolue). |
| `videos_removed_from_playlists` | INTEGER | Nombre de retraits de vidéos d'une playlist, y compris À regarder plus tard (valeur absolue). |
| `red_views` | INTEGER | Nombre de vues par des membres YouTube Premium. |
| `red_watch_time_minutes` | FLOAT | Minutes de visionnage des membres YouTube Premium. |

</details>

### Content Owner Video - User Activity by Province (content_owner_province_a3)

Table de reporting YouTube Analytics - Content Owner Video - User Activity by Province. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Video - User Activity by Province.

Table: `content_owner_province_a3`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `claimed_status` (clé) | STRING | Indique que la ligne ne contient que des métriques de contenu revendiqué. La seule valeur valide est claimed. |
| `uploader_type` (clé) | STRING | Indique si les métriques portent sur du contenu mis en ligne par le propriétaire du contenu (self) ou par des tiers (thirdParty). |
| `live_or_on_demand` (clé) | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` (clé) | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` (clé) | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `province_code` (clé) | STRING | État américain ou D.C. associé aux métriques de la ligne, en code ISO 3166-2 (par exemple US-MI). US-ZZ signifie que l'État n'a pas pu être identifié. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Nombre de vues au-delà de la première image, ou pour lesquelles un utilisateur a cliqué ou appuyé pour lancer la lecture. |
| `views` | INTEGER | Nombre de vues de la vidéo. Dans les rapports de playlist, compte les vues dans le contexte de la playlist. |
| `comments` | INTEGER | Nombre de commentaires d'utilisateurs. |
| `likes` | INTEGER | Nombre d'évaluations positives. |
| `dislikes` | INTEGER | Nombre d'évaluations négatives. |
| `shares` | INTEGER | Nombre de fois où des utilisateurs ont partagé la vidéo avec le bouton Partager. |
| `watch_time_minutes` | FLOAT | Minutes de visionnage des utilisateurs. |
| `average_view_duration_seconds` | FLOAT | Durée moyenne des lectures de vidéo, en secondes. |
| `average_view_duration_percentage` | FLOAT | Pourcentage moyen de la vidéo regardé par lecture. |
| `subscribers_gained` | INTEGER | Nombre d'abonnements d'utilisateurs à la chaîne. |
| `subscribers_lost` | INTEGER | Nombre de désabonnements d'utilisateurs de la chaîne. |
| `videos_added_to_playlists` | INTEGER | Nombre d'ajouts de vidéos à une playlist, y compris À regarder plus tard (valeur absolue). |
| `videos_removed_from_playlists` | INTEGER | Nombre de retraits de vidéos d'une playlist, y compris À regarder plus tard (valeur absolue). |
| `red_views` | INTEGER | Nombre de vues par des membres YouTube Premium. |
| `red_watch_time_minutes` | FLOAT | Minutes de visionnage des membres YouTube Premium. |

</details>

### Content Owner Video - Viewer Demographics (content_owner_demographics_a1)

Table de reporting YouTube Analytics - Content Owner Video - Viewer Demographics. Nécessite un Content Owner (renseigner content_owner_id) ; en mode Channel (content_owner_id vide), cette table n'est pas synchronisée. Rapport YouTube Analytics : Content Owner Video - Viewer Demographics.

Table: `content_owner_demographics_a1`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des métriques de la ligne, de 00 h 00 à 23 h 59, heure du Pacifique. |
| `channel_id` (clé) | STRING | ID de la chaîne YouTube, correspondant à l'id d'une ressource channel dans la YouTube Data API. |
| `video_id` (clé) | STRING | ID de la vidéo YouTube, correspondant à l'id d'une ressource video dans la YouTube Data API. |
| `claimed_status` (clé) | STRING | Indique que la ligne ne contient que des métriques de contenu revendiqué. La seule valeur valide est claimed. |
| `uploader_type` (clé) | STRING | Indique si les métriques portent sur du contenu mis en ligne par le propriétaire du contenu (self) ou par des tiers (thirdParty). |
| `live_or_on_demand` | STRING | Indique si les vues ont eu lieu pendant une diffusion en direct (live) ou non (onDemand). |
| `subscribed_status` | STRING | Indique si le spectateur était abonné à la chaîne au moment de l'activité (subscribed ou unsubscribed). |
| `country_code` | STRING | Pays lié aux métriques de la ligne, en code ISO 3166-1 à deux lettres. ZZ signifie que le pays n'a pas pu être identifié. |
| `age_group` (clé) | STRING | Tranche d'âge des spectateurs connectés (AGE_13_17, AGE_18_24, AGE_25_34, AGE_35_44, AGE_45_54, AGE_55_64, AGE_65_). |
| `gender` (clé) | STRING | Genre des spectateurs connectés : FEMALE, MALE ou GENDER_OTHER. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `views_percentage` | FLOAT | Pourcentage de spectateurs connectés pendant le visionnage. |

</details>

<!-- End of the pre-built reports -->

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne |
| **Heure de synchronisation** | 3 h 00 | - |
| **Fenêtre de rattrapage** | 7 jours | 3, 7, 14, 30 jours |
| **Chargement de l'historique** | Jusqu'à 2 ans | 3, 6, 12, 24 mois ou dates personnalisées |

{% hint style="info" %}
Les données de la YouTube Reporting API sont généralement disponibles avec un délai de 2 à 3 jours. La fenêtre de rattrapage garantit que les jours récents sont complétés à chaque synchronisation.
{% endhint %}

***

## Notes

* **Reporting API et Data API** : les tables analytiques (`channel_basic_a3`, `playlist_basic_a2`, etc.) proviennent de la YouTube Reporting API et contiennent des métriques agrégées par jour. Les tables de métadonnées (`channel`, `video`, `playlist`) proviennent de la YouTube Data API v3 et sont actualisées chaque jour.
* **Mode Content Owner** : si vous avez accès à un Content Owner YouTube (MCN), vous pouvez aussi synchroniser les variantes de rapports `content_owner_*`, qui agrègent les données de toutes les chaînes gérées.
* **Délai des données** : les rapports de la YouTube Reporting API sont généralement finalisés 2 à 3 jours après la date du rapport.
* **Limites de quota** : la YouTube Data API v3 a un quota quotidien de 10 000 unités par projet. Les grandes chaînes comptant de nombreuses vidéos peuvent approcher cette limite.

<details>

<summary>Besoin d'aide ?</summary>

Pour toute aide supplémentaire, consultez notre documentation complète sur [www.quanti.io/learn/fr](https://www.quanti.io/learn/fr)

</details>
