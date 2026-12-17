---
description: 'Follow our setup guide to connect Microsoft Advertising to QUANTI:'
---

# Microsoft Advertising

<a href="https://dbdiagram.io/e/682704361227bdcb4e9c9d5b/6827045e1227bdcb4e9ca579" class="button primary" data-icon="table-tree">Prebuilt reports and definition  </a>

***

## <mark style="background-color:blue;">Prerequisites</mark>

To connect Microsoft Advertising to Quanti:, you need to access a [Microsoft Advertising](https://ads.microsoft.com/?signout=true\&ccuisrc=4) account.

***

## <mark style="background-color:blue;">Setup instructions</mark>

* Connect your Microsoft account to permit Quanti: to access to your data
* Connector information
  1. Connector Name : Name your connector. It must be unique.
  2. Dataset ID : Define the ID of the dataset. It must not exist yet, as it will be created and data will be sent there.
* Select accounts to sync.
* Select queries: You can select pre-built queries that you want to sync.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 2 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

### Ad Performance Daily Report

Daily advertising performance at ad level. Analyze Microsoft Ads ad delivery results (impressions, clicks, spend, conversions). Compare performance by ad, ad group and campaign.

Table: `ad_performance_daily_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date for daily aggregated metrics |
| `account_id` (key) | STRING | Advertising account ID |
| `account_name` | STRING | Advertising account name |
| `account_number` | STRING | Account number |
| `ad_description` | STRING | Ad description |
| `ad_description2` | STRING | Ad description 2 |
| `ad_distribution` (key) | STRING | Ad distribution |
| `ad_group_id` (key) | STRING | Ad group ID |
| `ad_group_name` | STRING | Ad group name |
| `ad_group_status` | STRING | Ad group status |
| `ad_id` (key) | STRING | Ad ID |
| `ad_title` | STRING | Ad title |
| `ad_type` | STRING | Ad type |
| `bid_match_type` (key) | STRING | Bid match type |
| `campaign_id` | STRING | Campaign ID |
| `campaign_name` | STRING | Campaign name |
| `campaign_status` | STRING | Campaign status |
| `currency_code` | STRING | Currency code |
| `custom_parameters` | STRING | Custom parameters |
| `delivered_match_type` (key) | STRING | Delivered match type |
| `destination_url` | STRING | Destination URL |
| `device_os` (key) | STRING | Operating system |
| `device_type` (key) | STRING | Device type |
| `final_app_url` | STRING | Final app URL |
| `language` (key) | STRING | Language |
| `network` (key) | STRING | Distribution network |
| `top_vs_other` (key) | STRING | Position (Top vs Other) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `all_conversion_rate` | STRING | Conversion rate (all) |
| `all_conversions` | INTEGER | All conversions |
| `all_conversions_qualified` | FLOAT | All qualified conversions |
| `all_cost_per_conversion` | FLOAT | Cost per conversion (all) |
| `all_return_on_ad_spend` | FLOAT | ROAS (all conversions) |
| `all_revenue` | FLOAT | Revenue (all conversions) |
| `all_revenue_per_conversion` | FLOAT | Revenue per conversion (all) |
| `assists` | INTEGER | Assists |
| `average_cpc` | STRING | Average CPC |
| `average_position` | STRING | Average position |
| `clicks` | INTEGER | Number of clicks |
| `conversion_rate` | STRING | Conversion rate |
| `conversions` | INTEGER | Number of conversions |
| `conversions_qualified` | FLOAT | Qualified conversions |
| `cost_per_assist` | FLOAT | Cost per assist |
| `cost_per_conversion` | FLOAT | Cost per conversion |
| `ctr` | STRING | Click-through rate (CTR) |
| `impressions` | INTEGER | Number of impressions |
| `return_on_ad_spend` | FLOAT | Return on ad spend |
| `revenue` | FLOAT | Revenue |
| `revenue_per_assist` | FLOAT | Revenue per assist |
| `revenue_per_conversion` | FLOAT | Revenue per conversion |
| `spend` | FLOAT | Total spend |
| `view_through_conversions` | STRING | View-through conversions |
| `view_through_conversions_qualified` | STRING | View-through qualified conversions |

</details>

### Campaign Performance Daily Report

Daily advertising performance at campaign level. Analyze Microsoft Ads campaign delivery results (impressions, clicks, spend, conversions). Compare performance over time and by device/network.

Table: `campaign_performance_daily_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date for daily aggregated metrics |
| `account_id` (key) | STRING | Advertising account ID |
| `account_name` | STRING | Advertising account name |
| `account_number` | STRING | Account number |
| `ad_distribution` (key) | STRING | Ad distribution (Search, Audience) |
| `bid_match_type` (key) | STRING | Bid match type |
| `budget_association_status` | STRING | Budget association status |
| `budget_name` | STRING | Budget name |
| `budget_status` | STRING | Budget status |
| `campaign_id` (key) | STRING | Campaign ID |
| `campaign_name` | STRING | Campaign name |
| `campaign_status` | STRING | Campaign status |
| `currency_code` | STRING | Currency code |
| `custom_parameters` | STRING | Custom parameters |
| `delivered_match_type` (key) | STRING | Delivered match type |
| `device_os` (key) | STRING | Device operating system |
| `device_type` (key) | STRING | Device type |
| `network` (key) | STRING | Distribution network |
| `top_vs_other` (key) | STRING | Position (Top vs Other) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `ad_relevance` | STRING | Ad relevance score |
| `all_conversion_rate` | STRING | Conversion rate (all conversions) |
| `all_conversions` | INTEGER | Total number of conversions (all) |
| `all_conversions_qualified` | FLOAT | Qualified conversions (all) |
| `all_cost_per_conversion` | FLOAT | Cost per conversion (all) |
| `all_return_on_ad_spend` | FLOAT | ROAS (all conversions) |
| `all_revenue` | FLOAT | Total revenue (all conversions) |
| `all_revenue_per_conversion` | FLOAT | Revenue per conversion (all) |
| `assists` | INTEGER | Number of assists |
| `average_cpc` | STRING | Average cost per click |
| `average_position` | STRING | Average position |
| `clicks` | INTEGER | Number of clicks |
| `conversion_rate` | STRING | Conversion rate |
| `conversions` | INTEGER | Number of conversions |
| `conversions_qualified` | FLOAT | Qualified conversions |
| `cost_per_assist` | FLOAT | Cost per assist |
| `cost_per_conversion` | FLOAT | Cost per conversion |
| `ctr` | STRING | Click-through rate (CTR) |
| `expected_ctr` | STRING | Expected CTR |
| `historical_ad_relevance` | STRING | Historical ad relevance |
| `historical_expected_ctr` | STRING | Historical expected CTR |
| `historical_landing_page_experience` | STRING | Historical landing page experience |
| `historical_quality_score` | STRING | Historical quality score |
| `impressions` | INTEGER | Number of impressions |
| `landing_page_experience` | STRING | Landing page experience |
| `low_quality_clicks` | STRING | Low quality clicks |
| `low_quality_clicks_percent` | STRING | Low quality clicks percentage |
| `low_quality_conversion_rate` | STRING | Low quality conversion rate |
| `low_quality_conversions` | STRING | Low quality conversions |
| `low_quality_conversions_qualified` | STRING | Low quality qualified conversions |
| `low_quality_general_clicks` | STRING | Low quality general clicks |
| `low_quality_impressions` | STRING | Low quality impressions |
| `low_quality_impressions_percent` | STRING | Low quality impressions percentage |
| `low_quality_sophisticated_clicks` | STRING | Low quality sophisticated clicks |
| `phone_calls` | STRING | Number of phone calls |
| `phone_impressions` | STRING | Phone impressions |
| `ptr` | STRING | Phone-through rate |
| `quality_score` | STRING | Quality score |
| `return_on_ad_spend` | FLOAT | Return on ad spend (ROAS) |
| `revenue` | FLOAT | Generated revenue |
| `revenue_per_assist` | FLOAT | Revenue per assist |
| `revenue_per_conversion` | FLOAT | Revenue per conversion |
| `spend` | FLOAT | Total spend |
| `view_through_conversions` | STRING | View-through conversions |
| `view_through_conversions_qualified` | STRING | View-through qualified conversions |

</details>

<!-- End of the pre-built reports -->
