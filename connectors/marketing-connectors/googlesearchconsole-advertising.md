---
description: 'Follow our setup guide to connect Google Search Console to QUANTI:'
---

# Google Search Console

<a href="https://dbdiagram.io/e/68555a41f039ec6d36273bf9/685562ddf039ec6d36286cbf" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Prerequisites

To connect Google Search Console to QUANTI, you need access to a [Google Search Console](https://search.google.com/search-console?hl=fr) account with at least one verified property.

***

## Setup Instructions

{% stepper %}
{% step %}
#### Authorize Google Connection

* Click on **Connect to Google**
* You will be redirected to Google's authorization page
* Log in with your Google account credentials
* Review and accept the requested permissions
* Click **Continue** to grant access
{% endstep %}

{% step %}
#### Configure Connector

* **Connector Name**: Name your connector. It must be unique.
* **Dataset ID**: Define the ID of the dataset. It must not exist yet, as it will be created and data will be sent there.
{% endstep %}

{% step %}
#### Select Account(s)

* Choose the Google Search Console property (or properties) you want to sync
* Click **Next**
{% endstep %}

{% step %}
#### Select Prebuilt reports

* Review the available Prebuilt reports (see section below for details)
* All tables are selected by default — you can deselect tables you don't need
* Click **Next**
{% endstep %}

{% step %}
#### Finish Setup

* Define a sync period and a lookback window — Click **Save**
* For the first sync, you have the following options:
  * Activate auto-sync for recurring syncs based on your sync settings by clicking the switch button
  * Launch a historical data recovery by choosing your desired dates in the historical data tab
  * Launch a manual sync immediately by clicking the **Sync now** button
* Wait for the sync to complete. Then navigate to your data warehouse to verify that tables are populated
* Check the connector dashboard for sync status and any potential errors
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 14 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

{% hint style="info" %}
`site_report_by_page` and `site_report_by_site` share the same dimensions but use different aggregation methods (`byPage` vs `byProperty`). Google computes metrics differently between the two — totals may vary slightly for the same date and filters.
{% endhint %}

{% hint style="info" %}
`keyword_site_report_by_page` and `keyword_site_report_by_site` share the same dimensions but use different aggregation methods. The same note on metric discrepancies applies as for the site reports above.
{% endhint %}

## Dimension tables

### Sitemap

Sitemap file metadata and status.

Table: `sitemap`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `last_downloaded` | TIMESTAMP | Last download date |
| `last_submitted` | TIMESTAMP | Last submission date |
| `path` (key) | STRING | Sitemap path |
| `site` (key) | STRING | Site URL |
| `type` | STRING | Sitemap type |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `submitted` | INTEGER | Number of submitted URLs |
| `indexed` | INTEGER | Number of indexed URLs |

</details>

## Fact tables

### Discover Stats

Daily Google Discover performance metrics (clicks, impressions, CTR).

Table: `discover_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Data date |
| `site` (key) | STRING | Search Console property URL |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `clicks` | FLOAT | Number of clicks from Google Discover |
| `impressions` | FLOAT | Number of times the page appeared in Google Discover feeds |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |

</details>

### Discover Stats By Country

Daily Google Discover performance metrics by country (clicks, impressions, CTR).

Table: `discover_report_by_country`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Data date |
| `site` (key) | STRING | Search Console property URL |
| `country` (key) | STRING | ISO country code |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `clicks` | FLOAT | Number of clicks from Google Discover |
| `impressions` | FLOAT | Number of times the page appeared in Google Discover feeds |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |

</details>

### Discover Stats By Page

Daily Google Discover performance metrics by page (clicks, impressions, CTR).

Table: `discover_report_by_page`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Data date |
| `site` (key) | STRING | Search Console property URL |
| `page` (key) | STRING | Page URL |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `clicks` | FLOAT | Number of clicks from Google Discover |
| `impressions` | FLOAT | Number of times the page appeared in Google Discover feeds |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |

</details>

### Keyword Page Report

Keyword-level performance per page.

Table: `keyword_page_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Data date |
| `search_type` (key) | STRING | Search type (web, image, video, news, discover, googleNews) |
| `site` (key) | STRING | Site URL |
| `country` (key) | STRING | ISO country code |
| `device` (key) | STRING | Device type (desktop, mobile, tablet) |
| `page` (key) | STRING | Page URL |
| `query` (key) | STRING | Search query keyword |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `clicks` | FLOAT | Number of clicks |
| `impressions` | FLOAT | Number of impressions |
| `ctr` | FLOAT | Click-through rate |
| `position` | FLOAT | Average position |

</details>

### Keyword Report By Page

Keywords aggregated by page across the site.

Table: `keyword_site_report_by_page`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Data date |
| `search_type` (key) | STRING | Search type (web, image, video, news, discover, googleNews) |
| `site` (key) | STRING | Site URL |
| `country` (key) | STRING | ISO country code |
| `device` (key) | STRING | Device type (desktop, mobile, tablet) |
| `query` (key) | STRING | Search query keyword |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `clicks` | FLOAT | Number of clicks |
| `impressions` | FLOAT | Number of impressions |
| `ctr` | FLOAT | Click-through rate |
| `position` | FLOAT | Average position |

</details>

### Keyword Report By Site

Keywords aggregated at the site level.

Table: `keyword_site_report_by_site`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Data date |
| `search_type` (key) | STRING | Search type (web, image, video, news, discover, googleNews) |
| `site` (key) | STRING | Site URL |
| `country` (key) | STRING | ISO country code |
| `device` (key) | STRING | Device type (desktop, mobile, tablet) |
| `query` (key) | STRING | Search query keyword |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `clicks` | FLOAT | Number of clicks |
| `impressions` | FLOAT | Number of impressions |
| `ctr` | FLOAT | Click-through rate |
| `position` | FLOAT | Average position |

</details>

### News Stats

Daily Google News performance metrics (clicks, impressions, CTR, position).

Table: `news_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Data date |
| `site` (key) | STRING | Search Console property URL |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `clicks` | FLOAT | Number of clicks from Google News |
| `impressions` | FLOAT | Number of times the page appeared in Google News |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |

</details>

### News Stats By Country

Daily Google News performance metrics by country (clicks, impressions, CTR, position).

Table: `news_report_by_country`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Data date |
| `site` (key) | STRING | Search Console property URL |
| `country` (key) | STRING | ISO country code |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `clicks` | FLOAT | Number of clicks from Google News |
| `impressions` | FLOAT | Number of times the page appeared in Google News |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |

</details>

### News Stats By Device

Daily Google News performance metrics by device (clicks, impressions, CTR, position).

Table: `news_report_by_device`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Data date |
| `site` (key) | STRING | Search Console property URL |
| `device` (key) | STRING | Device type (desktop, mobile, tablet) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `clicks` | FLOAT | Number of clicks from Google News |
| `impressions` | FLOAT | Number of times the page appeared in Google News |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |

</details>

### News Stats By Page

Daily Google News performance metrics by page (clicks, impressions, CTR, position).

Table: `news_report_by_page`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Data date |
| `site` (key) | STRING | Search Console property URL |
| `page` (key) | STRING | Page URL |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `clicks` | FLOAT | Number of clicks from Google News |
| `impressions` | FLOAT | Number of times the page appeared in Google News |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |

</details>

### Page Report

Performance data per page.

Table: `page_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Data date |
| `search_type` (key) | STRING | Search type (web, image, video, news, discover, googleNews) |
| `site` (key) | STRING | Site URL |
| `country` (key) | STRING | ISO country code |
| `device` (key) | STRING | Device type (desktop, mobile, tablet) |
| `page` (key) | STRING | Page URL |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `clicks` | FLOAT | Number of clicks |
| `impressions` | FLOAT | Number of impressions |
| `ctr` | FLOAT | Click-through rate |
| `position` | FLOAT | Average position |

</details>

### Site Report By Page

Site-level data broken down by page.

Table: `site_report_by_page`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Data date |
| `search_type` (key) | STRING | Search type (web, image, video, news, discover, googleNews) |
| `site` (key) | STRING | Site URL |
| `country` (key) | STRING | ISO country code |
| `device` (key) | STRING | Device type (desktop, mobile, tablet) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `clicks` | FLOAT | Number of clicks |
| `impressions` | FLOAT | Number of impressions |
| `ctr` | FLOAT | Click-through rate |
| `position` | FLOAT | Average position |

</details>

### Site Report By Site

Overall performance at the site level.

Table: `site_report_by_site`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Data date |
| `search_type` (key) | STRING | Search type (web, image, video, news, discover, googleNews) |
| `site` (key) | STRING | Site URL |
| `country` (key) | STRING | ISO country code |
| `device` (key) | STRING | Device type (desktop, mobile, tablet) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `clicks` | FLOAT | Number of clicks |
| `impressions` | FLOAT | Number of impressions |
| `ctr` | FLOAT | Click-through rate |
| `position` | FLOAT | Average position |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Data Availability Delay**: Google Search Console data is typically available with a **2 to 3 day delay**. The most recent days will not be populated immediately after a sync — this is a Google API limitation. It is recommended to configure a **lookback window of at least 3 days** to ensure complete and finalized data is retrieved.
* **No Real-Time or Fresh Data via API**: The Search Analytics API only returns **finalized data**. The "fresh data" available in the Google Search Console web interface (including the 24-hour view) is not exposed through the API and therefore not available in QUANTI.
* **Data May Retroactively Change**: Data for the last few days before finalization can change slightly as Google continues processing. This is expected behavior — the lookback window ensures these days are re-synced and updated automatically.
* **`byPage` vs `byProperty` Aggregation**: Google computes metrics differently depending on the aggregation type. `byPage` and `byProperty` tables for the same date and dimensions may show slightly different numbers for clicks, impressions, and position. Refer to [Google's documentation](https://support.google.com/webmasters/answer/6155685) for details on how each method calculates data.
* **Historical Data Limit**: The Search Analytics API provides data for up to **16 months** of history.
* **API Rate Limits**: Google enforces quotas on API requests. QUANTI automatically manages these limits to ensure reliable data extraction.
