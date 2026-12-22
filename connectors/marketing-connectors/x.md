---
description: 'Follow our setup guide to connect X Ads to QUANTI:'
---

# X Ads

{% hint style="info" %}
This connector is currently in **beta**. It uses the [X Ads API v12](https://developer.x.com/en/docs/x-ads-api) via OAuth 1.0a.
{% endhint %}

<a href="https://dbdiagram.io/e/6a9ab9a550ad2c46dc403b31/6a9ab9b95450bea1beef25a1" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Overview

The X Ads connector pulls campaign management data and performance analytics from your X Ads account into your data warehouse. It covers the full advertising hierarchy — from account configuration down to individual promoted tweets — along with tweet content and media assets.

Data is split into two types:

* **History tables** (SCD Type 2) — capture every change to campaigns, ad groups, creatives and account settings over time by appending a new row whenever `updated_at` changes.
* **Stats tables** — daily performance metrics at campaign, line item, and promoted tweet level, refreshed with a configurable lookback window.

***

## Prerequisites

* An active **X Ads account**
* Access to the account as **Account Admin** or higher

No developer app or API keys are required — authentication is handled via OAuth 1.0a directly in the setup flow.

***

## Setup Instructions

{% stepper %}
{% step %}
**Connect your X account**

Click **Connect with X** and authorize QUANTI: to access your X Ads account. You will be redirected to X to approve the connection, then returned to QUANTI:.
{% endstep %}

{% step %}
**Select your Ad Accounts**

Choose one or more X Ads accounts to sync. Each selected account will be synchronized independently.
{% endstep %}

{% step %}
**Select your Prebuilt reports**

Choose which prebuilt reports to activate. You can enable all reports or select only those relevant to your use case. See the [Prebuilt Reports](#pre-built-reports) section for a description of each table.
{% endstep %}

{% step %}
**Name your connector**

Give the connector a unique name within your QUANTI: project, then click **Create**.
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 16 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Account History

History of X Ads account settings and configuration. A new row is captured whenever updated_at changes (SCD Type 2). Track how account configuration (name, timezone, approval status, industry) evolves over time.

Table: `account_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` (key) | STRING | Unique identifier of the X Ads account |
| `updated_at` (key) | TIMESTAMP | Last update date of the account (key field for historization) |
| `name` | STRING | Display name of the account |
| `business_name` | STRING | Legal business name associated with the account |
| `timezone` | STRING | Account timezone (e.g. America/Los_Angeles) |
| `timezone_switch_at` | TIMESTAMP | Date of last timezone change |
| `created_at` | TIMESTAMP | Account creation date |
| `approval_status` | STRING | Account approval status (e.g. ACCEPTED) |
| `deleted` | BOOLEAN | Whether the account has been deleted |
| `business_id` | STRING | ID of the associated business entity |
| `industry_type` | STRING | Industry category of the account |

</details>

### Account Media History

History of account-level media assets (preroll/interstitial) — SCD Type 2 on updated_at. Track account creative assets over time.

Table: `account_media_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` (key) | STRING | X Ads account id (injected) |
| `account_media_id` (key) | STRING | Account media object id |
| `updated_at` (key) | TIMESTAMP | Last update date (historization key) |
| `media_key` | STRING | Media key of associated library asset (normalized from video_id) |
| `creative_type` | STRING | Creative format type |
| `deleted` | BOOLEAN | Whether deleted |
| `created_at` | TIMESTAMP | Creation date |

</details>

### Campaign History

History of campaign settings, budget and status (SCD Type 2 on updated_at). Track how campaigns evolve: budget changes, pauses, schedule edits.

Table: `campaign_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` (key) | STRING | X Ads account id (injected) |
| `campaign_id` (key) | STRING | Campaign id (base-36) |
| `updated_at` (key) | TIMESTAMP | Last update date (historization key) |
| `name` | STRING | Campaign display name |
| `entity_status` | STRING | Advertiser-set status |
| `effective_status` | STRING | Effective serving status |
| `servable` | BOOLEAN | Whether the campaign can serve |
| `funding_instrument_id` | STRING | Funding instrument id |
| `daily_budget_amount_local_micro` | INTEGER | Daily budget in micros |
| `total_budget_amount_local_micro` | INTEGER | Total budget cap in micros |
| `standard_delivery` | BOOLEAN | Even delivery pacing enabled |
| `start_time` | TIMESTAMP | Scheduled start time |
| `end_time` | TIMESTAMP | Scheduled end time (null = no end) |
| `duration_in_days` | INTEGER | Duration in days |
| `frequency_cap` | INTEGER | Max times an ad is shown to a user |
| `purchase_order_number` | STRING | Insertion order reference |
| `currency` | STRING | ISO 4217 currency code |
| `created_at` | TIMESTAMP | Creation date |
| `deleted` | BOOLEAN | Whether deleted |

</details>

### Line Item History

History of ad group targeting, bidding and status (SCD Type 2 on updated_at). Track targeting and bidding strategy changes over time.

Table: `line_item_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` (key) | STRING | X Ads account id (injected) |
| `line_item_id` (key) | STRING | Line item id (base-36) |
| `updated_at` (key) | TIMESTAMP | Last update date (historization key) |
| `campaign_id` | STRING | Parent campaign id |
| `name` | STRING | Line item display name |
| `entity_status` | STRING | Advertiser-set status |
| `product_type` | STRING | Promoted product type |
| `objective` | STRING | Campaign objective |
| `placements` | STRING | JSON array of placements |
| `bid_type` | STRING | Bid type (legacy) |
| `bid_strategy` | STRING | Bid strategy |
| `bid_amount_local_micro` | INTEGER | Bid amount in micros |
| `automatically_select_bid` | BOOLEAN | Auto bid selection |
| `charge_by` | STRING | Billing event |
| `bid_unit` | STRING | Unit used for bidding |
| `optimization` | STRING | Delivery optimization strategy |
| `total_budget_amount_local_micro` | INTEGER | Total budget cap in micros |
| `start_time` | TIMESTAMP | Scheduled start time |
| `end_time` | TIMESTAMP | Scheduled end time (null = no end) |
| `duration_in_days` | INTEGER | Duration in days |
| `frequency_cap` | INTEGER | Max times an ad is shown to a user |
| `categories` | STRING | JSON array of IAB category codes |
| `advertiser_domain` | STRING | Advertiser website domain |
| `primary_web_event_tag` | STRING | Primary web event tag id |
| `ios_app_store_identifier` | STRING | iOS App Store id (MAP) |
| `android_app_store_identifier` | STRING | Android app id (MAP) |
| `currency` | STRING | ISO 4217 currency code |
| `created_at` | TIMESTAMP | Creation date |
| `deleted` | BOOLEAN | Whether deleted |

</details>

### Media Creative History

History of associations between line items and account media (SCD Type 2 on updated_at). Reconstruct active creatives per line item over time.

Table: `media_creative_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` (key) | STRING | X Ads account id (injected) |
| `media_creative_id` (key) | STRING | Media creative association id |
| `updated_at` (key) | TIMESTAMP | Last update date (historization key) |
| `line_item_id` | STRING | Associated line item id |
| `account_media_id` | STRING | Account media asset id used as creative |
| `entity_status` | STRING | Serving status |
| `approval_status` | STRING | Review status |
| `deleted` | BOOLEAN | Whether deleted |
| `created_at` | TIMESTAMP | Creation date |

</details>

### Media Library

Catalog of all media assets (images, videos, GIFs) in the account (current state). Reference of account media assets, joinable to tweets and creatives.

Table: `media_library`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` (key) | STRING | X Ads account id (injected) |
| `media_key` (key) | STRING | Unique media asset id (type_prefix_media_id) |
| `name` | STRING | User-defined name |
| `file_name` | STRING | Original file name |
| `description` | STRING | User-defined description |
| `title` | STRING | User-defined title |
| `media_type` | STRING | Media type (VIDEO, IMAGE, GIF) |
| `media_category` | STRING | Media category (e.g. TWEET_IMAGE) — not served on every asset |
| `media_url` | STRING | Public URL of the media asset |
| `media_status` | STRING | Processing status |
| `tweeted` | BOOLEAN | Used in at least one tweet |
| `deleted` | BOOLEAN | Whether deleted |
| `duration` | INTEGER | Duration in ms (null for images) |
| `aspect_ratio` | STRING | Aspect ratio (videos/GIFs) |
| `original_width` | INTEGER | Source width in pixels — undocumented API field, served in practice |
| `original_height` | INTEGER | Source height in pixels — undocumented API field, served in practice |
| `poster_media_key` | STRING | Media key of the video thumbnail |
| `poster_media_url` | STRING | Public URL of the video thumbnail |
| `created_at` | TIMESTAMP | Added to library date |
| `updated_at` | TIMESTAMP | Last updated date |

</details>

### Promoted Tweet History

History of promoted tweets and their status (SCD Type 2 on updated_at). Track which tweets were promoted, on which ad groups, with which status.

Table: `promoted_tweet_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` (key) | STRING | X Ads account id (injected) |
| `promoted_tweet_id` (key) | STRING | Promoted tweet association id (base-36) |
| `updated_at` (key) | TIMESTAMP | Last update date (historization key) |
| `tweet_id` | STRING | Underlying tweet (X post) id |
| `line_item_id` | STRING | Parent line item id |
| `entity_status` | STRING | Serving status |
| `approval_status` | STRING | Review approval status |
| `created_at` | TIMESTAMP | Association creation date |
| `deleted` | BOOLEAN | Whether disassociated |

</details>

### Tweet

Content and metadata of all tweets (organic and sponsored). Entities denormalized into child tables. Analyze tweet content promoted on X Ads.

Table: `tweet`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` (key) | STRING | X Ads account id (injected) |
| `tweet_id` (key) | STRING | Tweet (X post) id |
| `full_text` | STRING | Full text content |
| `lang` | STRING | Language (ISO 639-1) |
| `tweet_type` | STRING | PUBLISHED, SCHEDULED, DRAFT |
| `nullcast` | BOOLEAN | Promoted-only (not on organic timeline) |
| `source` | STRING | Client application used |
| `favorite_count` | INTEGER | Number of likes |
| `retweet_count` | INTEGER | Number of retweets |
| `conversation_settings` | STRING | Who can reply |
| `in_reply_to_status_id` | STRING | Reply-to tweet id |
| `in_reply_to_user_id` | STRING | Reply-to user id |
| `in_reply_to_screen_name` | STRING | Reply-to screen name |
| `created_at` | TIMESTAMP | Tweet creation date |

</details>

### Tweet Hashtag

Hashtags extracted from tweet entities (one row per hashtag). Analyze hashtags used in promoted tweets.

Table: `tweet_hashtag`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` (key) | STRING | X Ads account id (injected) |
| `tweet_id` (key) | STRING | Parent tweet id |
| `text` (key) | STRING | Hashtag text without # |

</details>

### Tweet Media

Media assets attached to tweets, extracted from entities (one row per media). Analyze media attached to promoted tweets.

Table: `tweet_media`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` (key) | STRING | X Ads account id (injected) |
| `tweet_id` (key) | STRING | Parent tweet id |
| `media_id` (key) | STRING | Media asset id |
| `media_url_https` | STRING | HTTPS URL of the media |
| `media_type` | STRING | photo, video, animated_gif |
| `width` | INTEGER | Width in pixels |
| `height` | INTEGER | Height in pixels |

</details>

### Tweet Symbol

Cashtags extracted from tweet entities (one row per symbol). Analyze cashtags used in promoted tweets.

Table: `tweet_symbol`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` (key) | STRING | X Ads account id (injected) |
| `tweet_id` (key) | STRING | Parent tweet id |
| `text` (key) | STRING | Cashtag symbol without $ |

</details>

### Tweet URL

URLs extracted from tweet entities (one row per URL). Analyze links in promoted tweets.

Table: `tweet_url`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` (key) | STRING | X Ads account id (injected) |
| `tweet_id` (key) | STRING | Parent tweet id |
| `url` (key) | STRING | Shortened t.co URL |
| `expanded_url` | STRING | Fully resolved destination URL |
| `display_url` | STRING | Display-friendly URL |

</details>

### Tweet User Mention

User mentions extracted from tweet entities (one row per mention). Analyze accounts mentioned in promoted tweets.

Table: `tweet_user_mention`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` (key) | STRING | X Ads account id (injected) |
| `tweet_id` (key) | STRING | Parent tweet id |
| `user_id` (key) | STRING | Mentioned user id |
| `name` | STRING | Display name of mentioned user |
| `screen_name` | STRING | @handle of mentioned user |

</details>

## Fact tables

### Campaign Stats

Daily performance metrics at campaign level (async analytics). Analyze daily campaign performance.

Table: `campaign_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Date of the metrics |
| `account_id` (key) | STRING | X Ads account id (injected) |
| `campaign_id` (key) | STRING | campaign_id (from job) |
| `placement` (key) | STRING | Placement (ALL_ON_TWITTER, PUBLISHER_NETWORK) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of times the ad was displayed |
| `engagements` | INTEGER | Total number of interactions |
| `clicks` | INTEGER | Total number of clicks |
| `url_clicks` | INTEGER | Number of clicks on URLs in the ad |
| `card_engagements` | INTEGER | Interactions with the attached card |
| `likes` | INTEGER | Number of likes (favorites) |
| `replies` | INTEGER | Number of replies |
| `retweets` | INTEGER | Number of retweets |
| `follows` | INTEGER | New followers gained from the ad |
| `profile_visits` | INTEGER | Visits to the advertiser's profile |
| `hashtag_clicks` | INTEGER | Clicks on hashtags in the ad |
| `billed_engagements` | INTEGER | Number of billable engagement actions |
| `billed_charge_local_micro` | INTEGER | Total spend in local currency, in micros |
| `video_total_views` | INTEGER | Video views (>=50% in-view for 2s, MRC) |
| `video_3s100pct_views` | INTEGER | Video views (100% in-view for >=3s) |
| `video_views_25` | INTEGER | Views to 25% completion |
| `video_views_50` | INTEGER | Views to 50% completion |
| `video_views_75` | INTEGER | Views to 75% completion |
| `video_views_100` | INTEGER | Views to 100% completion |
| `video_content_starts` | INTEGER | Times video content started |
| `video_6s_views` | INTEGER | Video views lasting >=6s |

</details>

### Line Item Stats

Daily performance metrics at line item level (async analytics). Analyze daily line item performance.

Table: `line_item_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Date of the metrics |
| `account_id` (key) | STRING | X Ads account id (injected) |
| `line_item_id` (key) | STRING | line_item_id (from job) |
| `placement` (key) | STRING | Placement (ALL_ON_TWITTER, PUBLISHER_NETWORK) |
| `campaign_id` | STRING | Parent campaign id (enriched from line_item_history) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of times the ad was displayed |
| `engagements` | INTEGER | Total number of interactions |
| `clicks` | INTEGER | Total number of clicks |
| `url_clicks` | INTEGER | Number of clicks on URLs in the ad |
| `card_engagements` | INTEGER | Interactions with the attached card |
| `likes` | INTEGER | Number of likes (favorites) |
| `replies` | INTEGER | Number of replies |
| `retweets` | INTEGER | Number of retweets |
| `follows` | INTEGER | New followers gained from the ad |
| `profile_visits` | INTEGER | Visits to the advertiser's profile |
| `hashtag_clicks` | INTEGER | Clicks on hashtags in the ad |
| `billed_engagements` | INTEGER | Number of billable engagement actions |
| `billed_charge_local_micro` | INTEGER | Total spend in local currency, in micros |
| `video_total_views` | INTEGER | Video views (>=50% in-view for 2s, MRC) |
| `video_3s100pct_views` | INTEGER | Video views (100% in-view for >=3s) |
| `video_views_25` | INTEGER | Views to 25% completion |
| `video_views_50` | INTEGER | Views to 50% completion |
| `video_views_75` | INTEGER | Views to 75% completion |
| `video_views_100` | INTEGER | Views to 100% completion |
| `video_content_starts` | INTEGER | Times video content started |
| `video_6s_views` | INTEGER | Video views lasting >=6s |

</details>

### Promoted Tweet Stats

Daily performance metrics at promoted tweet level (async analytics). Analyze daily promoted tweet performance.

Table: `promoted_tweet_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Date of the metrics |
| `account_id` (key) | STRING | X Ads account id (injected) |
| `promoted_tweet_id` (key) | STRING | promoted_tweet_id (from job) |
| `placement` (key) | STRING | Placement (ALL_ON_TWITTER, PUBLISHER_NETWORK) |
| `tweet_id` | STRING | Underlying tweet id (enriched) |
| `line_item_id` | STRING | Parent line item id (enriched) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of times the ad was displayed |
| `engagements` | INTEGER | Total number of interactions |
| `clicks` | INTEGER | Total number of clicks |
| `url_clicks` | INTEGER | Number of clicks on URLs in the ad |
| `card_engagements` | INTEGER | Interactions with the attached card |
| `likes` | INTEGER | Number of likes (favorites) |
| `replies` | INTEGER | Number of replies |
| `retweets` | INTEGER | Number of retweets |
| `follows` | INTEGER | New followers gained from the ad |
| `profile_visits` | INTEGER | Visits to the advertiser's profile |
| `hashtag_clicks` | INTEGER | Clicks on hashtags in the ad |
| `billed_engagements` | INTEGER | Number of billable engagement actions |
| `billed_charge_local_micro` | INTEGER | Total spend in local currency, in micros |
| `video_total_views` | INTEGER | Video views (>=50% in-view for 2s, MRC) |
| `video_3s100pct_views` | INTEGER | Video views (100% in-view for >=3s) |
| `video_views_25` | INTEGER | Views to 25% completion |
| `video_views_50` | INTEGER | Views to 50% completion |
| `video_views_75` | INTEGER | Views to 75% completion |
| `video_views_100` | INTEGER | Views to 100% completion |
| `video_content_starts` | INTEGER | Times video content started |
| `video_6s_views` | INTEGER | Video views lasting >=6s |

</details>

<!-- End of the pre-built reports -->

## Scheduling

| Setting | Options |
|---|---|
| **Frequency** | Daily (recommended) or Weekly |
| **Lookback window** | 1, 3, 7, 14, or 30 days |
| **Historical load** | Up to 730 days (≈2 years) |

{% hint style="info" %}
Stats tables use a **delete-insert** strategy on the lookback window: each run deletes and reloads the selected period to account for delayed reporting from X. History (dimension) tables use **append-only** insertion based on `updated_at`.
{% endhint %}

***

## Troubleshooting

<details>

<summary>OAuth authorization fails or expires</summary>

X OAuth 1.0a tokens do not expire automatically, but they can be revoked by the user or by X (e.g. after a password change). If the connector reports an authentication error, reconnect your X account from the connector's **Settings** tab.

</details>

<details>

<summary>Some prebuilt tables are empty after the first run</summary>

Certain tables (e.g. `tweet_hashtag`, `tweet_symbol`) only contain data if the corresponding entities exist in your promoted tweets. An empty table for a newly connected account is expected if no such content has been promoted.

</details>

<details>

<summary>Stats show a discrepancy with the X Ads interface</summary>

X applies late attribution corrections within a 30-day window. Use a lookback of at least 7 days to capture these adjustments. For month-over-month comparisons, a 30-day lookback is recommended.

</details>

<details>

<summary>Need help?</summary>

Contact QUANTI: support at support@quanti.io or consult our documentation at https://www.quanti.io/learn

</details>
