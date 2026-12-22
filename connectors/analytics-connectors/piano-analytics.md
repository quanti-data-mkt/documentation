---
description: 'Follow our setup guide to connect Piano to QUANTI:'
---

# Piano Analytics

<a href="https://dbdiagram.io/e/684ae2df1dff20a534ca7171/684ae3f71dff20a534ca9d5f" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

{% hint style="warning" %}
**Piano Analytics limits the number of rows returned per query to 1,500,000.**\
We split our queries by day and by account, but it's important to understand that if a single query for one account exceeds 1,500,000 rows, the API returns an error.\
As a result, the query fails, and the data is not inserted into our system.

To avoid this, make sure to use the filtering feature to reduce the number of returned rows and stay within the API limits.
{% endhint %}

## Prerequisites

To connect Piano to QUANTI, you need a [Piano](https://piano.io/fr/?utm_source=quanti.io\&utm_medium=partnership\&utm_campaign=ecommerce-data-connector) account.

## Setup instructions

### Find your credentials

{% stepper %}
{% step %}
#### Access your profile parameters

Go on your profile parameters to the top-right corner : See profile > API Key<br>

<figure><img src="../../.gitbook/assets/piano1.png" alt="Access path to API keys on Piano interface"><figcaption><p>Access path to API keys on Piano interface<br></p></figcaption></figure>
{% endstep %}

{% step %}
#### Create a new API Key

Create a new API Key clicking on the blue button "Create a new API Key".<br>

<figure><img src="../../.gitbook/assets/piano2.png" alt="Button to generate a new API key on Piano interface" width="263"><figcaption><p>Button to generate a new API key</p></figcaption></figure>
{% endstep %}

{% step %}
#### Give it a name and a description

Give it a name and a description. Let the box ticked and save it.<br>

<figure><img src="../../.gitbook/assets/piano3.png" alt="Description pop-in of API key in Piano interface" width="563"><figcaption><p>Description pop-in of API key</p></figcaption></figure>
{% endstep %}

{% step %}
#### Note the API credentials

Make a note of the API credentials. You will need it to configure QUANTI.
{% endstep %}
{% endstepper %}

### Find your Website ID

Your **Website ID** is in the url when you are connected to your Piano account. This is the value of the parameter **site**.

`https://explorer.atinternet-solutions.com/core/#/overview/overview/020202?period.shortcut=yesterday&period.granularity=3&site=`**`612329`**`&graph.options.defaultlist=minmax&graph.options.comparisonlist=nocomparison&graph.options.eventloglist=eventlog&isIgnoreNullProperties=false`

### Connector configuration

{% stepper %}
{% step %}
#### Authorize your account

1. Access Key and Secret Key retrieved following the steps above.
2. Site ID retrieved following the steps above.
{% endstep %}

{% step %}
#### Connector information

1. Connector Name : Name your connector. It must be unique.
2. Dataset ID : Define the ID of the dataset. It must not exist yet, as it will be created and data will be sent there.
{% endstep %}

{% step %}
#### Create reports

Select the pre-built reports you want to activate, and/or create your own custom reports. To help you configure custom reports, refer to the 'Custom reports' chapter below.
{% endstep %}
{% endstepper %}

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 12 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

### Content Pages

Content pages performance metrics including visits, events and time spent. Analyze page-level content performance. Track page views, time spent, bounce rates, entry/exit rates and revenue per page.

Table: `content_pages`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `page` (key) | STRING | Page name |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `m_bounces` | INTEGER | Number of bounces |
| `m_events` | INTEGER | Number of events |
| `m_events_all` | INTEGER | Total number of events |
| `m_page_loads` | INTEGER | Number of page views |
| `m_time_spent` | FLOAT | Time spent (seconds) |
| `m_transactions` | INTEGER | Number of transactions |
| `m_transactions_turnover_withtax` | FLOAT | Revenue including tax |
| `m_unique_visitors` | INTEGER | Unique visitors |
| `m_users` | INTEGER | Number of users |
| `m_entry_rate` | STRING | Entry rate |
| `m_exit_rate` | STRING | Exit rate |
| `m_visits` | INTEGER | Number of visits |

</details>

### Device & Tech

Audience breakdown by device type, operating system, browser and screen resolution. Analyze audience distribution by device type, OS, browser and screen resolution.

Table: `device_tech`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `device_type` (key) | STRING | Device type (mobile, desktop, tablet) |
| `os` (key) | STRING | Operating system |
| `browser_group` (key) | STRING | Browser family/group |
| `device_screen_width` (key) | STRING | Screen width in pixels |
| `device_screen_height` (key) | STRING | Screen height in pixels |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `m_visits` | INTEGER | Number of visits |
| `m_unique_visitors` | INTEGER | Unique visitors |
| `m_bounce_rate` | STRING | Bounce rate |

</details>

### Geography

Audience and revenue breakdown by geographic zone (country, region, city). Analyze audience and revenue distribution by geographic zone (country, region, city).

Table: `geo_breakdown`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `geo_country` (key) | STRING | Country |
| `geo_region` (key) | STRING | Region |
| `geo_city` (key) | STRING | City |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `m_visits` | INTEGER | Number of visits |
| `m_unique_visitors` | INTEGER | Unique visitors |
| `m_transactions` | INTEGER | Number of transactions |
| `m_transactions_turnover_withtax` | FLOAT | Revenue including tax |

</details>

### Internal Search

Internal site search performance: keywords searched, results consulted and click position. Analyze internal site search usage. Track search keywords, result consultation and click-through position.

Table: `internal_search`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ise_keyword` (key) | STRING | Search keyword/query typed by the visitor |
| `ise_page` (key) | STRING | Result page number (pagination) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `m_unique_visitors` | INTEGER | Unique visitors |

</details>

### Marketing Campaigns

Consolidated view of traffic and conversion by marketing campaign (UTM), aggregating acquisition and conversion data. Analyze marketing campaign performance end to end: visits generated and resulting conversions/revenue, per campaign/UTM.

Table: `marketing_campaigns`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `src` (key) | STRING | Traffic source (SEO, SEA, Direct, etc.) |
| `src_campaign` (key) | STRING | Source campaign name |
| `src_content` (key) | STRING | UTM Content |
| `src_term` (key) | STRING | UTM Term |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `m_visits` | INTEGER | Number of visits |
| `m_transactions` | INTEGER | Number of transactions |
| `m_transactions_turnover_withtax` | FLOAT | Revenue including tax |

</details>

### Onsite Ads Performance

Onsite advertising and self-promotion performance: impressions, clicks and CTR by placement. Analyze onsite advertising and self-promotion performance. Track impressions, clicks and CTR by placement, format and advertiser.

Table: `onsite_ads_performance`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `onsitead_campaign` (key) | STRING | Ad campaign name |
| `onsitead_type` (key) | STRING | Ad type: self_promotion or publisher |
| `onsitead_general_placement` (key) | STRING | Ad placement/position on page |
| `onsitead_format` (key) | STRING | Ad format |
| `onsitead_advertiser` (key) | STRING | Advertiser name (publisher ads only) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `m_clicks` | INTEGER | Number of clicks |

</details>

### Product & Cart Funnel

Product and cart funnel: views, add/remove to cart and purchases, complementing the transaction_source prebuild. Analyze the product and cart funnel from product view to purchase. Complements transaction_source, which only captures the final transaction.

Table: `product_cart_funnel`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `product_id` (key) | STRING | Product identifier |
| `product_category1` (key) | STRING | Product category (level 1) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `m_prod_page_loads` | INTEGER | Number of product page views |
| `m_prod_add_cart` | INTEGER | Number of add-to-cart events |
| `m_prod_remove_cart` | INTEGER | Number of remove-from-cart events |
| `m_prod_purchased` | INTEGER | Number of products purchased |
| `m_prod_qty_purchased` | INTEGER | Quantity of units purchased |

</details>

### Publisher Ad Revenue

Third-party advertising performance and revenue for publishers monetizing their audience. Analyze third-party advertising performance and revenue by advertiser, format and placement.

Table: `publisher_ad_revenue`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `onsitead_advertiser` (key) | STRING | Advertiser name |
| `onsitead_format` (key) | STRING | Ad format |
| `onsitead_general_placement` (key) | STRING | Ad placement/position on page |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `m_clicks` | INTEGER | Number of clicks |

</details>

### Traffic Sources

Traffic sources metrics including visits, events and revenue by campaign. Analyze website traffic sources performance (SEO, SEA, Direct, referrals). Compare visits, bounce rates, events and revenue by campaign and source type.

Table: `traffic_sources`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `src` (key) | STRING | Traffic source (SEO, SEA, Direct, etc.) |
| `src_campaign` (key) | STRING | Source campaign name |
| `src_detail` (key) | STRING | Source detail |
| `src_type` (key) | STRING | Source type |
| `src_referrer_url` (key) | STRING | Referrer URL |
| `src_referrer_site_url` (key) | STRING | Referrer site URL |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `m_bounces` | INTEGER | Number of bounces |
| `m_events` | INTEGER | Number of events |
| `m_events_all` | INTEGER | Total number of events |
| `m_page_loads` | INTEGER | Number of page views |
| `m_time_spent` | FLOAT | Time spent (seconds) |
| `m_transactions` | INTEGER | Number of transactions |
| `m_transactions_turnover_withtax` | FLOAT | Revenue including tax |
| `m_unique_visitors` | INTEGER | Unique visitors |
| `m_users` | INTEGER | Number of users |
| `m_visits` | INTEGER | Number of visits |

</details>

### Transaction Source

Transaction origins details including campaign data and product revenue. Analyze e-commerce transaction attribution by traffic source. Track revenue, product quantities and shipping costs per campaign, UTM parameters and promo codes.

Table: `transaction_source`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `transaction_id` (key) | STRING | Transaction ID |
| `src` (key) | STRING | Traffic source |
| `src_campaign` (key) | STRING | Source campaign name |
| `src_campaign_group` (key) | STRING | Source campaign group |
| `src_content` (key) | STRING | UTM Content |
| `src_term` (key) | STRING | UTM Term |
| `src_referrer_url` (key) | STRING | Referrer URL |
| `transaction_promocode` (key) | STRING | Transaction promo code |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `m_transactions_prod_bought_qty` | INTEGER | Quantity of products purchased |
| `m_transactions_turnover_taxfree` | FLOAT | Revenue excluding tax |
| `m_transactions_turnover_withtax` | FLOAT | Revenue including tax |
| `m_transactions_shipping_withtax` | FLOAT | Shipping costs including tax |

</details>

### Video Engagement

Video/audio engagement metrics including plays, completion, time watched and playback quality issues. Analyze video/audio content engagement. Track plays, completion rate, time watched, and playback quality issues per media.

Table: `video_engagement`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `av_content` (key) | STRING | Media/content name |
| `av_content_type` (key) | STRING | Media type (video, audio, live) |
| `av_channel` (key) | STRING | Media channel/category |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `m_unique_visitors` | INTEGER | Unique visitors |

</details>

### Visitor Loyalty

Visitor loyalty metrics: new vs returning visitors, visit frequency and recency. Segment the audience by loyalty behaviour: new vs returning visitors, visit frequency and recency.

Table: `visitor_loyalty`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `visitor_new_return` (key) | STRING | Visitor status: new or returning |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `m_unique_visitors` | INTEGER | Unique visitors |
| `m_visits` | INTEGER | Number of visits |
| `m_new_visitors` | INTEGER | Number of new visitors |
| `m_returning_visitors` | INTEGER | Number of returning visitors |

</details>

<!-- End of the pre-built reports -->

## Custom reports

{% hint style="warning" %}
**Piano Analytics limits the number of rows returned per query to 1,500,000.**\
We split our queries by day and by account, but it's important to understand that if a single query for one account exceeds 1,500,000 rows, the API returns an error.\
As a result, the query fails, and the data is not inserted into our system.

To avoid this, make sure to use the filtering feature to reduce the number of returned rows and stay within the API limits.
{% endhint %}

{% stepper %}
{% step %}
#### Retrieve your field names from Piano Analytics

The easiest way to identify the field names expected by the Piano API is to use the **Data Query** tool directly in the Piano Analytics interface.

* In Piano Analytics, navigate to **Data Query** (top-right corner, icon with 4 squares)

<figure><img src="../../.gitbook/assets/image (6).png" alt=""></figure>

* Build the report you want to extract via the QUANTI connector by selecting your dimensions and metrics

<figure><img src="../../.gitbook/assets/image (7).png" alt=""></figure>

* Once your report is configured, click the **copy/paste button** in the top-right corner, then select **Copy the API body (POST)**<br>

<figure><img src="../../.gitbook/assets/image (4).png" alt=""></figure>

* A pop-in appears with the full API body. Retrieve:
  * The content of the `columns` object → this will populate the `fields` array in your JSON
  * The content of the `filter` object (if any) → this will populate the `filter` field in your JSON

<figure><img src="../../.gitbook/assets/image (10).png" alt=""></figure>
{% endstep %}

{% step %}
#### Configure the custom report query

In QUANTI, at the **Create reports** step, click **Add custom report**. A pop-in opens with two steps: **Query** and **Schema**.

In the **Query** step:

* Give your report a name in the **Query name** field — this name will become the table name in your data warehouse

{% hint style="danger" %}
The name chosen for your custom report is the one that names your table in the data warehouse.
{% endhint %}

* Fill in the **Query configuration (JSON)** with the following structure:

```json
{
  "fields": [],
  "sort": [],
  "filter": ""
}
```

* **`fields`** _(required)_: Paste the field names retrieved from Piano Analytics. Each field name must be a quoted string, separated by commas.\
  Example: `"fields": ["src", "page", "m_visits", "m_page_loads"]`
* **`sort`** _(optional)_: List of fields to sort by. Can be left empty.
* **`filter`** _(optional)_: Paste the filter expression copied from the Piano API body. Can be left as an empty string if no filter is needed.

Once your JSON is filled in, click **Next**.
{% endstep %}

{% step %}
#### Map your fields (Schema)

The second step of the pop-in is the **Schema** mapping. QUANTI infers the type of each field and displays them in a table.

For each field, you can:

* Adjust the **Type** (STRING, INTEGER, FLOAT, etc.)
* Check **Unique identifiers** to mark the field as part of the primary key — this should include all dimension fields of your report, as they collectively form the unique identifier of each row
* Check **Metric** to flag a field as a numeric metric

Once all fields are correctly mapped, click **Save** to create the custom report table.
{% endstep %}
{% endstepper %}

{% hint style="info" %}
**Limits**

* Max 50 dimensions and metrics per Custom Report
* Piano Analytics limits the number of rows returned per query to 1,500,000 — use filters to stay within this limit
{% endhint %}
