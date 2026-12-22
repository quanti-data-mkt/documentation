---
description: 'Follow our setup guide to connect Facebook Organic to QUANTI:'
---

# Facebook Organic

<a href="https://dbdiagram.io/e/6943dbc1e4bb1dd3a98c5af8/6944301ee4bb1dd3a9961b6b" class="button primary" data-icon="table-tree">Prebuilt reports and definition  </a>

***

## Prerequisites

Before connecting Facebook Organic to QUANTI, ensure you have:

* **Facebook Page Access**: Administrator or Editor access to the Facebook Page(s) you want to connect
* **Facebook Business Account**: A Facebook Business account linked to your Page(s)
* **Active Facebook Page**: Your Page must have published content to retrieve insights

***

## Setup Instructions

{% stepper %}
{% step %}
### Authorize Facebook Connection

* Click on **Connect to Facebook**
* You will be redirected to Facebook's authorization page
* Log in with your Facebook account credentials
* Review and accept the requested permissions:
* Click **Continue** to grant access
{% endstep %}

{% step %}
### **Connector Information**

* **Connector Name**: Define a unique name for your connector
* **Dataset ID**: Specify the BigQuery dataset ID where tables will be created
  * The dataset will be created automatically if it doesn't exist
* Click **Next**
{% endstep %}

{% step %}
### Select Facebook Page(s)

* After authorization, you'll see a list of your Facebook Pages
* Select the Page(s) you want to connect to QUANTI
* You can select multiple Pages to track organic content from different sources
* Click **Next**
{% endstep %}

{% step %}
### Select Prebuilt reports

* Review the available Prebuilt reports (see section below for details)
* All tables are selected by default - you can deselect tables you don't need
* Recommended: Keep all tables enabled for complete organic performance tracking
* Click **Next**
{% endstep %}

{% step %}
### **Finish setup**

* Define a sync period and a lookback window - Click save
* For the first sync, you have the following options:
  * Activate auto-sync for recurring syncs based on your sync settings by clicking the switch button
  * Launch a historical data recovery by choosing your desired dates in the historical data tab
  * Launch a manual sync immediately by clicking the Sync now button
* Wait for the sync to complete. Then navigate to your data warehouse to verify that tables are populated
* Check the connector dashboard for sync status and any potential errors
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 6 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Lifetime page info

Basic information about Facebook Pages.

Table: `lifetime_page_info`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `page_id` (key) | STRING | The ID representing a Facebook Page. |
| `page_name` (key) | STRING | The name of the Page. |
| `category` (key) | STRING | The Page's category, such as Product/Service or Computers/Technology. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `fan_count` (key) | INTEGER | The number of users who like the Page. |
| `followers_count` (key) | INTEGER | The number of Page followers. |

</details>

### Lifetime Post Insights

Lifetime engagement metrics for individual posts (API v24.0 compatible).

Table: `lifetime_post_insights`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `post_id` (key) | STRING | The ID of the Page post. |
| `reactions_like` (key) | INTEGER | Number of 'like' reactions on the post, extracted from post_reactions_by_type_total. |
| `reactions_love` (key) | INTEGER | Number of 'love' reactions on the post, extracted from post_reactions_by_type_total. |
| `reactions_wow` (key) | INTEGER | Number of 'wow' reactions on the post, extracted from post_reactions_by_type_total. |
| `reactions_haha` (key) | INTEGER | Number of 'haha' reactions on the post, extracted from post_reactions_by_type_total. |
| `reactions_sorry` (key) | INTEGER | Number of 'sorry' reactions on the post, extracted from post_reactions_by_type_total. |
| `reactions_anger` (key) | INTEGER | Number of 'anger' reactions on the post, extracted from post_reactions_by_type_total. |
| `activity_like` (key) | INTEGER | Number of 'like' stories created about the post, extracted from post_activity_by_action_type. |
| `activity_share` (key) | INTEGER | Number of 'share' stories created about the post, extracted from post_activity_by_action_type. |
| `activity_comment` (key) | INTEGER | Number of 'comment' stories created about the post, extracted from post_activity_by_action_type. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `post_total_media_view_unique` (key) | INTEGER | The number of total unique media viewers for the post (lifetime). |
| `post_clicks` (key) | INTEGER | The number of times people clicked anywhere on the post without generating a story (lifetime). |
| `post_reactions` (key) | STRING | Total reactions to the post, broken down by reaction type (post_reactions_by_type_total, lifetime). |
| `post_activity_by_action` (key) | STRING | The number of stories created about the Page post, grouped by action type (post_activity_by_action_type, lifetime). |

</details>

### Lifetime video insights

Lifetime performance metrics for video posts (cumulative, not daily).

Table: `lifetime_video_insights`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `video_id` (key) | STRING | The ID of the Page video. |
| `likes_by_reaction_type` (key) | STRING | Reels metric: the number of likes on a reel (post_video_likes_by_reaction_type, lifetime). |
| `social_actions` (key) | STRING | Reels metric combining the number of comments on a reel with the number of times it was shared (post_video_social_actions, lifetime). |
| `video_reactions_like` (key) | INTEGER | Number of 'like' likes/reactions on the video, extracted from post_video_likes_by_reaction_type. |
| `video_reactions_love` (key) | INTEGER | Number of 'love' likes/reactions on the video, extracted from post_video_likes_by_reaction_type. |
| `video_reactions_wow` (key) | INTEGER | Number of 'wow' likes/reactions on the video, extracted from post_video_likes_by_reaction_type. |
| `video_reactions_haha` (key) | INTEGER | Number of 'haha' likes/reactions on the video, extracted from post_video_likes_by_reaction_type. |
| `video_reactions_sorry` (key) | INTEGER | Number of 'sorry' likes/reactions on the video, extracted from post_video_likes_by_reaction_type. |
| `video_reactions_anger` (key) | INTEGER | Number of 'anger' likes/reactions on the video, extracted from post_video_likes_by_reaction_type. |
| `video_actions_like` (key) | INTEGER | Number of 'like' social actions on the video, extracted from post_video_social_actions. |
| `video_actions_share` (key) | INTEGER | Number of 'share' social actions on the video, extracted from post_video_social_actions. |
| `video_actions_comment` (key) | INTEGER | Number of 'comment' social actions on the video, extracted from post_video_social_actions. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `total_plays` (key) | INTEGER | The number of times the reel starts playing after an impression has been counted (fb_reels_total_plays, lifetime). Replays within the same session are included. |
| `impressions_unique` (key) | INTEGER | The number of distinct people who saw the reel at least once (post_impressions_unique, lifetime). The figure is estimated. |
| `avg_time_watched_ms` (key) | INTEGER | Average video watch time in milliseconds (post_video_avg_time_watched). |
| `total_view_time_ms` (key) | INTEGER | Total video watch time in milliseconds, including short views and replays (post_video_view_time). |
| `replay_count` (key) | INTEGER | The number of times the reel starts to play again after an initial play (fb_reels_replay_count). |

</details>

### Page post

Posts published on Facebook Pages.

Table: `page_posts`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `post_id` (key) | STRING | The ID of the Page post. |
| `message` (key) | STRING | The message written in the post. |
| `created_time` (key) | TIMESTAMP | The time the post was published. |
| `permalink_url` (key) | STRING | The permanent static URL to the post on www.facebook.com. |

</details>

## Fact tables

### Daily page insight

Daily insights metrics for Facebook Pages.

Table: `daily_page_insights`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Date the metric value applies to. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `page_media_view` | INTEGER | The number of times your content was played or displayed. Content includes videos, posts, stories and ads. |
| `page_total_media_view_unique` | INTEGER | The number of total unique media viewers for the Page. |
| `page_post_engagements` | INTEGER | The number of times people engaged with your posts through reactions, comments, shares and more. |
| `page_follows` | INTEGER | The Page's total followers: people who started following minus those who unfollowed since the Page was created. |

</details>

### Daily page views

Daily page views metrics.

Table: `daily_page_views`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Date the metric value applies to. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `page_views_total` | INTEGER | The number of times the Page's profile was viewed by logged-in and logged-out people. |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Data Refresh**: Facebook Organic data is typically updated once per day
* **Historical Limitations**: Facebook's API has limitations on historical data retrieval. Some metrics may only be available for the last 90 days
* **Lifetime vs Daily Metrics**: Note that video insights and post insights are lifetime/cumulative metrics, while page insights are aggregated daily
* **JSON Fields**: Some fields (reactions, activities) are stored as JSON strings for flexible analysis
* **API Rate Limits**: Facebook enforces rate limits on API requests. QUANTI automatically manages these limits to ensure reliable data extraction
* **Video Detection**: Only posts identified as video content will appear in the `lifetime_video_insights` table

***

## Troubleshooting

<details>

<summary>Connection Issues</summary>

* Verify that your Facebook Business account has proper permissions
* Ensure your Page is not restricted or deactivated
* Check that API permissions haven't been revoked

</details>

<details>

<summary>Missing Data</summary>

* Some metrics may not be available for all post types
* Historical data older than 90 days may be limited
* Private or unpublished posts won't be included

</details>

<details>

<summary>Need Help?</summary>

Contact QUANTI support at support@quanti.io or consult our comprehensive documentation at https://www.quanti.io/learn

</details>
