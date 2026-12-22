---
description: 'Follow our setup guide to connect Pinterest to QUANTI:'
---

# Pinterest

<a href="https://dbdiagram.io/e/68e7ba6bd2b621e42211ab2b/68e7be77d2b621e422129949" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Prerequisites

Before connecting Pinterest Ads to QUANTI, ensure you have:

* **Pinterest Business Account**: A Pinterest Business account with active advertising campaigns
* **Ad Account Access**: Admin or Analyst access to the Pinterest Ad Account(s) you want to connect
* **Active Campaigns**: At least one active or historical advertising campaign to retrieve performance data
* **API Access**: Your Pinterest account must have API access enabled (automatically granted for Business accounts)

***

## Setup Instructions

{% stepper %}
{% step %}
**Authorize Pinterest Connection**

* Click on **Connect to Pinterest**
* You will be redirected to Pinterest's authorization page
* Log in with your Pinterest Business account credentials
* Review and accept the requested permissions:
  * See all of your advertising data, including ads, ad groups, campaigns etc
  * Afficher vos comptes utilisateurs et vos abonnés
* Click **Allow** to grant access
{% endstep %}

{% step %}
**Connector Information**

* **Connector Name**: Define a unique name for your connector
* **Dataset ID**: Specify the BigQuery dataset ID where tables will be created
  * The dataset will be created automatically if it doesn't exist
* Click **Next**
{% endstep %}

{% step %}
**Select Account(s)**

* Select the account(s) you want to connect to QUANTI
* You can select multiple Ad Accounts to track performance across different accounts
* Click **Next**
{% endstep %}

{% step %}
**Select Queries**

* Review the available Prebuilt reports
* All tables are selected by default - you can deselect tables you don't need
* Click **Next**
{% endstep %}

{% step %}
**Attribution Settings** _(optional)_

Configure how Pinterest attributes conversions in your report tables. These three fields are optional — leaving them blank preserves the current behavior (Pinterest API defaults apply).

| Field | API parameter | Allowed values | Default |
|---|---|---|---|
| **Click Attribution Window** | `click_window_days` | 1 / 7 / 30 / 60 | 30 |
| **View Attribution Window** | `view_window_days` | 1 / 7 / 30 / 60 | 1 |
| **Conversion Report Time** | `conversion_report_time` | `TIME_OF_AD_ACTION` / `TIME_OF_CONVERSION` | `TIME_OF_AD_ACTION` |

{% hint style="warning" %}
**View Attribution Window cannot exceed Click Attribution Window.** Valid combinations (click, view) are: (60, 60) (60, 30) (60, 7) (60, 1) (30, 30) (30, 7) (30, 1) (7, 7) (7, 1) (1, 1).
{% endhint %}

{% hint style="info" %}
**Conversion Report Time** controls the date used to report conversions:
* `TIME_OF_AD_ACTION` — conversion is reported on the date the user interacted with the ad (default)
* `TIME_OF_CONVERSION` — conversion is reported on the date the user completed the conversion

These settings only affect **Campaign Report**, **Ad Group Report**, and **Pin Promotion Report**. History/dimension tables are not impacted.
{% endhint %}
{% endstep %}

{% step %}
**Finish Setup**

* Define a sync period and a lookback window
* Click **Save**
* For the first sync, you have the following options:
  * Activate auto-sync for recurring syncs based on your sync settings by clicking the switch button
  * Launch a historical data recovery by choosing your desired dates in the historical data tab
  * Launch a manual sync immediately by clicking the **Sync now** button
* Wait for the sync to complete
* Navigate to your data warehouse to verify that tables are populated
* Check the connector dashboard for sync status and any potential errors
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 10 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Ad Group History

Attributes information at ad group level. Track the status and attributes of Pinterest ad groups day by day.

Table: `ad_group_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_group_id` (key) | STRING | ID of the ad group. |
| `ad_group_name` | STRING | Name of the ad group. |
| `status` | STRING | Ad group status. |
| `budget` | INTEGER | Ad group budget in micro currency. |
| `bid_amount` | INTEGER | Bid price in micro currency. |
| `optimization_goal` | STRING |  |
| `budget_type` | STRING | Budget type: DAILY (daily spend will not exceed the budget) or LIFETIME. |
| `start_time` | TIMESTAMP | Scheduled start time of the ad group, Unix timestamp. |
| `end_time` | TIMESTAMP | Scheduled end time of the ad group, Unix timestamp. |
| `targeting_spec` | STRING | Targeting specification of the ad group. |
| `lifetime_frequency_cap` | INTEGER | Limit on the number of times a promoted pin from this ad group can be impressed by a Pinner within the past rolling 30 days (CPM ad groups only). |
| `tracking_urls` | STRING | Tracking URLs of the ad group. |
| `auto_targeting_enabled` | BOOLEAN | Whether auto-targeting (Performance+ targeting) is enabled for the ad group. |
| `placement_group` | STRING | Placement group of the ad group. |
| `pacing_delivery_type` | STRING | Ad group pacing delivery type: ACCELERATED (budget spent as fast as possible) or STANDARD (spent smoothly over a day). |
| `campaign_id` | STRING | ID of the campaign. |
| `billable_event` | STRING | Billable event of the ad group. |
| `bid_strategy_type` | STRING | Bid strategy type of the ad group. |
| `created_time` | TIMESTAMP | Ad group creation time. |
| `updated_time` (key) | TIMESTAMP | Ad group last update time. |

</details>

### Advertiser History

Attributes information at advertiser level. Track the status and attributes of Pinterest ad accounts (advertisers) day by day.

Table: `advertiser_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `advertiser_id` (key) | STRING | ID of the advertiser (ad account). |
| `name` | STRING | Name of the ad account. |
| `country` | STRING | Country of the ad account. |
| `currency` | STRING | Currency of the ad account. |
| `permissions` | STRING |  |
| `created_time` | TIMESTAMP | Ad account creation time. |
| `updated_time` (key) | TIMESTAMP | Ad account last update time. |

</details>

### Campaign History

Attributes information at campaign level. Track the status and attributes of Pinterest campaigns day by day.

Table: `campaign_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | STRING | ID of the campaign. |
| `advertiser_id` (key) | STRING | ID of the advertiser (ad account). |
| `campaign_name` | STRING | Name of the campaign. |
| `status` | STRING | Campaign status. |
| `lifetime_spend_cap` | INTEGER | Lifetime spend cap of the campaign, in micro currency. |
| `daily_spend_cap` | INTEGER | Daily spend cap of the campaign, in micro currency. |
| `order_line_id` | STRING | Order line ID that appears on the invoice. |
| `tracking_urls` | STRING | Tracking URLs of the campaign. |
| `start_time` | TIMESTAMP | Scheduled start time of the campaign, Unix timestamp. |
| `end_time` | TIMESTAMP | Scheduled end time of the campaign, Unix timestamp. |
| `objective_type` | STRING | Advertiser campaign objective type. |
| `created_time` | TIMESTAMP | Campaign creation time. |
| `updated_time` (key) | TIMESTAMP | Campaign last update time. |

</details>

### Pin History

Editorial and creative attributes of the Pin behind a Pinterest ad (title, description, alt text, dominant color, format, origin board). Describe the creative and editorial attributes of the Pin behind a Pinterest ad, as a complement to Pin Promotion History.

Table: `pin_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Unique identifier of the Pin |
| `created_at` | TIMESTAMP | Creation date of the Pin |
| `title` | STRING | Title of the Pin |
| `description` | STRING | Editorial description of the Pin |
| `link` | STRING | Destination URL carried by the Pin |
| `dominant_color` | STRING | Dominant color of the image, hex format (e.g. #6E7874) |
| `alt_text` | STRING | Alternative text (accessibility/SEO) |
| `creative_type` | STRING | Pin format: REGULAR, VIDEO, CAROUSEL, MAX_VIDEO, SHOPPING, COLLECTION, IDEA |
| `board_id` | STRING | Board the Pin is saved to |
| `board_section_id` | STRING | Board section, if applicable |
| `board_owner_username` | STRING | Username of the board owner (flattened from the nested board_owner.username object, not confirmed in sandbox) |
| `parent_pin_id` | STRING | ID of the source Pin if this Pin was saved from another Pin |
| `is_standard` | BOOLEAN | Whether the Pin is "standard" as defined by Pinterest |
| `has_been_promoted` | BOOLEAN | Whether the Pin has ever been promoted as an ad |
| `media_type` | STRING | Media type of the Pin: image / video / multi_image (flattened from the nested media.media_type object) |
| `note` | STRING | Private note on the Pin, if present |

</details>

### Pin Media

Media asset metadata of the Pin (media type, video/idea-pin attributes: duration, cover image, format). Describe the Pin's media asset (type, video duration, Idea Pin attributes) to match the creative with its performance.

Table: `pin_media`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `pin_id` (key) | STRING | Identifier of the parent Pin |
| `media_type` | STRING | Media type: image / video / multi_image (flattened from the nested media.media_type object) |
| `cover_image_url` | STRING | Thumbnail/cover URL, notably for videos and Idea Pins |
| `duration` | INTEGER | Duration in milliseconds for video media |
| `item_type` | STRING | Item type for multi-page Pins (Idea Pin): VIDEO, IMAGE |
| `title` | STRING | Title carried at the media level (distinct from the Pin title, relevant for multi-page Idea Pins) |
| `description` | STRING | Description carried at the media level |
| `link` | STRING | Link carried at the media level, if different from the Pin link |
| `height` | INTEGER | Height of the source media in pixels |
| `width` | INTEGER | Width of the source media in pixels |

</details>

### Pin Media Image

Available image renditions (sizes) of the Pin's media, with URL, width and height per size. Expose the Pin's image resolution variants for display/preview in a dashboard, without calling the API again.

Table: `pin_media_image`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `pin_id` (key) | STRING | Identifier of the parent Pin |
| `image_size_label` (key) | STRING | Key of the media.images dictionary identifying the resolution (e.g. 150x150, 400x300, 600x, 1200x, originals) — nested field name, not a value |
| `url` | STRING | Direct URL of the image at this resolution |
| `width` | INTEGER | Width in pixels of this variant |
| `height` | INTEGER | Height in pixels of this variant |

</details>

### Pin Promotion History

Attributes information at pin promotion level. Track the status and attributes of Pinterest promoted pins (ads) day by day.

Table: `pin_promotion_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `pin_promotion_id` (key) | STRING | ID of the ad (promoted pin). |
| `ad_group_id` (key) | STRING | ID of the ad group. |
| `pin_id` (key) | STRING | ID of the Pin. |
| `status` | STRING | Ad status. |
| `destination_url` | STRING | Destination URL of the ad. |
| `name` | STRING | Name of the ad. |
| `tracking_urls` | STRING | Tracking URLs of the ad. |
| `view_tracking_url` | STRING | Tracking URL for ad impressions. |
| `click_tracking_url` | STRING | Tracking URL for ad clicks. |
| `creative_type` | STRING | Ad creative type. |
| `created_time` | TIMESTAMP | Pin creation time. Unix timestamp in seconds. |
| `updated_time` (key) | TIMESTAMP | Ad last update time. |

</details>

## Fact tables

### Ad Group Report

Performance metrics aggregated at ad group level. Track and analyze advertising performance metrics for ad groups including spend, impressions, clicks, conversions and engagement data.

Table: `ad_group_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Date of the performance metrics |
| `ad_group_id` (key) | STRING | Unique identifier for the ad group |
| `campaign_id` (key) | STRING | Parent campaign identifier |
| `advertiser_id` (key) | STRING | Advertiser account identifier |
| `ad_group_name` | STRING | Display name of the ad group |
| `campaign_name` | STRING | Display name of the parent campaign |
| `ad_group_entity_status` | STRING | Current status of the ad group |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `spend_in_micro_dollar` | INTEGER | Total advertising spend in microdollars |
| `spend_in_dollar` | FLOAT | Total advertising spend in dollars |
| `paid_impression` | INTEGER | Number of paid impressions |
| `impression_1` | INTEGER | Paid impressions within attribution window |
| `impression_1_gross` | INTEGER | Gross paid impressions including invalid traffic |
| `impression_2` | INTEGER | Earned impressions from organic engagement |
| `clickthrough_1` | INTEGER | Paid clicks within attribution window |
| `clickthrough_1_gross` | INTEGER | Gross paid clicks including invalid traffic |
| `clickthrough_2` | INTEGER | Earned clicks from organic engagement |
| `total_clickthrough` | INTEGER | Total clicks from paid and earned sources |
| `total_impression` | INTEGER | Total impressions from paid and earned sources |
| `ctr` | FLOAT | Paid click-through rate |
| `ctr_2` | FLOAT | Earned click-through rate |
| `ectr` | FLOAT | Effective click-through rate |
| `cpc_in_micro_dollar` | FLOAT | Cost per click in microdollars |
| `ecpc_in_micro_dollar` | FLOAT | Effective cost per click in microdollars |
| `ecpc_in_dollar` | FLOAT | Effective cost per click in dollars |
| `cpm_in_micro_dollar` | FLOAT | Cost per thousand impressions in microdollars |
| `cpm_in_dollar` | FLOAT | Cost per thousand impressions in dollars |
| `ecpm_in_micro_dollar` | FLOAT | Effective cost per thousand impressions in microdollars |
| `outbound_click_1` | INTEGER | Paid outbound clicks to destination URL |
| `outbound_click_2` | INTEGER | Earned outbound clicks to destination URL |
| `engagement_1` | INTEGER | Paid engagement actions |
| `engagement_2` | INTEGER | Earned engagement actions |
| `total_engagement` | INTEGER | Total engagement from paid and earned sources |
| `engagement_rate` | FLOAT | Rate of engagement relative to impressions |
| `eengagement_rate` | FLOAT | Effective engagement rate |
| `ecpe_in_dollar` | FLOAT | Effective cost per engagement in dollars |
| `repin_1` | INTEGER | Paid repins within attribution window |
| `repin_2` | INTEGER | Earned repins from organic engagement |
| `repin_rate` | FLOAT | Rate of repins relative to impressions |
| `total_impression_user` | INTEGER | Total unique users who saw impressions |
| `total_impression_frequency` | FLOAT | Average frequency of impressions per user |
| `cost_per_outbound_click_in_dollar` | FLOAT | Cost per outbound click in dollars |
| `total_conversions` | INTEGER | Total conversion events tracked |
| `total_engagement_signup` | INTEGER | Total signup conversions from engagement |
| `total_engagement_checkout` | INTEGER | Total checkout conversions from engagement |
| `total_engagement_lead` | INTEGER | Total lead conversions from engagement |
| `total_click_signup` | INTEGER | Total signup conversions from clicks |
| `total_click_checkout` | INTEGER | Total checkout conversions from clicks |
| `total_click_lead` | INTEGER | Total lead conversions from clicks |
| `total_view_signup` | INTEGER | Total signup conversions from views |
| `total_view_checkout` | INTEGER | Total checkout conversions from views |
| `total_view_lead` | INTEGER | Total lead conversions from views |
| `total_engagement_checkout_value_in_micro_dollar` | INTEGER | Total checkout value from engagement in microdollars |
| `total_click_checkout_value_in_micro_dollar` | INTEGER | Total checkout value from clicks in microdollars |
| `total_view_checkout_value_in_micro_dollar` | INTEGER | Total checkout value from views in microdollars |
| `total_signup` | INTEGER | Total signup conversions across all sources |
| `total_checkout` | INTEGER | Total checkout conversions across all sources |
| `total_lead` | INTEGER | Total lead conversions across all sources |
| `total_signup_value_in_micro_dollar` | INTEGER | Total signup value in microdollars |
| `total_checkout_value_in_micro_dollar` | INTEGER | Total checkout value in microdollars |
| `web_sessions_1` | INTEGER | Web sessions from paid sources |
| `web_sessions_2` | INTEGER | Web sessions from earned sources |
| `video_3sec_views_2` | INTEGER | Earned video views of 3+ seconds |
| `video_p100_complete_2` | INTEGER | Earned complete video views at 100% |
| `total_video_3sec_views` | INTEGER | Total video views of 3+ seconds |
| `total_video_p100_complete` | INTEGER | Total complete video views at 100% |
| `checkout_roas` | FLOAT | Return on ad spend for checkout conversions |

</details>

### Campaign Report

Advertising report at campaign level. Analyze ad performance at the campaign level (spend, impressions, clicks, conversions).

Table: `campaign_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | STRING | ID of the campaign. |
| `advertiser_id` (key) | STRING | ID of the advertiser (ad account). |
| `ad_account_id` | STRING | ID of the advertiser (ad account). |
| `pin_promotion_id` (key) | STRING | ID of the ad (promoted pin). |
| `ad_id` | STRING | ID of the ad. |
| `ad_group_id` | STRING | ID of the ad group. |
| `campaign_entity_status` | STRING | Campaign entity status as an integer: 1 Active, 2 Paused, 3 Archived. |
| `campaign_objective_type` | STRING |  |
| `ad_group_name` | STRING | Name of the ad group. |
| `ad_group_budget_type` | STRING | Budget type of the ad group: DAILY or LIFETIME. |
| `ad_group_budget_in_local_currency` | FLOAT |  |
| `ad_group_entity_status` | STRING | Ad group entity status as an integer: 1 Active, 2 Paused, 3 Archived. |
| `ad_group_bid_multiplier` | FLOAT | Bid multiplier of the ad group (value between 0.1 and 10.0). |
| `promo_id` | STRING |  |
| `promo_name` | STRING |  |
| `order_line_id` | STRING | Order line ID that appears on the invoice. |
| `order_line_name` | STRING |  |
| `ad_name` | STRING | Name of the ad. |
| `campaign_lifetime_spend_cap` | FLOAT |  |
| `ad_group_optimization` | STRING |  |
| `campaign_brand_label` | STRING |  |
| `campaign_daily_spend_cap` | FLOAT |  |
| `campaign_budget_optimization` | STRING | Whether campaign budget optimization is enabled (campaign automatically generates ad group budgets). |
| `product_group_ad_image_tag` | STRING |  |
| `video_length` | FLOAT |  |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `spend_in_micro_dollar` | FLOAT | Spend (micro-dollars: value in the advertiser profile's currency divided by 1,000,000). |
| `paid_impression` | FLOAT |  |
| `spend_in_dollar` | FLOAT |  |
| `cpc_in_micro_dollar` | FLOAT | Cost per click (micro-dollars: value in the advertiser profile's currency divided by 1,000,000). |
| `ecpc_in_micro_dollar` | FLOAT | Effective cost per click (micro-dollars: value in the advertiser profile's currency divided by 1,000,000). |
| `ecpc_in_dollar` | FLOAT |  |
| `ctr` | FLOAT |  |
| `engagement_1` | FLOAT | Engagements on the ad: saves, Pin clicks, outbound clicks, carousel card swipes and collections secondary creative clicks (first-order ad event). |
| `engagement_2` | FLOAT | Engagements on saved instances of the ad: saves, Pin clicks, outbound clicks, carousel card swipes and collections secondary creative clicks (earned (downstream) event on saved instances of the ad; advertisers are not billed for earned activity). |
| `ecpe_in_dollar` | FLOAT |  |
| `engagement_rate` | FLOAT | Total engagements divided by the total number of times the Pins were seen. |
| `eengagement_rate` | FLOAT |  |
| `ecpm_in_micro_dollar` | FLOAT | Effective cost per thousand impressions (micro-dollars: value in the advertiser profile's currency divided by 1,000,000). |
| `repin_rate` | FLOAT | Save rate: total saves divided by the total number of times the Pins were on screen. |
| `ctr_2` | FLOAT |  |
| `cpm_in_micro_dollar` | FLOAT | Cost per thousand impressions (micro-dollars: value in the advertiser profile's currency divided by 1,000,000). |
| `cpm_in_dollar` | FLOAT |  |
| `clickthrough_1` | FLOAT | Pin clicks on the ad that open it in closeup (first-order ad event). |
| `repin_1` | FLOAT | Number of times people saved the ad to a board (first-order ad event). |
| `impression_1` | FLOAT | Number of times the ad was on screen (first-order ad event). |
| `impression_1_gross` | FLOAT |  |
| `clickthrough_1_gross` | FLOAT |  |
| `outbound_click_1` | FLOAT | Actions that lead people to a destination off Pinterest (first-order ad event). |
| `clickthrough_2` | FLOAT | Earned Pin clicks: Pin clicks on ads saved to another person's board (earned (downstream) event on saved instances of the ad; advertisers are not billed for earned activity). |
| `repin_2` | FLOAT | Number of times people saved saved instances of the ad to a board (earned (downstream) event on saved instances of the ad; advertisers are not billed for earned activity). |
| `impression_2` | FLOAT | Number of times saved instances of the ad were on screen (earned (downstream) event on saved instances of the ad; advertisers are not billed for earned activity). |
| `outbound_click_2` | FLOAT | Actions that lead people to a destination off Pinterest from saved instances of the ad (earned (downstream) event on saved instances of the ad; advertisers are not billed for earned activity). |
| `total_clickthrough` | FLOAT |  |
| `total_impression` | FLOAT |  |
| `total_impression_user` | FLOAT |  |
| `total_impression_frequency` | FLOAT |  |
| `cost_per_outbound_click_in_dollar` | FLOAT |  |
| `cost_per_outbound_click_in_dollar_1` | FLOAT |  |
| `total_engagement_signup` | FLOAT | Total engagement-through conversions of type signup. |
| `total_engagement_checkout` | FLOAT | Total engagement-through conversions of type checkout. |
| `total_engagement_lead` | FLOAT | Total engagement-through conversions of type lead. |
| `total_click_signup` | FLOAT | Total click-through conversions of type signup. |
| `total_click_checkout` | FLOAT | Total click-through conversions of type checkout. |
| `total_click_add_to_cart` | FLOAT | Total click-through conversions of type add to cart. |
| `total_click_lead` | FLOAT | Total click-through conversions of type lead. |
| `total_view_signup` | FLOAT | Total view-through conversions of type signup. |
| `total_view_checkout` | FLOAT | Total view-through conversions of type checkout. |
| `total_view_add_to_cart` | FLOAT | Total view-through conversions of type add to cart. |
| `total_view_lead` | FLOAT | Total view-through conversions of type lead. |
| `total_conversions` | FLOAT | Total number of conversions for the reporting period. |
| `total_engagement_signup_value_in_micro_dollar` | FLOAT | Total order value of engagement-through conversions of type signup, in micro currency (millionths of the advertiser's currency unit). |
| `total_engagement_checkout_value_in_micro_dollar` | FLOAT | Total order value of engagement-through conversions of type checkout, in micro currency (millionths of the advertiser's currency unit). |
| `total_click_signup_value_in_micro_dollar` | FLOAT | Total order value of click-through conversions of type signup, in micro currency (millionths of the advertiser's currency unit). |
| `total_click_checkout_value_in_micro_dollar` | FLOAT | Total order value of click-through conversions of type checkout, in micro currency (millionths of the advertiser's currency unit). |
| `total_view_signup_value_in_micro_dollar` | FLOAT | Total order value of view-through conversions of type signup, in micro currency (millionths of the advertiser's currency unit). |
| `total_view_checkout_value_in_micro_dollar` | FLOAT | Total order value of view-through conversions of type checkout, in micro currency (millionths of the advertiser's currency unit). |
| `web_sessions_1` | FLOAT |  |
| `web_sessions_2` | FLOAT |  |
| `total_page_visit` | FLOAT | Total page visit conversions (all attribution types). |
| `total_signup` | FLOAT | Total signup conversions (all attribution types). |
| `total_checkout` | FLOAT | Total checkout conversions (all attribution types). |
| `total_custom` | FLOAT | Total custom conversions (all attribution types). |
| `total_lead` | FLOAT | Total lead conversions (all attribution types). |
| `total_signup_value_in_micro_dollar` | FLOAT | Total order value of signup conversions, in micro currency (millionths of the advertiser's currency unit). |
| `total_checkout_value_in_micro_dollar` | FLOAT | Total order value of checkout conversions, in micro currency (millionths of the advertiser's currency unit). |
| `total_custom_value_in_micro_dollar` | FLOAT | Total order value of custom conversions, in micro currency (millionths of the advertiser's currency unit). |
| `page_visit_cost_per_action` | FLOAT |  |
| `page_visit_roas` | FLOAT |  |
| `checkout_roas` | FLOAT |  |
| `custom_roas` | FLOAT |  |
| `video_3sec_views_2` | FLOAT |  |
| `video_p100_complete_2` | FLOAT |  |
| `video_p0_combined_2` | FLOAT |  |
| `video_p25_combined_2` | FLOAT |  |
| `video_p50_combined_2` | FLOAT |  |
| `video_p75_combined_2` | FLOAT |  |
| `video_p95_combined_2` | FLOAT |  |
| `video_spend_in_dollar` | FLOAT |  |
| `ecpv_in_dollar` | FLOAT |  |
| `ecpcv_in_dollar` | FLOAT |  |
| `ecpcv_p95_in_dollar` | FLOAT |  |
| `total_video_3sec_views` | FLOAT |  |
| `total_video_p100_complete` | FLOAT |  |
| `total_video_p0_combined` | FLOAT |  |
| `total_video_p25_combined` | FLOAT |  |
| `total_video_p50_combined` | FLOAT |  |
| `total_video_p75_combined` | FLOAT |  |
| `total_video_p95_combined` | FLOAT |  |
| `total_video_mrc_views` | FLOAT |  |
| `total_video_avg_watchtime_in_second` | FLOAT |  |
| `total_repin_rate` | FLOAT |  |
| `inapp_checkout_cost_per_action` | FLOAT |  |
| `total_offline_checkout` | FLOAT |  |
| `idea_pin_product_tag_visit_1` | FLOAT |  |
| `idea_pin_product_tag_visit_2` | FLOAT |  |
| `total_idea_pin_product_tag_visit` | FLOAT |  |
| `leads` | FLOAT |  |
| `cost_per_lead` | FLOAT |  |
| `quiz_completed` | FLOAT |  |
| `quiz_pin_result_open` | FLOAT |  |
| `quiz_completion_rate` | FLOAT |  |
| `showcase_pin_clickthrough` | FLOAT |  |
| `showcase_subpage_clickthrough` | FLOAT |  |
| `showcase_subpin_clickthrough` | FLOAT |  |
| `showcase_subpage_impression` | FLOAT |  |
| `showcase_subpin_impression` | FLOAT |  |
| `showcase_subpage_swipe_left` | FLOAT |  |
| `showcase_subpage_swipe_right` | FLOAT |  |
| `showcase_subpin_swipe_left` | FLOAT |  |
| `showcase_subpin_swipe_right` | FLOAT |  |
| `showcase_subpage_repin` | FLOAT |  |
| `showcase_subpin_repin` | FLOAT |  |
| `showcase_subpage_closeup` | FLOAT |  |
| `showcase_card_thumbnail_swipe_forward` | FLOAT |  |
| `showcase_card_thumbnail_swipe_backward` | FLOAT |  |
| `showcase_average_subpage_closeup_per_session` | FLOAT |  |
| `total_checkout_conversion_rate` | FLOAT |  |
| `total_view_category_conversion_rate` | FLOAT |  |
| `total_add_to_cart_conversion_rate` | FLOAT |  |
| `total_signup_conversion_rate` | FLOAT |  |
| `total_page_visit_conversion_rate` | FLOAT |  |
| `total_lead_conversion_rate` | FLOAT |  |
| `total_search_conversion_rate` | FLOAT |  |
| `total_watch_video_conversion_rate` | FLOAT |  |
| `total_unknown_conversion_rate` | FLOAT |  |
| `total_custom_conversion_rate` | FLOAT |  |

</details>

### Pin Promotion Report

Advertising report at pin promotion level. Analyze ad performance at the pin promotion level (spend, impressions, clicks, conversions).

Table: `pin_promotion_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_group_id` | STRING | ID of the ad group. |
| `advertiser_id` (key) | STRING | ID of the advertiser (ad account). |
| `campaign_id` (key) | STRING | ID of the campaign. |
| `pin_promotion_id` (key) | STRING | ID of the ad (promoted pin). |
| `ad_group_name` | STRING | Name of the ad group. |
| `campaign_name` | STRING | Name of the campaign. |
| `ad_name` | STRING | Name of the ad. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `campaign_daily_spend_cap` | INTEGER |  |
| `campaign_lifetime_spend_cap` | INTEGER |  |
| `clickthrough_1` | INTEGER | Pin clicks on the ad that open it in closeup (first-order ad event). |
| `clickthrough_1_gross` | INTEGER |  |
| `clickthrough_2` | INTEGER | Earned Pin clicks: Pin clicks on ads saved to another person's board (earned (downstream) event on saved instances of the ad; advertisers are not billed for earned activity). |
| `cpc_in_micro_dollar` | FLOAT | Cost per click (micro-dollars: value in the advertiser profile's currency divided by 1,000,000). |
| `cpm_in_micro_dollar` | FLOAT | Cost per thousand impressions (micro-dollars: value in the advertiser profile's currency divided by 1,000,000). |
| `ctr` | FLOAT |  |
| `ctr_2` | FLOAT |  |
| `ecpc_in_micro_dollar` | FLOAT | Effective cost per click (micro-dollars: value in the advertiser profile's currency divided by 1,000,000). |
| `ecpm_in_micro_dollar` | FLOAT | Effective cost per thousand impressions (micro-dollars: value in the advertiser profile's currency divided by 1,000,000). |
| `ectr` | FLOAT |  |
| `engagement_1` | INTEGER | Engagements on the ad: saves, Pin clicks, outbound clicks, carousel card swipes and collections secondary creative clicks (first-order ad event). |
| `engagement_2` | INTEGER | Engagements on saved instances of the ad: saves, Pin clicks, outbound clicks, carousel card swipes and collections secondary creative clicks (earned (downstream) event on saved instances of the ad; advertisers are not billed for earned activity). |
| `impression_1` | INTEGER | Number of times the ad was on screen (first-order ad event). |
| `impression_1_gross` | INTEGER |  |
| `impression_2` | INTEGER | Number of times saved instances of the ad were on screen (earned (downstream) event on saved instances of the ad; advertisers are not billed for earned activity). |
| `outbound_click_1` | INTEGER | Actions that lead people to a destination off Pinterest (first-order ad event). |
| `outbound_click_2` | INTEGER | Actions that lead people to a destination off Pinterest from saved instances of the ad (earned (downstream) event on saved instances of the ad; advertisers are not billed for earned activity). |
| `paid_impression` | INTEGER |  |
| `pin_id` | INTEGER | ID of the Pin. |
| `repin_1` | INTEGER | Number of times people saved the ad to a board (first-order ad event). |
| `repin_2` | INTEGER | Number of times people saved saved instances of the ad to a board (earned (downstream) event on saved instances of the ad; advertisers are not billed for earned activity). |
| `spend_in_micro_dollar` | INTEGER | Spend (micro-dollars: value in the advertiser profile's currency divided by 1,000,000). |
| `total_checkout` | INTEGER | Total checkout conversions (all attribution types). |
| `total_checkout_value_in_micro_dollar` | INTEGER | Total order value of checkout conversions, in micro currency (millionths of the advertiser's currency unit). |
| `total_conversions` | INTEGER | Total number of conversions for the reporting period. |
| `total_engagement` | INTEGER |  |
| `total_impression_frequency` | FLOAT |  |
| `total_impression_user` | INTEGER |  |
| `total_engagement_checkout_value_in_micro_dollar` | INTEGER | Total order value of engagement-through conversions of type checkout, in micro currency (millionths of the advertiser's currency unit). |
| `total_web_engagement_checkout` | INTEGER |  |
| `total_web_engagement_checkout_value_in_micro_dollar` | INTEGER |  |
| `total_engagement_checkout` | INTEGER | Total engagement-through conversions of type checkout. |

</details>

<!-- End of the pre-built reports -->

### conversion_report_time — Which day your conversions are counted on

Pinterest records two dates for each conversion: the day someone engaged with your ad, and the day they completed the purchase or sign-up. This setting decides which of the two days your conversions appear on in your daily reports.

**Where to find it**

Two options:

* **Time of ad action** (Pinterest's default): the conversion is counted on the day the person clicked or viewed your ad. Best to judge each day's ads against their spend.
* **Time of conversion**: the conversion is counted on the day the purchase or sign-up happened. Best to match your site's daily sales.

Example: a click on May 3, a €80 purchase on May 6. Time of ad action shows 1 conversion and €80 on May 3. Time of conversion shows them on May 6. Each conversion is counted once.

Left empty, Pinterest applies Time of ad action.
