---
description: 'Follow our setup guide to connect Instagram Business to QUANTI:'
---

# Instagram Business

<a href="https://dbdiagram.io/e/69443544e4bb1dd3a996a990/69443574e4bb1dd3a996ae40" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Prerequisites

Before connecting Instagram Business to QUANTI, ensure you have:

* **Instagram Business or Creator account**: Your Instagram profile must be converted to a Business or Creator account. Personal accounts are not supported.
* **Facebook Page connection**: Your Instagram account must be linked to a Facebook Page.
* **Facebook Business Manager access**: You need administrator rights on the Facebook Page connected to your Instagram account.
* **Published content**: Your profile should have published media to retrieve media and comment insights.

***

## Setup Instructions

{% stepper %}
{% step %}
#### Authorize your Facebook connection

* Click **Continue with Facebook** (Instagram Business relies on Facebook's authentication)
* You will be redirected to Facebook's authorization page
* Log in with the Facebook account that manages your Instagram Business Page
* Review and accept the requested permissions for Instagram data access
{% endstep %}

{% step %}
#### Select your Instagram Business account(s)

* QUANTI lists the Instagram Business accounts linked to the Facebook Pages you manage
* Select the account(s) you want to connect — multiple accounts can be synced through the same connector
* Click **Next**
{% endstep %}

{% step %}
#### Select pre-built reports

* Review the available pre-built reports (see section below for details)
* All reports are selected by default — deselect any you don't need
* Click **Next**
{% endstep %}

{% step %}
#### Connector Information

* **Connector Name**: Define a unique name for your connector
* **Dataset ID**: Specify the BigQuery dataset ID where tables will be created
  * The dataset will be created automatically if it doesn't exist
* Click **Next**
{% endstep %}

{% step %}
#### Finish setup

* Define a sync frequency (daily, weekly, or monthly) and a lookback window (1, 3, 5, 7, 14, or 30 days — default 7 days)
* For the first sync, you have the following options:
  * Activate auto-sync for recurring syncs by clicking the switch button
  * Launch a historical data recovery — quick options of 3, 6, or 12 months, or a custom date range up to 730 days
  * Launch a manual sync immediately by clicking **Sync now**
* Wait for the sync to complete, then check your data warehouse to verify that tables are populated
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 5 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Lifetime media insights

Lifetime insights for each media (reach, total_interactions, saves, likes, comments, shares, views).

Table: `lifetime_media_insights`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `media_id` (key) | STRING | The unique identifier of the media object. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `reach` (key) | INTEGER | Number of unique accounts that have seen the media at least once. Estimated. |
| `total_interactions` (key) | INTEGER | Likes, saves, comments and shares on the media, minus unlikes, unsaves and deleted comments. |
| `saved` (key) | INTEGER | The number of times an Instagram user saved the media. |
| `likes` (key) | INTEGER | Number of likes on the media object. |
| `comments` (key) | INTEGER | Number of comments on the media object. |
| `shares` (key) | INTEGER | The number of shares of the reel. |
| `views` (key) | INTEGER | Total number of times the media has been played on Instagram. |

</details>

### Lifetime user history

Daily snapshot of Instagram account metrics (followers, media count, profile info).

Table: `lifetime_user_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `instagram_id` (key) | STRING | The ID of the Instagram user (app-scoped). |
| `username` (key) | STRING | The Instagram username of the account. |
| `name` (key) | STRING | The Instagram profile name. |
| `biography` (key) | STRING | The profile bio text. |
| `website` (key) | STRING | The website URL on the profile. |
| `profile_picture_url` (key) | STRING | The URL of the profile picture. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `followers_count` (key) | INTEGER | Total number of Instagram users following the account. |
| `follows_count` (key) | INTEGER | Total number of Instagram users the account follows. |
| `media_count` (key) | INTEGER | Total number of media published on the account. |

</details>

### Media comments

Comments on published media.

Table: `media_comments`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `comment_id` (key) | STRING | The ID of the comment. |
| `media_id` (key) | STRING | The unique identifier of the media object the comment was posted on. |
| `text` (key) | STRING | The content of the comment. |
| `timestamp` (key) | TIMESTAMP | ISO 8601 date and time the comment was created. |
| `username` (key) | STRING | The Instagram username (handle) of the author of the comment. |
| `hidden` (key) | BOOLEAN | True if the comment is hidden, false otherwise. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `like_count` (key) | INTEGER | The number of likes on the comment. |

</details>

### Media history

History of published media with metadata (type, caption, permalink, engagement).

Table: `media_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `media_id` (key) | STRING | The unique identifier of the media object. |
| `caption` (key) | STRING | The media's text caption. |
| `media_type` (key) | STRING | The format of the media: CAROUSEL_ALBUM, IMAGE or VIDEO. |
| `media_product_type` (key) | STRING | The surface where the media is published: AD, FEED, STORY or REELS. |
| `media_url` (key) | STRING | The link to the media file. |
| `thumbnail_url` (key) | STRING | The URL of a preview image, available only for VIDEO media. |
| `permalink` (key) | STRING | The permanent URL to the media. |
| `timestamp` (key) | TIMESTAMP | ISO 8601 timestamp of when the media was created (UTC by default). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `like_count` (key) | INTEGER | The number of likes on the media, including likes on comment replies. May be omitted if the owner hid like counts. |
| `comments_count` (key) | INTEGER | The number of comments on the media, including replies to comments. |

</details>

## Fact tables

### Daily user insights

Daily user insights metrics (reach, profile views, website clicks, follower count, total interactions, views).

Table: `daily_user_insights`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Date the metric value applies to. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `reach` | INTEGER | The number of unique accounts that have seen your content at least once, including in ads. Estimated. |
| `profile_views` | INTEGER |  |
| `website_clicks` | INTEGER |  |
| `follower_count` | INTEGER |  |
| `total_interactions` | INTEGER | Total of post, story, reels, video and live video interactions, including interactions on boosted content. |
| `views` | INTEGER | The number of times your content (reels, posts, stories) was played or displayed. |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Data refresh**: Syncs run daily (default), weekly, or monthly, with a default lookback window of 7 days to capture retroactive metric adjustments.
* **Historical data**: Historical recovery is available up to **730 days** (~24 months). Media insights are only retrievable for media published within the last 2 years, per Instagram Graph API limitations.
* **`views` metric**: Since April 21, 2025, Instagram consolidated `impressions`, `plays`, and `video_views` into a single `views` metric, available for FEED, REELS, and STORY media. `impressions` and `video_views` are no longer collected as they are deprecated on the Graph API.
* **`total_interactions`**: Replaces the deprecated `engagement` metric and aggregates likes, comments, saves, and shares.
* **Metric delay**: Some insights can take up to 48 hours to become available via the Instagram Graph API.
* **Timestamps**: Timestamps returned by the API are normalized to RFC3339 format (e.g. `2024-11-15T10:30:00Z`).
* **Custom reports**: This connector does not support custom queries. Only the pre-built reports above are available.

***

## Troubleshooting

<details>

<summary>Connection Issues</summary>

* Verify that your Instagram account is converted to a Business or Creator account
* Ensure your Instagram account is properly linked to a Facebook Page
* Check that you have administrator rights on the Facebook Page connected to your Instagram account
* Verify that API permissions haven't been revoked in your Facebook account settings

</details>

<details>

<summary>Missing Data</summary>

* Media insights are only available for media published within the last 2 years
* Historical recovery beyond 730 days is not supported by the Instagram Graph API
* `impressions` and `video_views` are deprecated and will not appear in any table — use `reach` and `views` instead
* Some metrics may take up to 48 hours to appear after publication

</details>

<details>

<summary>Need Help?</summary>

Contact QUANTI support at [support@quanti.io](mailto:support@quanti.io) or consult our comprehensive documentation at [www.quanti.io/learn](https://www.quanti.io/learn)

</details>
