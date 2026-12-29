---
description: >-
  Follow our setup guide to connect your Google Analytics 4 connector with
  QUANTI:
---

# Google Analytics 4

<a href="https://dbdiagram.io/e/67a9ceb2263d6cf9a09b868e/67a9d214263d6cf9a09c02c9" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Prerequisites

Before connecting Google Analytics 4 to QUANTI, ensure you have:

* **Google Account**: A valid Google account with access to Google Analytics 4
* **GA4 Property Access**: At least Viewer access to the GA4 property(ies) you want to connect
* **Active GA4 Property**: Your property must have active data collection to retrieve insights

***

## Setup Instructions

{% stepper %}
{% step %}
#### Authorize Google Connection

* Click on **Connect to Google**
* You will be redirected to Google's authorization page
* Log in with your Google account credentials
* Review and accept the requested permissions
* Click **Allow** to grant QUANTI access to your Google Analytics 4 data
{% endstep %}

{% step %}
#### **Connector Information**

* **Connector Name**: Define a unique name for your connector
* **Dataset ID**: Specify the BigQuery dataset ID where tables will be created
  * The dataset will be created automatically if it doesn't exist
* Click **Next**
{% endstep %}

{% step %}
#### Configure Connector

* **Connector Name**: Enter a unique name for this connector
* **Dataset ID**: Define the BigQuery dataset ID where data will be stored (must not exist yet, will be created automatically)
* Click **Next**
{% endstep %}

{% step %}
#### Select Accounts & Properties

* You'll see a list of your accessible GA4 accounts and properties
* Select the account(s) and property(ies) you want to connect to QUANTI
* You can select multiple properties to track data from different sources
* Click **Next**
{% endstep %}

{% step %}
#### Select pre-built reports

* Review the available pre-built reports (see section below for details)
* All reports are selected by default — you can deselect reports you don't need
* You can also create your own custom reports by clicking **Add custom report** (refer to the **Custom reports** chapter below)
* Click **Next**
{% endstep %}

{% step %}
#### Finish Setup

* Define a sync period and a lookback window
* Click **Save**
* For the first sync, you have the following options:
  * **Activate auto-sync** for recurring syncs based on your sync settings by clicking the switch button
  * **Launch a historical data recovery** by choosing your desired dates in the historical data tab
  * **Launch a manual sync** immediately by clicking the **Sync now** button
* Wait for the sync to complete
* Navigate to your data warehouse to verify that tables are populated
* Check the connector dashboard for sync status and any potential errors
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 25 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Accounts

List of accessible Google Analytics 4 accounts.

Table: `accounts`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `create_time` (key) | DATETIME | Account creation date and time |
| `display_name` (key) | STRING | Account display name |
| `gmp_organization` (key) | STRING | Google Marketing Platform organization associated with the account |
| `name` (key) | STRING | Unique resource name of the account in the API (format: accounts/{account_id}) |
| `region_code` (key) | STRING | Country/region code of the account (CLDR format) |
| `update_time` | DATETIME | Last update date and time of the account |

</details>

### Conversion Events

List of conversion events configured in GA4.

Table: `conversion_events`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `counting_method` (key) | STRING | Conversion counting method (once_per_session, once_per_event) |
| `create_time` | DATETIME | Conversion event creation date and time |
| `event_name` (key) | STRING | Name of the event marked as conversion |
| `name` (key) | STRING | Unique resource name of the conversion event in the API |
| `property` (key) | STRING | GA4 property identifier |

</details>

### Custom Dimensions

List of custom dimensions configured in GA4.

Table: `custom_dimensions`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `display_name` (key) | STRING | Display name of the custom dimension |
| `name` (key) | STRING | Unique resource name of the custom dimension in the API |
| `parameter_name` (key) | STRING | Event parameter name associated with this dimension |
| `property` (key) | STRING | GA4 property identifier |
| `scope` (key) | STRING | Dimension scope (EVENT, USER, ITEM) |

</details>

### Google Ads Links

List of links between GA4 properties and Google Ads accounts.

Table: `google_ads_links`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ads_personalization_enabled` (key) | BOOLEAN | Indicates whether ad personalization is enabled |
| `create_time` | DATETIME | Link creation date and time |
| `creator_email_address` (key) | STRING | Email of the link creator |
| `customer_id` (key) | STRING | Linked Google Ads customer ID |
| `name` (key) | STRING | Unique resource name of the link in the API |
| `property` (key) | STRING | GA4 property identifier |
| `update_time` (key) | DATETIME | Last update date and time of the link |

</details>

### Properties

List of GA4 properties.

Table: `properties`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account` (key) | STRING | Parent account resource name (accounts/{id}) |
| `create_time` | DATETIME | Creation date and time |
| `currency_code` (key) | STRING | Default reporting currency (ISO 4217) |
| `display_name` (key) | STRING | User-readable name |
| `name` (key) | STRING | Unique resource name of the object in the API |
| `parent` (key) | STRING | Parent resource (account/property) |
| `property_type` (key) | STRING | Property type (standard, subproperty, rollup) |
| `service_level` (key) | STRING | Service level (Standard or 360) |
| `time_zone` (key) | STRING | Property time zone |
| `update_time` | DATETIME | Last update date and time |

</details>

## Fact tables

### AI Traffic Stats

Session acquisition filtered to AI assistant referral traffic (medium = ai-assistant).

Table: `ai_traffic_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Event date in YYYYMMDD format |
| `channel_group` (key) | STRING | Session default channel group (e.g. AI Assistant) |
| `source` (key) | STRING | Session source (e.g. chatgpt.com, gemini.google.com) |
| `medium` (key) | STRING | Session medium (always 'ai-assistant' on this report, filtered at the API level) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `sessions` | INTEGER | Number of sessions |
| `total_users` | INTEGER | Total number of users |
| `engaged_sessions` | INTEGER | Number of engaged sessions |
| `key_events` | FLOAT | Number of key events |
| `purchase_revenue` | FLOAT | Purchase revenue (net of refunds) |
| `total_revenue` | FLOAT | Total revenue (purchases, subscriptions, ads, net of refunds) |

</details>

### Conversion Attribution Stats

Attributed conversions compared across DATA_DRIVEN and LAST_CLICK models (v1alpha Conversion Reporting API). No per-event breakdown in this V1 — the Conversions schema has no eventName dimension. No geo/device breakdown either — those dimensions are incompatible with the advertiser-cost metrics used here.

Table: `conversion_attribution_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Event date (scoped via dateRanges, not requested as an API dimension — invalid on the Conversions schema) |
| `channel_group` (key) | STRING | Conversion's default channel group (Conversions schema dimension — not sessionDefaultChannelGroup) |
| `attribution_model` (key) | STRING | DATA_DRIVEN or LAST_CLICK - injected by the connector, not returned by the API (one call per model) |
| `campaign_name` (key) | STRING | Marketing campaign name, present only for conversion events |
| `source_medium` (key) | STRING | Combined source and medium attributed to the conversion event |
| `source_platform` (key) | STRING | Campaign source platform attributed to the conversion event |
| `medium` (key) | STRING | Medium attributed to the conversion event |
| `primary_channel_group` (key) | STRING | Primary channel group attributed to the conversion event |
| `source` (key) | STRING | Source attributed to the conversion event |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `conversions_by_conversion_date` | FLOAT | Conversions attributed on their completion date (fractional under DATA_DRIVEN) |
| `conversions_by_interaction_date` | FLOAT | Conversions attributed on the day the interaction occurred (fractional under DATA_DRIVEN) |
| `attributed_revenue_by_conversion_date` | FLOAT | Revenue attributed on conversion completion date |
| `attributed_revenue_by_interaction_date` | FLOAT | Revenue attributed on interaction date |
| `ad_cost` | FLOAT | Total ad spend from linked accounts and imports |
| `ad_clicks` | INTEGER | Total ad clicks from linked accounts and imports |
| `ad_impressions` | INTEGER | Total ad impressions from linked accounts and imports |
| `ad_cost_per_click` | FLOAT | Ad cost per click (CPC) |
| `ad_cost_per_conversion_by_conversion_date` | FLOAT | Ad cost per attributed conversion (CPA), conversion date range |
| `ad_cost_per_conversion_by_interaction_date` | FLOAT | Ad cost per attributed conversion (CPA), interaction date range |

</details>

### Daily Global Report

Daily aggregated statistics across all sources.

Table: `daily_global_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Report date |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `sessions` | INTEGER | Total number of sessions (all sources) |
| `total_users` | INTEGER | Total number of users (all sources) |
| `engaged_sessions` | INTEGER | Total engaged sessions |
| `engagement_rate` | FLOAT | Overall engagement rate |
| `conversions` | INTEGER | Total conversions (all sources) |
| `total_revenue` | FLOAT | Total revenue (all sources) |

</details>

### Daily Source Medium Campaign Report

Daily statistics by source/medium/campaign.

Table: `daily_source_medium_campaign_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Report date |
| `session_source_medium` (key) | STRING | Combined source/medium |
| `session_campaign_name` (key) | STRING | Campaign name |
| `session_campaign_id` (key) | STRING | Campaign ID (numeric, can be null) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `sessions` | INTEGER | Total number of sessions |
| `total_users` | INTEGER | Total number of users |
| `engaged_sessions` | INTEGER | Sessions with engagement |
| `engagement_rate` | FLOAT | Engagement rate (engaged_sessions / sessions) |
| `conversions` | INTEGER | Total number of conversions |
| `total_revenue` | FLOAT | Total revenue |

</details>

### Daily Source Medium Report

Daily statistics by source/medium combination.

Table: `daily_source_medium_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Report date |
| `session_source_medium` (key) | STRING | Combined source/medium (e.g., 'google / organic') |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `sessions` | INTEGER | Total number of sessions |
| `total_users` | INTEGER | Total number of users |
| `engaged_sessions` | INTEGER | Sessions with engagement (>10s or conversion or 2+ pages) |
| `engagement_rate` | FLOAT | Engagement rate (engaged_sessions / sessions) |
| `conversions` | INTEGER | Total number of conversions |
| `total_revenue` | FLOAT | Total revenue (in property currency) |

</details>

### Data Driven Key Events Report

Report of key events attributed by data-driven model.

Table: `data_driven_key_events_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | STRING | Marketing campaign identifier |
| `campaign_name` (key) | STRING | Marketing campaign name |
| `date` | DATE | Event date in YYYYMMDD format |
| `event_name` (key) | STRING | Event name |
| `manual_ad_content` (key) | STRING | Ad content (utm_content) |
| `manual_term` (key) | STRING | Search term (utm_term) |
| `source_medium` (key) | STRING | Traffic source / medium (e.g., google / organic) |
| `source_platform` (key) | STRING | Campaign source platform (utm_source_platform) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `key_events` | FLOAT | Number of key events |
| `total_revenue` | FLOAT | Total revenue (purchases, subscriptions, ads, net of refunds) |
| `total_users` | INTEGER | Total number of users |

</details>

### Data Driven Transaction IDs

Report of transactions with IDs attributed by data-driven model.

Table: `data_driven_transaction_ids`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | STRING | Marketing campaign identifier |
| `campaign_name` (key) | STRING | Marketing campaign name |
| `date` | DATE | Event date in YYYYMMDD format |
| `manual_ad_content` (key) | STRING | Ad content (utm_content) |
| `manual_creative_format` (key) | STRING | Creative format (utm_creative_format). GA4 does not serve this dimension on older dates: on those dates, the whole report returns no rows (DATA_TRUNCATION_TYPE_DATE_RANGE). Remove it from the report to load history. |
| `manual_term` (key) | STRING | Search term (utm_term) |
| `source_medium` (key) | STRING | Traffic source / medium (e.g., google / organic) |
| `source_platform` (key) | STRING | Campaign source platform (utm_source_platform). GA4 does not serve this dimension on older dates: on those dates, the whole report returns no rows (DATA_TRUNCATION_TYPE_DATE_RANGE). Remove it from the report to load history. |
| `transaction_id` (key) | STRING | Transaction identifier |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `key_events` | FLOAT | Number of key events |
| `purchase_revenue` | FLOAT | Purchase revenue (net of refunds) |

</details>

### Ecommerce Item Report

E-commerce item performance report.

Table: `ecommerce_item_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Event date in YYYYMMDD format |
| `item_brand` (key) | STRING | Item brand |
| `item_category` (key) | STRING | Item category (level 1) |
| `item_category2` (key) | STRING | Item category (level 2) |
| `item_category3` (key) | STRING | Item category (level 3) |
| `item_category4` (key) | STRING | Item category (level 4) |
| `item_category5` (key) | STRING | Item category (level 5) |
| `item_id` (key) | STRING | Item identifier |
| `item_name` (key) | STRING | Item name |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `item_revenue` | FLOAT | Revenue generated by the item |
| `items_added_to_cart` | INTEGER | Number of items added to cart |
| `items_checked_out` | INTEGER | Number of items checked out |
| `items_purchased` | INTEGER | Number of items purchased |
| `items_viewed` | INTEGER | Number of items viewed |
| `items_viewed_in_list` | INTEGER | Number of items viewed in list |

</details>

### Ecommerce Purchase Item Report

Detailed report of purchased items by transaction.

Table: `ecommerce_purchase_item_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Event date in YYYYMMDD format |
| `item_id` (key) | STRING | Item identifier |
| `transaction_id` (key) | STRING | Transaction identifier |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `item_revenue` | FLOAT | Revenue generated by the item |
| `items_purchased` | INTEGER | Number of items purchased |

</details>

### Events Reports

Events report with aggregated metrics.

Table: `events_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Event date in YYYYMMDD format |
| `event_name` (key) | STRING | Event name |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `event_count` | INTEGER | Total number of events |
| `event_count_per_user` | FLOAT | Average number of events per user |
| `total_revenue` | FLOAT | Total revenue (purchases, subscriptions, ads, net of refunds) |
| `total_users` | INTEGER | Total number of users |

</details>

### First User Acquisition Report

Acquisition report based on user's first source/campaign.

Table: `first_user_acquisition_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Event date in YYYYMMDD format |
| `first_user_campaign_id` (key) | STRING | First acquisition campaign identifier |
| `first_user_campaign_name` (key) | STRING | First acquisition campaign name |
| `first_user_manual_ad_content` (key) | STRING | First ad content (utm_content) |
| `first_user_manual_creative_format` (key) | STRING | First creative format (utm_creative_format). GA4 does not serve this dimension on older dates: on those dates, the whole report returns no rows (DATA_TRUNCATION_TYPE_DATE_RANGE). Remove it from the report to load history. |
| `first_user_manual_marketing_tactic` (key) | STRING | First marketing tactic (utm_marketing_tactic). GA4 does not serve this dimension on older dates: on those dates, the whole report returns no rows (DATA_TRUNCATION_TYPE_DATE_RANGE). Remove it from the report to load history. |
| `first_user_manual_term` (key) | STRING | First search term (utm_term) |
| `first_user_source_medium` (key) | STRING | First source / medium that acquired the user |
| `first_user_source_platform` (key) | STRING | First source platform |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `ecommerce_purchases` | INTEGER | Number of e-commerce purchases |
| `engaged_sessions` | INTEGER | Number of engaged sessions |
| `event_count` | INTEGER | Total number of events |
| `events_per_session` | FLOAT | Average events per session |
| `key_events` | FLOAT | Number of key events |
| `purchase_revenue` | FLOAT | Purchase revenue (net of refunds) |
| `sessions` | INTEGER | Number of sessions |
| `total_revenue` | FLOAT | Total revenue (purchases, subscriptions, ads, net of refunds) |
| `total_users` | INTEGER | Total number of users |
| `user_engagement_duration` | INTEGER | Total user engagement time (seconds) |

</details>

### Funnel Tech Report

Funnel steps (event_name) crossed with technical segments (platform, OS version, browser version, screen resolution, device model) to detect conversion drop-offs isolated to a specific technical segment.

Table: `funnel_tech_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `browser` (key) | STRING | Browser |
| `browser_version` (key) | STRING | Browser version. GA4 does not serve this dimension on older dates: on those dates, the whole report returns no rows (DATA_TRUNCATION_TYPE_DATE_RANGE). Remove it from the report to load history. |
| `date` | DATE | Event date in YYYYMMDD format |
| `device_category` (key) | STRING | Device category (desktop/tablet/mobile) |
| `event_name` (key) | STRING | Event name |
| `mobile_device_model` (key) | STRING | Mobile device model name (iPhone X, SM-G950F) |
| `operating_system_with_version` (key) | STRING | Operating system with version (Android 10, iOS 17.4) |
| `platform` (key) | STRING | Platform (web, iOS, Android) |
| `screen_resolution` (key) | STRING | Screen resolution (e.g., 360x800) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `event_count` | INTEGER | Total number of events |
| `key_events` | FLOAT | Number of key events |
| `total_revenue` | FLOAT | Total revenue (purchases, subscriptions, ads, net of refunds) |
| `total_users` | INTEGER | Total number of users |

</details>

### Landing Page Device Report

Performance report by landing page and device.

Table: `landing_page_device_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Event date in YYYYMMDD format |
| `device_category` (key) | STRING | Device category (desktop, mobile, tablet) |
| `landing_page` (key) | STRING | Landing page path |
| `session_campaign_id` (key) | STRING | Session campaign identifier |
| `session_source_medium` (key) | STRING | Session source/medium (combined) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_sessions` | INTEGER | Number of engaged sessions |
| `event_count` | INTEGER | Total number of events |
| `key_events` | FLOAT | Number of key events |
| `screen_page_views` | INTEGER | Number of screen/page views |
| `sessions` | INTEGER | Number of sessions |
| `total_revenue` | FLOAT | Total revenue (purchases, subscriptions, ads, net of refunds) |
| `total_users` | INTEGER | Total number of users |

</details>

### Pages Path Report

Performance report by page path.

Table: `pages_path_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Event date in YYYYMMDD format |
| `page_path` (key) | STRING | Page URL path |
| `page_title` (key) | STRING | Web page title |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `bounce_rate` | FLOAT | Bounce rate (non-engaged sessions / sessions) |
| `event_count` | INTEGER | Total number of events |
| `key_events` | FLOAT | Number of key events |
| `screen_page_views` | INTEGER | Number of screen/page views |
| `screen_page_views_per_session` | FLOAT | Average number of screen/page views per session |
| `sessions` | INTEGER | Number of sessions |
| `total_revenue` | FLOAT | Total revenue (purchases, subscriptions, ads, net of refunds) |
| `total_users` | INTEGER | Total number of users |
| `user_engagement_duration` | INTEGER | Total user engagement time (seconds) |

</details>

### Pages Screen Name Report

Performance report by page/screen.

Table: `pages_screen_name_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Event date in YYYYMMDD format |
| `page_path` (key) | STRING | Page URL |
| `page_title` (key) | STRING | Page title |
| `unified_screen_name` (key) | STRING | Unified page/screen name |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `bounce_rate` | FLOAT | Bounce rate (non-engaged sessions / sessions) |
| `event_count` | INTEGER | Total number of events |
| `key_events` | FLOAT | Number of key events |
| `screen_page_views` | INTEGER | Number of screen/page views |
| `screen_page_views_per_session` | FLOAT | Average number of screen/page views per session |
| `sessions` | INTEGER | Number of sessions |
| `total_revenue` | FLOAT | Total revenue (purchases, subscriptions, ads, net of refunds) |
| `total_users` | INTEGER | Total number of users |
| `user_engagement_duration` | INTEGER | Total user engagement time (seconds) |

</details>

### Session Acquisition By Geo Report

Session acquisition report by source/campaign, broken down by country and language.

Table: `session_acquisition_by_geo_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `country` (key) | STRING | Country where sessions originated |
| `date` | DATE | Event date in YYYYMMDD format |
| `language` (key) | STRING | Language of sessions |
| `session_campaign_id` (key) | STRING | Session campaign identifier |
| `session_campaign_name` (key) | STRING | Session campaign name |
| `session_manual_ad_content` (key) | STRING | Session ad content (utm_content) |
| `session_manual_term` (key) | STRING | Session term (utm_term) |
| `session_source_medium` (key) | STRING | Session source / medium |
| `session_source_platform` (key) | STRING | Session source platform |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_sessions` | INTEGER | Number of engaged sessions |
| `engagement_rate` | FLOAT | Percentage of engaged sessions |
| `key_events` | FLOAT | An event flagged as representing a key action for the business (purchase, lead, sign-up, etc.). |
| `purchase_revenue` | FLOAT | Purchase revenue (net of refunds) |
| `sessions` | INTEGER | Number of sessions |
| `total_revenue` | FLOAT | Total revenue (purchases, subscriptions, ads, net of refunds) |
| `total_users` | INTEGER | Total number of users |

</details>

### Session Acquisition Report

Session acquisition report by source/campaign.

Table: `session_acquisition_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Event date in YYYYMMDD format |
| `session_campaign_id` (key) | STRING | Session campaign identifier |
| `session_campaign_name` (key) | STRING | Session campaign name |
| `session_manual_ad_content` (key) | STRING | Session ad content (utm_content) |
| `session_manual_term` (key) | STRING | Session term (utm_term) |
| `session_source_medium` (key) | STRING | Session source / medium |
| `session_source_platform` (key) | STRING | Session source platform. GA4 does not serve this dimension on older dates: on those dates, the whole report returns no rows (DATA_TRUNCATION_TYPE_DATE_RANGE). Remove it from the report to load history. |
| `sessionmanual_creative_format` (key) | STRING | Session creative format (utm_creative_format). GA4 does not serve this dimension on older dates: on those dates, the whole report returns no rows (DATA_TRUNCATION_TYPE_DATE_RANGE). Remove it from the report to load history. |
| `sessionmanual_marketing_tactic` (key) | STRING | Marketing tactic (utm_marketing_tactic). GA4 does not serve this dimension on older dates: on those dates, the whole report returns no rows (DATA_TRUNCATION_TYPE_DATE_RANGE). Remove it from the report to load history. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `ecommerce_purchases` | INTEGER | Number of e-commerce purchases |
| `engaged_sessions` | INTEGER | Number of engaged sessions |
| `event_count` | INTEGER | Total number of events |
| `events_per_session` | FLOAT | Average events per session |
| `key_events` | FLOAT | Number of key events |
| `purchase_revenue` | FLOAT | Purchase revenue (net of refunds) |
| `sessions` | INTEGER | Number of sessions |
| `total_revenue` | FLOAT | Total revenue (purchases, subscriptions, ads, net of refunds) |
| `total_users` | INTEGER | Total number of users |
| `user_engagement_duration` | INTEGER | Total user engagement time (seconds) |

</details>

### Tech Browser Report

Performance report by browser.

Table: `tech_browser_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `browser` (key) | STRING | Browser |
| `date` | DATE | Event date in YYYYMMDD format |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_sessions` | INTEGER | Number of engaged sessions |
| `engagement_rate` | FLOAT | Engagement rate (engaged sessions / sessions) |
| `event_count` | INTEGER | Total number of events |
| `key_events` | FLOAT | Number of key events |
| `new_users` | INTEGER | New users |
| `total_revenue` | FLOAT | Total revenue (purchases, subscriptions, ads, net of refunds) |
| `total_users` | INTEGER | Total number of users |

</details>

### Tech Device Report

Performance report by device and operating system.

Table: `tech_device_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Event date in YYYYMMDD format |
| `device_category` (key) | STRING | Device category (desktop/tablet/mobile) |
| `device_model` (key) | STRING | Device model |
| `mobile_device_branding` (key) | STRING | Mobile device manufacturer or brand (Samsung, HTC, Verizon, T-Mobile) |
| `mobile_device_model` (key) | STRING | Mobile device model name (iPhone X, SM-G950F) |
| `operating_system` (key) | STRING | Operating system (Windows, Android, iOS, etc.) |
| `operating_system_version` (key) | STRING | Operating system version (10, 13.5.1, etc.) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `engaged_sessions` | INTEGER | Number of engaged sessions |
| `event_count` | INTEGER | Total number of events |
| `key_events` | FLOAT | Number of key events |
| `sessions` | INTEGER | Number of sessions |
| `total_users` | INTEGER | Total number of users |

</details>

### Unified Screen Class Report

Screen/page performance with engagement metrics.

Table: `unified_screen_class_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Report date |
| `unified_screen_class` (key) | STRING | Screen class name (app) or page title (web) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `screen_page_views` | INTEGER | Total screen or page views |
| `total_users` | INTEGER | Total number of users |
| `user_engagement_duration` | FLOAT | Total engagement time in seconds |
| `average_session_duration` | FLOAT | Average session duration in seconds |
| `bounce_rate` | FLOAT | Percentage of sessions without engagement |
| `conversions` | INTEGER | Total number of conversions |
| `total_revenue` | FLOAT | Total revenue attributed to screen/page |

</details>

<!-- End of the pre-built reports -->

## Custom reports

GA4 custom reports let you query any combination of dimensions and metrics from your GA4 property via the [Google Analytics Data API](https://developers.google.com/analytics/devguides/reporting/data/v1).

#### Find available dimensions and metrics

The reference for all available dimensions and metrics is the official GA4 explorer:
👉 [ga-dev-tools.google/ga4/dimensions-metrics-explorer/](https://ga-dev-tools.google/ga4/dimensions-metrics-explorer/)

The explorer also shows **field compatibility** — not all dimensions and metrics can be combined in the same query.

{% hint style="info" %}
**Use an AI assistant to speed up the configuration.** Rather than browsing the explorer manually, describe the report you want to reproduce — as you see it in the GA4 interface — to an AI assistant (Claude, ChatGPT…). For example:

> *"I want a custom GA4 report showing sessions, engaged sessions and total revenue by source, medium and device category. What dimensions and metrics should I use in the QUANTI JSON format `{ "dimensions": "", "metrics": "" }` ?"*

The AI will identify the correct API names and fill in the JSON for you.
{% endhint %}

#### Configure the custom report

In QUANTI, at the **Select pre-built reports** step, click **Add custom report**. Fill in the following JSON:

```json
{
  "dimensions": "",
  "metrics": ""
}
```

* **`dimensions`** *(required)*: Comma-separated list of GA4 dimension API names (e.g. `"sessionSource,sessionMedium,deviceCategory"`)
* **`metrics`** *(required)*: Comma-separated list of GA4 metric API names (e.g. `"sessions,engagedSessions,totalRevenue"`)

> ⚠️ The GA4 API limits custom reports to **9 dimensions maximum**. Not all dimension/metric combinations are compatible — refer to the explorer to verify compatibility before configuring.

#### Filter the custom report

Add the optional **`dimensionFilter`** key to load only part of the data.

**Keep a single value.** This report only loads Chrome sessions:

```json
{
  "dimensions": "date,browser",
  "metrics": "sessions",
  "dimensionFilter": { "fieldName": "browser", "value": "Chrome" }
}
```

**Exclude a combination of values.** This report loads everything except Chrome sessions on an 800x600 screen. Chrome sessions on other resolutions are kept:

```json
{
  "dimensions": "date,browser,screenResolution",
  "metrics": "sessions",
  "dimensionFilter": {
    "notExpression": {
      "andGroup": {
        "expressions": [
          { "filter": { "fieldName": "browser", "stringFilter": { "matchType": "EXACT", "value": "Chrome" } } },
          { "filter": { "fieldName": "screenResolution", "stringFilter": { "matchType": "EXACT", "value": "800x600" } } }
        ]
      }
    }
  }
}
```

* **`notExpression`**: excludes what matches the condition inside it
* **`andGroup`**: all conditions must match
* **`orGroup`**: at least one condition must match. To exclude several combinations, put one `andGroup` per combination in an `orGroup`, inside `notExpression`

The syntax is the one of the GA4 API: see the [FilterExpression reference](https://developers.google.com/analytics/devguides/reporting/data/v1/rest/v1beta/FilterExpression).

The filter applies to the data loaded from then on. **To apply it to dates already loaded**, run a history reload.

#### Map your fields (Schema)

After configuring the query, the **Schema** step lets you define how fields are stored in your data warehouse:

* Adjust the **Type** (STRING, INTEGER, FLOAT…) for each field
* Check **Unique identifiers** to mark dimension fields as part of the primary key — they collectively form the unique identifier of each row

Once all fields are mapped, click **Save** to create the custom report table.

***

## Notes

* **Data Refresh**: Google Analytics 4 data is typically updated once per day
* **Historical Limitations**: GA4 API has limitations on historical data retrieval. Some metrics may only be available from the property creation date
* **Sampling**: For large datasets, GA4 may apply sampling. QUANTI automatically manages sampling thresholds
* **API Rate Limits**: Google enforces rate limits on API requests. QUANTI automatically manages these limits to ensure reliable data extraction
* **Data Processing Time**: GA4 data can take 24-48 hours to be fully processed after collection
* **Custom Dimensions**: Custom dimensions must be created in GA4 before they can be used in QUANTI queries

***

## Limits

* **Custom Query Dimensions**: The Google Analytics 4 API limits custom queries to **9 dimensions maximum**, so choose them carefully
* **API Quota**: Google Analytics 4 API has daily quotas. QUANTI automatically manages these quotas across syncs
* **Date Range**: Historical data availability depends on your GA4 property retention settings (default: 14 months for standard properties)

***

## Troubleshooting

<details>

<summary>Connection Issues</summary>

* Verify that your Google account has proper access to the GA4 property
* Ensure you've granted all required permissions during authorization
* Check that the GA4 property is active and collecting data
* Verify that API access is enabled for your GA4 property

</details>

<details>

<summary>Missing Data</summary>

* Some metrics may not be available for all dimension combinations
* Historical data older than your retention period will not be available
* Data processing can take 24-48 hours - recent data may be incomplete
* Custom dimensions must be configured in GA4 before syncing

</details>

<details>

<summary>Sync Errors</summary>

* **API Quota Exceeded**: Wait for quota reset (24 hours) or reduce sync frequency
* **Invalid Dimension/Metric Combination**: Some dimensions and metrics cannot be used together - consult GA4 documentation
* **Sampling Applied**: For very large date ranges, GA4 may apply sampling - consider splitting into smaller date ranges

</details>

<details>

<summary>Need Help?</summary>

Contact QUANTI support at [support@quanti.io](mailto:support@quanti.io) or consult our comprehensive documentation at [www.quanti.io/learn](https://www.quanti.io/learn)

</details>
