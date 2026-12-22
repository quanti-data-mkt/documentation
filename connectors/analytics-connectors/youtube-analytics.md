---
description: 'Follow our setup guide to connect YouTube Analytics to QUANTI:'
---

# YouTube Analytics

{% hint style="info" %}
The YouTube Analytics connector syncs the organic performance of your YouTube channels and videos: views, watch time, engagement, audience, traffic sources, reach and playlists. It combines the **YouTube Reporting API** (daily bulk reports) with the **YouTube Data API v3** (video, channel and playlist metadata).
{% endhint %}

***

## Prerequisites

* A Google account with access to a YouTube channel or Content Owner
* YouTube Analytics & Reporting API enabled in [Google Cloud Console](https://console.cloud.google.com/)

***

## Authentication

YouTube Analytics uses **OAuth 2.0**. You will authenticate directly via your Google account during connector setup.

***

## Setup Instructions

{% stepper %}
{% step %}
**Connect your Google account**

Click **Connect with Google** and authorize QUANTI: to access your YouTube Analytics data. Select the Google account linked to your YouTube channel or Content Owner.
{% endstep %}

{% step %}
**Select your YouTube account**

Choose the channel(s) or Content Owner(s) you want to sync. Each account maps to one QUANTI: connection.
{% endstep %}

{% step %}
**Choose your reports**

Select which report types to include. See [Available Reports](#pre-built-reports) for the full list. You can always add or remove reports later.
{% endstep %}

{% step %}
**Configure scheduling**

Set your sync frequency and lookback window, then click **Create**. See [Scheduling](#scheduling) for defaults.
{% endstep %}
{% endstepper %}

***

## Data Model

The connector loads **metadata tables** (refreshed daily via the YouTube Data API v3) and **analytics tables** (daily bulk reports from the YouTube Reporting API).

The three metadata tables are the core dimension tables. Analytics tables reference them via `channel_id`, `video_id`, and `playlist_id`.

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

<a href="https://dbdiagram.io/e/6ac360a70f25a52d018da819/6ac3b5ebabcc87fb7af6e31c" class="button primary" data-icon="table-tree">Open in dbdiagram</a>

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 64 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Channel (metadata)

YouTube channel metadata (Data API v3). YouTube channel metadata (Data API v3).

Table: `channel`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | ID that YouTube uses to uniquely identify the resource. |
| `branding_settings` | STRING | Branding settings of the channel (channel page title, description, keywords, default language, country, banner). |
| `content_details_likes` | STRING | ID of the playlist containing the channel's liked videos. |
| `content_details_uploads` | STRING | ID of the playlist containing the channel's uploaded videos. |
| `content_owner_details` | STRING | Content owner link details, visible only to the YouTube Partner that linked the channel to a Content Manager (contentOwner ID and timeLinked). |
| `etag` | STRING | Etag (version identifier) of the resource. |
| `kind` | STRING | Resource type, for example youtube#channel, youtube#video or youtube#playlist. |
| `localizations` | STRING | Translated titles and descriptions of the resource, keyed by BCP-47 language code. |
| `snippet_country` | STRING | Country the channel is associated with. |
| `snippet_custom_url` | STRING | Custom URL of the channel. |
| `snippet_default_language` | STRING | Language of the resource's title and description text. |
| `snippet_description` | STRING | Description of the resource. |
| `snippet_localized` | STRING | Title and description in the requested language, or the default-language metadata if no localized version exists. Read-only. |
| `snippet_published_at` | DATETIME | Date and time the resource was created (channel, playlist) or made public (video), in ISO 8601 format. |
| `snippet_thumbnails` | STRING | Map of thumbnail images for the resource, keyed by size, each with URL, width and height. |
| `snippet_title` | STRING | Title of the resource. |
| `statistics_hidden_subscriber_count` | BOOLEAN | Whether the channel's subscriber count is hidden from public view. |
| `statistics_subscriber_count` | INTEGER | Number of channel subscribers, rounded down to three significant figures. |
| `statistics_video_count` | INTEGER | Number of public videos on the channel. |
| `statistics_view_count` | INTEGER | Total views across all of the channel's videos. |
| `status` | STRING | Channel privacy and audience information (privacyStatus, isLinked, longUploadsStatus, madeForKids, selfDeclaredMadeForKids). |
| `topic_details` | STRING | Topics associated with the channel (topicIds and Wikipedia topicCategories URLs). |

</details>

### Content Owner - Daily Active Claims (content_owner_active_claims_a3)

Daily active claims for a Content Owner. Requires a Content Owner (set content_owner_id). Best-effort schema (Fivetran ERD), to validate with a Content Owner account. Daily active claims.

Table: `content_owner_active_claims_a3`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `asset_id` (key) | STRING | ID of an asset in YouTube's Content ID system, which represents a rights holder's intellectual property. |
| `claim_id` (key) | STRING | YouTube claim ID. |
| `custom_id` (key) | STRING | Metadata provider's unique asset identifier, such as an internal ID or ISRC. |
| `reference_id` | STRING | YouTube-generated reference ID for a claim; blank for partner uploads. |
| `reference_video_id` | STRING | YouTube video ID of a reference created from a video. |
| `asset_policy_id` | STRING | Unique ID of the owner policy (API only). |
| `claim_policy_id` | STRING | Unique ID of the applied claim policy (API only). |
| `report_start_time` | STRING |  |
| `album` | STRING | Album of a sound recording. |
| `artist` | STRING | Artist associated with the asset. |
| `asset_labels` | STRING | Custom category labels attached to the asset, used for grouping, searching and filtering. |
| `asset_policy_block` | STRING | Two-letter territory codes where the owner policy is Block. |
| `asset_policy_monetize` | STRING | Territory codes where the owner policy is Monetize. |
| `asset_policy_track` | STRING | Territory codes where the owner policy is Track. |
| `asset_title` | STRING | Title of the asset. |
| `channel_display_name` | STRING | Display name of the uploading channel. |
| `claim_created_date` | STRING | Date the claim was created. |
| `claim_origin` | STRING | How the claim was created (e.g. Audio Match, Video Match, Web Upload, Content ID API). |
| `claim_policy_block` | STRING | Two-letter territory codes where the claim policy is Block. |
| `claim_policy_monetize` | STRING | Territory codes where the claim policy is Monetize. |
| `claim_policy_track` | STRING | Territory codes where the claim policy is Track. |
| `claim_status` | STRING | Status of the claim: ACTIVE, INACTIVE or PENDING. |
| `claim_status_detail` | STRING | Detail of the claim status, such as CLOSED_MANUALLY. |
| `claim_type` | STRING | Audio, Audio-Visual or Visual portion of the claimed content. |
| `content_type` | STRING | Source of the claimed video: Partner-provided, Premium UGC or UGC. |
| `director` | STRING | Director of the asset. |
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `episode_number` | INTEGER | Episode number. |
| `episode_title` | STRING | Title of a TV or movie episode. |
| `grid` | STRING | Global Release Identifier (18 alphanumeric characters). |
| `hfa_song_code` | STRING | Six-character Harry Fox Agency composition code. |
| `is_shorts_eligible` | BOOLEAN | Whether the video is eligible for Shorts. |
| `isrc` | STRING | International Standard Recording Code (12 alphanumeric characters). |
| `iswc` | STRING | International Standard Musical Work Code (a letter T followed by 10 digits). |
| `longest_match` | STRING | Longest matching portion of the claim. |
| `matching_duration` | INTEGER | Total match duration of the claim. |
| `record_label` | STRING | Record label from the asset metadata (music partners only). |
| `release_date` | STRING | Release date from the asset metadata (TV and movie partners only). |
| `season` | STRING | Season number of a TV episode. |
| `tms` | STRING | Tribune Media Systems ID for a movie or episode (12 to 14 characters). |
| `upc` | STRING | Universal Product Code; optional asset identifier. |
| `uploader` | STRING | Content owner who uploaded the video. |
| `video_duration_sec` | INTEGER | Video length, in seconds. |
| `video_matching_length` | INTEGER | Total matched duration in the claimed video. |
| `video_title` | STRING | Title of the video. |
| `video_upload_date` | STRING | Date the claimed video was published. |

</details>

### Content Owner - Daily Asset Report (content_owner_asset_a3)

Daily asset report for a Content Owner. Requires a Content Owner (set content_owner_id). Best-effort schema (Fivetran ERD), to validate with a Content Owner account. Daily assets report.

Table: `content_owner_asset_a3`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `asset_id` (key) | STRING | ID of an asset in YouTube's Content ID system, which represents a rights holder's intellectual property. |
| `custom_id` (key) | STRING | Metadata provider's unique asset identifier, such as an internal ID or ISRC. |
| `active_reference_id` | STRING | YouTube-generated ID of the linked active reference. |
| `constituent_asset_id` | STRING | Asset ID held before a merge. |
| `inactive_reference_id` | STRING | YouTube-generated ID of the linked inactive reference. |
| `report_start_time` | STRING |  |
| `active_claims` | STRING | Number of active claims. |
| `approx_daily_engaged_views` | INTEGER | Approximate daily engaged views of the asset. |
| `approx_daily_views` | INTEGER | Average daily views of the asset. |
| `asset_labels` | STRING | Custom category labels attached to the asset, used for grouping, searching and filtering. |
| `asset_type` | STRING | Type of asset: Art Track, Composition, Movie, Music Video, Sound Recording, Television episode or Web. |
| `conflicting_country_code` | STRING | ISO codes of territories with ownership conflicts. |
| `conflicting_owner` | STRING | Partner IDs of the conflicting owners. |
| `display_isrc` | STRING | ISRC displayed for the asset. |
| `episode_title` | STRING | Title of a TV or movie episode. |
| `is_merged` | BOOLEAN | Whether the asset was created by an asset merge. |
| `match_policy` | STRING | Match policy applied to the asset. |
| `metadata_origination` | STRING | Source of the asset's metadata. |
| `other_isrc` | STRING | ISRC supplied by another partner. |
| `ownership` | STRING | Asset owner by territory. |
| `season` | STRING | Season number of a TV episode. |
| `sr_approx_daily_engaged_views` | INTEGER | Approximate daily engaged views of the sound recording. |
| `tms` | STRING | Tribune Media Systems ID for a movie or episode (12 to 14 characters). |
| `your_isrc` | STRING | ISRC supplied by the reporting partner for the asset. |

</details>

### Content Owner - Daily Video Metadata (content_owner_video_metadata_a4)

Daily video metadata for a Content Owner. Requires a Content Owner (set content_owner_id). Best-effort schema (Fivetran ERD), to validate with a Content Owner account. Daily video metadata.

Table: `content_owner_video_metadata_a4`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `asset_id` (key) | STRING | ID of an asset in YouTube's Content ID system, which represents a rights holder's intellectual property. |
| `claim_id` (key) | STRING | YouTube claim ID. |
| `custom_id` (key) | STRING | Metadata provider's unique asset identifier, such as an internal ID or ISRC. |
| `report_start_time` | STRING |  |
| `category` | STRING | Video genre, as a YouTube video category ID. |
| `channel_display_name` | STRING | Display name of the uploading channel. |
| `claim_origin` | STRING | How the claim was created (e.g. Audio Match, Video Match, Web Upload, Content ID API). |
| `claimed_by_this_owner` | BOOLEAN | Whether the reporting owner has an active first- or third-party claim on the video. |
| `comments` | STRING | Number of user comments. |
| `comments_allowed` | BOOLEAN | Whether comments are enabled on the video. |
| `content_type` | STRING | Source of the claimed video: Partner-provided, Premium UGC or UGC. |
| `display_ads_enabled` | BOOLEAN | Whether third-party ads display on the video. |
| `effective_policy` | STRING | Usage policy applied in the owner's territories. |
| `eidr` | STRING | EIDR ID for a movie or episode. |
| `embedding_allowed` | BOOLEAN | Whether the video can be embedded on third-party sites. |
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `in_video_ads_enabled` | BOOLEAN | Whether in-video ads are enabled on the video. |
| `is_made_for_kids_effective_setting` | BOOLEAN | Effective Made For Kids setting of the video. |
| `is_made_for_kids_modifiable` | BOOLEAN | Whether the user can change the Made For Kids setting. |
| `is_made_for_kids_user_selection` | BOOLEAN | Whether the user designated the video as Made For Kids. |
| `isrc` | STRING | International Standard Recording Code (12 alphanumeric characters). |
| `long_nonskippable_video_ads_enabled` | BOOLEAN | Deprecated; always No. |
| `midrolls_enabled` | BOOLEAN | Whether mid-roll ads can play; licensed content only. |
| `nonskippable_video_ads_enabled` | BOOLEAN | Whether third-party nonskippable in-stream ads play. |
| `offweb_syndicatable` | BOOLEAN | Whether the video can be displayed outside the browser. |
| `other_owners_claiming` | STRING | Names of other owners with claims on the video. |
| `overlay_ads_enabled` | BOOLEAN | Whether overlay ads play, shown over the video after 10 seconds. |
| `postrolls_enabled` | BOOLEAN | Whether post-roll ads can play after the video or stream. |
| `prerolls_enabled` | BOOLEAN | Whether pre-roll ads can play before the video or stream. |
| `ratings_allowed` | BOOLEAN | Whether ratings are enabled on the video. |
| `skippable_video_ads_enabled` | BOOLEAN | Whether skippable in-stream ads are enabled; viewers can skip after 5 seconds. |
| `sponsored_cards_enabled` | BOOLEAN | Whether sponsored product cards are enabled. |
| `third_party_ads_enabled` | BOOLEAN | Whether third-party ads are enabled. |
| `third_party_video_id` | STRING | Partner-provided video ID for ad targeting. |
| `time_published` | STRING | Publish date and time; blank for private or unlisted videos that were never public. |
| `time_uploaded` | STRING | Upload date and time. |
| `upload_source` | STRING | Method used to upload the video. |
| `video_length` | INTEGER | Video length, in seconds. |
| `video_privacy_status` | STRING | Privacy status of the video: public, private or unlisted. |
| `video_title` | STRING | Title of the video. |
| `video_url` | STRING | YouTube URL of the video. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |

</details>

### Playlist (metadata)

YouTube playlist metadata (Data API v3). YouTube playlist metadata (Data API v3).

Table: `playlist`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | ID that YouTube uses to uniquely identify the resource. |
| `snippet_channel_id` | STRING | ID of the channel that published the resource. |
| `content_details_item_count` | INTEGER | Number of videos in the playlist. |
| `etag` | STRING | Etag (version identifier) of the resource. |
| `kind` | STRING | Resource type, for example youtube#channel, youtube#video or youtube#playlist. |
| `localizations` | STRING | Translated titles and descriptions of the resource, keyed by BCP-47 language code. |
| `player_embed_html` | STRING | iframe tag that embeds a player for the video or playlist. |
| `privacy_status` | STRING | Privacy status: private, public or unlisted. |
| `snippet_channel_title` | STRING | Title of the channel the resource belongs to. |
| `snippet_default_language` | STRING | Language of the resource's title and description text. |
| `snippet_description` | STRING | Description of the resource. |
| `snippet_localized` | STRING | Title and description in the requested language, or the default-language metadata if no localized version exists. Read-only. |
| `snippet_published_at` | DATETIME | Date and time the resource was created (channel, playlist) or made public (video), in ISO 8601 format. |
| `snippet_thumbnails` | STRING | Map of thumbnail images for the resource, keyed by size, each with URL, width and height. |
| `snippet_title` | STRING | Title of the resource. |

</details>

### Video (metadata)

YouTube video metadata (Data API v3). YouTube video metadata (Data API v3).

Table: `video`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | ID that YouTube uses to uniquely identify the resource. |
| `snippet_channel_id` | STRING | ID of the channel that published the resource. |
| `content_details_caption` | STRING | Whether captions are available for the video. |
| `content_details_definition` | STRING | Whether the video is available in HD or SD. |
| `content_details_dimension` | STRING | Whether the video is available in 3D or 2D. |
| `content_details_duration` | STRING | Length of the video as an ISO 8601 duration. |
| `content_details_has_custom_thumbnail` | BOOLEAN | Whether the uploader supplied a custom thumbnail (visible only to the uploader). |
| `content_details_licensed_content` | BOOLEAN | Whether the video is claimed licensed content from a content partner. |
| `content_details_projection` | STRING | Video projection format: rectangular or 360. |
| `content_details_region_restriction` | STRING | Countries where the video is allowed or blocked. |
| `etag` | STRING | Etag (version identifier) of the resource. |
| `kind` | STRING | Resource type, for example youtube#channel, youtube#video or youtube#playlist. |
| `player_embed_height` | INTEGER | Height of the embedded player; returned only when maxHeight or maxWidth is requested. |
| `player_embed_html` | STRING | iframe tag that embeds a player for the video or playlist. |
| `player_embed_width` | INTEGER | Width of the embedded player; returned only when maxHeight or maxWidth is requested. |
| `privacy_status` | STRING | Privacy status: private, public or unlisted. |
| `snippet_category_id` | STRING | Category ID of the video. |
| `snippet_channel_title` | STRING | Title of the channel the resource belongs to. |
| `snippet_default_audio_language` | STRING | Language of the video's default audio track. |
| `snippet_default_language` | STRING | Language of the resource's title and description text. |
| `snippet_description` | STRING | Description of the resource. |
| `snippet_live_broadcast_content` | STRING | Whether the video is a live broadcast, an upcoming broadcast, or neither (none). |
| `snippet_localized` | STRING | Title and description in the requested language, or the default-language metadata if no localized version exists. Read-only. |
| `snippet_published_at` | DATETIME | Date and time the resource was created (channel, playlist) or made public (video), in ISO 8601 format. |
| `snippet_tags` | STRING | List of keyword tags associated with the video. |
| `snippet_thumbnails` | STRING | Map of thumbnail images for the resource, keyed by size, each with URL, width and height. |
| `snippet_title` | STRING | Title of the resource. |
| `statistics_comment_count` | INTEGER | Number of comments on the video. |
| `statistics_dislike_count` | INTEGER | Number of dislikes on the video; returned only to the video owner. |
| `statistics_favorite_count` | INTEGER | Deprecated; always 0. |
| `statistics_like_count` | INTEGER | Number of users who liked the video. |
| `statistics_view_count` | INTEGER | Number of views of the video. |
| `status_embeddable` | BOOLEAN | Whether the video can be embedded on another website. |
| `status_failure_reason` | STRING | Why the upload failed; present only when the upload failed. |
| `status_license` | STRING | License of the video: creativeCommon or youtube. |
| `status_made_for_kids` | BOOLEAN | Whether the video is treated as child-directed. |
| `status_public_stats_viewable` | BOOLEAN | Whether extended statistics on the watch page are public. |
| `status_publish_at` | DATETIME | Scheduled publish time of a private video. |
| `status_rejection_reason` | STRING | Why YouTube rejected the upload; present only when rejected. |
| `status_self_declared_made_for_kids` | BOOLEAN | Owner's child-directed designation of the video. |
| `upload_status` | STRING | Upload state of the video: deleted, failed, processed, rejected or uploaded. |

</details>

## Fact tables

### Audience Retention

Per-video audience retention curve by elapsed video time ratio (YouTube Analytics API targeted query). Lifetime curve, snapshotted per run. Analyze where viewers drop off within videos.

Table: `audience_retention`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `elapsed_video_time_ratio` (key) | FLOAT | Amount of the video that has elapsed for the corresponding metric values, as a ratio of the video length. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `audience_watch_ratio` | FLOAT | Ratio comparing the number of times a portion of the video has been watched to the video's total views. |
| `relative_retention_performance` | FLOAT | How well the video retains viewers during playbacks relative to other YouTube videos of a similar length. |

</details>

### Channel Playlist - Combined (playlist_combined_a2)

YouTube Analytics reporting table - Channel Playlist - Combined. Rapport YouTube Analytics : Channel Playlist - Combined.

Table: `playlist_combined_a2`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `playlist_id` (key) | STRING | ID of the YouTube playlist, matching the id of a playlist resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `live_or_on_demand` | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `playback_location_type` (key) | STRING | Type of page or app where the activity occurred (e.g. watch page, embedded player, channel page, search results, Shorts feed). |
| `traffic_source_type` (key) | STRING | How viewers reached the content (e.g. direct, YouTube search, suggested videos, external websites, playlists, end screens). |
| `device_type` (key) | STRING | Physical form factor of the device (e.g. computer, TV, game console, mobile phone, tablet). |
| `operating_system` (key) | STRING | Software platform of the device (e.g. Windows, Android, iOS, Macintosh). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `playlist_starts` | INTEGER | Number of times viewers started playing a playlist. |
| `playlist_saves_added` | INTEGER | Number of times users saved a playlist (absolute count). |
| `playlist_saves_removed` | INTEGER | Number of times users removed a playlist from their saved lists (absolute count). |

</details>

### Channel Playlist - Device Type and OS (playlist_device_os_a2)

YouTube Analytics reporting table - Channel Playlist - Device Type and OS. Rapport YouTube Analytics : Channel Playlist - Device Type and OS.

Table: `playlist_device_os_a2`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `playlist_id` (key) | STRING | ID of the YouTube playlist, matching the id of a playlist resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `live_or_on_demand` | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `device_type` (key) | STRING | Physical form factor of the device (e.g. computer, TV, game console, mobile phone, tablet). |
| `operating_system` (key) | STRING | Software platform of the device (e.g. Windows, Android, iOS, Macintosh). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `playlist_starts` | INTEGER | Number of times viewers started playing a playlist. |
| `playlist_saves_added` | INTEGER | Number of times users saved a playlist (absolute count). |
| `playlist_saves_removed` | INTEGER | Number of times users removed a playlist from their saved lists (absolute count). |

</details>

### Channel Playlist - Playback Locations (playlist_playback_location_a2)

YouTube Analytics reporting table - Channel Playlist - Playback Locations. Rapport YouTube Analytics : Channel Playlist - Playback Locations.

Table: `playlist_playback_location_a2`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `playlist_id` (key) | STRING | ID of the YouTube playlist, matching the id of a playlist resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `live_or_on_demand` | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `playback_location_type` (key) | STRING | Type of page or app where the activity occurred (e.g. watch page, embedded player, channel page, search results, Shorts feed). |
| `playback_location_detail` (key) | STRING | URL or app where playback occurred. Populated only for embedded-player playback, otherwise empty. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `playlist_starts` | INTEGER | Number of times viewers started playing a playlist. |
| `playlist_saves_added` | INTEGER | Number of times users saved a playlist (absolute count). |
| `playlist_saves_removed` | INTEGER | Number of times users removed a playlist from their saved lists (absolute count). |

</details>

### Channel Playlist - Traffic Sources (playlist_traffic_source_a2)

YouTube Analytics reporting table - Channel Playlist - Traffic Sources. Rapport YouTube Analytics : Channel Playlist - Traffic Sources.

Table: `playlist_traffic_source_a2`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `playlist_id` (key) | STRING | ID of the YouTube playlist, matching the id of a playlist resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `live_or_on_demand` | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `traffic_source_type` (key) | STRING | How viewers reached the content (e.g. direct, YouTube search, suggested videos, external websites, playlists, end screens). |
| `traffic_source_detail` (key) | STRING | Extra detail for some traffic source types, e.g. ad format, YouTube feature, referring channel or video ID, search term, or external page. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `playlist_starts` | INTEGER | Number of times viewers started playing a playlist. |
| `playlist_saves_added` | INTEGER | Number of times users saved a playlist (absolute count). |
| `playlist_saves_removed` | INTEGER | Number of times users removed a playlist from their saved lists (absolute count). |

</details>

### Channel Playlist - User Activity (playlist_basic_a2)

YouTube Analytics reporting table - Channel Playlist - User Activity. Rapport YouTube Analytics : Channel Playlist - User Activity.

Table: `playlist_basic_a2`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `playlist_id` (key) | STRING | ID of the YouTube playlist, matching the id of a playlist resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `live_or_on_demand` (key) | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` (key) | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` (key) | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `playlist_starts` | INTEGER | Number of times viewers started playing a playlist. |
| `playlist_saves_added` | INTEGER | Number of times users saved a playlist (absolute count). |
| `playlist_saves_removed` | INTEGER | Number of times users removed a playlist from their saved lists (absolute count). |

</details>

### Channel Playlist - User Activity by Province (playlist_province_a2)

YouTube Analytics reporting table - Channel Playlist - User Activity by Province. Rapport YouTube Analytics : Channel Playlist - User Activity by Province.

Table: `playlist_province_a2`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `playlist_id` (key) | STRING | ID of the YouTube playlist, matching the id of a playlist resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `live_or_on_demand` (key) | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` (key) | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` (key) | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `province_code` (key) | STRING | U.S. state or D.C. tied to the row's metrics, as an ISO 3166-2 code (e.g. US-MI). US-ZZ means the state could not be identified. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `playlist_starts` | INTEGER | Number of times viewers started playing a playlist. |
| `playlist_saves_added` | INTEGER | Number of times users saved a playlist (absolute count). |
| `playlist_saves_removed` | INTEGER | Number of times users removed a playlist from their saved lists (absolute count). |

</details>

### Channel Reach - Basic (channel_reach_basic_a1)

YouTube Analytics reporting table - Channel Reach - Basic. Rapport YouTube Analytics : Channel Reach - Basic.

Table: `channel_reach_basic_a1`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `video_thumbnail_impressions` | INTEGER | Number of times video thumbnails were shown (on screen more than 1 second and at least 50% visible). |
| `video_thumbnail_impressions_ctr` | FLOAT | Thumbnail clicks divided by thumbnail impressions, as a percentage. |

</details>

### Channel Reach - Combined (channel_reach_combined_a1)

YouTube Analytics reporting table - Channel Reach - Combined. Rapport YouTube Analytics : Channel Reach - Combined.

Table: `channel_reach_combined_a1`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `traffic_source_type` (key) | STRING | How viewers reached the content (e.g. direct, YouTube search, suggested videos, external websites, playlists, end screens). |
| `traffic_source_detail` (key) | STRING | Extra detail for some traffic source types, e.g. ad format, YouTube feature, referring channel or video ID, search term, or external page. |
| `operating_system` (key) | STRING | Software platform of the device (e.g. Windows, Android, iOS, Macintosh). |
| `device_type` (key) | STRING | Physical form factor of the device (e.g. computer, TV, game console, mobile phone, tablet). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `video_thumbnail_impressions` | INTEGER | Number of times video thumbnails were shown (on screen more than 1 second and at least 50% visible). |
| `video_thumbnail_impressions_ctr` | FLOAT | Thumbnail clicks divided by thumbnail impressions, as a percentage. |

</details>

### Channel Video - Annotations (channel_annotations_a1)

YouTube Analytics reporting table - Channel Video - Annotations. Rapport YouTube Analytics : Channel Video - Annotations.

Table: `channel_annotations_a1`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `live_or_on_demand` (key) | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` (key) | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` (key) | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `annotation_type` (key) | STRING | How the annotation is displayed (e.g. note, spotlight, title, speech bubble, label, call-to-action). |
| `annotation_id` (key) | STRING | YouTube's unique ID for an annotation. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `annotation_click_through_rate` | FLOAT | Annotation clicks divided by clickable annotation impressions. |
| `annotation_close_rate` | FLOAT | Annotation closes divided by total annotation impressions. |
| `annotation_impressions` | INTEGER | Total number of annotation impressions. |
| `annotation_clickable_impressions` | INTEGER | Number of annotation impressions that could be clicked. |
| `annotation_closable_impressions` | INTEGER | Number of annotation impressions that could be closed. |
| `annotation_clicks` | INTEGER | Number of clicked annotations. |
| `annotation_closes` | INTEGER | Number of closed annotations. |

</details>

### Channel Video - Cards (channel_cards_a1)

YouTube Analytics reporting table - Channel Video - Cards. Rapport YouTube Analytics : Channel Video - Cards.

Table: `channel_cards_a1`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `live_or_on_demand` (key) | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` (key) | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` (key) | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `card_type` (key) | STRING | Type of card shown (e.g. link, video, playlist, channel). |
| `card_id` (key) | STRING | YouTube's unique ID for a card. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `card_click_rate` | FLOAT | Card clicks divided by card impressions. |
| `card_teaser_click_rate` | FLOAT | Card teaser clicks divided by card teaser impressions. |
| `card_impressions` | INTEGER | Number of times cards were displayed. One impression per card when the card panel opens. |
| `card_teaser_impressions` | INTEGER | Number of times card teasers were displayed. One view can produce multiple impressions. |
| `card_clicks` | INTEGER | Number of times cards were clicked. |
| `card_teaser_clicks` | INTEGER | Number of card teaser clicks. Icon clicks count toward the last teaser shown. |

</details>

### Channel Video - Combined (channel_combined_a3)

YouTube Analytics reporting table - Channel Video - Combined. Rapport YouTube Analytics : Channel Video - Combined.

Table: `channel_combined_a3`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `live_or_on_demand` | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `playback_location_type` (key) | STRING | Type of page or app where the activity occurred (e.g. watch page, embedded player, channel page, search results, Shorts feed). |
| `traffic_source_type` (key) | STRING | How viewers reached the content (e.g. direct, YouTube search, suggested videos, external websites, playlists, end screens). |
| `device_type` (key) | STRING | Physical form factor of the device (e.g. computer, TV, game console, mobile phone, tablet). |
| `operating_system` (key) | STRING | Software platform of the device (e.g. Windows, Android, iOS, Macintosh). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `average_view_duration_percentage` | FLOAT | Average percentage of the video watched per playback. |
| `red_views` | INTEGER | Number of views by YouTube Premium members. |
| `red_watch_time_minutes` | FLOAT | Minutes YouTube Premium members spent watching. |

</details>

### Channel Video - Content Sharing by Platform (channel_sharing_service_a1)

YouTube Analytics reporting table - Channel Video - Content Sharing by Platform. Rapport YouTube Analytics : Channel Video - Content Sharing by Platform.

Table: `channel_sharing_service_a1`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `live_or_on_demand` (key) | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` (key) | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` (key) | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `sharing_service` (key) | STRING | Service used to share the video through YouTube's Share button or player (numeric service code). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `shares` | INTEGER | Number of times users shared the video through the Share button. |

</details>

### Channel Video - Device Type and OS (channel_device_os_a3)

YouTube Analytics reporting table - Channel Video - Device Type and OS. Rapport YouTube Analytics : Channel Video - Device Type and OS.

Table: `channel_device_os_a3`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `live_or_on_demand` (key) | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` (key) | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` (key) | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `device_type` (key) | STRING | Physical form factor of the device (e.g. computer, TV, game console, mobile phone, tablet). |
| `operating_system` (key) | STRING | Software platform of the device (e.g. Windows, Android, iOS, Macintosh). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `average_view_duration_percentage` | FLOAT | Average percentage of the video watched per playback. |
| `red_views` | INTEGER | Number of views by YouTube Premium members. |
| `red_watch_time_minutes` | FLOAT | Minutes YouTube Premium members spent watching. |

</details>

### Channel Video - End Screens (channel_end_screens_a1)

YouTube Analytics reporting table - Channel Video - End Screens. Rapport YouTube Analytics : Channel Video - End Screens.

Table: `channel_end_screens_a1`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `live_or_on_demand` (key) | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` (key) | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` (key) | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `end_screen_element_type` (key) | STRING | Type of end screen element shown (e.g. video, playlist, website, channel, subscribe). |
| `end_screen_element_id` (key) | STRING | YouTube's unique ID for an end screen element. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `end_screen_element_clicks` | INTEGER | Number of times end screen elements were clicked. |
| `end_screen_element_impressions` | INTEGER | Number of times end screen elements were displayed. |
| `end_screen_element_click_rate` | FLOAT | End screen element clicks divided by end screen element impressions. |

</details>

### Channel Video - Playback Locations (channel_playback_location_a3)

YouTube Analytics reporting table - Channel Video - Playback Locations. Rapport YouTube Analytics : Channel Video - Playback Locations.

Table: `channel_playback_location_a3`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `live_or_on_demand` (key) | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` (key) | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` (key) | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `playback_location_type` (key) | STRING | Type of page or app where the activity occurred (e.g. watch page, embedded player, channel page, search results, Shorts feed). |
| `playback_location_detail` (key) | STRING | URL or app where playback occurred. Populated only for embedded-player playback, otherwise empty. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `average_view_duration_percentage` | FLOAT | Average percentage of the video watched per playback. |
| `red_views` | INTEGER | Number of views by YouTube Premium members. |
| `red_watch_time_minutes` | FLOAT | Minutes YouTube Premium members spent watching. |

</details>

### Channel Video - Subtitles (channel_subtitles_a3)

YouTube Analytics reporting table - Channel Video - Subtitles. Rapport YouTube Analytics : Channel Video - Subtitles.

Table: `channel_subtitles_a3`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `live_or_on_demand` | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `subtitle_language` (key) | STRING | Closed caption language that was on for the longest part of a view. |
| `subtitle_language_autotranslated` (key) | STRING | Auto-translated closed caption language that was on for the longest part of a view. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `average_view_duration_percentage` | FLOAT | Average percentage of the video watched per playback. |
| `red_views` | INTEGER | Number of views by YouTube Premium members. |
| `red_watch_time_minutes` | FLOAT | Minutes YouTube Premium members spent watching. |

</details>

### Channel Video - Traffic Sources (channel_traffic_source_a3)

YouTube Analytics reporting table - Channel Video - Traffic Sources. Rapport YouTube Analytics : Channel Video - Traffic Sources.

Table: `channel_traffic_source_a3`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `live_or_on_demand` (key) | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` (key) | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` (key) | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `traffic_source_type` (key) | STRING | How viewers reached the content (e.g. direct, YouTube search, suggested videos, external websites, playlists, end screens). |
| `traffic_source_detail` (key) | STRING | Extra detail for some traffic source types, e.g. ad format, YouTube feature, referring channel or video ID, search term, or external page. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `average_view_duration_percentage` | FLOAT | Average percentage of the video watched per playback. |
| `red_views` | INTEGER | Number of views by YouTube Premium members. |
| `red_watch_time_minutes` | FLOAT | Minutes YouTube Premium members spent watching. |

</details>

### Channel Video - User Activity (channel_basic_a3)

YouTube Analytics reporting table - Channel Video - User Activity. Rapport YouTube Analytics : Channel Video - User Activity.

Table: `channel_basic_a3`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `live_or_on_demand` (key) | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` (key) | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` (key) | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `comments` | INTEGER | Number of user comments. |
| `likes` | INTEGER | Number of positive ratings. |
| `dislikes` | INTEGER | Number of negative ratings. |
| `shares` | INTEGER | Number of times users shared the video through the Share button. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `average_view_duration_percentage` | FLOAT | Average percentage of the video watched per playback. |
| `subscribers_gained` | INTEGER | Number of times users subscribed to the channel. |
| `subscribers_lost` | INTEGER | Number of times users unsubscribed from the channel. |
| `red_views` | INTEGER | Number of views by YouTube Premium members. |
| `red_watch_time_minutes` | FLOAT | Minutes YouTube Premium members spent watching. |

</details>

### Channel Video - User Activity by Province (channel_province_a3)

YouTube Analytics reporting table - Channel Video - User Activity by Province. Rapport YouTube Analytics : Channel Video - User Activity by Province.

Table: `channel_province_a3`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `live_or_on_demand` (key) | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` (key) | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` (key) | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `province_code` (key) | STRING | U.S. state or D.C. tied to the row's metrics, as an ISO 3166-2 code (e.g. US-MI). US-ZZ means the state could not be identified. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `comments` | INTEGER | Number of user comments. |
| `likes` | INTEGER | Number of positive ratings. |
| `dislikes` | INTEGER | Number of negative ratings. |
| `shares` | INTEGER | Number of times users shared the video through the Share button. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `average_view_duration_percentage` | FLOAT | Average percentage of the video watched per playback. |
| `subscribers_gained` | INTEGER | Number of times users subscribed to the channel. |
| `subscribers_lost` | INTEGER | Number of times users unsubscribed from the channel. |
| `red_views` | INTEGER | Number of views by YouTube Premium members. |
| `red_watch_time_minutes` | FLOAT | Minutes YouTube Premium members spent watching. |

</details>

### Channel Video - Viewer Demographics (channel_demographics_a1)

YouTube Analytics reporting table - Channel Video - Viewer Demographics. Rapport YouTube Analytics : Channel Video - Viewer Demographics.

Table: `channel_demographics_a1`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `live_or_on_demand` (key) | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` (key) | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` (key) | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `age_group` (key) | STRING | Age group of logged-in viewers (AGE_13_17, AGE_18_24, AGE_25_34, AGE_35_44, AGE_45_54, AGE_55_64, AGE_65_). |
| `gender` (key) | STRING | Gender of logged-in viewers: FEMALE, MALE or GENDER_OTHER. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `views_percentage` | FLOAT | Percentage of viewers who were logged in while watching. |

</details>

### Content Owner - Ad Rates (content_owner_ad_rates_a1)

YouTube Analytics reporting table - Content Owner - Ad Rates. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner - Ad Rates.

Table: `content_owner_ad_rates_a1`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `claimed_status` (key) | STRING | Indicates the row contains only claimed-content metrics. The only valid value is claimed. |
| `uploader_type` (key) | STRING | Whether the metrics are for content uploaded by the content owner (self) or by third parties (thirdParty). |
| `country_code` (key) | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `ad_type` (key) | STRING | Type of ad that ran during playback (e.g. skippable video, display, non-skippable video, bumper; auction or reserved). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `estimated_youtube_ad_revenue` | FLOAT | Estimated gross ad revenue from Google-sold or DoubleClick-partner-sold ads, before revenue-share deductions (USD). |
| `ad_impressions` | INTEGER | Number of verified ad impressions served. |
| `estimated_cpm` | FLOAT | Estimated gross revenue per thousand ad impressions (USD). |

</details>

### Content Owner - Daily Ad Revenue per Asset (content_owner_asset_ad_revenue_raw_a1)

Daily ad revenue per asset for a Content Owner. Requires a Content Owner (set content_owner_id). Best-effort schema (Fivetran ERD), to validate with a Content Owner account. Daily ad revenue by asset.

Table: `content_owner_asset_ad_revenue_raw_a1`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `asset_id` (key) | STRING | ID of an asset in YouTube's Content ID system, which represents a rights holder's intellectual property. |
| `country_code` (key) | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `asset_channel_id` | STRING | YouTube channel ID owning the partner-uploaded video claimed by the asset. |
| `administer_publish_rights` | STRING | True or False; whether the label collects and manages publishing royalties for composition owners. |
| `album` | STRING | Album of a sound recording. |
| `artist` | STRING | Artist associated with the asset. |
| `asset_labels` | STRING | Custom category labels attached to the asset, used for grouping, searching and filtering. |
| `asset_title` | STRING | Title of the asset. |
| `asset_type` | STRING | Type of asset: Art Track, Composition, Movie, Music Video, Sound Recording, Television episode or Web. |
| `custom_id` | STRING | Metadata provider's unique asset identifier, such as an internal ID or ISRC. |
| `director` | STRING | Director of the asset. |
| `eidr` | STRING | EIDR ID for a movie or episode. |
| `episode_number` | INTEGER | Episode number. |
| `episode_title` | STRING | Title of a TV or movie episode. |
| `grid` | STRING | Global Release Identifier (18 alphanumeric characters). |
| `hfa_song_code` | STRING | Six-character Harry Fox Agency composition code. |
| `isrc` | STRING | International Standard Recording Code (12 alphanumeric characters). |
| `iswc` | STRING | International Standard Musical Work Code (a letter T followed by 10 digits). |
| `label` | STRING | Record label that released the recording. |
| `season` | STRING | Season number of a TV episode. |
| `studio` | STRING | Studio associated with the asset. |
| `tms` | STRING | Tribune Media Systems ID for a movie or episode (12 to 14 characters). |
| `upc` | STRING | Universal Product Code; optional asset identifier. |
| `writers` | STRING | Pipe-delimited list of composition writers. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `owned_views` | INTEGER | Engaged views of owned content under a monetize or track policy. |
| `partner_revenue` | FLOAT | Partner advertising revenue after the revenue share split (USD). |
| `partner_revenue_auction` | FLOAT | Partner revenue from auction-sold AdSense ads. |
| `partner_revenue_partner_sold_partner_served` | FLOAT | Partner revenue from ads the partner sold and served on its own ad servers. |
| `partner_revenue_partner_sold_youtube_served` | FLOAT | Partner revenue from partner-sold ads served by YouTube (DFP), after the split. |
| `partner_revenue_reserved` | FLOAT | Partner revenue from reserved-sold ads (DCLK and other YouTube-sold sources), after the split. |
| `youtube_revenue_split` | FLOAT | Total YouTube ads revenue from the content before the revenue share split. |
| `youtube_revenue_split_auction` | FLOAT | Total auction-sold AdSense revenue before the revenue share split. |
| `youtube_revenue_split_partner_sold_partner_served` | FLOAT | Total partner-sold, partner-served revenue before the revenue share split. |
| `youtube_revenue_split_partner_sold_youtube_served` | FLOAT | Total DFP revenue (partner-sold, YouTube-served) before the revenue share split. |
| `youtube_revenue_split_reserved` | FLOAT | Total reserved-sold revenue (DCLK and other YouTube-sold sources) before the revenue share split. |

</details>

### Content Owner - Daily Ad Revenue per Video (content_owner_ad_revenue_raw_a1)

Daily ad revenue per video for a Content Owner. Requires a Content Owner (set content_owner_id). Best-effort schema (Fivetran ERD), to validate with a Content Owner account. Daily ad revenue by video.

Table: `content_owner_ad_revenue_raw_a1`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `country_code` (key) | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `category` | STRING | Video genre, as a YouTube video category ID. |
| `channel_display_name` | STRING | Display name of the uploading channel. |
| `content_type` | STRING | Source of the claimed video: Partner-provided, Premium UGC or UGC. |
| `uploader` | STRING | Content owner who uploaded the video. |
| `video_duration_sec` | INTEGER | Video length, in seconds. |
| `video_title` | STRING | Title of the video. |
| `policy` | STRING | Usage policy applied: monetize or track. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `owned_views` | INTEGER | Engaged views of owned content under a monetize or track policy. |
| `partner_revenue` | FLOAT | Partner advertising revenue after the revenue share split (USD). |
| `partner_revenue_auction` | FLOAT | Partner revenue from auction-sold AdSense ads. |
| `partner_revenue_partner_sold_partner_served` | FLOAT | Partner revenue from ads the partner sold and served on its own ad servers. |
| `partner_revenue_partner_sold_youtube_served` | FLOAT | Partner revenue from partner-sold ads served by YouTube (DFP), after the split. |
| `partner_revenue_reserved` | FLOAT | Partner revenue from reserved-sold ads (DCLK and other YouTube-sold sources), after the split. |
| `youtube_revenue_split` | FLOAT | Total YouTube ads revenue from the content before the revenue share split. |
| `youtube_revenue_split_auction` | FLOAT | Total auction-sold AdSense revenue before the revenue share split. |
| `youtube_revenue_split_partner_sold_partner_served` | FLOAT | Total partner-sold, partner-served revenue before the revenue share split. |
| `youtube_revenue_split_partner_sold_youtube_served` | FLOAT | Total DFP revenue (partner-sold, YouTube-served) before the revenue share split. |
| `youtube_revenue_split_reserved` | FLOAT | Total reserved-sold revenue (DCLK and other YouTube-sold sources) before the revenue share split. |

</details>

### Content Owner - Estimated Asset Revenue (content_owner_asset_estimated_revenue_a1)

YouTube Analytics reporting table - Content Owner - Estimated Asset Revenue. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner - Estimated Asset Revenue.

Table: `content_owner_asset_estimated_revenue_a1`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `asset_id` (key) | STRING | ID of an asset in YouTube's Content ID system, which represents a rights holder's intellectual property. |
| `claimed_status` (key) | STRING | Indicates the row contains only claimed-content metrics. The only valid value is claimed. |
| `uploader_type` (key) | STRING | Whether the metrics are for content uploaded by the content owner (self) or by third parties (thirdParty). |
| `country_code` (key) | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `estimated_partner_revenue` | FLOAT | Estimated net revenue from all Google-sold ad sources and non-ad sources (USD). |
| `estimated_partner_ad_revenue` | FLOAT | Estimated net revenue from Google-sold ad sources (USD). |
| `estimated_partner_ad_auction_revenue` | FLOAT | Estimated net auction-sold ad revenue via AdSense (USD). |
| `estimated_partner_ad_reserved_revenue` | FLOAT | Estimated net reserved-sold ad revenue via DoubleClick and other YouTube-sold sources (USD). |
| `estimated_partner_red_revenue` | FLOAT | Estimated net revenue from YouTube Premium subscriptions (USD). |
| `estimated_partner_transaction_revenue` | FLOAT | Estimated revenue from transactions such as paid content and Fan Funding, minus partner-charged refunds (USD). |

</details>

### Content Owner - Estimated Video Revenue (content_owner_estimated_revenue_a1)

YouTube Analytics reporting table - Content Owner - Estimated Video Revenue. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner - Estimated Video Revenue.

Table: `content_owner_estimated_revenue_a1`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `claimed_status` (key) | STRING | Indicates the row contains only claimed-content metrics. The only valid value is claimed. |
| `uploader_type` (key) | STRING | Whether the metrics are for content uploaded by the content owner (self) or by third parties (thirdParty). |
| `country_code` (key) | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `estimated_partner_revenue` | FLOAT | Estimated net revenue from all Google-sold ad sources and non-ad sources (USD). |
| `estimated_partner_ad_revenue` | FLOAT | Estimated net revenue from Google-sold ad sources (USD). |
| `estimated_partner_ad_auction_revenue` | FLOAT | Estimated net auction-sold ad revenue via AdSense (USD). |
| `estimated_partner_ad_reserved_revenue` | FLOAT | Estimated net reserved-sold ad revenue via DoubleClick and other YouTube-sold sources (USD). |
| `estimated_youtube_ad_revenue` | FLOAT | Estimated gross ad revenue from Google-sold or DoubleClick-partner-sold ads, before revenue-share deductions (USD). |
| `estimated_monetized_playbacks` | INTEGER | Number of playbacks where at least one ad impression was shown. |
| `estimated_playback_based_cpm` | FLOAT | Estimated gross revenue per thousand playbacks (USD). |
| `ad_impressions` | INTEGER | Number of verified ad impressions served. |
| `estimated_cpm` | FLOAT | Estimated gross revenue per thousand ad impressions (USD). |
| `estimated_partner_red_revenue` | FLOAT | Estimated net revenue from YouTube Premium subscriptions (USD). |
| `estimated_partner_transaction_revenue` | FLOAT | Estimated revenue from transactions such as paid content and Fan Funding, minus partner-charged refunds (USD). |

</details>

### Content Owner - Monthly Non-Music Asset Subscription Revenue (content_owner_non_music_asset_red_revenue_raw_a1)

Monthly subscription (YouTube Premium) revenue for non-music assets of a Content Owner. Requires a Content Owner (set content_owner_id). Best-effort schema (Fivetran ERD), to validate with a Content Owner account. Monthly subscription revenue for non-music assets.

Table: `content_owner_non_music_asset_red_revenue_raw_a1`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `asset_id` (key) | STRING | ID of an asset in YouTube's Content ID system, which represents a rights holder's intellectual property. |
| `country` (key) | STRING | Country where the activity occurred. |
| `custom_id` | STRING | Metadata provider's unique asset identifier, such as an internal ID or ISRC. |
| `asset_labels` | STRING | Custom category labels attached to the asset, used for grouping, searching and filtering. |
| `asset_title` | STRING | Title of the asset. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `owned_watchtime` | FLOAT |  |
| `partner_revenue` | FLOAT | Partner advertising revenue after the revenue share split (USD). |

</details>

### Content Owner Asset - Annotations (content_owner_asset_annotations_a1)

YouTube Analytics reporting table - Content Owner Asset - Annotations. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Asset - Annotations.

Table: `content_owner_asset_annotations_a1`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `asset_id` (key) | STRING | ID of an asset in YouTube's Content ID system, which represents a rights holder's intellectual property. |
| `claimed_status` (key) | STRING | Indicates the row contains only claimed-content metrics. The only valid value is claimed. |
| `uploader_type` (key) | STRING | Whether the metrics are for content uploaded by the content owner (self) or by third parties (thirdParty). |
| `live_or_on_demand` (key) | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` (key) | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` (key) | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `annotation_type` (key) | STRING | How the annotation is displayed (e.g. note, spotlight, title, speech bubble, label, call-to-action). |
| `annotation_title` (key) | STRING | Title of the annotation. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `annotation_click_through_rate` | FLOAT | Annotation clicks divided by clickable annotation impressions. |
| `annotation_close_rate` | FLOAT | Annotation closes divided by total annotation impressions. |
| `annotation_impressions` | INTEGER | Total number of annotation impressions. |
| `annotation_clickable_impressions` | INTEGER | Number of annotation impressions that could be clicked. |
| `annotation_closable_impressions` | INTEGER | Number of annotation impressions that could be closed. |
| `annotation_clicks` | INTEGER | Number of clicked annotations. |
| `annotation_closes` | INTEGER | Number of closed annotations. |

</details>

### Content Owner Asset - Cards (content_owner_asset_cards_a1)

YouTube Analytics reporting table - Content Owner Asset - Cards. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Asset - Cards.

Table: `content_owner_asset_cards_a1`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `asset_id` (key) | STRING | ID of an asset in YouTube's Content ID system, which represents a rights holder's intellectual property. |
| `claimed_status` (key) | STRING | Indicates the row contains only claimed-content metrics. The only valid value is claimed. |
| `uploader_type` (key) | STRING | Whether the metrics are for content uploaded by the content owner (self) or by third parties (thirdParty). |
| `live_or_on_demand` (key) | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` (key) | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` (key) | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `card_type` (key) | STRING | Type of card shown (e.g. link, video, playlist, channel). |
| `card_id` (key) | STRING | YouTube's unique ID for a card. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `card_click_rate` | FLOAT | Card clicks divided by card impressions. |
| `card_teaser_click_rate` | FLOAT | Card teaser clicks divided by card teaser impressions. |
| `card_impressions` | INTEGER | Number of times cards were displayed. One impression per card when the card panel opens. |
| `card_teaser_impressions` | INTEGER | Number of times card teasers were displayed. One view can produce multiple impressions. |
| `card_clicks` | INTEGER | Number of times cards were clicked. |
| `card_teaser_clicks` | INTEGER | Number of card teaser clicks. Icon clicks count toward the last teaser shown. |

</details>

### Content Owner Asset - Combined (content_owner_asset_combined_a3)

YouTube Analytics reporting table - Content Owner Asset - Combined. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Asset - Combined.

Table: `content_owner_asset_combined_a3`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `asset_id` (key) | STRING | ID of an asset in YouTube's Content ID system, which represents a rights holder's intellectual property. |
| `claimed_status` | STRING | Indicates the row contains only claimed-content metrics. The only valid value is claimed. |
| `uploader_type` | STRING | Whether the metrics are for content uploaded by the content owner (self) or by third parties (thirdParty). |
| `live_or_on_demand` | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `playback_location_type` (key) | STRING | Type of page or app where the activity occurred (e.g. watch page, embedded player, channel page, search results, Shorts feed). |
| `traffic_source_type` (key) | STRING | How viewers reached the content (e.g. direct, YouTube search, suggested videos, external websites, playlists, end screens). |
| `device_type` (key) | STRING | Physical form factor of the device (e.g. computer, TV, game console, mobile phone, tablet). |
| `operating_system` (key) | STRING | Software platform of the device (e.g. Windows, Android, iOS, Macintosh). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `comments` | INTEGER | Number of user comments. |
| `likes` | INTEGER | Number of positive ratings. |
| `dislikes` | INTEGER | Number of negative ratings. |
| `shares` | INTEGER | Number of times users shared the video through the Share button. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `average_view_duration_percentage` | FLOAT | Average percentage of the video watched per playback. |
| `subscribers_gained` | INTEGER | Number of times users subscribed to the channel. |
| `subscribers_lost` | INTEGER | Number of times users unsubscribed from the channel. |
| `videos_added_to_playlists` | INTEGER | Number of times videos were added to any playlist, including Watch Later (absolute count). |
| `videos_removed_from_playlists` | INTEGER | Number of times videos were removed from any playlist, including Watch Later (absolute count). |
| `red_views` | INTEGER | Number of views by YouTube Premium members. |
| `red_watch_time_minutes` | FLOAT | Minutes YouTube Premium members spent watching. |

</details>

### Content Owner Asset - Content Sharing by Platform (content_owner_asset_sharing_service_a1)

YouTube Analytics reporting table - Content Owner Asset - Content Sharing by Platform. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Asset - Content Sharing by Platform.

Table: `content_owner_asset_sharing_service_a1`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `asset_id` (key) | STRING | ID of an asset in YouTube's Content ID system, which represents a rights holder's intellectual property. |
| `claimed_status` | STRING | Indicates the row contains only claimed-content metrics. The only valid value is claimed. |
| `uploader_type` | STRING | Whether the metrics are for content uploaded by the content owner (self) or by third parties (thirdParty). |
| `live_or_on_demand` | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `sharing_service` (key) | STRING | Service used to share the video through YouTube's Share button or player (numeric service code). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `shares` | INTEGER | Number of times users shared the video through the Share button. |

</details>

### Content Owner Asset - Device Type and OS (content_owner_asset_device_os_a3)

YouTube Analytics reporting table - Content Owner Asset - Device Type and OS. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Asset - Device Type and OS.

Table: `content_owner_asset_device_os_a3`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `asset_id` (key) | STRING | ID of an asset in YouTube's Content ID system, which represents a rights holder's intellectual property. |
| `claimed_status` | STRING | Indicates the row contains only claimed-content metrics. The only valid value is claimed. |
| `uploader_type` | STRING | Whether the metrics are for content uploaded by the content owner (self) or by third parties (thirdParty). |
| `live_or_on_demand` | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `device_type` (key) | STRING | Physical form factor of the device (e.g. computer, TV, game console, mobile phone, tablet). |
| `operating_system` (key) | STRING | Software platform of the device (e.g. Windows, Android, iOS, Macintosh). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `comments` | INTEGER | Number of user comments. |
| `likes` | INTEGER | Number of positive ratings. |
| `dislikes` | INTEGER | Number of negative ratings. |
| `shares` | INTEGER | Number of times users shared the video through the Share button. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `average_view_duration_percentage` | FLOAT | Average percentage of the video watched per playback. |
| `subscribers_gained` | INTEGER | Number of times users subscribed to the channel. |
| `subscribers_lost` | INTEGER | Number of times users unsubscribed from the channel. |
| `videos_added_to_playlists` | INTEGER | Number of times videos were added to any playlist, including Watch Later (absolute count). |
| `videos_removed_from_playlists` | INTEGER | Number of times videos were removed from any playlist, including Watch Later (absolute count). |
| `red_views` | INTEGER | Number of views by YouTube Premium members. |
| `red_watch_time_minutes` | FLOAT | Minutes YouTube Premium members spent watching. |

</details>

### Content Owner Asset - End Screens (content_owner_asset_end_screens_a1)

YouTube Analytics reporting table - Content Owner Asset - End Screens. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Asset - End Screens.

Table: `content_owner_asset_end_screens_a1`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `asset_id` (key) | STRING | ID of an asset in YouTube's Content ID system, which represents a rights holder's intellectual property. |
| `claimed_status` (key) | STRING | Indicates the row contains only claimed-content metrics. The only valid value is claimed. |
| `uploader_type` (key) | STRING | Whether the metrics are for content uploaded by the content owner (self) or by third parties (thirdParty). |
| `live_or_on_demand` (key) | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` (key) | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` (key) | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `end_screen_element_type` (key) | STRING | Type of end screen element shown (e.g. video, playlist, website, channel, subscribe). |
| `end_screen_element_id` (key) | STRING | YouTube's unique ID for an end screen element. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `end_screen_element_clicks` | INTEGER | Number of times end screen elements were clicked. |
| `end_screen_element_impressions` | INTEGER | Number of times end screen elements were displayed. |
| `end_screen_element_click_rate` | FLOAT | End screen element clicks divided by end screen element impressions. |

</details>

### Content Owner Asset - Traffic Sources (content_owner_asset_traffic_source_a3)

YouTube Analytics reporting table - Content Owner Asset - Traffic Sources. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Asset - Traffic Sources.

Table: `content_owner_asset_traffic_source_a3`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `asset_id` (key) | STRING | ID of an asset in YouTube's Content ID system, which represents a rights holder's intellectual property. |
| `claimed_status` | STRING | Indicates the row contains only claimed-content metrics. The only valid value is claimed. |
| `uploader_type` | STRING | Whether the metrics are for content uploaded by the content owner (self) or by third parties (thirdParty). |
| `live_or_on_demand` | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `traffic_source_type` (key) | STRING | How viewers reached the content (e.g. direct, YouTube search, suggested videos, external websites, playlists, end screens). |
| `traffic_source_detail` (key) | STRING | Extra detail for some traffic source types, e.g. ad format, YouTube feature, referring channel or video ID, search term, or external page. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `comments` | INTEGER | Number of user comments. |
| `likes` | INTEGER | Number of positive ratings. |
| `dislikes` | INTEGER | Number of negative ratings. |
| `shares` | INTEGER | Number of times users shared the video through the Share button. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `average_view_duration_percentage` | FLOAT | Average percentage of the video watched per playback. |
| `subscribers_gained` | INTEGER | Number of times users subscribed to the channel. |
| `subscribers_lost` | INTEGER | Number of times users unsubscribed from the channel. |
| `videos_added_to_playlists` | INTEGER | Number of times videos were added to any playlist, including Watch Later (absolute count). |
| `videos_removed_from_playlists` | INTEGER | Number of times videos were removed from any playlist, including Watch Later (absolute count). |
| `red_views` | INTEGER | Number of views by YouTube Premium members. |
| `red_watch_time_minutes` | FLOAT | Minutes YouTube Premium members spent watching. |

</details>

### Content Owner Asset - User Activity (content_owner_asset_basic_a3)

YouTube Analytics reporting table - Content Owner Asset - User Activity. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Asset - User Activity.

Table: `content_owner_asset_basic_a3`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `asset_id` (key) | STRING | ID of an asset in YouTube's Content ID system, which represents a rights holder's intellectual property. |
| `claimed_status` (key) | STRING | Indicates the row contains only claimed-content metrics. The only valid value is claimed. |
| `uploader_type` (key) | STRING | Whether the metrics are for content uploaded by the content owner (self) or by third parties (thirdParty). |
| `live_or_on_demand` (key) | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` (key) | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` (key) | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `comments` | INTEGER | Number of user comments. |
| `likes` | INTEGER | Number of positive ratings. |
| `dislikes` | INTEGER | Number of negative ratings. |
| `shares` | INTEGER | Number of times users shared the video through the Share button. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `average_view_duration_percentage` | FLOAT | Average percentage of the video watched per playback. |
| `subscribers_gained` | INTEGER | Number of times users subscribed to the channel. |
| `subscribers_lost` | INTEGER | Number of times users unsubscribed from the channel. |
| `videos_added_to_playlists` | INTEGER | Number of times videos were added to any playlist, including Watch Later (absolute count). |
| `videos_removed_from_playlists` | INTEGER | Number of times videos were removed from any playlist, including Watch Later (absolute count). |
| `red_views` | INTEGER | Number of views by YouTube Premium members. |
| `red_watch_time_minutes` | FLOAT | Minutes YouTube Premium members spent watching. |

</details>

### Content Owner Asset - User Activity by Province (content_owner_asset_province_a3)

YouTube Analytics reporting table - Content Owner Asset - User Activity by Province. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Asset - User Activity by Province.

Table: `content_owner_asset_province_a3`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `asset_id` (key) | STRING | ID of an asset in YouTube's Content ID system, which represents a rights holder's intellectual property. |
| `claimed_status` | STRING | Indicates the row contains only claimed-content metrics. The only valid value is claimed. |
| `uploader_type` | STRING | Whether the metrics are for content uploaded by the content owner (self) or by third parties (thirdParty). |
| `live_or_on_demand` | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `province_code` (key) | STRING | U.S. state or D.C. tied to the row's metrics, as an ISO 3166-2 code (e.g. US-MI). US-ZZ means the state could not be identified. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `comments` | INTEGER | Number of user comments. |
| `likes` | INTEGER | Number of positive ratings. |
| `dislikes` | INTEGER | Number of negative ratings. |
| `shares` | INTEGER | Number of times users shared the video through the Share button. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `average_view_duration_percentage` | FLOAT | Average percentage of the video watched per playback. |
| `subscribers_gained` | INTEGER | Number of times users subscribed to the channel. |
| `subscribers_lost` | INTEGER | Number of times users unsubscribed from the channel. |
| `videos_added_to_playlists` | INTEGER | Number of times videos were added to any playlist, including Watch Later (absolute count). |
| `videos_removed_from_playlists` | INTEGER | Number of times videos were removed from any playlist, including Watch Later (absolute count). |
| `red_views` | INTEGER | Number of views by YouTube Premium members. |
| `red_watch_time_minutes` | FLOAT | Minutes YouTube Premium members spent watching. |

</details>

### Content Owner Asset - Video Playback Locations (content_owner_asset_playback_location_a3)

YouTube Analytics reporting table - Content Owner Asset - Video Playback Locations. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Asset - Video Playback Locations.

Table: `content_owner_asset_playback_location_a3`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `asset_id` (key) | STRING | ID of an asset in YouTube's Content ID system, which represents a rights holder's intellectual property. |
| `claimed_status` | STRING | Indicates the row contains only claimed-content metrics. The only valid value is claimed. |
| `uploader_type` | STRING | Whether the metrics are for content uploaded by the content owner (self) or by third parties (thirdParty). |
| `live_or_on_demand` | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `playback_location_type` (key) | STRING | Type of page or app where the activity occurred (e.g. watch page, embedded player, channel page, search results, Shorts feed). |
| `playback_location_detail` (key) | STRING | URL or app where playback occurred. Populated only for embedded-player playback, otherwise empty. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `comments` | INTEGER | Number of user comments. |
| `likes` | INTEGER | Number of positive ratings. |
| `dislikes` | INTEGER | Number of negative ratings. |
| `shares` | INTEGER | Number of times users shared the video through the Share button. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `average_view_duration_percentage` | FLOAT | Average percentage of the video watched per playback. |
| `subscribers_gained` | INTEGER | Number of times users subscribed to the channel. |
| `subscribers_lost` | INTEGER | Number of times users unsubscribed from the channel. |
| `videos_added_to_playlists` | INTEGER | Number of times videos were added to any playlist, including Watch Later (absolute count). |
| `videos_removed_from_playlists` | INTEGER | Number of times videos were removed from any playlist, including Watch Later (absolute count). |
| `red_views` | INTEGER | Number of views by YouTube Premium members. |
| `red_watch_time_minutes` | FLOAT | Minutes YouTube Premium members spent watching. |

</details>

### Content Owner Asset - Viewer Demographics (content_owner_asset_demographics_a1)

YouTube Analytics reporting table - Content Owner Asset - Viewer Demographics. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Asset - Viewer Demographics.

Table: `content_owner_asset_demographics_a1`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `asset_id` (key) | STRING | ID of an asset in YouTube's Content ID system, which represents a rights holder's intellectual property. |
| `claimed_status` | STRING | Indicates the row contains only claimed-content metrics. The only valid value is claimed. |
| `uploader_type` | STRING | Whether the metrics are for content uploaded by the content owner (self) or by third parties (thirdParty). |
| `live_or_on_demand` | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `age_group` (key) | STRING | Age group of logged-in viewers (AGE_13_17, AGE_18_24, AGE_25_34, AGE_35_44, AGE_45_54, AGE_55_64, AGE_65_). |
| `gender` (key) | STRING | Gender of logged-in viewers: FEMALE, MALE or GENDER_OTHER. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `views_percentage` | FLOAT | Percentage of viewers who were logged in while watching. |

</details>

### Content Owner Playlist - Combined (content_owner_playlist_combined_a2)

YouTube Analytics reporting table - Content Owner Playlist - Combined. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Playlist - Combined.

Table: `content_owner_playlist_combined_a2`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `playlist_id` (key) | STRING | ID of the YouTube playlist, matching the id of a playlist resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `live_or_on_demand` | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `playback_location_type` (key) | STRING | Type of page or app where the activity occurred (e.g. watch page, embedded player, channel page, search results, Shorts feed). |
| `traffic_source_type` (key) | STRING | How viewers reached the content (e.g. direct, YouTube search, suggested videos, external websites, playlists, end screens). |
| `device_type` (key) | STRING | Physical form factor of the device (e.g. computer, TV, game console, mobile phone, tablet). |
| `operating_system` (key) | STRING | Software platform of the device (e.g. Windows, Android, iOS, Macintosh). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `playlist_starts` | INTEGER | Number of times viewers started playing a playlist. |
| `playlist_saves_added` | INTEGER | Number of times users saved a playlist (absolute count). |
| `playlist_saves_removed` | INTEGER | Number of times users removed a playlist from their saved lists (absolute count). |

</details>

### Content Owner Playlist - Device Type and OS (content_owner_playlist_device_os_a2)

YouTube Analytics reporting table - Content Owner Playlist - Device Type and OS. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Playlist - Device Type and OS.

Table: `content_owner_playlist_device_os_a2`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `playlist_id` (key) | STRING | ID of the YouTube playlist, matching the id of a playlist resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `live_or_on_demand` | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `device_type` (key) | STRING | Physical form factor of the device (e.g. computer, TV, game console, mobile phone, tablet). |
| `operating_system` (key) | STRING | Software platform of the device (e.g. Windows, Android, iOS, Macintosh). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `playlist_starts` | INTEGER | Number of times viewers started playing a playlist. |
| `playlist_saves_added` | INTEGER | Number of times users saved a playlist (absolute count). |
| `playlist_saves_removed` | INTEGER | Number of times users removed a playlist from their saved lists (absolute count). |

</details>

### Content Owner Playlist - Playback Locations (content_owner_playlist_playback_location_a2)

YouTube Analytics reporting table - Content Owner Playlist - Playback Locations. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Playlist - Playback Locations.

Table: `content_owner_playlist_playback_location_a2`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `playlist_id` (key) | STRING | ID of the YouTube playlist, matching the id of a playlist resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `live_or_on_demand` | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `playback_location_type` (key) | STRING | Type of page or app where the activity occurred (e.g. watch page, embedded player, channel page, search results, Shorts feed). |
| `playback_location_detail` (key) | STRING | URL or app where playback occurred. Populated only for embedded-player playback, otherwise empty. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `playlist_starts` | INTEGER | Number of times viewers started playing a playlist. |
| `playlist_saves_added` | INTEGER | Number of times users saved a playlist (absolute count). |
| `playlist_saves_removed` | INTEGER | Number of times users removed a playlist from their saved lists (absolute count). |

</details>

### Content Owner Playlist - Traffic Sources (content_owner_playlist_traffic_source_a2)

YouTube Analytics reporting table - Content Owner Playlist - Traffic Sources. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Playlist - Traffic Sources.

Table: `content_owner_playlist_traffic_source_a2`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `playlist_id` (key) | STRING | ID of the YouTube playlist, matching the id of a playlist resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `live_or_on_demand` | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `traffic_source_type` (key) | STRING | How viewers reached the content (e.g. direct, YouTube search, suggested videos, external websites, playlists, end screens). |
| `traffic_source_detail` (key) | STRING | Extra detail for some traffic source types, e.g. ad format, YouTube feature, referring channel or video ID, search term, or external page. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `playlist_starts` | INTEGER | Number of times viewers started playing a playlist. |
| `playlist_saves_added` | INTEGER | Number of times users saved a playlist (absolute count). |
| `playlist_saves_removed` | INTEGER | Number of times users removed a playlist from their saved lists (absolute count). |

</details>

### Content Owner Playlist - User Activity (content_owner_playlist_basic_a2)

YouTube Analytics reporting table - Content Owner Playlist - User Activity. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Playlist - User Activity.

Table: `content_owner_playlist_basic_a2`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `playlist_id` (key) | STRING | ID of the YouTube playlist, matching the id of a playlist resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `live_or_on_demand` | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `playlist_starts` | INTEGER | Number of times viewers started playing a playlist. |
| `playlist_saves_added` | INTEGER | Number of times users saved a playlist (absolute count). |
| `playlist_saves_removed` | INTEGER | Number of times users removed a playlist from their saved lists (absolute count). |

</details>

### Content Owner Playlist - User Activity by Province (content_owner_playlist_province_a2)

YouTube Analytics reporting table - Content Owner Playlist - User Activity by Province. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Playlist - User Activity by Province.

Table: `content_owner_playlist_province_a2`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `playlist_id` (key) | STRING | ID of the YouTube playlist, matching the id of a playlist resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `live_or_on_demand` | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `province_code` (key) | STRING | U.S. state or D.C. tied to the row's metrics, as an ISO 3166-2 code (e.g. US-MI). US-ZZ means the state could not be identified. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `playlist_starts` | INTEGER | Number of times viewers started playing a playlist. |
| `playlist_saves_added` | INTEGER | Number of times users saved a playlist (absolute count). |
| `playlist_saves_removed` | INTEGER | Number of times users removed a playlist from their saved lists (absolute count). |

</details>

### Content Owner Reach - Basic (content_owner_reach_basic_a1)

YouTube Analytics reporting table - Content Owner Reach - Basic. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Reach - Basic.

Table: `content_owner_reach_basic_a1`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `video_thumbnail_impressions` | INTEGER | Number of times video thumbnails were shown (on screen more than 1 second and at least 50% visible). |
| `video_thumbnail_impressions_ctr` | FLOAT | Thumbnail clicks divided by thumbnail impressions, as a percentage. |

</details>

### Content Owner Reach - Combined (content_owner_reach_combined_a1)

YouTube Analytics reporting table - Content Owner Reach - Combined. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Reach - Combined.

Table: `content_owner_reach_combined_a1`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `traffic_source_type` (key) | STRING | How viewers reached the content (e.g. direct, YouTube search, suggested videos, external websites, playlists, end screens). |
| `traffic_source_detail` (key) | STRING | Extra detail for some traffic source types, e.g. ad format, YouTube feature, referring channel or video ID, search term, or external page. |
| `operating_system` (key) | STRING | Software platform of the device (e.g. Windows, Android, iOS, Macintosh). |
| `device_type` (key) | STRING | Physical form factor of the device (e.g. computer, TV, game console, mobile phone, tablet). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `video_thumbnail_impressions` | INTEGER | Number of times video thumbnails were shown (on screen more than 1 second and at least 50% visible). |
| `video_thumbnail_impressions_ctr` | FLOAT | Thumbnail clicks divided by thumbnail impressions, as a percentage. |

</details>

### Content Owner Video - Annotations (content_owner_annotations_a1)

YouTube Analytics reporting table - Content Owner Video - Annotations. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Video - Annotations.

Table: `content_owner_annotations_a1`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `claimed_status` (key) | STRING | Indicates the row contains only claimed-content metrics. The only valid value is claimed. |
| `uploader_type` (key) | STRING | Whether the metrics are for content uploaded by the content owner (self) or by third parties (thirdParty). |
| `live_or_on_demand` (key) | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` (key) | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` (key) | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `annotation_type` (key) | STRING | How the annotation is displayed (e.g. note, spotlight, title, speech bubble, label, call-to-action). |
| `annotation_id` (key) | STRING | YouTube's unique ID for an annotation. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `annotation_click_through_rate` | FLOAT | Annotation clicks divided by clickable annotation impressions. |
| `annotation_close_rate` | FLOAT | Annotation closes divided by total annotation impressions. |
| `annotation_impressions` | INTEGER | Total number of annotation impressions. |
| `annotation_clickable_impressions` | INTEGER | Number of annotation impressions that could be clicked. |
| `annotation_closable_impressions` | INTEGER | Number of annotation impressions that could be closed. |
| `annotation_clicks` | INTEGER | Number of clicked annotations. |
| `annotation_closes` | INTEGER | Number of closed annotations. |

</details>

### Content Owner Video - Cards (content_owner_cards_a1)

YouTube Analytics reporting table - Content Owner Video - Cards. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Video - Cards.

Table: `content_owner_cards_a1`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `claimed_status` (key) | STRING | Indicates the row contains only claimed-content metrics. The only valid value is claimed. |
| `uploader_type` (key) | STRING | Whether the metrics are for content uploaded by the content owner (self) or by third parties (thirdParty). |
| `live_or_on_demand` (key) | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` (key) | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` (key) | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `card_type` (key) | STRING | Type of card shown (e.g. link, video, playlist, channel). |
| `card_id` (key) | STRING | YouTube's unique ID for a card. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `card_click_rate` | FLOAT | Card clicks divided by card impressions. |
| `card_teaser_click_rate` | FLOAT | Card teaser clicks divided by card teaser impressions. |
| `card_impressions` | INTEGER | Number of times cards were displayed. One impression per card when the card panel opens. |
| `card_teaser_impressions` | INTEGER | Number of times card teasers were displayed. One view can produce multiple impressions. |
| `card_clicks` | INTEGER | Number of times cards were clicked. |
| `card_teaser_clicks` | INTEGER | Number of card teaser clicks. Icon clicks count toward the last teaser shown. |

</details>

### Content Owner Video - Combined (content_owner_combined_a3)

YouTube Analytics reporting table - Content Owner Video - Combined. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Video - Combined.

Table: `content_owner_combined_a3`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `claimed_status` | STRING | Indicates the row contains only claimed-content metrics. The only valid value is claimed. |
| `uploader_type` | STRING | Whether the metrics are for content uploaded by the content owner (self) or by third parties (thirdParty). |
| `live_or_on_demand` | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `playback_location_type` (key) | STRING | Type of page or app where the activity occurred (e.g. watch page, embedded player, channel page, search results, Shorts feed). |
| `traffic_source_type` (key) | STRING | How viewers reached the content (e.g. direct, YouTube search, suggested videos, external websites, playlists, end screens). |
| `device_type` (key) | STRING | Physical form factor of the device (e.g. computer, TV, game console, mobile phone, tablet). |
| `operating_system` (key) | STRING | Software platform of the device (e.g. Windows, Android, iOS, Macintosh). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `average_view_duration_percentage` | FLOAT | Average percentage of the video watched per playback. |
| `red_views` | INTEGER | Number of views by YouTube Premium members. |
| `red_watch_time_minutes` | FLOAT | Minutes YouTube Premium members spent watching. |

</details>

### Content Owner Video - Content Sharing by Platform (content_owner_sharing_service_a1)

YouTube Analytics reporting table - Content Owner Video - Content Sharing by Platform. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Video - Content Sharing by Platform.

Table: `content_owner_sharing_service_a1`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `claimed_status` | STRING | Indicates the row contains only claimed-content metrics. The only valid value is claimed. |
| `uploader_type` | STRING | Whether the metrics are for content uploaded by the content owner (self) or by third parties (thirdParty). |
| `live_or_on_demand` | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `sharing_service` (key) | STRING | Service used to share the video through YouTube's Share button or player (numeric service code). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `shares` | INTEGER | Number of times users shared the video through the Share button. |

</details>

### Content Owner Video - Device Type and OS (content_owner_device_os_a3)

YouTube Analytics reporting table - Content Owner Video - Device Type and OS. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Video - Device Type and OS.

Table: `content_owner_device_os_a3`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `claimed_status` (key) | STRING | Indicates the row contains only claimed-content metrics. The only valid value is claimed. |
| `uploader_type` (key) | STRING | Whether the metrics are for content uploaded by the content owner (self) or by third parties (thirdParty). |
| `live_or_on_demand` | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `device_type` (key) | STRING | Physical form factor of the device (e.g. computer, TV, game console, mobile phone, tablet). |
| `operating_system` (key) | STRING | Software platform of the device (e.g. Windows, Android, iOS, Macintosh). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `average_view_duration_percentage` | FLOAT | Average percentage of the video watched per playback. |
| `red_views` | INTEGER | Number of views by YouTube Premium members. |
| `red_watch_time_minutes` | FLOAT | Minutes YouTube Premium members spent watching. |

</details>

### Content Owner Video - End Screens (content_owner_end_screens_a1)

YouTube Analytics reporting table - Content Owner Video - End Screens. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Video - End Screens.

Table: `content_owner_end_screens_a1`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `claimed_status` (key) | STRING | Indicates the row contains only claimed-content metrics. The only valid value is claimed. |
| `uploader_type` (key) | STRING | Whether the metrics are for content uploaded by the content owner (self) or by third parties (thirdParty). |
| `live_or_on_demand` (key) | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` (key) | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` (key) | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `end_screen_element_type` (key) | STRING | Type of end screen element shown (e.g. video, playlist, website, channel, subscribe). |
| `end_screen_element_id` (key) | STRING | YouTube's unique ID for an end screen element. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `end_screen_element_clicks` | INTEGER | Number of times end screen elements were clicked. |
| `end_screen_element_impressions` | INTEGER | Number of times end screen elements were displayed. |
| `end_screen_element_click_rate` | FLOAT | End screen element clicks divided by end screen element impressions. |

</details>

### Content Owner Video - Playback Locations (content_owner_playback_location_a3)

YouTube Analytics reporting table - Content Owner Video - Playback Locations. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Video - Playback Locations.

Table: `content_owner_playback_location_a3`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `claimed_status` (key) | STRING | Indicates the row contains only claimed-content metrics. The only valid value is claimed. |
| `uploader_type` (key) | STRING | Whether the metrics are for content uploaded by the content owner (self) or by third parties (thirdParty). |
| `live_or_on_demand` | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `playback_location_type` (key) | STRING | Type of page or app where the activity occurred (e.g. watch page, embedded player, channel page, search results, Shorts feed). |
| `playback_location_detail` (key) | STRING | URL or app where playback occurred. Populated only for embedded-player playback, otherwise empty. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `average_view_duration_percentage` | FLOAT | Average percentage of the video watched per playback. |
| `red_views` | INTEGER | Number of views by YouTube Premium members. |
| `red_watch_time_minutes` | FLOAT | Minutes YouTube Premium members spent watching. |

</details>

### Content Owner Video - Subtitles (content_owner_subtitles_a3)

YouTube Analytics reporting table - Content Owner Video - Subtitles. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Video - Subtitles.

Table: `content_owner_subtitles_a3`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `claimed_status` | STRING | Indicates the row contains only claimed-content metrics. The only valid value is claimed. |
| `uploader_type` | STRING | Whether the metrics are for content uploaded by the content owner (self) or by third parties (thirdParty). |
| `live_or_on_demand` | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `subtitle_language` (key) | STRING | Closed caption language that was on for the longest part of a view. |
| `subtitle_language_autotranslated` (key) | STRING | Auto-translated closed caption language that was on for the longest part of a view. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `average_view_duration_percentage` | FLOAT | Average percentage of the video watched per playback. |
| `red_views` | INTEGER | Number of views by YouTube Premium members. |
| `red_watch_time_minutes` | FLOAT | Minutes YouTube Premium members spent watching. |

</details>

### Content Owner Video - Traffic Sources (content_owner_traffic_source_a3)

YouTube Analytics reporting table - Content Owner Video - Traffic Sources. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Video - Traffic Sources.

Table: `content_owner_traffic_source_a3`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `claimed_status` (key) | STRING | Indicates the row contains only claimed-content metrics. The only valid value is claimed. |
| `uploader_type` (key) | STRING | Whether the metrics are for content uploaded by the content owner (self) or by third parties (thirdParty). |
| `live_or_on_demand` | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `traffic_source_type` (key) | STRING | How viewers reached the content (e.g. direct, YouTube search, suggested videos, external websites, playlists, end screens). |
| `traffic_source_detail` (key) | STRING | Extra detail for some traffic source types, e.g. ad format, YouTube feature, referring channel or video ID, search term, or external page. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `average_view_duration_percentage` | FLOAT | Average percentage of the video watched per playback. |
| `red_views` | INTEGER | Number of views by YouTube Premium members. |
| `red_watch_time_minutes` | FLOAT | Minutes YouTube Premium members spent watching. |

</details>

### Content Owner Video - User Activity (content_owner_basic_a4)

YouTube Analytics reporting table - Content Owner Video - User Activity. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Video - User Activity.

Table: `content_owner_basic_a4`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `claimed_status` (key) | STRING | Indicates the row contains only claimed-content metrics. The only valid value is claimed. |
| `uploader_type` (key) | STRING | Whether the metrics are for content uploaded by the content owner (self) or by third parties (thirdParty). |
| `live_or_on_demand` (key) | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` (key) | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` (key) | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `comments` | INTEGER | Number of user comments. |
| `likes` | INTEGER | Number of positive ratings. |
| `dislikes` | INTEGER | Number of negative ratings. |
| `shares` | INTEGER | Number of times users shared the video through the Share button. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `average_view_duration_percentage` | FLOAT | Average percentage of the video watched per playback. |
| `subscribers_gained` | INTEGER | Number of times users subscribed to the channel. |
| `subscribers_lost` | INTEGER | Number of times users unsubscribed from the channel. |
| `videos_added_to_playlists` | INTEGER | Number of times videos were added to any playlist, including Watch Later (absolute count). |
| `videos_removed_from_playlists` | INTEGER | Number of times videos were removed from any playlist, including Watch Later (absolute count). |
| `red_views` | INTEGER | Number of views by YouTube Premium members. |
| `red_watch_time_minutes` | FLOAT | Minutes YouTube Premium members spent watching. |

</details>

### Content Owner Video - User Activity by Province (content_owner_province_a3)

YouTube Analytics reporting table - Content Owner Video - User Activity by Province. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Video - User Activity by Province.

Table: `content_owner_province_a3`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `claimed_status` (key) | STRING | Indicates the row contains only claimed-content metrics. The only valid value is claimed. |
| `uploader_type` (key) | STRING | Whether the metrics are for content uploaded by the content owner (self) or by third parties (thirdParty). |
| `live_or_on_demand` (key) | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` (key) | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` (key) | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `province_code` (key) | STRING | U.S. state or D.C. tied to the row's metrics, as an ISO 3166-2 code (e.g. US-MI). US-ZZ means the state could not be identified. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_views` | INTEGER | Number of views past the first frame, or where a user clicked or tapped to play. |
| `views` | INTEGER | Number of times the video was viewed. In playlist reports, counts views within the playlist context. |
| `comments` | INTEGER | Number of user comments. |
| `likes` | INTEGER | Number of positive ratings. |
| `dislikes` | INTEGER | Number of negative ratings. |
| `shares` | INTEGER | Number of times users shared the video through the Share button. |
| `watch_time_minutes` | FLOAT | Minutes users spent watching. |
| `average_view_duration_seconds` | FLOAT | Average length of video playbacks, in seconds. |
| `average_view_duration_percentage` | FLOAT | Average percentage of the video watched per playback. |
| `subscribers_gained` | INTEGER | Number of times users subscribed to the channel. |
| `subscribers_lost` | INTEGER | Number of times users unsubscribed from the channel. |
| `videos_added_to_playlists` | INTEGER | Number of times videos were added to any playlist, including Watch Later (absolute count). |
| `videos_removed_from_playlists` | INTEGER | Number of times videos were removed from any playlist, including Watch Later (absolute count). |
| `red_views` | INTEGER | Number of views by YouTube Premium members. |
| `red_watch_time_minutes` | FLOAT | Minutes YouTube Premium members spent watching. |

</details>

### Content Owner Video - Viewer Demographics (content_owner_demographics_a1)

YouTube Analytics reporting table - Content Owner Video - Viewer Demographics. Requires a Content Owner (set content_owner_id); in Channel mode (content_owner_id empty), this table is not synced. Rapport YouTube Analytics : Content Owner Video - Viewer Demographics.

Table: `content_owner_demographics_a1`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the row's metrics, from 12:00 AM to 11:59 PM Pacific time. |
| `channel_id` (key) | STRING | ID of the YouTube channel, matching the id of a channel resource in the YouTube Data API. |
| `video_id` (key) | STRING | ID of the YouTube video, matching the id of a video resource in the YouTube Data API. |
| `claimed_status` (key) | STRING | Indicates the row contains only claimed-content metrics. The only valid value is claimed. |
| `uploader_type` (key) | STRING | Whether the metrics are for content uploaded by the content owner (self) or by third parties (thirdParty). |
| `live_or_on_demand` | STRING | Whether the views happened during a live broadcast (live) or not (onDemand). |
| `subscribed_status` | STRING | Whether the viewer was subscribed to the channel at the moment of the activity (subscribed or unsubscribed). |
| `country_code` | STRING | Country tied to the row's metrics, as a two-letter ISO 3166-1 code. ZZ means the country could not be identified. |
| `age_group` (key) | STRING | Age group of logged-in viewers (AGE_13_17, AGE_18_24, AGE_25_34, AGE_35_44, AGE_45_54, AGE_55_64, AGE_65_). |
| `gender` (key) | STRING | Gender of logged-in viewers: FEMALE, MALE or GENDER_OTHER. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `views_percentage` | FLOAT | Percentage of viewers who were logged in while watching. |

</details>

<!-- End of the pre-built reports -->

### Channel mode — Video

#### channel\_annotations\_a1

Channel Video - Annotations. Official reference: [YouTube documentation](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Day of the report |
| `channel_id` | STRING | YouTube channel ID |
| `video_id` | STRING | YouTube video ID |
| `annotation_type` | STRING | Type of annotation |
| `annotation_id` | STRING | Annotation ID |

**Metrics**

| Column | Type | Description |
|---|---|---|
| `annotation_impressions` | INTEGER | Annotation impressions |
| `annotation_clickable_impressions` | INTEGER | Clickable annotation impressions |
| `annotation_clicks` | INTEGER | Annotation clicks |
| `annotation_click_through_rate` | FLOAT | Click-through rate |
| `annotation_closable_impressions` | INTEGER | Closable annotation impressions |
| `annotation_closes` | INTEGER | Annotation closes |
| `annotation_close_rate` | FLOAT | Close rate |

***

#### channel\_basic\_a3

Channel Video - Basic. Official reference: [YouTube documentation](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Day of the report |
| `channel_id` | STRING | YouTube channel ID |
| `video_id` | STRING | YouTube video ID |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND`, or `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` or `UNSUBSCRIBED` |
| `country_code` | STRING | ISO 3166-1 alpha-2 country code |

**Metrics**

| Column | Type | Description |
|---|---|---|
| `views` | INTEGER | Video views |
| `comments` | INTEGER | Comments |
| `likes` | INTEGER | Likes |
| `dislikes` | INTEGER | Dislikes |
| `videos_added_to_playlists` | INTEGER | Times video was added to a playlist |
| `videos_removed_from_playlists` | INTEGER | Times video was removed from a playlist |
| `shares` | INTEGER | Shares |
| `estimated_minutes_watched` | FLOAT | Estimated minutes watched |
| `average_view_duration` | FLOAT | Average view duration in seconds |
| `average_view_percentage` | FLOAT | Average percentage of video viewed |
| `annotation_impressions` | INTEGER | Annotation impressions |
| `annotation_clickable_impressions` | INTEGER | Clickable annotation impressions |
| `annotation_clicks` | INTEGER | Annotation clicks |
| `annotation_click_through_rate` | FLOAT | Annotation click-through rate |
| `annotation_closable_impressions` | INTEGER | Closable annotation impressions |
| `annotation_closes` | INTEGER | Annotation closes |
| `annotation_close_rate` | FLOAT | Annotation close rate |
| `card_impressions` | INTEGER | Card impressions |
| `card_clicks` | INTEGER | Card clicks |
| `card_click_rate` | FLOAT | Card click rate |
| `card_teaser_impressions` | INTEGER | Card teaser impressions |
| `card_teaser_clicks` | INTEGER | Card teaser clicks |
| `card_teaser_click_rate` | FLOAT | Card teaser click rate |
| `subscribers_gained` | INTEGER | Subscribers gained |
| `subscribers_lost` | INTEGER | Subscribers lost |

***

#### channel\_cards\_a1

Channel Video - Cards. Official reference: [YouTube documentation](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Day of the report |
| `channel_id` | STRING | YouTube channel ID |
| `video_id` | STRING | YouTube video ID |
| `card_type` | STRING | Type of card |
| `card_id` | STRING | Card ID |

**Metrics**

| Column | Type | Description |
|---|---|---|
| `card_impressions` | INTEGER | Card impressions |
| `card_clicks` | INTEGER | Card clicks |
| `card_click_rate` | FLOAT | Card click-through rate |
| `card_teaser_impressions` | INTEGER | Card teaser impressions |
| `card_teaser_clicks` | INTEGER | Card teaser clicks |
| `card_teaser_click_rate` | FLOAT | Card teaser click-through rate |

***

#### channel\_combined\_a3

Channel Video - Combined. Official reference: [YouTube documentation](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Day of the report |
| `channel_id` | STRING | YouTube channel ID |
| `video_id` | STRING | YouTube video ID |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND`, or `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` or `UNSUBSCRIBED` |
| `country_code` | STRING | ISO 3166-1 alpha-2 country code |
| `traffic_source_type` | STRING | Traffic source type |
| `traffic_source_detail` | STRING | Traffic source detail |
| `device_type` | STRING | Device type |
| `operating_system` | STRING | Operating system |
| `sharing_service` | STRING | Sharing service |
| `playback_location_type` | STRING | Playback location type |
| `playback_location_detail` | STRING | Playback location detail |

**Metrics**

| Column | Type | Description |
|---|---|---|
| `views` | INTEGER | Video views |
| `estimated_minutes_watched` | FLOAT | Estimated minutes watched |
| `average_view_duration` | FLOAT | Average view duration in seconds |
| `average_view_percentage` | FLOAT | Average percentage of video viewed |
| `comments` | INTEGER | Comments |
| `likes` | INTEGER | Likes |
| `dislikes` | INTEGER | Dislikes |
| `shares` | INTEGER | Shares |
| `subscribers_gained` | INTEGER | Subscribers gained |
| `subscribers_lost` | INTEGER | Subscribers lost |

***

#### channel\_demographics\_a1

Channel Video - Demographics. Official reference: [YouTube documentation](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Day of the report |
| `channel_id` | STRING | YouTube channel ID |
| `video_id` | STRING | YouTube video ID |
| `age_group` | STRING | Age group (e.g., `age13-17`) |
| `gender` | STRING | `MALE`, `FEMALE`, or `USER_SPECIFIED` |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND`, or `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` or `UNSUBSCRIBED` |
| `country_code` | STRING | ISO 3166-1 alpha-2 country code |

**Metrics**

| Column | Type | Description |
|---|---|---|
| `views_percentage` | FLOAT | Percentage of views from this demographic |

***

#### channel\_device\_os\_a3

Channel Video - Device & OS. Official reference: [YouTube documentation](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Day of the report |
| `channel_id` | STRING | YouTube channel ID |
| `video_id` | STRING | YouTube video ID |
| `device_type` | STRING | Device type (e.g., `MOBILE`, `DESKTOP`, `TABLET`) |
| `operating_system` | STRING | Operating system |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND`, or `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` or `UNSUBSCRIBED` |
| `country_code` | STRING | ISO 3166-1 alpha-2 country code |

**Metrics**

| Column | Type | Description |
|---|---|---|
| `views` | INTEGER | Video views |
| `estimated_minutes_watched` | FLOAT | Estimated minutes watched |

***

#### channel\_end\_screens\_a1

Channel Video - End Screens. Official reference: [YouTube documentation](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Day of the report |
| `channel_id` | STRING | YouTube channel ID |
| `video_id` | STRING | YouTube video ID |
| `end_screen_element_type` | STRING | Type of end screen element |
| `end_screen_element_id` | STRING | End screen element ID |

**Metrics**

| Column | Type | Description |
|---|---|---|
| `end_screen_element_impressions` | INTEGER | End screen element impressions |
| `end_screen_element_clicks` | INTEGER | End screen element clicks |
| `end_screen_element_click_rate` | FLOAT | End screen element click rate |

***

#### channel\_playback\_location\_a3

Channel Video - Playback Location. Official reference: [YouTube documentation](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Day of the report |
| `channel_id` | STRING | YouTube channel ID |
| `video_id` | STRING | YouTube video ID |
| `playback_location_type` | STRING | Playback location type |
| `playback_location_detail` | STRING | Playback location detail (URL or app) |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND`, or `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` or `UNSUBSCRIBED` |
| `country_code` | STRING | ISO 3166-1 alpha-2 country code |

**Metrics**

| Column | Type | Description |
|---|---|---|
| `views` | INTEGER | Video views |
| `estimated_minutes_watched` | FLOAT | Estimated minutes watched |

***

#### channel\_province\_a3

Channel Video - Province (US states). Official reference: [YouTube documentation](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Day of the report |
| `channel_id` | STRING | YouTube channel ID |
| `video_id` | STRING | YouTube video ID |
| `province` | STRING | US state code (e.g., `US-CA`) |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND`, or `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` or `UNSUBSCRIBED` |

**Metrics**

| Column | Type | Description |
|---|---|---|
| `views` | INTEGER | Video views |
| `estimated_minutes_watched` | FLOAT | Estimated minutes watched |
| `average_view_duration` | FLOAT | Average view duration in seconds |
| `average_view_percentage` | FLOAT | Average percentage of video viewed |

***

#### channel\_reach\_basic\_a1

Channel Video - Reach. Official reference: [YouTube documentation](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Day of the report |
| `channel_id` | STRING | YouTube channel ID |
| `video_id` | STRING | YouTube video ID |

**Metrics**

| Column | Type | Description |
|---|---|---|
| `video_thumbnail_impressions` | INTEGER | Thumbnail impressions |
| `video_thumbnail_impressions_ctr` | FLOAT | Thumbnail click-through rate |
| `views` | INTEGER | Video views |
| `unique_viewers` | INTEGER | Unique viewers |

***

#### channel\_reach\_combined\_a1

Channel Video - Reach Combined. Official reference: [YouTube documentation](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Day of the report |
| `channel_id` | STRING | YouTube channel ID |
| `video_id` | STRING | YouTube video ID |
| `traffic_source_type` | STRING | Traffic source type |
| `traffic_source_detail` | STRING | Traffic source detail |

**Metrics**

| Column | Type | Description |
|---|---|---|
| `video_thumbnail_impressions` | INTEGER | Thumbnail impressions |
| `video_thumbnail_impressions_ctr` | FLOAT | Thumbnail click-through rate |
| `views` | INTEGER | Video views |
| `unique_viewers` | INTEGER | Unique viewers |

***

#### channel\_sharing\_service\_a1

Channel Video - Sharing Service. Official reference: [YouTube documentation](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Day of the report |
| `channel_id` | STRING | YouTube channel ID |
| `video_id` | STRING | YouTube video ID |
| `sharing_service` | STRING | Sharing platform (e.g., `WHATSAPP`, `TWITTER`) |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND`, or `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` or `UNSUBSCRIBED` |
| `country_code` | STRING | ISO 3166-1 alpha-2 country code |

**Metrics**

| Column | Type | Description |
|---|---|---|
| `shares` | INTEGER | Shares via this service |

***

#### channel\_subtitles\_a3

Channel Video - Subtitles. Official reference: [YouTube documentation](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Day of the report |
| `channel_id` | STRING | YouTube channel ID |
| `video_id` | STRING | YouTube video ID |
| `subtitle_language` | STRING | Subtitle language code |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND`, or `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` or `UNSUBSCRIBED` |
| `country_code` | STRING | ISO 3166-1 alpha-2 country code |

**Metrics**

| Column | Type | Description |
|---|---|---|
| `views` | INTEGER | Video views with subtitles |
| `estimated_minutes_watched` | FLOAT | Estimated minutes watched with subtitles |

***

#### channel\_traffic\_source\_a3

Channel Video - Traffic Source. Official reference: [YouTube documentation](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Day of the report |
| `channel_id` | STRING | YouTube channel ID |
| `video_id` | STRING | YouTube video ID |
| `traffic_source_type` | STRING | Traffic source type |
| `traffic_source_detail` | STRING | Traffic source detail (search term, URL, etc.) |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND`, or `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` or `UNSUBSCRIBED` |
| `country_code` | STRING | ISO 3166-1 alpha-2 country code |

**Metrics**

| Column | Type | Description |
|---|---|---|
| `views` | INTEGER | Video views |
| `estimated_minutes_watched` | FLOAT | Estimated minutes watched |

***

### Channel mode — Audience Retention

#### audience\_retention

Channel Video - Audience Retention. Official reference: [YouTube documentation](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Day of the report |
| `video_id` | STRING | YouTube video ID |
| `elapsed_video_time_ratio` | FLOAT | Point in video (0.0 = start, 1.0 = end) |

**Metrics**

| Column | Type | Description |
|---|---|---|
| `audience_watch_ratio` | FLOAT | Ratio of viewers still watching at this point |
| `relative_retention_performance` | FLOAT | Retention compared to similar videos |

***

### Channel mode — Playlist

#### playlist\_basic\_a2

Channel Playlist - Basic. Official reference: [YouTube documentation](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Day of the report |
| `channel_id` | STRING | YouTube channel ID |
| `playlist_id` | STRING | YouTube playlist ID |
| `video_id` | STRING | YouTube video ID |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND`, or `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` or `UNSUBSCRIBED` |
| `country_code` | STRING | ISO 3166-1 alpha-2 country code |

**Metrics**

| Column | Type | Description |
|---|---|---|
| `views` | INTEGER | Video views in playlist context |
| `playlist_starts` | INTEGER | Times the playlist was started |
| `estimated_minutes_watched` | FLOAT | Estimated minutes watched |
| `average_time_in_playlist` | FLOAT | Average time spent in the playlist |
| `average_view_duration` | FLOAT | Average view duration in seconds |
| `average_view_percentage` | FLOAT | Average percentage of video viewed |

***

#### playlist\_combined\_a2

Channel Playlist - Combined. Official reference: [YouTube documentation](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Day of the report |
| `channel_id` | STRING | YouTube channel ID |
| `playlist_id` | STRING | YouTube playlist ID |
| `video_id` | STRING | YouTube video ID |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND`, or `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` or `UNSUBSCRIBED` |
| `country_code` | STRING | ISO 3166-1 alpha-2 country code |
| `traffic_source_type` | STRING | Traffic source type |
| `traffic_source_detail` | STRING | Traffic source detail |
| `device_type` | STRING | Device type |
| `operating_system` | STRING | Operating system |

**Metrics**

| Column | Type | Description |
|---|---|---|
| `views` | INTEGER | Video views in playlist context |
| `playlist_starts` | INTEGER | Times the playlist was started |
| `estimated_minutes_watched` | FLOAT | Estimated minutes watched |
| `average_time_in_playlist` | FLOAT | Average time spent in the playlist |

***

#### playlist\_device\_os\_a2

Channel Playlist - Device & OS. Official reference: [YouTube documentation](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Day of the report |
| `channel_id` | STRING | YouTube channel ID |
| `playlist_id` | STRING | YouTube playlist ID |
| `video_id` | STRING | YouTube video ID |
| `device_type` | STRING | Device type |
| `operating_system` | STRING | Operating system |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND`, or `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` or `UNSUBSCRIBED` |
| `country_code` | STRING | ISO 3166-1 alpha-2 country code |

**Metrics**

| Column | Type | Description |
|---|---|---|
| `views` | INTEGER | Video views in playlist context |
| `playlist_starts` | INTEGER | Times the playlist was started |
| `estimated_minutes_watched` | FLOAT | Estimated minutes watched |

***

#### playlist\_playback\_location\_a2

Channel Playlist - Playback Location. Official reference: [YouTube documentation](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Day of the report |
| `channel_id` | STRING | YouTube channel ID |
| `playlist_id` | STRING | YouTube playlist ID |
| `video_id` | STRING | YouTube video ID |
| `playback_location_type` | STRING | Playback location type |
| `playback_location_detail` | STRING | Playback location detail |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND`, or `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` or `UNSUBSCRIBED` |
| `country_code` | STRING | ISO 3166-1 alpha-2 country code |

**Metrics**

| Column | Type | Description |
|---|---|---|
| `views` | INTEGER | Video views in playlist context |
| `playlist_starts` | INTEGER | Times the playlist was started |
| `estimated_minutes_watched` | FLOAT | Estimated minutes watched |

***

#### playlist\_province\_a2

Channel Playlist - Province (US states). Official reference: [YouTube documentation](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Day of the report |
| `channel_id` | STRING | YouTube channel ID |
| `playlist_id` | STRING | YouTube playlist ID |
| `video_id` | STRING | YouTube video ID |
| `province` | STRING | US state code (e.g., `US-CA`) |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND`, or `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` or `UNSUBSCRIBED` |

**Metrics**

| Column | Type | Description |
|---|---|---|
| `views` | INTEGER | Video views in playlist context |
| `playlist_starts` | INTEGER | Times the playlist was started |
| `estimated_minutes_watched` | FLOAT | Estimated minutes watched |

***

#### playlist\_traffic\_source\_a2

Channel Playlist - Traffic Source. Official reference: [YouTube documentation](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

**Dimensions**

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Day of the report |
| `channel_id` | STRING | YouTube channel ID |
| `playlist_id` | STRING | YouTube playlist ID |
| `video_id` | STRING | YouTube video ID |
| `traffic_source_type` | STRING | Traffic source type |
| `traffic_source_detail` | STRING | Traffic source detail |
| `live_or_on_demand` | STRING | `LIVE`, `ON_DEMAND`, or `ALL` |
| `subscribed_status` | STRING | `SUBSCRIBED` or `UNSUBSCRIBED` |
| `country_code` | STRING | ISO 3166-1 alpha-2 country code |

**Metrics**

| Column | Type | Description |
|---|---|---|
| `views` | INTEGER | Video views in playlist context |
| `playlist_starts` | INTEGER | Times the playlist was started |
| `estimated_minutes_watched` | FLOAT | Estimated minutes watched |

***

## Scheduling

| Setting | Default | Options |
|---|---|---|
| **Frequency** | Daily | Daily |
| **Sync time** | 3:00 AM | — |
| **Lookback window** | 7 days | 3, 7, 14, 30 days |
| **Historical load** | Up to 2 years | 3, 6, 12, 24 months or custom dates |

{% hint style="info" %}
YouTube Reporting API data is typically available with a 2–3 day delay. The lookback window ensures recent days are backfilled on each sync.
{% endhint %}

***

## Notes

* **Reporting API vs Data API**: Analytics tables (`channel_basic_a3`, `playlist_basic_a2`, etc.) come from the YouTube Reporting API and contain daily aggregated metrics. Metadata tables (`channel`, `video`, `playlist`) come from the YouTube Data API v3 and are refreshed daily.
* **Content Owner mode**: If you have access to a YouTube Content Owner (MCN), you can also sync `content_owner_*` report variants which aggregate data across all managed channels.
* **Data delay**: YouTube Reporting API reports are typically finalized 2–3 days after the reporting date.
* **Quota limits**: The YouTube Data API v3 has a daily quota of 10,000 units per project. Large channels with many videos may approach this limit.

<details>

<summary>Need help?</summary>

For additional assistance, please consult our comprehensive documentation at [https://docs.quanti.io](https://docs.quanti.io/)

</details>
