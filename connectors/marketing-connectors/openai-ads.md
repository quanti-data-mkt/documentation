---
description: 'Follow our setup guide to connect OpenAI Ads (ChatGPT Ads) to QUANTI:'
---

# OpenAI Ads

{% hint style="info" %}
This connector pulls your **ChatGPT Ads** data from OpenAI Ads Manager through the [OpenAI Ads API](https://developers.openai.com/ads). It authenticates with an Ads Manager API key.
{% endhint %}

<a href="https://dbdiagram.io/d/[OpenAi-Ads]-6b0855db4af980b2fb9c018d" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Overview

The OpenAI Ads connector loads the structure of your ChatGPT campaigns (campaigns, ad groups, ads) and their daily performance into your data warehouse, so you can report on ChatGPT alongside your other advertising channels.

Data is split into two types:

* **Configuration tables**: campaigns, ad groups, ads, custom audiences, product feeds and the ad account itself. A new row is appended whenever an object changes (`updated_at`).
* **Stats tables**: daily delivery metrics (impressions, clicks, spend) and attributed conversions, at account, campaign, ad group and ad level, with optional breakdowns by country, device, platform or product.

***

## Prerequisites

* An active **OpenAI Ads Manager** account ([ads.openai.com](https://ads.openai.com))
* An **Ads Manager API key**

***

## Authentication

Generate the API key in Ads Manager: **ads.openai.com > Settings > API Keys**.

{% hint style="warning" %}
The Ads Manager API key is **not** your OpenAI platform API key (the one used for the OpenAI API). Ads Manager keys start with `sk-ads-`.
{% endhint %}

One API key gives access to **one ad account**. To sync several ad accounts, create one connector per account, each with its own key.

***

## Setup Instructions

{% stepper %}
{% step %}
**Enter your API key**

Paste the Ads Manager API key generated in the previous section.
{% endstep %}

{% step %}
**Select your Prebuilt reports**

Choose which prebuilt reports to activate. See the [Prebuilt Reports](#pre-built-reports) section for a description of each table.
{% endstep %}

{% step %}
**Name your connector**

Give the connector a unique name within your QUANTI: project, then click **Create**.
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 26 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

{% hint style="info" %}
Amounts are expressed in the ad account currency (`ad_account.currency_code`). Fields ending in `_micros` are in micros: divide by 1,000,000 to get the actual amount.
{% endhint %}

{% hint style="info" %}
Conversion tables are only filled if conversion tracking (Measurement Pixel or Conversions API) is set up in Ads Manager.
{% endhint %}

## Dimension tables

### Ad Account

Dimension table of the ad account: currency, timezone and brand review status.

Table: `ad_account`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Ad account ID |
| `name` | STRING | Legal business name (kept for compatibility) |
| `legal_name` | STRING | Legal business name |
| `account_name` | STRING | Internal account name shown in Ads Manager |
| `brand_name` | STRING | Public advertiser name shown in ads |
| `url` | STRING | Advertiser primary destination URL |
| `status` | STRING | Ad account status |
| `timezone` | STRING | Ad account timezone (dates of all stats tables) |
| `currency_code` | STRING | Ad account currency, ISO 4217 (unit of all amounts) |
| `review_status` | STRING | Brand review status (approved = the account can deliver) |

</details>

### Ad Groups

Dimension table of ad group configuration: bidding, context hints and product targeting.

Table: `ad_groups`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Ad group ID |
| `campaign_id` | STRING | Parent campaign ID |
| `name` | STRING | Ad group name |
| `description` | STRING | Ad group description |
| `status` | STRING | Ad group status (active, paused, archived) |
| `context_hints` | STRING | Audience/placement hint keywords (JSON array, serialized as string) |
| `bidding_config_billing_event_type` | STRING | Billing event type (impression, click) |
| `bidding_config_max_bid_micros` | INTEGER | Maximum bid, in micros of the account currency |
| `bidding_config_custom_audience_bid_multipliers` | STRING | Per-audience bid multipliers (JSON array, serialized as string) |
| `product_set_product_feed_id` | STRING | Product feed ID used by this ad group, if any (inherits campaign feed when empty) |
| `product_set_filters` | STRING | Product filtering rules applied on the feed (JSON array, serialized as string) |
| `created_at` | TIMESTAMP | Creation timestamp |
| `updated_at` (key) | TIMESTAMP | Last update timestamp |

</details>

### Ads

Dimension table of ad-level configuration and creative content.

Table: `ads`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Ad ID |
| `ad_group_id` | STRING | Parent ad group ID |
| `name` | STRING | Ad name |
| `status` | STRING | Ad status (active, paused, archived) |
| `creative_type` | STRING | Creative format (e.g. chat_card) |
| `creative_title` | STRING | Creative title |
| `creative_body` | STRING | Creative body text |
| `creative_target_url` | STRING | Creative landing page URL |
| `creative_file_id` | STRING | Uploaded creative asset file ID |
| `created_at` | TIMESTAMP | Creation timestamp |
| `updated_at` (key) | TIMESTAMP | Last update timestamp |

</details>

### Campaigns

Dimension table of campaign configuration: budget, bidding, schedule and targeting.

Table: `campaigns`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Campaign ID |
| `name` | STRING | Campaign name |
| `description` | STRING | Campaign description |
| `status` | STRING | Campaign status (active, paused, archived) |
| `start_time` | TIMESTAMP | Delivery start time |
| `end_time` | TIMESTAMP | Delivery end time |
| `bidding_type` | STRING | Optimization goal (impressions, clicks, conversions) |
| `mode` | STRING | Campaign mode modifier (e.g. product_feed), null for standard campaigns |
| `budget_lifetime_spend_limit_micros` | INTEGER | Lifetime spend limit, in micros of the account currency |
| `conversion_event_setting_ids` | STRING | Connected conversion event setting IDs (JSON array, serialized as string) |
| `targeting_locations_include` | STRING | Included geographic targeting (JSON array, serialized as string) |
| `targeting_platforms_included` | STRING | Included platform targeting (JSON array, serialized as string) |
| `targeting_custom_audiences_ids` | STRING | Included custom audience IDs (JSON array, serialized as string) |
| `targeting_excluded_custom_audiences_ids` | STRING | Excluded custom audience IDs (JSON array, serialized as string) |
| `created_at` | TIMESTAMP | Creation timestamp |
| `updated_at` (key) | TIMESTAMP | Last update timestamp |

</details>

### Custom Audiences

Dimension table of custom audiences available for campaign/ad group targeting.

Table: `custom_audiences`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Custom audience ID |
| `name` | STRING | Custom audience name |
| `created_at` | TIMESTAMP | Creation timestamp |
| `updated_at` (key) | TIMESTAMP | Last update timestamp |

</details>

### Product Feeds

Dimension table of merchant product feeds used by product-feed campaigns.

Table: `product_feeds`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Product feed ID |
| `name` | STRING | Product feed name |
| `status` | STRING | Product feed status |
| `created_at` | TIMESTAMP | Creation timestamp |
| `updated_at` (key) | TIMESTAMP | Last update timestamp |

</details>

## Fact tables

### Account Conversion Stats

Daily attributed conversion totals (click-through and view-through) at ad_account level.

Table: `ad_account_conversion_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Daily report bucket date (UTC) |
| `ad_account_id` (key) | STRING | OpenAI Ads account ID |
| `ad_account_name` | STRING | OpenAI Ads account name |
| `order_created_attributed_sales_currency` | STRING | Currency of the attributed sales |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `conversions` | INTEGER | Total attributed conversions (click-through takes precedence over view-through) |
| `click_through_conversions` | INTEGER | Conversions attributed to a click, within the configured click attribution window |
| `view_through_conversions` | INTEGER | Conversions attributed to a view only, within the fixed 1-day view attribution window (supplemental, not summed into conversions) |
| `order_created_attributed_sales` | FLOAT | Attributed order_created value |

</details>

### Account Stats

Daily delivery performance (impressions, clicks, spend, ctr, cpc, cpm) at ad_account level.

Table: `ad_account_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Daily report bucket date (UTC) |
| `ad_account_id` (key) | STRING | OpenAI Ads account ID |
| `ad_account_name` | STRING | OpenAI Ads account name |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of ad impressions delivered |
| `clicks` | INTEGER | Number of clicks on the ad |
| `spend` | FLOAT | Amount spent, in the ad account's currency |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |
| `cpc` | FLOAT | Average cost per click |
| `cpm` | FLOAT | Average cost per 1,000 impressions |
| `conversions` | INTEGER | Attributed goal conversions (click-through + view-through) |
| `cpa` | FLOAT | Spend divided by conversions, in account currency |
| `post_click_cvr` | FLOAT | Click-through conversions divided by clicks (ratio) |
| `order_created_attributed_sales` | FLOAT | Attributed order_created value in account currency |
| `order_created_roas` | FLOAT | Attributed purchase value divided by spend |

</details>

### Account Stats by Country

Daily delivery performance (impressions, clicks, spend, ctr, cpc, cpm) at ad_account level, broken down by country.

Table: `ad_account_stats_by_country`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Daily report bucket date (UTC) |
| `ad_account_id` (key) | STRING | OpenAI Ads account ID |
| `ad_account_name` | STRING | OpenAI Ads account name |
| `country_name` (key) | STRING | Country breakdown for this row |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of ad impressions delivered |
| `clicks` | INTEGER | Number of clicks on the ad |
| `spend` | FLOAT | Amount spent, in the ad account's currency |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |
| `cpc` | FLOAT | Average cost per click |
| `cpm` | FLOAT | Average cost per 1,000 impressions |

</details>

### Ad Conversion Stats

Daily attributed conversion totals (click-through and view-through) at ad level.

Table: `ad_conversion_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Daily report bucket date (UTC) |
| `campaign_id` (key) | STRING | Parent campaign ID |
| `ad_group_id` (key) | STRING | Parent ad group ID |
| `ad_id` (key) | STRING | Ad ID |
| `ad_name` | STRING | Ad name |
| `ad_status` | STRING | Ad status (active, paused, archived) |
| `order_created_attributed_sales_currency` | STRING | Currency of the attributed sales |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `conversions` | INTEGER | Total attributed conversions (click-through takes precedence over view-through) |
| `click_through_conversions` | INTEGER | Conversions attributed to a click, within the configured click attribution window |
| `view_through_conversions` | INTEGER | Conversions attributed to a view only, within the fixed 1-day view attribution window (supplemental, not summed into conversions) |
| `order_created_attributed_sales` | FLOAT | Attributed order_created value |

</details>

### Ad Group Conversion Stats

Daily attributed conversion totals (click-through and view-through) at ad_group level.

Table: `ad_group_conversion_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Daily report bucket date (UTC) |
| `campaign_id` (key) | STRING | Parent campaign ID |
| `ad_group_id` (key) | STRING | Ad group ID |
| `ad_group_name` | STRING | Ad group name |
| `ad_group_status` | STRING | Ad group status (active, paused, archived) |
| `order_created_attributed_sales_currency` | STRING | Currency of the attributed sales |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `conversions` | INTEGER | Total attributed conversions (click-through takes precedence over view-through) |
| `click_through_conversions` | INTEGER | Conversions attributed to a click, within the configured click attribution window |
| `view_through_conversions` | INTEGER | Conversions attributed to a view only, within the fixed 1-day view attribution window (supplemental, not summed into conversions) |
| `order_created_attributed_sales` | FLOAT | Attributed order_created value |

</details>

### Ad Group Stats

Daily delivery performance (impressions, clicks, spend, ctr, cpc, cpm) at ad_group level.

Table: `ad_group_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Daily report bucket date (UTC) |
| `campaign_id` (key) | STRING | Parent campaign ID |
| `ad_group_id` (key) | STRING | Ad group ID |
| `ad_group_name` | STRING | Ad group name |
| `ad_group_status` | STRING | Ad group status (active, paused, archived) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of ad impressions delivered |
| `clicks` | INTEGER | Number of clicks on the ad |
| `spend` | FLOAT | Amount spent, in the ad account's currency |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |
| `cpc` | FLOAT | Average cost per click |
| `cpm` | FLOAT | Average cost per 1,000 impressions |
| `conversions` | INTEGER | Attributed goal conversions (click-through + view-through) |
| `cpa` | FLOAT | Spend divided by conversions, in account currency |
| `post_click_cvr` | FLOAT | Click-through conversions divided by clicks (ratio) |
| `order_created_attributed_sales` | FLOAT | Attributed order_created value in account currency |
| `order_created_roas` | FLOAT | Attributed purchase value divided by spend |

</details>

### Ad Group Stats by Device

Daily delivery performance (impressions, clicks, spend, ctr, cpc, cpm) at ad_group level, broken down by device.

Table: `ad_group_stats_by_device`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Daily report bucket date (UTC) |
| `campaign_id` (key) | STRING | Parent campaign ID |
| `ad_group_id` (key) | STRING | Ad group ID |
| `ad_group_name` | STRING | Ad group name |
| `ad_group_status` | STRING | Ad group status (active, paused, archived) |
| `device_type` (key) | STRING | Device type breakdown for this row |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of ad impressions delivered |
| `clicks` | INTEGER | Number of clicks on the ad |
| `spend` | FLOAT | Amount spent, in the ad account's currency |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |
| `cpc` | FLOAT | Average cost per click |
| `cpm` | FLOAT | Average cost per 1,000 impressions |

</details>

### Ad Group Stats by Platform

Daily delivery performance (impressions, clicks, spend, ctr, cpc, cpm) at ad_group level, broken down by platform.

Table: `ad_group_stats_by_platform`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Daily report bucket date (UTC) |
| `campaign_id` (key) | STRING | Parent campaign ID |
| `ad_group_id` (key) | STRING | Ad group ID |
| `ad_group_name` | STRING | Ad group name |
| `ad_group_status` | STRING | Ad group status (active, paused, archived) |
| `platform` (key) | STRING | Delivery platform breakdown: android_app, android_web, desktop_web, ios_app, ios_web, web |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of ad impressions delivered |
| `clicks` | INTEGER | Number of clicks on the ad |
| `spend` | FLOAT | Amount spent, in the ad account's currency |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |
| `cpc` | FLOAT | Average cost per click |
| `cpm` | FLOAT | Average cost per 1,000 impressions |

</details>

### Ad Group Stats by Product

Daily delivery performance (impressions, clicks, spend, ctr, cpc, cpm) at ad_group level, broken down by product.

Table: `ad_group_stats_by_product`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Daily report bucket date (UTC) |
| `campaign_id` (key) | STRING | Parent campaign ID |
| `ad_group_id` (key) | STRING | Ad group ID |
| `ad_group_name` | STRING | Ad group name |
| `ad_group_status` | STRING | Ad group status (active, paused, archived) |
| `product_feed_id` (key) | STRING | Product feed ID (joins to the product_feeds dimension table) |
| `product_item_id` (key) | STRING | Merchant catalog item ID for this row |
| `product_title` | STRING | Product title |
| `product_brand` | STRING | Product brand |
| `product_price` | FLOAT | Product price as listed in the feed, amount only (currency in product_currency) |
| `product_currency` | STRING | Currency code of product_price (e.g. EUR) |
| `product_availability` | STRING | Product availability status in the feed |
| `product_target_url` | STRING | Product landing page URL |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of ad impressions delivered |
| `clicks` | INTEGER | Number of clicks on the ad |
| `spend` | FLOAT | Amount spent, in the ad account's currency |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |
| `cpc` | FLOAT | Average cost per click |
| `cpm` | FLOAT | Average cost per 1,000 impressions |

</details>

### Ad Stats

Daily delivery performance (impressions, clicks, spend, ctr, cpc, cpm) at ad level.

Table: `ad_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Daily report bucket date (UTC) |
| `campaign_id` (key) | STRING | Parent campaign ID |
| `ad_group_id` (key) | STRING | Parent ad group ID |
| `ad_id` (key) | STRING | Ad ID |
| `ad_name` | STRING | Ad name |
| `ad_status` | STRING | Ad status (active, paused, archived) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of ad impressions delivered |
| `clicks` | INTEGER | Number of clicks on the ad |
| `spend` | FLOAT | Amount spent, in the ad account's currency |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |
| `cpc` | FLOAT | Average cost per click |
| `cpm` | FLOAT | Average cost per 1,000 impressions |
| `conversions` | INTEGER | Attributed goal conversions (click-through + view-through) |
| `cpa` | FLOAT | Spend divided by conversions, in account currency |
| `post_click_cvr` | FLOAT | Click-through conversions divided by clicks (ratio) |
| `order_created_attributed_sales` | FLOAT | Attributed order_created value in account currency |
| `order_created_roas` | FLOAT | Attributed purchase value divided by spend |

</details>

### Ad Stats by Country

Daily delivery performance (impressions, clicks, spend, ctr, cpc, cpm) at ad level, broken down by country.

Table: `ad_stats_by_country`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Daily report bucket date (UTC) |
| `campaign_id` (key) | STRING | Parent campaign ID |
| `ad_group_id` (key) | STRING | Parent ad group ID |
| `ad_id` (key) | STRING | Ad ID |
| `ad_name` | STRING | Ad name |
| `ad_status` | STRING | Ad status (active, paused, archived) |
| `country_name` (key) | STRING | Country breakdown for this row |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of ad impressions delivered |
| `clicks` | INTEGER | Number of clicks on the ad |
| `spend` | FLOAT | Amount spent, in the ad account's currency |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |
| `cpc` | FLOAT | Average cost per click |
| `cpm` | FLOAT | Average cost per 1,000 impressions |

</details>

### Ad Stats by Device

Daily delivery performance (impressions, clicks, spend, ctr, cpc, cpm) at ad level, broken down by device.

Table: `ad_stats_by_device`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Daily report bucket date (UTC) |
| `campaign_id` (key) | STRING | Parent campaign ID |
| `ad_group_id` (key) | STRING | Parent ad group ID |
| `ad_id` (key) | STRING | Ad ID |
| `ad_name` | STRING | Ad name |
| `ad_status` | STRING | Ad status (active, paused, archived) |
| `device_type` (key) | STRING | Device type breakdown for this row |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of ad impressions delivered |
| `clicks` | INTEGER | Number of clicks on the ad |
| `spend` | FLOAT | Amount spent, in the ad account's currency |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |
| `cpc` | FLOAT | Average cost per click |
| `cpm` | FLOAT | Average cost per 1,000 impressions |

</details>

### Ad Stats by Platform

Daily delivery performance (impressions, clicks, spend, ctr, cpc, cpm) at ad level, broken down by platform.

Table: `ad_stats_by_platform`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Daily report bucket date (UTC) |
| `campaign_id` (key) | STRING | Parent campaign ID |
| `ad_group_id` (key) | STRING | Parent ad group ID |
| `ad_id` (key) | STRING | Ad ID |
| `ad_name` | STRING | Ad name |
| `ad_status` | STRING | Ad status (active, paused, archived) |
| `platform` (key) | STRING | Delivery platform breakdown: android_app, android_web, desktop_web, ios_app, ios_web, web |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of ad impressions delivered |
| `clicks` | INTEGER | Number of clicks on the ad |
| `spend` | FLOAT | Amount spent, in the ad account's currency |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |
| `cpc` | FLOAT | Average cost per click |
| `cpm` | FLOAT | Average cost per 1,000 impressions |

</details>

### Ad Stats by Product

Daily delivery performance (impressions, clicks, spend, ctr, cpc, cpm) at ad level, broken down by product.

Table: `ad_stats_by_product`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Daily report bucket date (UTC) |
| `campaign_id` (key) | STRING | Parent campaign ID |
| `ad_group_id` (key) | STRING | Parent ad group ID |
| `ad_id` (key) | STRING | Ad ID |
| `ad_name` | STRING | Ad name |
| `ad_status` | STRING | Ad status (active, paused, archived) |
| `product_feed_id` (key) | STRING | Product feed ID (joins to the product_feeds dimension table) |
| `product_item_id` (key) | STRING | Merchant catalog item ID for this row |
| `product_title` | STRING | Product title |
| `product_brand` | STRING | Product brand |
| `product_price` | FLOAT | Product price as listed in the feed, amount only (currency in product_currency) |
| `product_currency` | STRING | Currency code of product_price (e.g. EUR) |
| `product_availability` | STRING | Product availability status in the feed |
| `product_target_url` | STRING | Product landing page URL |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of ad impressions delivered |
| `clicks` | INTEGER | Number of clicks on the ad |
| `spend` | FLOAT | Amount spent, in the ad account's currency |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |
| `cpc` | FLOAT | Average cost per click |
| `cpm` | FLOAT | Average cost per 1,000 impressions |

</details>

### Campaign Conversion Stats

Daily attributed conversion totals (click-through and view-through) at campaign level.

Table: `campaign_conversion_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Daily report bucket date (UTC) |
| `campaign_id` (key) | STRING | Campaign ID |
| `campaign_name` | STRING | Campaign name |
| `campaign_status` | STRING | Campaign status (active, paused, archived) |
| `order_created_attributed_sales_currency` | STRING | Currency of the attributed sales |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `conversions` | INTEGER | Total attributed conversions (click-through takes precedence over view-through) |
| `click_through_conversions` | INTEGER | Conversions attributed to a click, within the configured click attribution window |
| `view_through_conversions` | INTEGER | Conversions attributed to a view only, within the fixed 1-day view attribution window (supplemental, not summed into conversions) |
| `order_created_attributed_sales` | FLOAT | Attributed order_created value |

</details>

### Campaign Stats

Daily delivery performance (impressions, clicks, spend, ctr, cpc, cpm) at campaign level.

Table: `campaign_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Daily report bucket date (UTC) |
| `campaign_id` (key) | STRING | Campaign ID |
| `campaign_name` | STRING | Campaign name |
| `campaign_status` | STRING | Campaign status (active, paused, archived) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of ad impressions delivered |
| `clicks` | INTEGER | Number of clicks on the ad |
| `spend` | FLOAT | Amount spent, in the ad account's currency |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |
| `cpc` | FLOAT | Average cost per click |
| `cpm` | FLOAT | Average cost per 1,000 impressions |
| `conversions` | INTEGER | Attributed goal conversions (click-through + view-through) |
| `cpa` | FLOAT | Spend divided by conversions, in account currency |
| `post_click_cvr` | FLOAT | Click-through conversions divided by clicks (ratio) |
| `order_created_attributed_sales` | FLOAT | Attributed order_created value in account currency |
| `order_created_roas` | FLOAT | Attributed purchase value divided by spend |

</details>

### Campaign Stats by Country

Daily delivery performance (impressions, clicks, spend, ctr, cpc, cpm) at campaign level, broken down by country.

Table: `campaign_stats_by_country`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Daily report bucket date (UTC) |
| `campaign_id` (key) | STRING | Campaign ID |
| `campaign_name` | STRING | Campaign name |
| `campaign_status` | STRING | Campaign status (active, paused, archived) |
| `country_name` (key) | STRING | Country breakdown for this row |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of ad impressions delivered |
| `clicks` | INTEGER | Number of clicks on the ad |
| `spend` | FLOAT | Amount spent, in the ad account's currency |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |
| `cpc` | FLOAT | Average cost per click |
| `cpm` | FLOAT | Average cost per 1,000 impressions |

</details>

### Campaign Stats by Device

Daily delivery performance (impressions, clicks, spend, ctr, cpc, cpm) at campaign level, broken down by device.

Table: `campaign_stats_by_device`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Daily report bucket date (UTC) |
| `campaign_id` (key) | STRING | Campaign ID |
| `campaign_name` | STRING | Campaign name |
| `campaign_status` | STRING | Campaign status (active, paused, archived) |
| `device_type` (key) | STRING | Device type breakdown for this row |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of ad impressions delivered |
| `clicks` | INTEGER | Number of clicks on the ad |
| `spend` | FLOAT | Amount spent, in the ad account's currency |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |
| `cpc` | FLOAT | Average cost per click |
| `cpm` | FLOAT | Average cost per 1,000 impressions |

</details>

### Campaign Stats by Platform

Daily delivery performance (impressions, clicks, spend, ctr, cpc, cpm) at campaign level, broken down by platform.

Table: `campaign_stats_by_platform`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Daily report bucket date (UTC) |
| `campaign_id` (key) | STRING | Campaign ID |
| `campaign_name` | STRING | Campaign name |
| `campaign_status` | STRING | Campaign status (active, paused, archived) |
| `platform` (key) | STRING | Delivery platform breakdown: android_app, android_web, desktop_web, ios_app, ios_web, web |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of ad impressions delivered |
| `clicks` | INTEGER | Number of clicks on the ad |
| `spend` | FLOAT | Amount spent, in the ad account's currency |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |
| `cpc` | FLOAT | Average cost per click |
| `cpm` | FLOAT | Average cost per 1,000 impressions |

</details>

### Campaign Stats by Product

Daily delivery performance (impressions, clicks, spend, ctr, cpc, cpm) at campaign level, broken down by product.

Table: `campaign_stats_by_product`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Daily report bucket date (UTC) |
| `campaign_id` (key) | STRING | Campaign ID |
| `campaign_name` | STRING | Campaign name |
| `campaign_status` | STRING | Campaign status (active, paused, archived) |
| `product_feed_id` (key) | STRING | Product feed ID (joins to the product_feeds dimension table) |
| `product_item_id` (key) | STRING | Merchant catalog item ID for this row |
| `product_title` | STRING | Product title |
| `product_brand` | STRING | Product brand |
| `product_price` | FLOAT | Product price as listed in the feed, amount only (currency in product_currency) |
| `product_currency` | STRING | Currency code of product_price (e.g. EUR) |
| `product_availability` | STRING | Product availability status in the feed |
| `product_target_url` | STRING | Product landing page URL |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of ad impressions delivered |
| `clicks` | INTEGER | Number of clicks on the ad |
| `spend` | FLOAT | Amount spent, in the ad account's currency |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |
| `cpc` | FLOAT | Average cost per click |
| `cpm` | FLOAT | Average cost per 1,000 impressions |

</details>

<!-- End of the pre-built reports -->

## Scheduling

| Setting | Default | Options |
|---|---|---|
| **Frequency** | Daily | Daily |
| **Sync time** | 3:00 AM | — |
| **Lookback window** | 30 days | 7, 14, 30 days |
| **Historical load** | — | 3, 6, 12 months or custom dates (up to 365 days) |

{% hint style="info" %}
Stats tables use a **delete-insert** strategy: each run deletes and reloads every day of the lookback window, so late conversions are picked up. Configuration tables are **append-only**: a new row is added when an object changes.
{% endhint %}

***

## Troubleshooting

<details>

<summary>Authentication error (401)</summary>

Check that you used an **Ads Manager** API key (`sk-ads-…`), not an OpenAI platform key. If the key was deleted or regenerated in Ads Manager, update it in the connector's **Settings** tab.

</details>

<details>

<summary>Conversion tables are empty</summary>

Conversions only appear once a conversion event is set up in Ads Manager (Measurement Pixel or Conversions API) and attached to your campaigns.

</details>

<details>

<summary>Product tables are empty</summary>

`*_stats_by_product` tables and `product_feeds` only contain data for campaigns running in **product feed** mode. They stay empty for standard campaigns.

</details>

<details>

<summary>Need help?</summary>

Contact QUANTI: support at support@quanti.io or consult our documentation at https://www.quanti.io/learn

</details>
