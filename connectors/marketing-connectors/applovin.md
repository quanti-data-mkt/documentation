---
description: 'Follow our setup guide to connect AppLovin to QUANTI:'
---

# AppLovin

{% hint style="info" %}
Sync your AppLovin Growth advertiser performance (campaigns and creatives) into your warehouse.
{% endhint %}

***

## Prerequisites

* An AppLovin advertiser account.
* A **Report Key**, found by clicking your account in the top right of the AppLovin dashboard and selecting **Keys**.

***

## Authentication

The connector uses your AppLovin **Report Key**. Find it by clicking your account in the top right of the AppLovin dashboard and selecting **Keys**, then paste it in the setup screen.

***

## Setup Instructions

{% stepper %}
{% step %}
**Enter your Report Key**

Paste your AppLovin **Report Key**.
{% endstep %}

{% step %}
**Choose your reports**

Select the reports to sync.
{% endstep %}
{% endstepper %}

***

## Data Model

```mermaid
erDiagram
    campaign_performance {
        DATE day
        STRING campaign_id_external PK
        STRING platform PK
        STRING country PK
        INTEGER impressions
        FLOAT cost
    }
    ad_performance {
        DATE day
        STRING campaign_id_external PK
        STRING creative_set_id PK
        STRING ad_type PK
        STRING platform PK
        STRING country PK
        INTEGER impressions
        FLOAT cost
    }
    campaign_performance ||--o{ ad_performance : "campaign_id_external"
```

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 2 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

### Ad Performance

Daily creative-level performance metrics broken down by ad, ad type, platform, and country.

Table: `ad_performance`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `day` | DATE | Reporting date (YYYY-MM-DD) |
| `campaign_id_external` (key) | STRING | Unique campaign reference ID |
| `creative_set_id` (key) | STRING | Unique creative set identifier |
| `ad` | STRING | Name of the advertisement |
| `ad_type` (key) | STRING | Ad type (APPOPEN, GRAPHIC, PLAY, REWARD, VIDEO) |
| `platform` (key) | STRING | Target platform (android, fireos, ios, tvos) |
| `country` (key) | STRING | ISO 3166-1 alpha-2 country code |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of ad impressions served |
| `clicks` | INTEGER | Number of ad clicks |
| `cost` | FLOAT | Total advertiser spend in USD |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |

</details>

### Campaign Performance

Daily campaign performance metrics broken down by campaign, platform, and country.

Table: `campaign_performance`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `day` | DATE | Reporting date (YYYY-MM-DD) |
| `campaign` | STRING | Campaign name |
| `campaign_id_external` (key) | STRING | Unique campaign reference ID |
| `platform` (key) | STRING | Target platform (android, fireos, ios, tvos) |
| `country` (key) | STRING | ISO 3166-1 alpha-2 country code |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of ad impressions served |
| `clicks` | INTEGER | Number of ad clicks |
| `conversions` | INTEGER | Number of attributed installs or conversions |
| `cost` | FLOAT | Total advertiser spend in USD |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |
| `conversion_rate` | FLOAT | Conversion rate (conversions / clicks) |
| `average_cpa` | FLOAT | Average cost per conversion in USD |

</details>

<!-- End of the pre-built reports -->

## Scheduling

| Setting | Default | Options |
|---|---|---|
| **Frequency** | Daily | Daily, Weekly |
| **Sync time** | 6:00 AM | — |
| **Lookback window** | 3 days | 1, 3, 7 days |
| **Historical load** | Up to 1 year | 3 months, 6 months, 12 months or custom dates |

