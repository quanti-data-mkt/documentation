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

## Rapports disponibles

Le nom de chaque table de la Reporting API est le `reportTypeId` de YouTube (par exemple `channel_basic_a3`). Le suffixe `_aN` est la version du rapport côté YouTube. Les colonnes de **clé primaire** identifient ensemble une ligne unique.

### Mode chaîne : vidéo

#### channel\_annotations\_a1

Channel Video - Annotations. Référence officielle : [documentation YouTube](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Jour du rapport |
| `channel_id` | STRING | Identifiant de la chaîne YouTube |
| `video_id` | STRING | Identifiant de la vidéo YouTube |
| `annotation_type` | STRING | Type d'annotation |
| `annotation_id` | STRING | Identifiant de l'annotation |

**Métriques**

| Colonne | Type | Description |
|---|---|---|
| `annotation_impressions` | INTEGER | Impressions des annotations |
| `annotation_clickable_impressions` | INTEGER | Impressions des annotations cliquables |
| `annotation_clicks` | INTEGER | Clics sur les annotations |
| `annotation_click_through_rate` | FLOAT | Taux de clics |
| `annotation_closable_impressions` | INTEGER | Impressions des annotations pouvant être fermées |
| `annotation_closes` | INTEGER | Fermetures d'annotations |
| `annotation_close_rate` | FLOAT | Taux de fermeture |

***

#### channel\_basic\_a3

Channel Video - Basic. Référence officielle : [documentation YouTube](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Jour du rapport |
| `channel_id` | STRING | Identifiant de la chaîne YouTube |
| `video_id` | STRING | Identifiant de la vidéo YouTube |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND` ou `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` ou `UNSUBSCRIBED` |
| `country_code` | STRING | Code pays ISO 3166-1 alpha-2 |

**Métriques**

| Colonne | Type | Description |
|---|---|---|
| `views` | INTEGER | Vues de vidéos |
| `comments` | INTEGER | Commentaires |
| `likes` | INTEGER | Mentions « J'aime » |
| `dislikes` | INTEGER | Mentions « Je n'aime pas » |
| `videos_added_to_playlists` | INTEGER | Nombre de fois où la vidéo a été ajoutée à une playlist |
| `videos_removed_from_playlists` | INTEGER | Nombre de fois où la vidéo a été retirée d'une playlist |
| `shares` | INTEGER | Partages |
| `estimated_minutes_watched` | FLOAT | Minutes de visionnage estimées |
| `average_view_duration` | FLOAT | Durée moyenne de visionnage en secondes |
| `average_view_percentage` | FLOAT | Pourcentage moyen de la vidéo visionné |
| `annotation_impressions` | INTEGER | Impressions des annotations |
| `annotation_clickable_impressions` | INTEGER | Impressions des annotations cliquables |
| `annotation_clicks` | INTEGER | Clics sur les annotations |
| `annotation_click_through_rate` | FLOAT | Taux de clics des annotations |
| `annotation_closable_impressions` | INTEGER | Impressions des annotations pouvant être fermées |
| `annotation_closes` | INTEGER | Fermetures d'annotations |
| `annotation_close_rate` | FLOAT | Taux de fermeture des annotations |
| `card_impressions` | INTEGER | Impressions des fiches |
| `card_clicks` | INTEGER | Clics sur les fiches |
| `card_click_rate` | FLOAT | Taux de clics des fiches |
| `card_teaser_impressions` | INTEGER | Impressions des teasers de fiche |
| `card_teaser_clicks` | INTEGER | Clics sur les teasers de fiche |
| `card_teaser_click_rate` | FLOAT | Taux de clics des teasers de fiche |
| `subscribers_gained` | INTEGER | Abonnés gagnés |
| `subscribers_lost` | INTEGER | Abonnés perdus |

***

#### channel\_cards\_a1

Channel Video - Cards. Référence officielle : [documentation YouTube](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Jour du rapport |
| `channel_id` | STRING | Identifiant de la chaîne YouTube |
| `video_id` | STRING | Identifiant de la vidéo YouTube |
| `card_type` | STRING | Type de fiche |
| `card_id` | STRING | Identifiant de la fiche |

**Métriques**

| Colonne | Type | Description |
|---|---|---|
| `card_impressions` | INTEGER | Impressions des fiches |
| `card_clicks` | INTEGER | Clics sur les fiches |
| `card_click_rate` | FLOAT | Taux de clics des fiches |
| `card_teaser_impressions` | INTEGER | Impressions des teasers de fiche |
| `card_teaser_clicks` | INTEGER | Clics sur les teasers de fiche |
| `card_teaser_click_rate` | FLOAT | Taux de clics des teasers de fiche |

***

#### channel\_combined\_a3

Channel Video - Combined. Référence officielle : [documentation YouTube](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Jour du rapport |
| `channel_id` | STRING | Identifiant de la chaîne YouTube |
| `video_id` | STRING | Identifiant de la vidéo YouTube |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND` ou `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` ou `UNSUBSCRIBED` |
| `country_code` | STRING | Code pays ISO 3166-1 alpha-2 |
| `traffic_source_type` | STRING | Type de source de trafic |
| `traffic_source_detail` | STRING | Détail de la source de trafic |
| `device_type` | STRING | Type d'appareil |
| `operating_system` | STRING | Système d'exploitation |
| `sharing_service` | STRING | Service de partage |
| `playback_location_type` | STRING | Type de contexte de lecture |
| `playback_location_detail` | STRING | Détail du contexte de lecture |

**Métriques**

| Colonne | Type | Description |
|---|---|---|
| `views` | INTEGER | Vues de vidéos |
| `estimated_minutes_watched` | FLOAT | Minutes de visionnage estimées |
| `average_view_duration` | FLOAT | Durée moyenne de visionnage en secondes |
| `average_view_percentage` | FLOAT | Pourcentage moyen de la vidéo visionné |
| `comments` | INTEGER | Commentaires |
| `likes` | INTEGER | Mentions « J'aime » |
| `dislikes` | INTEGER | Mentions « Je n'aime pas » |
| `shares` | INTEGER | Partages |
| `subscribers_gained` | INTEGER | Abonnés gagnés |
| `subscribers_lost` | INTEGER | Abonnés perdus |

***

#### channel\_demographics\_a1

Channel Video - Demographics. Référence officielle : [documentation YouTube](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Jour du rapport |
| `channel_id` | STRING | Identifiant de la chaîne YouTube |
| `video_id` | STRING | Identifiant de la vidéo YouTube |
| `age_group` | STRING | Tranche d'âge (par exemple `age13-17`) |
| `gender` | STRING | `MALE`, `FEMALE` ou `USER_SPECIFIED` |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND` ou `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` ou `UNSUBSCRIBED` |
| `country_code` | STRING | Code pays ISO 3166-1 alpha-2 |

**Métriques**

| Colonne | Type | Description |
|---|---|---|
| `views_percentage` | FLOAT | Pourcentage des vues provenant de ce segment démographique |

***

#### channel\_device\_os\_a3

Channel Video - Device & OS. Référence officielle : [documentation YouTube](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Jour du rapport |
| `channel_id` | STRING | Identifiant de la chaîne YouTube |
| `video_id` | STRING | Identifiant de la vidéo YouTube |
| `device_type` | STRING | Type d'appareil (par exemple `MOBILE`, `DESKTOP`, `TABLET`) |
| `operating_system` | STRING | Système d'exploitation |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND` ou `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` ou `UNSUBSCRIBED` |
| `country_code` | STRING | Code pays ISO 3166-1 alpha-2 |

**Métriques**

| Colonne | Type | Description |
|---|---|---|
| `views` | INTEGER | Vues de vidéos |
| `estimated_minutes_watched` | FLOAT | Minutes de visionnage estimées |

***

#### channel\_end\_screens\_a1

Channel Video - End Screens. Référence officielle : [documentation YouTube](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Jour du rapport |
| `channel_id` | STRING | Identifiant de la chaîne YouTube |
| `video_id` | STRING | Identifiant de la vidéo YouTube |
| `end_screen_element_type` | STRING | Type d'élément d'écran de fin |
| `end_screen_element_id` | STRING | Identifiant de l'élément d'écran de fin |

**Métriques**

| Colonne | Type | Description |
|---|---|---|
| `end_screen_element_impressions` | INTEGER | Impressions des éléments d'écran de fin |
| `end_screen_element_clicks` | INTEGER | Clics sur les éléments d'écran de fin |
| `end_screen_element_click_rate` | FLOAT | Taux de clics des éléments d'écran de fin |

***

#### channel\_playback\_location\_a3

Channel Video - Playback Location. Référence officielle : [documentation YouTube](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Jour du rapport |
| `channel_id` | STRING | Identifiant de la chaîne YouTube |
| `video_id` | STRING | Identifiant de la vidéo YouTube |
| `playback_location_type` | STRING | Type de contexte de lecture |
| `playback_location_detail` | STRING | Détail du contexte de lecture (URL ou application) |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND` ou `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` ou `UNSUBSCRIBED` |
| `country_code` | STRING | Code pays ISO 3166-1 alpha-2 |

**Métriques**

| Colonne | Type | Description |
|---|---|---|
| `views` | INTEGER | Vues de vidéos |
| `estimated_minutes_watched` | FLOAT | Minutes de visionnage estimées |

***

#### channel\_province\_a3

Channel Video - Province (US states). Référence officielle : [documentation YouTube](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Jour du rapport |
| `channel_id` | STRING | Identifiant de la chaîne YouTube |
| `video_id` | STRING | Identifiant de la vidéo YouTube |
| `province` | STRING | Code de l'État américain (par exemple `US-CA`) |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND` ou `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` ou `UNSUBSCRIBED` |

**Métriques**

| Colonne | Type | Description |
|---|---|---|
| `views` | INTEGER | Vues de vidéos |
| `estimated_minutes_watched` | FLOAT | Minutes de visionnage estimées |
| `average_view_duration` | FLOAT | Durée moyenne de visionnage en secondes |
| `average_view_percentage` | FLOAT | Pourcentage moyen de la vidéo visionné |

***

#### channel\_reach\_basic\_a1

Channel Video - Reach. Référence officielle : [documentation YouTube](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Jour du rapport |
| `channel_id` | STRING | Identifiant de la chaîne YouTube |
| `video_id` | STRING | Identifiant de la vidéo YouTube |

**Métriques**

| Colonne | Type | Description |
|---|---|---|
| `video_thumbnail_impressions` | INTEGER | Impressions de la miniature |
| `video_thumbnail_impressions_ctr` | FLOAT | Taux de clics de la miniature |
| `views` | INTEGER | Vues de vidéos |
| `unique_viewers` | INTEGER | Spectateurs uniques |

***

#### channel\_reach\_combined\_a1

Channel Video - Reach Combined. Référence officielle : [documentation YouTube](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Jour du rapport |
| `channel_id` | STRING | Identifiant de la chaîne YouTube |
| `video_id` | STRING | Identifiant de la vidéo YouTube |
| `traffic_source_type` | STRING | Type de source de trafic |
| `traffic_source_detail` | STRING | Détail de la source de trafic |

**Métriques**

| Colonne | Type | Description |
|---|---|---|
| `video_thumbnail_impressions` | INTEGER | Impressions de la miniature |
| `video_thumbnail_impressions_ctr` | FLOAT | Taux de clics de la miniature |
| `views` | INTEGER | Vues de vidéos |
| `unique_viewers` | INTEGER | Spectateurs uniques |

***

#### channel\_sharing\_service\_a1

Channel Video - Sharing Service. Référence officielle : [documentation YouTube](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Jour du rapport |
| `channel_id` | STRING | Identifiant de la chaîne YouTube |
| `video_id` | STRING | Identifiant de la vidéo YouTube |
| `sharing_service` | STRING | Plateforme de partage (par exemple `WHATSAPP`, `TWITTER`) |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND` ou `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` ou `UNSUBSCRIBED` |
| `country_code` | STRING | Code pays ISO 3166-1 alpha-2 |

**Métriques**

| Colonne | Type | Description |
|---|---|---|
| `shares` | INTEGER | Partages via ce service |

***

#### channel\_subtitles\_a3

Channel Video - Subtitles. Référence officielle : [documentation YouTube](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Jour du rapport |
| `channel_id` | STRING | Identifiant de la chaîne YouTube |
| `video_id` | STRING | Identifiant de la vidéo YouTube |
| `subtitle_language` | STRING | Code de langue des sous-titres |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND` ou `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` ou `UNSUBSCRIBED` |
| `country_code` | STRING | Code pays ISO 3166-1 alpha-2 |

**Métriques**

| Colonne | Type | Description |
|---|---|---|
| `views` | INTEGER | Vues de vidéos avec sous-titres |
| `estimated_minutes_watched` | FLOAT | Minutes de visionnage estimées avec sous-titres |

***

#### channel\_traffic\_source\_a3

Channel Video - Traffic Source. Référence officielle : [documentation YouTube](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Jour du rapport |
| `channel_id` | STRING | Identifiant de la chaîne YouTube |
| `video_id` | STRING | Identifiant de la vidéo YouTube |
| `traffic_source_type` | STRING | Type de source de trafic |
| `traffic_source_detail` | STRING | Détail de la source de trafic (terme de recherche, URL, etc.) |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND` ou `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` ou `UNSUBSCRIBED` |
| `country_code` | STRING | Code pays ISO 3166-1 alpha-2 |

**Métriques**

| Colonne | Type | Description |
|---|---|---|
| `views` | INTEGER | Vues de vidéos |
| `estimated_minutes_watched` | FLOAT | Minutes de visionnage estimées |

***

### Mode chaîne : rétention de l'audience

#### audience\_retention

Channel Video - Audience Retention. Référence officielle : [documentation YouTube](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Jour du rapport |
| `video_id` | STRING | Identifiant de la vidéo YouTube |
| `elapsed_video_time_ratio` | FLOAT | Position dans la vidéo (0.0 = début, 1.0 = fin) |

**Métriques**

| Colonne | Type | Description |
|---|---|---|
| `audience_watch_ratio` | FLOAT | Proportion de spectateurs encore en train de regarder à ce moment de la vidéo |
| `relative_retention_performance` | FLOAT | Rétention comparée à celle de vidéos similaires |

***

### Mode chaîne : playlist

#### playlist\_basic\_a2

Channel Playlist - Basic. Référence officielle : [documentation YouTube](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Jour du rapport |
| `channel_id` | STRING | Identifiant de la chaîne YouTube |
| `playlist_id` | STRING | Identifiant de la playlist YouTube |
| `video_id` | STRING | Identifiant de la vidéo YouTube |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND` ou `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` ou `UNSUBSCRIBED` |
| `country_code` | STRING | Code pays ISO 3166-1 alpha-2 |

**Métriques**

| Colonne | Type | Description |
|---|---|---|
| `views` | INTEGER | Vues de vidéos dans le contexte de la playlist |
| `playlist_starts` | INTEGER | Nombre de démarrages de la playlist |
| `estimated_minutes_watched` | FLOAT | Minutes de visionnage estimées |
| `average_time_in_playlist` | FLOAT | Temps moyen passé dans la playlist |
| `average_view_duration` | FLOAT | Durée moyenne de visionnage en secondes |
| `average_view_percentage` | FLOAT | Pourcentage moyen de la vidéo visionné |

***

#### playlist\_combined\_a2

Channel Playlist - Combined. Référence officielle : [documentation YouTube](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Jour du rapport |
| `channel_id` | STRING | Identifiant de la chaîne YouTube |
| `playlist_id` | STRING | Identifiant de la playlist YouTube |
| `video_id` | STRING | Identifiant de la vidéo YouTube |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND` ou `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` ou `UNSUBSCRIBED` |
| `country_code` | STRING | Code pays ISO 3166-1 alpha-2 |
| `traffic_source_type` | STRING | Type de source de trafic |
| `traffic_source_detail` | STRING | Détail de la source de trafic |
| `device_type` | STRING | Type d'appareil |
| `operating_system` | STRING | Système d'exploitation |

**Métriques**

| Colonne | Type | Description |
|---|---|---|
| `views` | INTEGER | Vues de vidéos dans le contexte de la playlist |
| `playlist_starts` | INTEGER | Nombre de démarrages de la playlist |
| `estimated_minutes_watched` | FLOAT | Minutes de visionnage estimées |
| `average_time_in_playlist` | FLOAT | Temps moyen passé dans la playlist |

***

#### playlist\_device\_os\_a2

Channel Playlist - Device & OS. Référence officielle : [documentation YouTube](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Jour du rapport |
| `channel_id` | STRING | Identifiant de la chaîne YouTube |
| `playlist_id` | STRING | Identifiant de la playlist YouTube |
| `video_id` | STRING | Identifiant de la vidéo YouTube |
| `device_type` | STRING | Type d'appareil |
| `operating_system` | STRING | Système d'exploitation |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND` ou `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` ou `UNSUBSCRIBED` |
| `country_code` | STRING | Code pays ISO 3166-1 alpha-2 |

**Métriques**

| Colonne | Type | Description |
|---|---|---|
| `views` | INTEGER | Vues de vidéos dans le contexte de la playlist |
| `playlist_starts` | INTEGER | Nombre de démarrages de la playlist |
| `estimated_minutes_watched` | FLOAT | Minutes de visionnage estimées |

***

#### playlist\_playback\_location\_a2

Channel Playlist - Playback Location. Référence officielle : [documentation YouTube](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Jour du rapport |
| `channel_id` | STRING | Identifiant de la chaîne YouTube |
| `playlist_id` | STRING | Identifiant de la playlist YouTube |
| `video_id` | STRING | Identifiant de la vidéo YouTube |
| `playback_location_type` | STRING | Type de contexte de lecture |
| `playback_location_detail` | STRING | Détail du contexte de lecture |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND` ou `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` ou `UNSUBSCRIBED` |
| `country_code` | STRING | Code pays ISO 3166-1 alpha-2 |

**Métriques**

| Colonne | Type | Description |
|---|---|---|
| `views` | INTEGER | Vues de vidéos dans le contexte de la playlist |
| `playlist_starts` | INTEGER | Nombre de démarrages de la playlist |
| `estimated_minutes_watched` | FLOAT | Minutes de visionnage estimées |

***

#### playlist\_province\_a2

Channel Playlist - Province (US states). Référence officielle : [documentation YouTube](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Jour du rapport |
| `channel_id` | STRING | Identifiant de la chaîne YouTube |
| `playlist_id` | STRING | Identifiant de la playlist YouTube |
| `video_id` | STRING | Identifiant de la vidéo YouTube |
| `province` | STRING | Code de l'État américain (par exemple `US-CA`) |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND` ou `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` ou `UNSUBSCRIBED` |

**Métriques**

| Colonne | Type | Description |
|---|---|---|
| `views` | INTEGER | Vues de vidéos dans le contexte de la playlist |
| `playlist_starts` | INTEGER | Nombre de démarrages de la playlist |
| `estimated_minutes_watched` | FLOAT | Minutes de visionnage estimées |

***

#### playlist\_traffic\_source\_a2

Channel Playlist - Traffic Source. Référence officielle : [documentation YouTube](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Jour du rapport |
| `channel_id` | STRING | Identifiant de la chaîne YouTube |
| `playlist_id` | STRING | Identifiant de la playlist YouTube |
| `video_id` | STRING | Identifiant de la vidéo YouTube |
| `traffic_source_type` | STRING | Type de source de trafic |
| `traffic_source_detail` | STRING | Détail de la source de trafic |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND` ou `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` ou `UNSUBSCRIBED` |
| `country_code` | STRING | Code pays ISO 3166-1 alpha-2 |

**Métriques**

| Colonne | Type | Description |
|---|---|---|
| `views` | INTEGER | Vues de vidéos dans le contexte de la playlist |
| `playlist_starts` | INTEGER | Nombre de démarrages de la playlist |
| `estimated_minutes_watched` | FLOAT | Minutes de visionnage estimées |

***

### Tables de métadonnées (YouTube Data API v3)

#### channel

Métadonnées de la chaîne YouTube. Actualisées chaque jour.

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant de la chaîne (quantiId) |
| `snippet_title` | STRING | Titre de la chaîne |
| `snippet_description` | STRING | Description de la chaîne |
| `snippet_published_at` | DATETIME | Date de création de la chaîne |
| `snippet_country` | STRING | Code pays |
| `snippet_custom_url` | STRING | Identifiant de l'URL personnalisée de la chaîne |
| `snippet_default_language` | STRING | Langue par défaut |
| `snippet_thumbnails` | STRING | URL des miniatures (JSON) |
| `snippet_localized` | STRING | Titre et description localisés (JSON) |
| `statistics_subscriber_count` | INTEGER | Nombre total d'abonnés |
| `statistics_hidden_subscriber_count` | BOOLEAN | Indique si le nombre d'abonnés est masqué |
| `statistics_video_count` | INTEGER | Nombre total de vidéos publiques |
| `statistics_view_count` | INTEGER | Nombre total de vues depuis la création |
| `status` | STRING | Statut de la chaîne (JSON) |
| `content_details_uploads` | STRING | Identifiant de la playlist des vidéos mises en ligne |
| `content_details_likes` | STRING | Identifiant de la playlist des vidéos « J'aime » |
| `branding_settings` | STRING | Paramètres de branding (JSON) |
| `topic_details` | STRING | Catégories thématiques (JSON) |
| `content_owner_details` | STRING | Informations sur le content owner (JSON) |
| `localizations` | STRING | Table des localisations (JSON) |
| `etag` | STRING | ETag de la ressource |
| `kind` | STRING | Type de ressource (`youtube#channel`) |

***

#### video

Métadonnées des vidéos YouTube. Actualisées chaque jour.

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant de la vidéo (quantiId) |
| `snippet_channel_id` | STRING | Identifiant de la chaîne parente |
| `snippet_title` | STRING | Titre de la vidéo |
| `snippet_description` | STRING | Description de la vidéo |
| `snippet_published_at` | DATETIME | Date de publication de la vidéo |
| `snippet_channel_title` | STRING | Titre de la chaîne |
| `snippet_category_id` | STRING | Identifiant de la catégorie de la vidéo |
| `snippet_tags` | STRING | Tags (tableau JSON) |
| `snippet_thumbnails` | STRING | URL des miniatures (JSON) |
| `snippet_default_language` | STRING | Langue par défaut |
| `snippet_default_audio_language` | STRING | Langue audio par défaut |
| `snippet_localized` | STRING | Titre et description localisés (JSON) |
| `snippet_live_broadcast_content` | STRING | `live`, `upcoming` ou `none` |
| `content_details_duration` | STRING | Durée au format ISO 8601 (par exemple `PT4M13S`) |
| `content_details_dimension` | STRING | `2d` ou `3d` |
| `content_details_definition` | STRING | `hd` ou `sd` |
| `content_details_caption` | STRING | `true` ou `false` |
| `content_details_licensed_content` | BOOLEAN | Indique si le contenu est sous licence |
| `content_details_projection` | STRING | `rectangular` ou `360` |
| `content_details_region_restriction` | STRING | Restriction régionale (JSON) |
| `content_details_has_custom_thumbnail` | BOOLEAN | Indique si une miniature personnalisée est définie |
| `privacy_status` | STRING | `public`, `private` ou `unlisted` |
| `upload_status` | STRING | Statut de la mise en ligne |
| `status_embeddable` | BOOLEAN | Indique si la vidéo peut être intégrée |
| `status_made_for_kids` | BOOLEAN | Indique si la vidéo est conçue pour les enfants |
| `status_self_declared_made_for_kids` | BOOLEAN | Paramètre « conçue pour les enfants » déclaré par le créateur |
| `status_public_stats_viewable` | BOOLEAN | Indique si les statistiques sont visibles publiquement |
| `status_license` | STRING | Type de licence |
| `status_publish_at` | DATETIME | Date de publication programmée (le cas échéant) |
| `status_failure_reason` | STRING | Motif d'échec de la mise en ligne (le cas échéant) |
| `status_rejection_reason` | STRING | Motif de rejet de la mise en ligne (le cas échéant) |
| `statistics_view_count` | INTEGER | Nombre total de vues |
| `statistics_like_count` | INTEGER | Nombre total de mentions « J'aime » |
| `statistics_dislike_count` | INTEGER | Nombre total de mentions « Je n'aime pas » |
| `statistics_favorite_count` | INTEGER | Nombre total de favoris |
| `statistics_comment_count` | INTEGER | Nombre total de commentaires |
| `player_embed_html` | STRING | Extrait HTML d'intégration |
| `player_embed_height` | INTEGER | Hauteur du lecteur intégré |
| `player_embed_width` | INTEGER | Largeur du lecteur intégré |
| `etag` | STRING | ETag de la ressource |
| `kind` | STRING | Type de ressource (`youtube#video`) |

***

#### playlist

Métadonnées des playlists YouTube. Actualisées chaque jour.

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant de la playlist (quantiId) |
| `snippet_channel_id` | STRING | Identifiant de la chaîne parente |
| `snippet_title` | STRING | Titre de la playlist |
| `snippet_description` | STRING | Description de la playlist |
| `snippet_published_at` | DATETIME | Date de création de la playlist |
| `snippet_channel_title` | STRING | Titre de la chaîne |
| `snippet_default_language` | STRING | Langue par défaut |
| `snippet_thumbnails` | STRING | URL des miniatures (JSON) |
| `snippet_localized` | STRING | Titre et description localisés (JSON) |
| `content_details_item_count` | INTEGER | Nombre de vidéos dans la playlist |
| `privacy_status` | STRING | `public`, `private` ou `unlisted` |
| `player_embed_html` | STRING | Extrait HTML d'intégration |
| `localizations` | STRING | Table des localisations (JSON) |
| `etag` | STRING | ETag de la ressource |
| `kind` | STRING | Type de ressource (`youtube#playlist`) |

***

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

Pour toute aide supplémentaire, consultez notre documentation complète sur [https://docs.quanti.io](https://docs.quanti.io/)

</details>
