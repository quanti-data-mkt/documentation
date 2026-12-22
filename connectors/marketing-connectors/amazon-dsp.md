---
description: 'Follow our setup guide to connect Amazon DSP to QUANTI:'
---

# Amazon DSP

{% hint style="warning" %}
This connector is currently in **beta**.
{% endhint %}

<a href="https://dbdiagram.io/e/69cd3ad0fb2db18e3b5a76bf/69cd3b0578c6c4bc7abfda08" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Prerequisites

To connect Amazon DSP to QUANTI, you need access to an [Amazon Advertising](https://advertising.amazon.com) account with at least one active DSP profile.

***

## Setup instructions

{% stepper %}
{% step %}
#### Authorize your Amazon account

* Click **Continue with Amazon**
* You will be redirected to Amazon's authorization page
* Log in with your Amazon Advertising credentials
* Review and accept the requested permissions
* Click **Allow** to grant access
{% endstep %}

{% step %}
#### Select DSP Profiles

Choose the Amazon DSP profiles you want to sync.
{% endstep %}

{% step %}
#### Select pre-built reports

Review the available Prebuilt reports and select the ones you want to activate.
{% endstep %}

{% step %}
#### Connector information

* **Connector Name**: Name your connector. It must be unique.
* **Dataset ID**: Define the ID of the dataset. It must not exist yet, as it will be created and data will be sent there.
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 5 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Ad Groups

Ad group entities.

Table: `ad_group_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_group_id` (key) | INTEGER | The unique identifier for the ad group. |
| `advertised_product_category_ids` | STRING | JSON array of advertised product category IDs. |
| `advertiser_id` (key) | STRING | The unique identifier for the advertiser. |
| `bid` | STRING | JSON object containing bid settings. |
| `budget_amount` | STRING | Budget amount for the ad group. |
| `budget_caps` | STRING | JSON array of budget caps. |
| `campaign_id` (key) | INTEGER | The unique identifier for the parent campaign. |
| `comments` | STRING | Comments on the ad group. |
| `creation_date_time` | STRING | Ad group creation date and time. |
| `creative_rotation_type` | STRING | Creative rotation type. |
| `delivery_status` | STRING | Ad group delivery status. |
| `digital_out_of_home_product_locations` | STRING | JSON array of digital out-of-home product locations. |
| `end_date_time` | STRING | Ad group end date and time. |
| `fees` | STRING | JSON array of fee settings. |
| `frequencies` | STRING | JSON array of frequency settings. |
| `inventory_type` | STRING | Inventory type for the ad group. |
| `last_updated_date_time` (key) | STRING | Last update date and time. |
| `name` | STRING | Name of the ad group. |
| `optimization_automate_budget_allocation` | STRING | Whether budget allocation is automated. |
| `optimization_bid_strategy` | STRING | Bid optimization strategy. |
| `optimization_daily_min_spend_amount` | STRING | Daily minimum spend amount. |
| `optimization_pacing_catch_up_boost_percentage` | STRING | Catch-up boost percentage for pacing. |
| `optimization_pacing_delivery_profile` | STRING | Delivery profile for pacing. |
| `purchase_order_number` | STRING | Purchase order number. |
| `start_date_time` | STRING | Ad group start date and time. |
| `state` | STRING | Ad group state. |
| `targeting_settings_amazon_viewability_include_unmeasurable_impressions` | STRING | Whether to include unmeasurable impressions. |
| `targeting_settings_amazon_viewability_viewability_tier` | STRING | Viewability tier setting. |
| `targeting_settings_automated_targeting_tactic` | STRING | Automated targeting tactic. |
| `targeting_settings_default_audience_targeting_match_type` | STRING | Default audience targeting match type. |
| `targeting_settings_enable_language_targeting` | STRING | Whether language targeting is enabled. |
| `targeting_settings_site_language` | STRING | Site language targeting. |
| `targeting_settings_tactics_converters_exclusion_type` | STRING | Tactics converters exclusion type. |
| `targeting_settings_targeted_pgdeal_id` | STRING | Targeted programmatic guaranteed deal ID. |
| `targeting_settings_time_zone_type` | STRING | Time zone type for targeting. |
| `targeting_settings_user_location_signal` | STRING | User location signal setting. |
| `targeting_settings_video_completion_tier` | STRING | Video completion tier setting. |

</details>

### Advertisers

Advertiser entities.

Table: `advertiser_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `advertiser_id` (key) | STRING | The unique identifier for the advertiser. |
| `name` | STRING | Name of the advertiser. |
| `currency` | STRING | Currency code for the advertiser. |
| `url` | STRING | URL of the advertiser. |
| `country` | STRING | Country. |
| `timezone` | STRING | Timezone of the advertiser. |

</details>

### Campaigns

Campaign entities.

Table: `campaign_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `advertiser_id` (key) | STRING | The unique identifier for the advertiser. |
| `campaign_id` (key) | INTEGER | The unique identifier for the campaign. |
| `name` | STRING | Name of the campaign. |
| `comments` | STRING | Comments on the campaign. |
| `country` | STRING | Country of the campaign. |
| `purchase_order_number` | STRING | Purchase order number. |
| `skan_app_id` | STRING | SKAdNetwork app identifier. |
| `targets_amazon_deal` | STRING | Whether the campaign targets Amazon deals. |
| `start_date_time` | STRING | Campaign start date and time. |
| `end_date_time` | STRING | Campaign end date and time. |
| `creation_date_time` | STRING | Campaign creation date and time. |
| `last_updated_date_time` (key) | STRING | Last update date and time. |
| `state` | STRING | Campaign state. |
| `delivery_status` | STRING | Campaign delivery status. |
| `fees_agency_fee_percentage` | STRING | Agency fee percentage. |
| `optimization_automate_bid_allocation` | STRING | Whether bid allocation is automated. |
| `optimization_automate_budget_allocation` | STRING | Whether budget allocation is automated. |
| `optimization_bid_strategy` | STRING | Bid optimization strategy. |
| `optimization_flight_budget_rollover_setting_rollover_strategy` | STRING | Flight budget rollover strategy. |
| `optimization_goal_setting_currency_code` | STRING | Currency code for the optimization goal. |
| `optimization_goal_setting_goal` | STRING | Optimization goal. |
| `optimization_goal_setting_kpi` | STRING | KPI for the optimization goal. |
| `optimization_goal_setting_target_kpi` | STRING | Target KPI value. |
| `budget_caps` | STRING | JSON stringified array of budget caps. |
| `flights` | STRING | JSON stringified array of campaign flights. |
| `frequencies` | STRING | JSON stringified array of frequency settings. |
| `primary_inventory_types` | STRING | JSON stringified array of primary inventory types. |

</details>

### Creatives

Creative assets and specifications.

Table: `creative_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_group_id` | INTEGER | Unique numerical ID of the ad group. |
| `ad_verification_status` | STRING | Ad verification status. |
| `profile_id` (key) | STRING | The unique identifier for the DSP profile. |
| `advertiser_id` (key) | STRING | The unique identifier for the advertiser. |
| `approval_date_time` | STRING | Creative approval date and time. |
| `audio_file_url` | STRING | URL of the audio file. |
| `campaign_id` | INTEGER | The unique identifier for the parent campaign. |
| `click_through_url` | STRING | Click-through URL. |
| `comments` | STRING | Comments on the creative. |
| `creation_date_time` | STRING | Creative creation date and time. |
| `creative_id` (key) | STRING | The unique identifier for the creative. |
| `creative_type` | STRING | Type of creative (image, video, audio, etc.). |
| `duration` | STRING | Duration of the creative. |
| `file_url` | STRING | URL of the creative file. |
| `height` | STRING | Height of the creative in pixels. |
| `impression_trackers` | STRING | JSON array of impression tracker URLs. |
| `landing_page_url` | STRING | Landing page URL. |
| `last_updated_date_time` (key) | STRING | Last update date and time. |
| `moderation_status` | STRING | Creative moderation status. |
| `name` | STRING | Name of the creative. |
| `rejection_reasons` | STRING | JSON array of rejection reasons. |
| `serving_status` | STRING | Creative serving status. |
| `state` | STRING | Creative state. |
| `third_party_trackers` | STRING | JSON array of third-party tracker URLs. |
| `vast_tag_url` | STRING | VAST tag URL for video ads. |
| `video_file_url` | STRING | URL of the video file. |
| `width` | STRING | Width of the creative in pixels. |

</details>

## Fact tables

### Campaign Stats

Campaign reports contain performance data broken down at the campaign level.

Table: `campaign_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date. |
| `advertiser_id` (key) | STRING | Unique identifier for the advertiser. |
| `advertiser_name` | STRING | Name of the advertiser. |
| `advertiser_country` | STRING | Country of the advertiser. |
| `advertiser_timezone` | STRING | Timezone of the advertiser. |
| `order_id` (key) | STRING | Unique identifier for the order (campaign). |
| `order_name` | STRING | Name of the order (campaign). |
| `order_currency` | STRING | Currency of the order. |
| `order_budget` | FLOAT | Budget of the order. |
| `order_start_date` | DATE | Start date of the order. |
| `order_end_date` | DATE | End date of the order. |
| `creative_id` (key) | STRING | Unique identifier for the creative. |
| `creative_name` | STRING | Name of the creative. |
| `creative_type` | STRING | Type of creative. |
| `creative_size` | STRING | Size of the creative. |
| `marketplace` | STRING | Amazon marketplace. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of impressions. |
| `clicks` | INTEGER | Number of clicks. |
| `click_through_rate` | FLOAT | Click-through rate. |
| `total_cost` | FLOAT | Total cost (spend). |
| `e_cpm` | FLOAT | Effective cost per thousand impressions. |
| `e_cpc` | FLOAT | Effective cost per click. |
| `purchases` | INTEGER | Total number of purchases. |
| `purchases_clicks` | INTEGER | Number of purchases attributed to clicks. |
| `purchases_views` | INTEGER | Number of purchases attributed to views. |
| `purchase_rate` | FLOAT | Purchase rate. |
| `sales` | FLOAT | Total sales amount. |
| `units_sold` | INTEGER | Total number of units sold. |
| `e_cpp` | FLOAT | Effective cost per purchase. |
| `roas` | FLOAT | Return on ad spend. |
| `detail_page_views` | INTEGER | Number of detail page views. |
| `add_to_cart` | INTEGER | Number of add to cart actions. |
| `add_to_cart_rate` | FLOAT | Add to cart rate. |
| `new_to_brand_purchases` | INTEGER | Number of new-to-brand purchases. |
| `new_to_brand_purchases_clicks` | INTEGER | New-to-brand purchases attributed to clicks. |
| `new_to_brand_purchases_percentage` | FLOAT | Percentage of purchases that are new-to-brand. |
| `new_to_brand_product_sales` | FLOAT | Sales from new-to-brand purchases. |
| `new_to_brand_roas` | FLOAT | ROAS for new-to-brand purchases. |
| `new_to_brand_units_sold` | INTEGER | Units sold to new-to-brand customers. |
| `video_ad_start` | INTEGER | Number of video ad starts. |
| `video_ad_complete` | INTEGER | Number of video ad completions. |
| `video_ad_completion_rate` | FLOAT | Video ad completion rate. |
| `video_ad_first_quartile` | INTEGER | Number of video ad first quartile views. |
| `video_ad_midpoint` | INTEGER | Number of video ad midpoint views. |
| `video_ad_third_quartile` | INTEGER | Number of video ad third quartile views. |
| `reach` | INTEGER | Unique users reached. |
| `frequency_average` | FLOAT | Average frequency per user. |
| `viewable_impressions` | INTEGER | Number of viewable impressions. |
| `viewability_rate` | FLOAT | Viewability rate. |
| `supply_cost` | FLOAT | Supply cost. |
| `amazon_dsp_console_fee` | FLOAT | Amazon DSP console fee. |
| `amazon_dsp_audience_fee` | FLOAT | Amazon DSP audience fee. |
| `agency_fee` | FLOAT | Agency fee. |
| `three_p_fees` | FLOAT | Third-party fees. |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Historical data limit**: The Amazon DSP API provides a maximum of **90 days** of history.
* **Lookback window**: Default lookback is **5 days** to account for Amazon's attribution processing delays.
* **Beta status**: This connector is in beta — some features or report fields may evolve.
