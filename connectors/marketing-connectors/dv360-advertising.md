---
description: 'Follow our setup guide to connect Google Display & Video 360 to QUANTI:'
---

# Google Display & Video 360

<a href="https://dbdiagram.io/e/689b4a341d75ee360a3f3158/689b4a4c1d75ee360a3f363f" class="button primary" data-icon="table-tree">Prebuilt reports and definition  </a>

***

## <mark style="background-color:blue;">Prerequisites</mark>

To connect Google DV360 to Quanti:, you need to access a Google account and an advertiser account [here](https://marketingplatform.google.com/about/display-video-360/).

***

## <mark style="background-color:blue;">Setup instructions</mark>

1. Connect your Google account to permit Quanti: to access to your data
2. Connector information
   1. Connector Name : Name your connector. It must be unique.
   2. Dataset ID : Define the ID of the dataset. It must not exist yet, as it will be created and data will be sent there.
3. Select Partners & Advertisers : Choose accounts to sync.
4. Select queries : Choose the pre-built queries you’d like to synchronize.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 5 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

### Campaign Age Gender

Campaign performance by age group and gender. Analyze campaign reach by age group and gender demographics.

Table: `campaign_age_gender`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date |
| `advertiser` | STRING | Advertiser name |
| `advertiser_id` (key) | STRING | DV360 Advertiser ID |
| `campaign` | STRING | Campaign name |
| `campaign_id` (key) | STRING | Campaign ID |
| `age` (key) | STRING | Age group |
| `country` (key) | STRING | Country |
| `gender` (key) | STRING | Gender |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of impressions |
| `clicks` | INTEGER | Number of clicks |

</details>

### Campaign Geo Device

Campaign performance by region, country and device type. Analyze campaign performance by geographic region, country and device type.

Table: `campaign_geo_device`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date |
| `advertiser` | STRING | Advertiser name |
| `advertiser_id` (key) | STRING | DV360 Advertiser ID |
| `campaign` | STRING | Campaign name |
| `campaign_id` (key) | STRING | Campaign ID |
| `advertiser_currency` | STRING | Advertiser currency code |
| `region` (key) | STRING | Geographic region |
| `country` (key) | STRING | Country |
| `device_type` (key) | STRING | Device type |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `billable_cost_adv_currency` | FLOAT | Billable cost in advertiser currency |
| `billable_impressions` | FLOAT | Billable impressions |
| `clicks` | INTEGER | Number of clicks |
| `active_view_measurable_impressions` | INTEGER | Active View measurable impressions |
| `active_view_viewable_impressions` | INTEGER | Active View viewable impressions |
| `complete_views_video` | INTEGER | Complete video views |
| `first_quartile_views_video` | INTEGER | First quartile video views (25%) |
| `impressions` | INTEGER | Number of impressions |
| `midpoint_views_video` | INTEGER | Midpoint video views (50%) |
| `post_click_conversions` | INTEGER | Post-click conversions |
| `post_view_conversions` | INTEGER | Post-view conversions |
| `starts_video` | INTEGER | Video play starts |
| `third_quartile_views_video` | INTEGER | Third quartile video views (75%) |
| `video_cost_ecpcv_adv_currency` | FLOAT | Video media cost eCPCV in advertiser currency |
| `video_revenue_ecpcv_adv_currency` | FLOAT | Revenue in advertiser currency |

</details>

### Campaign Stats

Campaign-level performance statistics by day with video metrics. Analyze campaign delivery results with video metrics (impressions, clicks, cost, video quartiles).

Table: `campaign_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date |
| `advertiser` | STRING | Advertiser name |
| `advertiser_id` (key) | STRING | DV360 Advertiser ID |
| `campaign` | STRING | Campaign name |
| `campaign_id` (key) | STRING | Campaign ID |
| `advertiser_currency` | STRING | Advertiser currency code |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `billable_cost_adv_currency` | FLOAT | Billable cost in advertiser currency |
| `clicks` | INTEGER | Number of clicks |
| `complete_views_video` | INTEGER | Complete video views |
| `first_quartile_views_video` | INTEGER | First quartile video views (25%) |
| `impressions` | INTEGER | Number of impressions |
| `midpoint_views_video` | INTEGER | Midpoint video views (50%) |
| `starts_video` | INTEGER | Video play starts |
| `third_quartile_views_video` | INTEGER | Third quartile video views (75%) |
| `total_video_media_cost_ecpcv_adv_currency` | FLOAT | Total video media cost eCPCV in advertiser currency |
| `video_cost_ecpcv_adv_currency` | FLOAT | Video media cost eCPCV in advertiser currency |

</details>

### Creative Stats

Creative-level performance statistics by day with IO and line item breakdown. Analyze creative-level performance with full campaign/IO/line item hierarchy.

Table: `creative_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date |
| `advertiser` | STRING | Advertiser name |
| `advertiser_currency` | STRING | Advertiser currency code |
| `advertiser_id` (key) | STRING | DV360 Advertiser ID |
| `campaign` | STRING | Campaign name |
| `campaign_id` (key) | STRING | Campaign ID |
| `insertion_order` | STRING | Insertion Order name |
| `insertion_order_id` (key) | STRING | Insertion Order ID |
| `line_item` | STRING | Line Item name |
| `line_item_id` (key) | STRING | Line Item ID |
| `creative` | STRING | Creative name |
| `creative_id` (key) | STRING | Creative ID |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `billable_cost_adv_currency` | FLOAT | Billable cost in advertiser currency |
| `billable_impressions` | FLOAT | Billable impressions |
| `clicks` | INTEGER | Number of clicks |
| `complete_views_video` | INTEGER | Complete video views |
| `first_quartile_views_video` | INTEGER | First quartile video views (25%) |
| `impressions` | INTEGER | Number of impressions |
| `active_view_measurable_impressions` | FLOAT | Active View measurable impressions |
| `active_view_viewable_impressions` | INTEGER | Active View viewable impressions |
| `midpoint_views_video` | INTEGER | Midpoint video views (50%) |
| `post_click_conversions` | INTEGER | Post-click conversions |
| `post_view_conversions` | INTEGER | Post-view conversions |
| `starts_video` | INTEGER | Video play starts |
| `third_quartile_views_video` | INTEGER | Third quartile video views (75%) |
| `video_cost_ecpcv_adv_currency` | FLOAT | Video media cost eCPCV in advertiser currency |
| `video_revenue_ecpcv_adv_currency` | FLOAT | Revenue in advertiser currency |

</details>

### URL Stats

Campaign performance by app/URL placement. Analyze performance by app/URL placement to identify top-performing sites.

Table: `url_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date |
| `advertiser` | STRING | Advertiser name |
| `advertiser_currency` | STRING | Advertiser currency code |
| `advertiser_id` (key) | STRING | DV360 Advertiser ID |
| `campaign` | STRING | Campaign name |
| `campaign_id` (key) | STRING | Campaign ID |
| `appurl` (key) | STRING | App or URL placement |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `billable_cost_adv_currency` | FLOAT | Billable cost in advertiser currency |
| `billable_impressions` | FLOAT | Billable impressions |
| `clicks` | INTEGER | Number of clicks |
| `complete_views_video` | INTEGER | Complete video views |
| `first_quartile_views_video` | INTEGER | First quartile video views (25%) |
| `impressions` | INTEGER | Number of impressions |
| `midpoint_views_video` | INTEGER | Midpoint video views (50%) |
| `post_click_conversions` | INTEGER | Post-click conversions |
| `post_view_conversions` | INTEGER | Post-view conversions |
| `starts_video` | INTEGER | Video play starts |
| `third_quartile_views_video` | INTEGER | Third quartile video views (75%) |
| `video_cost_ecpcv_adv_currency` | FLOAT | Video media cost eCPCV in advertiser currency |
| `video_revenue_ecpcv_adv_currency` | FLOAT | Revenue in advertiser currency |
| `active_view_viewable_impressions` | INTEGER | Active View viewable impressions |
| `active_view_measurable_impressions` | INTEGER | Active View measurable impressions |

</details>

<!-- End of the pre-built reports -->
