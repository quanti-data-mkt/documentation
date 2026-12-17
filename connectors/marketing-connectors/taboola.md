---
description: 'Follow our setup guide to connect Taboola to QUANTI:'
---

# Taboola

<a href="https://dbdiagram.io/e/68d2990c7c85fb9961f96134/68d299e47c85fb9961f98ba6" class="button primary" data-icon="table-tree">Prebuilt reports and definition  </a>

***

## <mark style="background-color:blue;">Prerequisites</mark>

To connect Taboola to Quanti:, you need to access a [Taboola](https://authentication.taboola.com/authentication/login) account as well as a Client ID and Secret ID, which are only available by contacting your Taboola Account Manager.

***

## <mark style="background-color:blue;">Setup instructions</mark>

1. Connect your Taboola account to permit Quanti: to access to your data
2. Connector information
   1. Connector Name : Name your connector. It must be unique.
   2. Dataset ID : Define the ID of the dataset. It must not exist yet, as it will be created and data will be sent there.
3. Select accounts to sync.
4. Select queries: You can select pre-built queries you want to sync.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 5 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Account History

Account dimension data for Taboola advertisers.

Table: `account_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Numeric ID of the Taboola account. |
| `account_id` (key) | STRING | Alphabetic ID of the Taboola account (e.g. taboola-demo-advertiser). |
| `is_active` | BOOLEAN |  |
| `language` | STRING |  |
| `name` | STRING | Account name. |
| `parent_network` | STRING | Account ID of the account the API credentials belong to (users/current/account), e.g. the network account. |
| `timezone` | STRING | Time zone name of the account (e.g. US/Eastern). |
| `type` | STRING | Account type (e.g. PARTNER). |

</details>

### Campaign History

Campaign dimension data for Taboola advertisers.

Table: `campaign_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` (key) | STRING | Alphabetic ID of the advertiser account that created the campaign. |
| `id` (key) | INTEGER | Unique ID of the campaign (numeric). |
| `approval_state` | STRING | Approval state of the campaign: APPROVED, REJECTED or PENDING. Only APPROVED campaigns can serve. |
| `cpc` | FLOAT | Cost per click bid of the campaign. |
| `daily_ad_delivery_model` | STRING | Daily delivery model: BALANCED (daily cap balanced against the monthly budget) or STRICT (daily_cap enforced). |
| `daily_cap` | FLOAT | Daily upper budget of the campaign, applied when daily_ad_delivery_model is STRICT (0 means unlimited). |
| `end_date` | DATE | End date of the campaign (9999-12-31 when open-ended). |
| `is_active` | BOOLEAN | Whether the campaign is active and may serve ads (when status is RUNNING). |
| `name` | STRING | Campaign name. |
| `spending_limit` | FLOAT | Maximum amount of money the campaign can consume. |
| `spending_limit_model` | STRING | Budget type: MONTHLY (recurring monthly budget), ENTIRE (non-recurring budget) or NONE (no spending limit). |
| `spent` | FLOAT | Estimated amount of money the campaign has consumed. |
| `start_date` | DATE | Start date of the campaign. |
| `status` | STRING | Serving status of the campaign (e.g. RUNNING, PAUSED, PENDING_START_DATE, DEPLETED, EXPIRED, TERMINATED, FROZEN, PENDING_APPROVAL). |
| `tracking_code` | STRING | Query string added to the URL of the campaign items to track Taboola traffic. |
| `traffic_allocation_mode` | STRING | Item exposure mode: OPTIMIZED (algorithm favors engaging items) or EVEN (A/B test giving items equal opportunity). |

</details>

## Fact tables

### Campaign Item Report

Daily performance by promoted item (article) including destination URL for Taboola.

Table: `campaign_item_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | TIMESTAMP |  |
| `campaign_id` (key) | INTEGER | Taboola campaign ID (numeric). |
| `campaign_name` | STRING | Human-readable campaign name. |
| `item_id` (key) | STRING | Unique ID of the item (ad), as a numeric string. |
| `item_name` | STRING | Title (display name) of the item. |
| `url` | STRING | Destination URL of the item. |
| `thumbnail_url` | STRING | Thumbnail image URL of the item. |
| `content_provider` | STRING | Machine-readable advertiser name (account ID). |
| `currency` | STRING | ISO 4217 currency code of the money columns. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Total number of served ads. Use visible_impressions to measure impressions (MRC guidelines). |
| `visible_impressions` | INTEGER | Total number of viewable impressions (at least 50% of the pixels visible). Recommended impressions metric. |
| `clicks` | INTEGER | Total number of clicks. |
| `spent` | FLOAT | Total amount spent, in the report currency. |
| `conversions_value` | FLOAT | Total revenue from conversions, in the report currency. |
| `ctr` | FLOAT | Click-through rate, as a percentage (clicks / impressions). Deprecated by Taboola in favor of vctr. |
| `vctr` | FLOAT | Viewable click-through rate, as a percentage (clicks / visible_impressions). Recommended CTR metric. |
| `cpc` | FLOAT | Average cost per click (spent / clicks). |
| `cpm` | FLOAT | Cost per 1,000 served impressions (spent / impressions * 1000). Deprecated by Taboola in favor of vcpm. |
| `vcpm` | FLOAT | Cost per 1,000 viewable impressions (spent / visible_impressions * 1000). Recommended CPM metric. |
| `cpa` | FLOAT | Average cost per action (spent / actions). |
| `cvr` | FLOAT | Average conversion rate, as a percentage (actions / clicks). |
| `roas` | FLOAT | Return on ad spend: total conversion value divided by total ad spend. |

</details>

### Campaign Site Day Report

Daily campaign performance report by site for Taboola.

Table: `campaign_site_day_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | TIMESTAMP | Start date of the reporting period (same as date_end_period for daily data). |
| `date_end_period` | TIMESTAMP | End date of the reporting period (same as date for daily data). |
| `blocking_level` | STRING | Blocking level of the site: NONE, CAMPAIGN, ADVERTISER or AUTO. |
| `campaign_id` (key) | INTEGER | Taboola campaign ID (numeric). |
| `campaign_name` | STRING | Human-readable campaign name. |
| `currency` | STRING | ISO 4217 currency code of the money columns. |
| `date_time` | TIMESTAMP |  |
| `site` (key) | STRING | Alphabetic site (publisher account) ID. |
| `site_name` | STRING | Site (publisher) name. |
| `timezone` | STRING | Time zone of the report data, as returned in the report response. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `clicks` | INTEGER | Total clicks. |
| `conversions_value` | FLOAT | Total revenue from conversions, in the report currency. |
| `cpa` | FLOAT | Cost per action, considering all conversions (spent / conversions). |
| `cpa_actions_num` | INTEGER | Total number of actions (conversions). |
| `cpa_actions_num_from_clicks` | INTEGER | Number of click-through actions (conversions); look-back window set per conversion rule (default 30 days). |
| `cpa_actions_num_from_views` | INTEGER | Number of view-through actions (conversions); look-back window set per conversion rule (default 24 hours). |
| `cpa_clicks` | FLOAT | Cost per action for click-through conversions only (spent / click-through conversions). |
| `cpa_conversion_rate` | FLOAT | Conversion rate, as a percentage, considering all conversions (conversions / clicks). |
| `cpa_conversion_rate_clicks` | FLOAT | Click-through conversion rate, as a percentage (click-through conversions / clicks). |
| `cpa_conversion_rate_views` | FLOAT | View-through conversion rate, as a percentage (view-through conversions / clicks). |
| `cpa_views` | FLOAT | Cost per action for view-through conversions only (spent / view-through conversions). |
| `cpc` | FLOAT | Actual cost per click (spent / clicks). |
| `cpm` | FLOAT | Cost per 1,000 served impressions (spent / impressions * 1000). |
| `ctr` | FLOAT | Click-through rate, as a percentage (clicks / impressions). Deprecated by Taboola in favor of vctr. |
| `impressions` | INTEGER | Total number of served ads. Use visible_impressions to measure impressions (MRC guidelines). |
| `roas` | FLOAT | Return on ad spend, as a percentage (conversions_value / spent). |
| `roas_clicks` | FLOAT | Return on ad spend for click-through conversions, as a percentage. |
| `roas_views` | FLOAT | Return on ad spend for view-through conversions, as a percentage. |
| `spent` | FLOAT | Total amount spent on campaign bidding, in the report currency. |
| `vcpm` | FLOAT | Cost per 1,000 viewable impressions (spent / visible_impressions * 1000). Recommended CPM metric. |
| `vctr` | FLOAT | Viewable click-through rate, as a percentage (clicks / visible_impressions). Recommended CTR metric. |
| `visible_impressions` | INTEGER | Total number of viewable impressions (at least 50% of the pixels visible). Recommended impressions metric. |

</details>

### User Segment Report

Daily campaign performance broken down by 3rd party audience segment (Marketplace Audiences) for Taboola.

Table: `user_segment_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | TIMESTAMP | Reporting day of the statistics. |
| `campaign_id` (key) | INTEGER | Taboola campaign ID (numeric) the audience statistics belong to. |
| `data_partner_audience_id` (key) | STRING | Machine-readable data partner audience ID. |
| `partner_name` | STRING | Human-readable name of the data partner providing the audience. |
| `audience_name` | STRING | Human-readable audience (segment) name. |
| `audience_description` | STRING | Description of the audience segment, as provided by the data partner. |
| `currency` | STRING | ISO 4217 currency code of the money columns. |
| `timezone` | STRING | Time zone of the report data, as returned in the report response. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Total number of served ads. Use visible_impressions to measure impressions (MRC guidelines). |
| `visible_impressions` | INTEGER | Total number of viewable impressions (at least 50% of the pixels visible). Recommended impressions metric. |
| `clicks` | INTEGER | Total clicks. |
| `spent` | FLOAT | Total amount spent on campaign bidding, in the report currency. |
| `conversions_value` | FLOAT | Total revenue from conversions, in the report currency. |
| `ctr` | FLOAT | Click-through rate, as a percentage (clicks / impressions). Deprecated by Taboola in favor of vctr. |
| `vctr` | FLOAT | Viewable click-through rate, as a percentage (clicks / visible_impressions). Recommended CTR metric. |
| `cpc` | FLOAT | Actual cost per click (spent / clicks). |
| `cpm` | FLOAT | Cost per 1,000 served impressions (spent / impressions * 1000). |
| `vcpm` | FLOAT | Cost per 1,000 viewable impressions (spent / visible_impressions * 1000). Recommended CPM metric. |
| `cpa` | FLOAT | Cost per action, considering all conversions (spent / conversions). |
| `cvr` | FLOAT |  |
| `roas` | FLOAT | Return on ad spend, as a percentage (conversions_value / spent). |

</details>

<!-- End of the pre-built reports -->

## <mark style="background-color:blue;">Data Schema</mark>

### Dimensions

#### `account_history`

```mermaid
erDiagram
    account_history {
        timestamp _quanti_loaded_at PK
        int id PK
        string account_id PK
        boolean is_active
        string language
        string name
        string parent_network
        string timezone
        string type
    }
```

#### `campaign_history`

```mermaid
erDiagram
    campaign_history {
        timestamp _quanti_loaded_at PK
        string account_id PK
        int id PK
        string approval_state
        float cpc
        string daily_ad_delivery_model
        float daily_cap
        date end_date
        boolean is_active
        string name
        float spending_limit
        string spending_limit_model
        float spent
        date start_date
        string status
        string tracking_code
        string traffic_allocation_mode
    }
```

### Reports

#### `campaign_site_day_report`

```mermaid
erDiagram
    campaign_site_day_report {
        timestamp _quanti_date PK
        int campaign_id PK
        string site PK
        string campaign_name
        string site_name
        int impressions
        int visible_impressions
        int clicks
        float spent
        float ctr
        float vctr
        float cpc
        float cpm
        float vcpm
        float cpa
        float roas
        float conversions_value
        string currency
        string timezone
    }
```

#### `campaign_item_report`

```mermaid
erDiagram
    campaign_item_report {
        timestamp _quanti_date PK
        int campaign_id PK
        string item_id PK
        string campaign_name
        string item_name
        string url
        string thumbnail_url
        string content_provider
        int impressions
        int visible_impressions
        int clicks
        float spent
        float conversions_value
        float ctr
        float vctr
        float cpc
        float cpm
        float vcpm
        float cpa
        float cvr
        float roas
        string currency
    }
```

#### `user_segment_report`

```mermaid
erDiagram
    user_segment_report {
        timestamp _quanti_date PK
        int campaign_id PK
        string data_partner_audience_id PK
        string partner_name
        string audience_name
        string audience_description
        int impressions
        int visible_impressions
        int clicks
        float spent
        float conversions_value
        float ctr
        float vctr
        float cpc
        float cpm
        float vcpm
        float cpa
        float cvr
        float roas
        string currency
        string timezone
    }
```

***

<a href="https://dbdiagram.io/e/68d2990c7c85fb9961f96134/68d299e47c85fb9961f98ba6" class="button primary" data-icon="table-tree">Prebuilt reports and definition  </a>
