---
description: 'Follow our setup guide to connect Snapchat to QUANTI:'
---

# Snapchat

<a href="https://dbdiagram.io/e/68c0383661a46d388e362747/68c03a9361a46d388e36b65a" class="button primary" data-icon="table-tree">Prebuilt reports and definition  </a>

***

## <mark style="background-color:blue;">Prerequisites</mark>

To connect Snapchat to Quanti:, you need to access a [Business account](https://accounts.snapchat.com/v2/login).

***

## <mark style="background-color:blue;">Setup instructions</mark>

1. Connect your Snapchat account to permit Quanti: to access to your data
2. Connector information
   1. Connector Name : Name your connector. It must be unique.
   2. Dataset ID : Define the ID of the dataset. It must not exist yet, as it will be created and data will be sent there.
3. Select accounts : Choose accounts to sync.
4. Select queries : Choose the pre-built queries you’d like to synchronize—or skip this step if none apply.
5. Create queries: create your own custom queries queries you’d like to synchronize—or skip this step if none apply.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 26 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Ad Account History

Ad account dimension data (ad account metadata). Retrieve metadata of Snapchat Ads ad accounts.

Table: `ad_account_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | ID of the ad account. |
| `updated_at` | DATETIME | Timestamp of the last update of the entity. |
| `organization_id` (key) | STRING | ID of the Organization that owns the ad account. |
| `advertiser` | STRING | Advertiser name of the ad account. |
| `created_at` | DATETIME | Timestamp of the creation of the entity. |
| `currency` | STRING | Currency of the ad account. |
| `name` | STRING | Name of the ad account. |
| `status` | STRING | Status of the ad account (e.g. ACTIVE, PENDING). |
| `timezone` | STRING | Time zone of the ad account. Snap stores all timings in UTC. |
| `type` | STRING | Ad account type (DIRECT or PARTNER). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `lifetime_spend_cap_micro` | INTEGER | Lifetime spend cap of the ad account, in micro-currency (1,000,000 = 1 currency unit). |

</details>

### Ad History

Ad dimension data (ad metadata). Retrieve metadata of Snapchat Ads ads.

Table: `ad_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | ID of the ad. |
| `updated_at` | DATETIME | Timestamp of the last update of the entity. |
| `ad_squad_id` (key) | STRING | ID of the ad squad that owns the ad. |
| `ad_account_id` (key) | STRING |  |
| `created_at` | DATETIME | Timestamp of the creation of the entity. |
| `name` | STRING | Name of the ad. |
| `review_status` | STRING | Ad review status (PENDING, APPROVED or REJECTED). |
| `review_status_reason` | STRING | List of ad review rejection reasons, set if the ad is rejected. |
| `status` | STRING | Ad status (ACTIVE or PAUSED). |
| `type` | STRING | Ad type (e.g. SNAP_AD, STORY, LENS). |

</details>

### Ad Squad History

Ad squad dimension data (ad squad metadata). Retrieve metadata of Snapchat Ads ad squads.

Table: `ad_squad_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | ID of the ad squad. |
| `updated_at` | DATETIME | Timestamp of the last update of the entity. |
| `campaign_id` (key) | STRING | ID of the campaign that owns the ad squad. |
| `audience_size_max` | STRING |  |
| `audience_size_min` | STRING |  |
| `auto_bid` | STRING | Whether auto bid is enabled (deprecated by Snap in favor of bid_strategy). |
| `bid_estimate_max` | STRING | Maximum of the bid estimate returned for the ad squad. |
| `bid_estimate_min` | STRING | Minimum of the bid estimate returned for the ad squad. |
| `bid_micro` | STRING | Maximum bid, in micro-currency. |
| `billing_event` | STRING | Billing event of the ad squad (currently only IMPRESSION). |
| `created_at` | DATETIME | Timestamp of the creation of the entity. |
| `daily_budget_micro` | STRING | Daily budget, in micro-currency. |
| `delivery_constraint` | STRING | Type of delivery: DAILY_BUDGET, LIFETIME_BUDGET or REACH_AND_FREQUENCY. |
| `end_time` | DATETIME | End time of the ad squad. |
| `lifetime_budget_micro` | STRING | Lifetime budget, in micro-currency. |
| `name` | STRING | Name of the ad squad. |
| `optimization_goal` | STRING | Optimization goal of the ad squad; determines how bid_micro is interpreted. |
| `pacing_type` | STRING | Type of pacing: STANDARD or ACCELERATED. |
| `placement` | STRING | Placement of the ad squad (deprecated by Snap in favor of placement_v2). |
| `start_time` | DATETIME | Start time of the ad squad. |
| `status` | STRING | Ad squad status (ACTIVE or PAUSED). |
| `target_audience` | STRING |  |
| `type` | STRING | Ad squad type (SNAP_ADS, LENS or FILTER). |

</details>

### Campaign History

Campaign dimension data (campaign metadata). Retrieve metadata of Snapchat Ads campaigns.

Table: `campaign_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | ID of the campaign. |
| `updated_at` | DATETIME | Timestamp of the last update of the entity. |
| `ad_account_id` (key) | STRING |  |
| `created_at` | DATETIME | Timestamp of the creation of the entity. |
| `daily_budget_micro` | INTEGER | Daily budget, in micro-currency. |
| `end_time` | DATETIME | End time of the campaign. |
| `name` | STRING | Name of the campaign. |
| `start_time` | DATETIME | Start time of the campaign. |
| `status` | STRING | Campaign status (ACTIVE or PAUSED). |
| `measurement_spec_` | STRING | Apps tracked for the campaign (iOS app ID, Android app URL). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `lifetime_spend_micro` | INTEGER |  |

</details>

### Organization History

Organization dimension data (business/organization metadata). Retrieve metadata of Snapchat Ads organizations linked to the configured accounts.

Table: `organization_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | ID of the organization. |
| `updated_at` | DATETIME | Timestamp of the last update of the entity. |
| `address_line_1` | STRING | Street line of the organization's address. |
| `administrative_district_level_1` | STRING | State or region of the organization's address. |
| `country` | STRING | ISO country code of the organization. |
| `created_at` | DATETIME | Timestamp of the creation of the entity. |
| `locality` | STRING | City of the organization's address. |
| `name` | STRING | Name of the organization. |
| `postal_code` | STRING | Postal code of the organization's address. |
| `type` | STRING | Organization type (e.g. ENTERPRISE). |

</details>

## Fact tables

### Ad Daily Report

Daily advertising performance report at ad level. Analyze daily ad performance at the ad level (impressions, swipes, conversions).

Table: `ad_daily_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_id` (key) | STRING | ID of the ad the stats belong to. |
| `date` (key) | DATE | Day the stats belong to (daily granularity). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `conversion_add_cart` | INTEGER | Number of attributed ADD_CART conversion events. |
| `conversion_app_opens` | INTEGER | Number of attributed APP_OPEN conversion events. |
| `conversion_page_views` | INTEGER | Number of attributed PAGE_VIEW conversion events. |
| `conversion_purchases` | INTEGER | Number of attributed PURCHASE conversion events. |
| `conversion_purchases_value` | INTEGER | Value of attributed PURCHASE conversion events, in micro-currency of the ad account currency. |
| `conversion_save` | INTEGER | Number of attributed SAVE conversion events. |
| `conversion_searches` | INTEGER | Number of attributed SEARCH conversion events. |
| `conversion_sign_ups` | INTEGER | Number of attributed SIGN_UP conversion events. |
| `conversion_start_checkout` | INTEGER | Number of attributed START_CHECKOUT conversion events. |
| `conversion_view_content` | INTEGER | Number of attributed VIEW_CONTENT conversion events. |
| `conversion_level_completes` | INTEGER | Number of attributed LEVEL_COMPLETE conversion events. |
| `android_installs` | INTEGER | Android app installs. |
| `avg_screen_time_millis` | FLOAT | Average time spent on the Top Snap across all impressions, in milliseconds. |
| `avg_view_time_millis` | FLOAT | Average Top Snap view time per user reached, in milliseconds (deprecated by Snap in favor of avg_screen_time_millis). |
| `impressions` | INTEGER | Number of impressions. |
| `ios_installs` | INTEGER | iOS app installs. |
| `quartile_1` | INTEGER | Video views to 25%. |
| `quartile_2` | INTEGER | Video views to 50%. |
| `quartile_3` | INTEGER | Video views to 75%. |
| `screen_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds. |
| `spend` | INTEGER | Amount spent, in micro-currency (1,000,000 = 1 unit of the ad account currency). |
| `story_completes` | INTEGER | Views through to the last Snap of a Story Ad. |
| `story_opens` | INTEGER | Taps on the ad tile to view a Story Ad. |
| `swipe_up_percent` | FLOAT | Share of impressions that resulted in a swipe-up. |
| `swipes` | INTEGER | Number of swipe-ups. |
| `total_installs` | INTEGER | Total app installs. |
| `video_views` | INTEGER | Impressions with at least 2 seconds of consecutive watch time, or a swipe-up on the Top Snap. |
| `video_views_15s` | INTEGER | Impressions with at least 15 seconds of watch time (or 97% completion if the video is shorter), or a swipe-up. |
| `view_completion` | INTEGER | Video views to completion. |
| `view_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds (deprecated by Snap in favor of screen_time_millis). |

</details>

### Ad Demographic Daily Report

Daily advertising performance report at ad level broken down by demographic (age, gender). Analyze ad performance at the ad level by demographic segment (age, gender).

Table: `ad_demographic_daily_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_id` (key) | STRING | ID of the ad the stats belong to. |
| `date` (key) | DATE | Day the stats belong to (daily granularity). |
| `gender` | STRING | Gender the metrics are broken down by. |
| `age_bucket` | STRING | Age range the metrics are broken down by. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Android app installs. |
| `impressions` | INTEGER | Number of impressions. |
| `ios_installs` | INTEGER | iOS app installs. |
| `quartile_1` | INTEGER | Video views to 25%. |
| `quartile_2` | INTEGER | Video views to 50%. |
| `quartile_3` | INTEGER | Video views to 75%. |
| `screen_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds. |
| `spend` | INTEGER | Amount spent, in micro-currency (1,000,000 = 1 unit of the ad account currency). |
| `story_completes` | INTEGER | Views through to the last Snap of a Story Ad. |
| `story_opens` | INTEGER | Taps on the ad tile to view a Story Ad. |
| `swipe_up_percent` | FLOAT | Share of impressions that resulted in a swipe-up. |
| `swipes` | INTEGER | Number of swipe-ups. |
| `total_installs` | INTEGER | Total app installs. |
| `video_views` | INTEGER | Impressions with at least 2 seconds of consecutive watch time, or a swipe-up on the Top Snap. |
| `video_views_15s` | INTEGER | Impressions with at least 15 seconds of watch time (or 97% completion if the video is shorter), or a swipe-up. |
| `view_completion` | INTEGER | Video views to completion. |
| `view_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds (deprecated by Snap in favor of screen_time_millis). |

</details>

### Ad Device Make Daily Report

Daily advertising performance report at ad level broken down by device make. Analyze ad performance at the ad level by device make.

Table: `ad_device_make_daily_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_id` (key) | STRING | ID of the ad the stats belong to. |
| `date` (key) | DATE | Day the stats belong to (daily granularity). |
| `make` | STRING | Device make the metrics are broken down by. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Android app installs. |
| `impressions` | INTEGER | Number of impressions. |
| `ios_installs` | INTEGER | iOS app installs. |
| `quartile_1` | INTEGER | Video views to 25%. |
| `quartile_2` | INTEGER | Video views to 50%. |
| `quartile_3` | INTEGER | Video views to 75%. |
| `screen_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds. |
| `spend` | INTEGER | Amount spent, in micro-currency (1,000,000 = 1 unit of the ad account currency). |
| `story_completes` | INTEGER | Views through to the last Snap of a Story Ad. |
| `story_opens` | INTEGER | Taps on the ad tile to view a Story Ad. |
| `swipe_up_percent` | FLOAT | Share of impressions that resulted in a swipe-up. |
| `swipes` | INTEGER | Number of swipe-ups. |
| `total_installs` | INTEGER | Total app installs. |
| `video_views` | INTEGER | Impressions with at least 2 seconds of consecutive watch time, or a swipe-up on the Top Snap. |
| `video_views_15s` | INTEGER | Impressions with at least 15 seconds of watch time (or 97% completion if the video is shorter), or a swipe-up. |
| `view_completion` | INTEGER | Video views to completion. |
| `view_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds (deprecated by Snap in favor of screen_time_millis). |

</details>

### Ad Device OS Daily Report

Daily advertising performance report at ad level broken down by device OS. Analyze ad performance at the ad level by operating system.

Table: `ad_device_os_daily_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_id` (key) | STRING | ID of the ad the stats belong to. |
| `date` (key) | DATE | Day the stats belong to (daily granularity). |
| `operating_system` | STRING | Device operating system the metrics are broken down by. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Android app installs. |
| `impressions` | INTEGER | Number of impressions. |
| `ios_installs` | INTEGER | iOS app installs. |
| `quartile_1` | INTEGER | Video views to 25%. |
| `quartile_2` | INTEGER | Video views to 50%. |
| `quartile_3` | INTEGER | Video views to 75%. |
| `screen_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds. |
| `spend` | INTEGER | Amount spent, in micro-currency (1,000,000 = 1 unit of the ad account currency). |
| `story_completes` | INTEGER | Views through to the last Snap of a Story Ad. |
| `story_opens` | INTEGER | Taps on the ad tile to view a Story Ad. |
| `swipe_up_percent` | FLOAT | Share of impressions that resulted in a swipe-up. |
| `swipes` | INTEGER | Number of swipe-ups. |
| `total_installs` | INTEGER | Total app installs. |
| `video_views` | INTEGER | Impressions with at least 2 seconds of consecutive watch time, or a swipe-up on the Top Snap. |
| `video_views_15s` | INTEGER | Impressions with at least 15 seconds of watch time (or 97% completion if the video is shorter), or a swipe-up. |
| `view_completion` | INTEGER | Video views to completion. |
| `view_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds (deprecated by Snap in favor of screen_time_millis). |

</details>

### Ad Geo Country Daily Report

Daily advertising performance report at ad level broken down by country. Analyze ad performance at the ad level by country.

Table: `ad_geo_country_daily_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_id` (key) | STRING | ID of the ad the stats belong to. |
| `date` (key) | DATE | Day the stats belong to (daily granularity). |
| `country` | STRING | ISO country code the metrics are broken down by. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Android app installs. |
| `impressions` | INTEGER | Number of impressions. |
| `ios_installs` | INTEGER | iOS app installs. |
| `quartile_1` | INTEGER | Video views to 25%. |
| `quartile_2` | INTEGER | Video views to 50%. |
| `quartile_3` | INTEGER | Video views to 75%. |
| `screen_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds. |
| `spend` | INTEGER | Amount spent, in micro-currency (1,000,000 = 1 unit of the ad account currency). |
| `story_completes` | INTEGER | Views through to the last Snap of a Story Ad. |
| `story_opens` | INTEGER | Taps on the ad tile to view a Story Ad. |
| `swipe_up_percent` | FLOAT | Share of impressions that resulted in a swipe-up. |
| `swipes` | INTEGER | Number of swipe-ups. |
| `total_installs` | INTEGER | Total app installs. |
| `video_views` | INTEGER | Impressions with at least 2 seconds of consecutive watch time, or a swipe-up on the Top Snap. |
| `video_views_15s` | INTEGER | Impressions with at least 15 seconds of watch time (or 97% completion if the video is shorter), or a swipe-up. |
| `view_completion` | INTEGER | Video views to completion. |
| `view_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds (deprecated by Snap in favor of screen_time_millis). |

</details>

### Ad Geo DMA Daily Report

Daily advertising performance report at ad level broken down by DMA (designated market area). Analyze ad performance at the ad level by designated market area (DMA).

Table: `ad_geo_dma_daily_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_id` (key) | STRING | ID of the ad the stats belong to. |
| `date` (key) | DATE | Day the stats belong to (daily granularity). |
| `dma` | STRING | DMA (designated market area) the metrics are broken down by. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Android app installs. |
| `impressions` | INTEGER | Number of impressions. |
| `ios_installs` | INTEGER | iOS app installs. |
| `quartile_1` | INTEGER | Video views to 25%. |
| `quartile_2` | INTEGER | Video views to 50%. |
| `quartile_3` | INTEGER | Video views to 75%. |
| `screen_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds. |
| `spend` | INTEGER | Amount spent, in micro-currency (1,000,000 = 1 unit of the ad account currency). |
| `story_completes` | INTEGER | Views through to the last Snap of a Story Ad. |
| `story_opens` | INTEGER | Taps on the ad tile to view a Story Ad. |
| `swipe_up_percent` | FLOAT | Share of impressions that resulted in a swipe-up. |
| `swipes` | INTEGER | Number of swipe-ups. |
| `total_installs` | INTEGER | Total app installs. |
| `video_views` | INTEGER | Impressions with at least 2 seconds of consecutive watch time, or a swipe-up on the Top Snap. |
| `video_views_15s` | INTEGER | Impressions with at least 15 seconds of watch time (or 97% completion if the video is shorter), or a swipe-up. |
| `view_completion` | INTEGER | Video views to completion. |
| `view_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds (deprecated by Snap in favor of screen_time_millis). |

</details>

### Ad Geo Region Daily Report

Daily advertising performance report at ad level broken down by region. Analyze ad performance at the ad level by region.

Table: `ad_geo_region_daily_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_id` (key) | STRING | ID of the ad the stats belong to. |
| `date` (key) | DATE | Day the stats belong to (daily granularity). |
| `region` | STRING | Region the metrics are broken down by. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Android app installs. |
| `impressions` | INTEGER | Number of impressions. |
| `ios_installs` | INTEGER | iOS app installs. |
| `quartile_1` | INTEGER | Video views to 25%. |
| `quartile_2` | INTEGER | Video views to 50%. |
| `quartile_3` | INTEGER | Video views to 75%. |
| `screen_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds. |
| `spend` | INTEGER | Amount spent, in micro-currency (1,000,000 = 1 unit of the ad account currency). |
| `story_completes` | INTEGER | Views through to the last Snap of a Story Ad. |
| `story_opens` | INTEGER | Taps on the ad tile to view a Story Ad. |
| `swipe_up_percent` | FLOAT | Share of impressions that resulted in a swipe-up. |
| `swipes` | INTEGER | Number of swipe-ups. |
| `total_installs` | INTEGER | Total app installs. |
| `video_views` | INTEGER | Impressions with at least 2 seconds of consecutive watch time, or a swipe-up on the Top Snap. |
| `video_views_15s` | INTEGER | Impressions with at least 15 seconds of watch time (or 97% completion if the video is shorter), or a swipe-up. |
| `view_completion` | INTEGER | Video views to completion. |
| `view_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds (deprecated by Snap in favor of screen_time_millis). |

</details>

### Ad Squad Daily Report

Daily advertising performance report at ad squad level. Analyze daily ad performance at the ad squad level.

Table: `ad_squad_daily_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_squad_id` (key) | STRING | ID of the ad squad the stats belong to. |
| `date` (key) | DATE | Day the stats belong to (daily granularity). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Android app installs. |
| `avg_screen_time_millis` | FLOAT | Average time spent on the Top Snap across all impressions, in milliseconds. |
| `avg_view_time_millis` | FLOAT | Average Top Snap view time per user reached, in milliseconds (deprecated by Snap in favor of avg_screen_time_millis). |
| `impressions` | INTEGER | Number of impressions. |
| `ios_installs` | INTEGER | iOS app installs. |
| `quartile_1` | INTEGER | Video views to 25%. |
| `quartile_2` | INTEGER | Video views to 50%. |
| `quartile_3` | INTEGER | Video views to 75%. |
| `screen_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds. |
| `spend` | INTEGER | Amount spent, in micro-currency (1,000,000 = 1 unit of the ad account currency). |
| `story_completes` | INTEGER | Views through to the last Snap of a Story Ad. |
| `story_opens` | INTEGER | Taps on the ad tile to view a Story Ad. |
| `swipe_up_percent` | FLOAT | Share of impressions that resulted in a swipe-up. |
| `swipes` | INTEGER | Number of swipe-ups. |
| `total_installs` | INTEGER | Total app installs. |
| `video_views` | INTEGER | Impressions with at least 2 seconds of consecutive watch time, or a swipe-up on the Top Snap. |
| `video_views_15s` | INTEGER | Impressions with at least 15 seconds of watch time (or 97% completion if the video is shorter), or a swipe-up. |
| `view_completion` | INTEGER | Video views to completion. |
| `view_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds (deprecated by Snap in favor of screen_time_millis). |

</details>

### Ad Squad Demographic Daily Report

Daily advertising performance report at ad squad level broken down by demographic (age, gender). Analyze ad performance at the ad squad level by demographic segment (age, gender).

Table: `ad_squad_demographic_daily_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_squad_id` (key) | STRING | ID of the ad squad the stats belong to. |
| `date` (key) | DATE | Day the stats belong to (daily granularity). |
| `gender` | STRING | Gender the metrics are broken down by. |
| `age_bucket` | STRING | Age range the metrics are broken down by. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Android app installs. |
| `impressions` | INTEGER | Number of impressions. |
| `ios_installs` | INTEGER | iOS app installs. |
| `quartile_1` | INTEGER | Video views to 25%. |
| `quartile_2` | INTEGER | Video views to 50%. |
| `quartile_3` | INTEGER | Video views to 75%. |
| `screen_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds. |
| `spend` | INTEGER | Amount spent, in micro-currency (1,000,000 = 1 unit of the ad account currency). |
| `story_completes` | INTEGER | Views through to the last Snap of a Story Ad. |
| `story_opens` | INTEGER | Taps on the ad tile to view a Story Ad. |
| `swipe_up_percent` | FLOAT | Share of impressions that resulted in a swipe-up. |
| `swipes` | INTEGER | Number of swipe-ups. |
| `total_installs` | INTEGER | Total app installs. |
| `video_views` | INTEGER | Impressions with at least 2 seconds of consecutive watch time, or a swipe-up on the Top Snap. |
| `video_views_15s` | INTEGER | Impressions with at least 15 seconds of watch time (or 97% completion if the video is shorter), or a swipe-up. |
| `view_completion` | INTEGER | Video views to completion. |
| `view_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds (deprecated by Snap in favor of screen_time_millis). |

</details>

### Ad Squad Device Make Daily Report

Daily advertising performance report at ad squad level broken down by device make. Analyze ad performance at the ad squad level by device make.

Table: `ad_squad_device_make_daily_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_squad_id` (key) | STRING | ID of the ad squad the stats belong to. |
| `date` (key) | DATE | Day the stats belong to (daily granularity). |
| `make` | STRING | Device make the metrics are broken down by. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Android app installs. |
| `impressions` | INTEGER | Number of impressions. |
| `ios_installs` | INTEGER | iOS app installs. |
| `quartile_1` | INTEGER | Video views to 25%. |
| `quartile_2` | INTEGER | Video views to 50%. |
| `quartile_3` | INTEGER | Video views to 75%. |
| `screen_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds. |
| `spend` | INTEGER | Amount spent, in micro-currency (1,000,000 = 1 unit of the ad account currency). |
| `story_completes` | INTEGER | Views through to the last Snap of a Story Ad. |
| `story_opens` | INTEGER | Taps on the ad tile to view a Story Ad. |
| `swipe_up_percent` | FLOAT | Share of impressions that resulted in a swipe-up. |
| `swipes` | INTEGER | Number of swipe-ups. |
| `total_installs` | INTEGER | Total app installs. |
| `video_views` | INTEGER | Impressions with at least 2 seconds of consecutive watch time, or a swipe-up on the Top Snap. |
| `video_views_15s` | INTEGER | Impressions with at least 15 seconds of watch time (or 97% completion if the video is shorter), or a swipe-up. |
| `view_completion` | INTEGER | Video views to completion. |
| `view_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds (deprecated by Snap in favor of screen_time_millis). |

</details>

### Ad Squad Device OS Daily Report

Daily advertising performance report at ad squad level broken down by device OS. Analyze ad performance at the ad squad level by operating system.

Table: `ad_squad_device_os_daily_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_squad_id` (key) | STRING | ID of the ad squad the stats belong to. |
| `date` (key) | DATE | Day the stats belong to (daily granularity). |
| `operating_system` | STRING | Device operating system the metrics are broken down by. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Android app installs. |
| `impressions` | INTEGER | Number of impressions. |
| `quartile_1` | INTEGER | Video views to 25%. |
| `quartile_2` | INTEGER | Video views to 50%. |
| `quartile_3` | INTEGER | Video views to 75%. |
| `screen_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds. |
| `spend` | INTEGER | Amount spent, in micro-currency (1,000,000 = 1 unit of the ad account currency). |
| `story_completes` | INTEGER | Views through to the last Snap of a Story Ad. |
| `story_opens` | INTEGER | Taps on the ad tile to view a Story Ad. |
| `swipe_up_percent` | FLOAT | Share of impressions that resulted in a swipe-up. |
| `swipes` | INTEGER | Number of swipe-ups. |
| `total_installs` | INTEGER | Total app installs. |
| `video_views` | INTEGER | Impressions with at least 2 seconds of consecutive watch time, or a swipe-up on the Top Snap. |
| `video_views_15s` | INTEGER | Impressions with at least 15 seconds of watch time (or 97% completion if the video is shorter), or a swipe-up. |
| `view_completion` | INTEGER | Video views to completion. |
| `view_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds (deprecated by Snap in favor of screen_time_millis). |

</details>

### Ad Squad Geo Country Daily Report

Daily advertising performance report at ad squad level broken down by country. Analyze ad performance at the ad squad level by country.

Table: `ad_squad_geo_country_daily_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_squad_id` (key) | STRING | ID of the ad squad the stats belong to. |
| `date` (key) | DATE | Day the stats belong to (daily granularity). |
| `country` | STRING | ISO country code the metrics are broken down by. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Android app installs. |
| `impressions` | INTEGER | Number of impressions. |
| `ios_installs` | INTEGER | iOS app installs. |
| `quartile_1` | INTEGER | Video views to 25%. |
| `quartile_2` | INTEGER | Video views to 50%. |
| `quartile_3` | INTEGER | Video views to 75%. |
| `screen_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds. |
| `spend` | INTEGER | Amount spent, in micro-currency (1,000,000 = 1 unit of the ad account currency). |
| `story_completes` | INTEGER | Views through to the last Snap of a Story Ad. |
| `story_opens` | INTEGER | Taps on the ad tile to view a Story Ad. |
| `swipe_up_percent` | FLOAT | Share of impressions that resulted in a swipe-up. |
| `swipes` | INTEGER | Number of swipe-ups. |
| `total_installs` | INTEGER | Total app installs. |
| `video_views` | INTEGER | Impressions with at least 2 seconds of consecutive watch time, or a swipe-up on the Top Snap. |
| `video_views_15s` | INTEGER | Impressions with at least 15 seconds of watch time (or 97% completion if the video is shorter), or a swipe-up. |
| `view_completion` | INTEGER | Video views to completion. |
| `view_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds (deprecated by Snap in favor of screen_time_millis). |

</details>

### Ad Squad Geo DMA Daily Report

Daily advertising performance report at ad squad level broken down by DMA (designated market area). Analyze ad performance at the ad squad level by designated market area (DMA).

Table: `ad_squad_geo_dma_daily_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_squad_id` (key) | STRING | ID of the ad squad the stats belong to. |
| `date` (key) | DATE | Day the stats belong to (daily granularity). |
| `dma` | STRING | DMA (designated market area) the metrics are broken down by. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Android app installs. |
| `impressions` | INTEGER | Number of impressions. |
| `ios_installs` | INTEGER | iOS app installs. |
| `quartile_1` | INTEGER | Video views to 25%. |
| `quartile_2` | INTEGER | Video views to 50%. |
| `quartile_3` | INTEGER | Video views to 75%. |
| `screen_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds. |
| `spend` | INTEGER | Amount spent, in micro-currency (1,000,000 = 1 unit of the ad account currency). |
| `story_completes` | INTEGER | Views through to the last Snap of a Story Ad. |
| `story_opens` | INTEGER | Taps on the ad tile to view a Story Ad. |
| `swipe_up_percent` | FLOAT | Share of impressions that resulted in a swipe-up. |
| `swipes` | INTEGER | Number of swipe-ups. |
| `total_installs` | INTEGER | Total app installs. |
| `video_views` | INTEGER | Impressions with at least 2 seconds of consecutive watch time, or a swipe-up on the Top Snap. |
| `video_views_15s` | INTEGER | Impressions with at least 15 seconds of watch time (or 97% completion if the video is shorter), or a swipe-up. |
| `view_completion` | INTEGER | Video views to completion. |
| `view_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds (deprecated by Snap in favor of screen_time_millis). |

</details>

### Ad Squad Geo Region Daily Report

Daily advertising performance report at ad squad level broken down by region. Analyze ad performance at the ad squad level by region.

Table: `ad_squad_geo_region_daily_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_squad_id` (key) | STRING | ID of the ad squad the stats belong to. |
| `date` (key) | DATE | Day the stats belong to (daily granularity). |
| `region` | STRING | Region the metrics are broken down by. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Android app installs. |
| `impressions` | INTEGER | Number of impressions. |
| `ios_installs` | INTEGER | iOS app installs. |
| `quartile_1` | INTEGER | Video views to 25%. |
| `quartile_2` | INTEGER | Video views to 50%. |
| `quartile_3` | INTEGER | Video views to 75%. |
| `screen_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds. |
| `spend` | INTEGER | Amount spent, in micro-currency (1,000,000 = 1 unit of the ad account currency). |
| `story_completes` | INTEGER | Views through to the last Snap of a Story Ad. |
| `story_opens` | INTEGER | Taps on the ad tile to view a Story Ad. |
| `swipe_up_percent` | FLOAT | Share of impressions that resulted in a swipe-up. |
| `swipes` | INTEGER | Number of swipe-ups. |
| `total_installs` | INTEGER | Total app installs. |
| `video_views` | INTEGER | Impressions with at least 2 seconds of consecutive watch time, or a swipe-up on the Top Snap. |
| `video_views_15s` | INTEGER | Impressions with at least 15 seconds of watch time (or 97% completion if the video is shorter), or a swipe-up. |
| `view_completion` | INTEGER | Video views to completion. |
| `view_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds (deprecated by Snap in favor of screen_time_millis). |

</details>

### Campaign Daily Report

Daily advertising performance report at campaign level. Analyze daily ad performance at the campaign level.

Table: `campaign_daily_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | STRING | ID of the campaign the stats belong to. |
| `date` (key) | DATE | Day the stats belong to (daily granularity). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Android app installs. |
| `avg_screen_time_millis` | FLOAT | Average time spent on the Top Snap across all impressions, in milliseconds. |
| `avg_view_time_millis` | FLOAT | Average Top Snap view time per user reached, in milliseconds (deprecated by Snap in favor of avg_screen_time_millis). |
| `impressions` | INTEGER | Number of impressions. |
| `ios_installs` | INTEGER | iOS app installs. |
| `quartile_1` | INTEGER | Video views to 25%. |
| `quartile_2` | INTEGER | Video views to 50%. |
| `quartile_3` | INTEGER | Video views to 75%. |
| `screen_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds. |
| `spend` | INTEGER | Amount spent, in micro-currency (1,000,000 = 1 unit of the ad account currency). |
| `story_completes` | INTEGER | Views through to the last Snap of a Story Ad. |
| `story_opens` | INTEGER | Taps on the ad tile to view a Story Ad. |
| `swipe_up_percent` | FLOAT | Share of impressions that resulted in a swipe-up. |
| `swipes` | INTEGER | Number of swipe-ups. |
| `total_installs` | INTEGER | Total app installs. |
| `video_views` | INTEGER | Impressions with at least 2 seconds of consecutive watch time, or a swipe-up on the Top Snap. |
| `video_views_15s` | INTEGER | Impressions with at least 15 seconds of watch time (or 97% completion if the video is shorter), or a swipe-up. |
| `view_completion` | INTEGER | Video views to completion. |
| `view_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds (deprecated by Snap in favor of screen_time_millis). |

</details>

### Campaign Demographic Daily Report

Daily advertising performance report at campaign level broken down by demographic (age, gender). Analyze ad performance at the campaign level by demographic segment (age, gender).

Table: `campaign_demographic_daily_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | STRING | ID of the campaign the stats belong to. |
| `date` (key) | DATE | Day the stats belong to (daily granularity). |
| `gender` | STRING | Gender the metrics are broken down by. |
| `age_bucket` | STRING | Age range the metrics are broken down by. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Android app installs. |
| `impressions` | INTEGER | Number of impressions. |
| `ios_installs` | INTEGER | iOS app installs. |
| `quartile_1` | INTEGER | Video views to 25%. |
| `quartile_2` | INTEGER | Video views to 50%. |
| `quartile_3` | INTEGER | Video views to 75%. |
| `screen_time_millis` | INTEGER | Total time spent on the top Snap Ad, in milliseconds. |
| `spend` | INTEGER | Amount spent, in micro-currency (1,000,000 = 1 unit of the ad account currency). |
| `story_completes` | INTEGER | Views through to the last Snap of a Story Ad. |
| `story_opens` | INTEGER | Taps on the ad tile to view a Story Ad. |
| `swipe_up_percent` | FLOAT | Share of impressions that resulted in a swipe-up. |
| `swipes` | INTEGER | Number of swipe-ups. |
| `total_installs` | INTEGER | Total app installs. |
| `video_views` | INTEGER | Impressions with at least 2 seconds of consecutive watch time, or a swipe-up on the Top Snap. |
| `video_views_15s` | INTEGER | Impressions with at least 15 seconds of watch time (or 97% completion if the video is shorter), or a swipe-up. |
| `view_completion` | INTEGER | Video views to completion. |
| `view_time_millis` | INTEGER | Total time spent on the top Snap Ad, in milliseconds (deprecated by Snap in favor of screen_time_millis). |

</details>

### Campaign Device Make Daily Report

Daily advertising performance report at campaign level broken down by device make. Analyze ad performance at the campaign level by device make.

Table: `campaign_device_make_daily_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | STRING | ID of the campaign the stats belong to. |
| `date` (key) | DATE | Day the stats belong to (daily granularity). |
| `make` | STRING | Device make the metrics are broken down by. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Android app installs. |
| `impressions` | INTEGER | Number of impressions. |
| `ios_installs` | INTEGER | iOS app installs. |
| `quartile_1` | INTEGER | Video views to 25%. |
| `quartile_2` | INTEGER | Video views to 50%. |
| `quartile_3` | INTEGER | Video views to 75%. |
| `screen_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds. |
| `spend` | INTEGER | Amount spent, in micro-currency (1,000,000 = 1 unit of the ad account currency). |
| `story_completes` | INTEGER | Views through to the last Snap of a Story Ad. |
| `story_opens` | INTEGER | Taps on the ad tile to view a Story Ad. |
| `swipe_up_percent` | FLOAT | Share of impressions that resulted in a swipe-up. |
| `swipes` | INTEGER | Number of swipe-ups. |
| `total_installs` | INTEGER | Total app installs. |
| `video_views` | INTEGER | Impressions with at least 2 seconds of consecutive watch time, or a swipe-up on the Top Snap. |
| `video_views_15s` | INTEGER | Impressions with at least 15 seconds of watch time (or 97% completion if the video is shorter), or a swipe-up. |
| `view_completion` | INTEGER | Video views to completion. |
| `view_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds (deprecated by Snap in favor of screen_time_millis). |

</details>

### Campaign Device OS Daily Report

Daily advertising performance report at campaign level broken down by device OS. Analyze ad performance at the campaign level by operating system.

Table: `campaign_device_os_daily_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | STRING | ID of the campaign the stats belong to. |
| `date` (key) | DATE | Day the stats belong to (daily granularity). |
| `operating_system` | STRING | Device operating system the metrics are broken down by. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Android app installs. |
| `impressions` | INTEGER | Number of impressions. |
| `ios_installs` | INTEGER | iOS app installs. |
| `quartile_1` | INTEGER | Video views to 25%. |
| `quartile_2` | INTEGER | Video views to 50%. |
| `quartile_3` | INTEGER | Video views to 75%. |
| `screen_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds. |
| `spend` | INTEGER | Amount spent, in micro-currency (1,000,000 = 1 unit of the ad account currency). |
| `story_completes` | INTEGER | Views through to the last Snap of a Story Ad. |
| `story_opens` | INTEGER | Taps on the ad tile to view a Story Ad. |
| `swipe_up_percent` | FLOAT | Share of impressions that resulted in a swipe-up. |
| `swipes` | INTEGER | Number of swipe-ups. |
| `total_installs` | INTEGER | Total app installs. |
| `video_views` | INTEGER | Impressions with at least 2 seconds of consecutive watch time, or a swipe-up on the Top Snap. |
| `video_views_15s` | INTEGER | Impressions with at least 15 seconds of watch time (or 97% completion if the video is shorter), or a swipe-up. |
| `view_completion` | INTEGER | Video views to completion. |
| `view_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds (deprecated by Snap in favor of screen_time_millis). |

</details>

### Campaign Geo Country Daily Report

Daily advertising performance report at campaign level broken down by country. Analyze ad performance at the campaign level by country.

Table: `campaign_geo_country_daily_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | STRING | ID of the campaign the stats belong to. |
| `date` (key) | DATE | Day the stats belong to (daily granularity). |
| `country` | STRING | ISO country code the metrics are broken down by. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Android app installs. |
| `impressions` | INTEGER | Number of impressions. |
| `ios_installs` | INTEGER | iOS app installs. |
| `quartile_1` | INTEGER | Video views to 25%. |
| `quartile_2` | INTEGER | Video views to 50%. |
| `quartile_3` | INTEGER | Video views to 75%. |
| `screen_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds. |
| `spend` | INTEGER | Amount spent, in micro-currency (1,000,000 = 1 unit of the ad account currency). |
| `story_completes` | INTEGER | Views through to the last Snap of a Story Ad. |
| `story_opens` | INTEGER | Taps on the ad tile to view a Story Ad. |
| `swipe_up_percent` | FLOAT | Share of impressions that resulted in a swipe-up. |
| `swipes` | INTEGER | Number of swipe-ups. |
| `total_installs` | INTEGER | Total app installs. |
| `video_views` | INTEGER | Impressions with at least 2 seconds of consecutive watch time, or a swipe-up on the Top Snap. |
| `video_views_15s` | INTEGER | Impressions with at least 15 seconds of watch time (or 97% completion if the video is shorter), or a swipe-up. |
| `view_completion` | INTEGER | Video views to completion. |
| `view_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds (deprecated by Snap in favor of screen_time_millis). |

</details>

### Campaign Geo DMA Daily Report

Daily advertising performance report at campaign level broken down by DMA (designated market area). Analyze ad performance at the campaign level by designated market area (DMA).

Table: `campaign_geo_dma_daily_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | STRING | ID of the campaign the stats belong to. |
| `date` (key) | DATE | Day the stats belong to (daily granularity). |
| `dma` | STRING | DMA (designated market area) the metrics are broken down by. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Android app installs. |
| `impressions` | INTEGER | Number of impressions. |
| `ios_installs` | INTEGER | iOS app installs. |
| `quartile_1` | INTEGER | Video views to 25%. |
| `quartile_2` | INTEGER | Video views to 50%. |
| `quartile_3` | INTEGER | Video views to 75%. |
| `screen_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds. |
| `spend` | INTEGER | Amount spent, in micro-currency (1,000,000 = 1 unit of the ad account currency). |
| `story_completes` | INTEGER | Views through to the last Snap of a Story Ad. |
| `story_opens` | INTEGER | Taps on the ad tile to view a Story Ad. |
| `swipe_up_percent` | FLOAT | Share of impressions that resulted in a swipe-up. |
| `swipes` | INTEGER | Number of swipe-ups. |
| `total_installs` | INTEGER | Total app installs. |
| `video_views` | INTEGER | Impressions with at least 2 seconds of consecutive watch time, or a swipe-up on the Top Snap. |
| `video_views_15s` | INTEGER | Impressions with at least 15 seconds of watch time (or 97% completion if the video is shorter), or a swipe-up. |
| `view_completion` | INTEGER | Video views to completion. |
| `view_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds (deprecated by Snap in favor of screen_time_millis). |

</details>

### Campaign Geo Region Daily Report

Daily advertising performance report at campaign level broken down by region. Analyze ad performance at the campaign level by region.

Table: `campaign_geo_region_daily_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | STRING | ID of the campaign the stats belong to. |
| `date` (key) | DATE | Day the stats belong to (daily granularity). |
| `region` | STRING | Region the metrics are broken down by. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `android_installs` | INTEGER | Android app installs. |
| `impressions` | INTEGER | Number of impressions. |
| `ios_installs` | INTEGER | iOS app installs. |
| `quartile_1` | INTEGER | Video views to 25%. |
| `quartile_2` | INTEGER | Video views to 50%. |
| `quartile_3` | INTEGER | Video views to 75%. |
| `screen_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds. |
| `spend` | INTEGER | Amount spent, in micro-currency (1,000,000 = 1 unit of the ad account currency). |
| `story_completes` | INTEGER | Views through to the last Snap of a Story Ad. |
| `story_opens` | INTEGER | Taps on the ad tile to view a Story Ad. |
| `swipe_up_percent` | FLOAT | Share of impressions that resulted in a swipe-up. |
| `swipes` | INTEGER | Number of swipe-ups. |
| `total_installs` | INTEGER | Total app installs. |
| `video_views` | INTEGER | Impressions with at least 2 seconds of consecutive watch time, or a swipe-up on the Top Snap. |
| `video_views_15s` | INTEGER | Impressions with at least 15 seconds of watch time (or 97% completion if the video is shorter), or a swipe-up. |
| `view_completion` | INTEGER | Video views to completion. |
| `view_time_millis` | FLOAT | Total time spent on the top Snap Ad, in milliseconds (deprecated by Snap in favor of screen_time_millis). |

</details>

<!-- End of the pre-built reports -->
