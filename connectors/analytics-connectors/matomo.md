---
description: 'Follow our setup guide to connect your Matomo connector with QUANTI:'
---

# Matomo

<a href="https://dbdiagram.io/e/689b41c01d75ee360a3d6e88/689b474e1d75ee360a3e98a0" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Prerequisites

To connect Matomo to QUANTI:, you need a [Matomo](https://fr.matomo.org/login/) account.

***

## Setup instructions

### Find your Auth token

1. Go to Matomo settings Settings Cog Icon > Personal > Security.
2.  At the bottom of the page, click on Create new token.<br>

    <figure><img src="../../.gitbook/assets/image (2) (1) (1).png" alt=""><figcaption></figcaption></figure>
3. Confirm your account password.
4. Enter the purpose for this token.
5. Choose if the token should only be valid for secure requests (Matomo 5 and newer).
6. Click on Create new token.

### Connector configuration

1. Authentication
   1. Enter the Auth token you retrieved in the previous step.
   2. Enter the Matomo URL that allows you to access your reports. This should be in the form: https://data.yourwebsite.com.
2. Connector information
   1. Connector Name: Name your connector. It must be unique.
   2. Dataset ID: Define the ID of the dataset. It must not already exist, as it will be created and data will be sent there.
3. Select your Advertiser Id: Choose your Advertiser ID.
4. Select the pre-built reports you want to synchronize, and/or create your own custom reports. To help you configure custom reports, refer to the **Custom reports** chapter below.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 8 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

### Acquisition Campaign

Captures visitor metrics grouped by marketing campaign name.

Table: `acquisition_campaign`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Report date |
| `campaign_name` (key) | STRING | Name of the marketing campaign |
| `website_id` | STRING | Matomo website identifier |
| `website_name` | STRING | Matomo website name |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `visits` | INTEGER | Number of visits |
| `users` | INTEGER | Number of unique visitors |
| `actions` | INTEGER | Number of actions performed during visits |
| `bounces` | INTEGER | Number of visits with a single action (bounces) |
| `conversions` | INTEGER | Number of conversions |
| `converted_visits` | INTEGER | Number of visits that resulted in at least one conversion |
| `max_actions` | INTEGER | Maximum number of actions in a single visit |
| `total_visit_length` | INTEGER | Total duration of all visits in seconds |
| `revenue` | FLOAT | Total revenue generated |

</details>

### Acquisition Channel Type

Aggregates website performance by high-level marketing channel type.

Table: `acquisition_channel_type`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Report date |
| `channel_type` (key) | STRING | High-level marketing channel type (e.g. Direct, Search, Social) |
| `website_id` | STRING | Matomo website identifier |
| `website_name` | STRING | Matomo website name |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `visits` | INTEGER | Number of visits |
| `users` | INTEGER | Number of unique visitors |
| `actions` | INTEGER | Number of actions performed during visits |
| `bounces` | INTEGER | Number of visits with a single action (bounces) |
| `conversions` | INTEGER | Number of conversions |
| `converted_visits` | INTEGER | Number of visits that resulted in at least one conversion |
| `max_actions` | INTEGER | Maximum number of actions in a single visit |
| `total_visit_length` | INTEGER | Total duration of all visits in seconds |
| `revenue` | FLOAT | Total revenue generated |

</details>

### Acquisition Referrer

Logs visits and conversions by referring source, type, and URL.

Table: `acquisition_referrer`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Report date |
| `referrer` (key) | STRING | Name of the referring source |
| `referrer_type` (key) | STRING | Type of referring source (e.g. search, social, direct) |
| `referrer_url` | STRING | Full URL of the referring source |
| `website_id` | STRING | Matomo website identifier |
| `website_name` | STRING | Matomo website name |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `visits` | INTEGER | Number of visits |
| `users` | INTEGER | Number of unique visitors |
| `actions` | INTEGER | Number of actions performed during visits |
| `bounces` | INTEGER | Number of visits with a single action (bounces) |
| `conversions` | INTEGER | Number of conversions |
| `converted_visits` | INTEGER | Number of visits that resulted in at least one conversion |
| `max_actions` | INTEGER | Maximum number of actions in a single visit |
| `total_visit_length` | INTEGER | Total duration of all visits in seconds |
| `revenue` | FLOAT | Total revenue generated |

</details>

### Behaviour Event

Tracks event categories with event counts, unique events, and event values.

Table: `behaviour_event`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Report date |
| `event_category` (key) | STRING | Event category label |
| `website_id` | STRING | Matomo website identifier |
| `website_name` | STRING | Matomo website name |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `events` | INTEGER | Total number of events |
| `unique_events` | INTEGER | Number of unique events |
| `event_value_sum` | FLOAT | Sum of event values |
| `event_value_avg` | FLOAT | Average event value |

</details>

### Behaviour Page

Monitors page-level behavior, including entrances, exits, pageviews, and time spent.

Table: `behaviour_page`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Report date |
| `page_title` (key) | STRING | Title of the page |
| `page_url` (key) | STRING | URL of the page |
| `website_id` | STRING | Matomo website identifier |
| `website_name` | STRING | Matomo website name |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `pageviews` | INTEGER | Number of times the page was viewed |
| `entrances` | INTEGER | Number of visits that started on this page |
| `entry_actions` | INTEGER | Number of actions during visits that started on this page |
| `entry_bounces` | INTEGER | Number of bounces for visits that started on this page |
| `entry_visit_length` | INTEGER | Total duration in seconds of visits that started on this page |
| `exits` | INTEGER | Number of visits that ended on this page |
| `total_time_spent` | INTEGER | Total time spent on this page across all views, in seconds |
| `visits_following_search` | INTEGER | Number of visits to this page that followed an internal search |

</details>

### Visitor Country

Tracks website visits, user actions, and conversions segmented by the visitor's country.

Table: `visitor_country`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Report date |
| `country` (key) | STRING | Country of the visitor |
| `website_id` | STRING | Matomo website identifier |
| `website_name` | STRING | Matomo website name |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `visits` | INTEGER | Number of visits |
| `users` | INTEGER | Number of unique visitors |
| `actions` | INTEGER | Number of actions performed during visits |
| `bounces` | INTEGER | Number of visits with a single action (bounces) |
| `conversions` | INTEGER | Number of conversions |
| `converted_visits` | INTEGER | Number of visits that resulted in at least one conversion |
| `max_actions` | INTEGER | Maximum number of actions in a single visit |
| `total_visit_length` | INTEGER | Total duration of all visits in seconds |
| `revenue` | FLOAT | Total revenue generated |

</details>

### Visitor Device Type

Measures website activity by the type of device used (e.g., desktop, mobile, tablet).

Table: `visitor_device_type`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Report date |
| `device_type` (key) | STRING | Type of device used by the visitor (e.g. desktop, mobile, tablet) |
| `website_id` | STRING | Matomo website identifier |
| `website_name` | STRING | Matomo website name |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `visits` | INTEGER | Number of visits |
| `users` | INTEGER | Number of unique visitors |
| `actions` | INTEGER | Number of actions performed during visits |
| `bounces` | INTEGER | Number of visits with a single action (bounces) |
| `conversions` | INTEGER | Number of conversions |
| `converted_visits` | INTEGER | Number of visits that resulted in at least one conversion |
| `max_actions` | INTEGER | Maximum number of actions in a single visit |
| `total_visit_length` | INTEGER | Total duration of all visits in seconds |
| `revenue` | FLOAT | Total revenue generated |

</details>

### Visitor Language

Records website engagement metrics based on the visitor's preferred language.

Table: `visitor_language`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Report date |
| `language` (key) | STRING | Preferred language of the visitor |
| `website_id` | STRING | Matomo website identifier |
| `website_name` | STRING | Matomo website name |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `visits` | INTEGER | Number of visits |
| `users` | INTEGER | Number of unique visitors |
| `actions` | INTEGER | Number of actions performed during visits |
| `bounces` | INTEGER | Number of visits with a single action (bounces) |
| `converted_visits` | INTEGER | Number of visits that resulted in at least one conversion |
| `max_actions` | INTEGER | Maximum number of actions in a single visit |
| `total_visit_length` | INTEGER | Total duration of all visits in seconds |
| `revenue` | FLOAT | Total revenue generated |

</details>

<!-- End of the pre-built reports -->

## Custom reports

Matomo custom reports let you query any endpoint of the [Matomo Reporting API](https://developer.matomo.org/api-reference/reporting-api) and bring the result directly into your data warehouse.

#### Find available methods and fields

Each custom report is built around a **Matomo API method** (e.g. `VisitsSummary.get`, `Events.getCategory`). The method determines which fields are returned.

The reference for all available methods and their fields is the official Matomo Reporting API documentation:
👉 [developer.matomo.org/api-reference/reporting-api](https://developer.matomo.org/api-reference/reporting-api)

{% hint style="info" %}
**Use an AI assistant to speed up the configuration.** Rather than browsing the full API reference manually, describe the report you want to reproduce — as you see it in the Matomo interface — to an AI assistant (Claude, ChatGPT…). For example:

> *"I want to build a custom Matomo report showing event categories with the number of events and their total value. What API method and fields should I use in the QUANTI JSON format `{ "report": "", "flat": "1", "fields": "" }` ?"*

The AI will identify the correct `report` value and the exact `fields` string for you.
{% endhint %}

#### Configure the custom report

In QUANTI, at the **Select pre-built reports** step, click **Add custom report**. Fill in the following JSON:

```json
{
  "report": "",
  "flat": "1",
  "fields": ""
}
```

* **`report`** *(required)*: The Matomo API method name (e.g. `"VisitsSummary.get"`, `"Events.getCategory"`)
* **`flat`**: Set to `"1"` to flatten nested JSON structures — recommended for most reports
* **`fields`** *(optional)*: Comma-separated list of field names to retrieve. If omitted, all fields returned by the method are ingested — useful for a first run to discover what arrives in BigQuery


#### Common report examples

| Report | `report` value | Key `fields` |
|---|---|---|
| Visit summary | `VisitsSummary.get` | `nb_visits,nb_uniq_visitors,nb_actions,bounce_rate,avg_time_on_site` |
| Event categories | `Events.getCategory` | `label,nb_events,sum_event_value,avg_event_value` |
| Campaigns | `Referrers.getCampaigns` | `label,nb_visits,nb_actions,bounce_rate,revenue` |
| Channel types | `Referrers.getReferrerType` | `label,nb_visits,nb_actions,avg_time_on_site,bounce_rate` |

#### Map your fields (Schema)

After configuring the query, the **Schema** step lets you define how fields are stored in your data warehouse:

* Set the **field type** (STRING, INTEGER, FLOAT, DATE…) for each field
* Check **Unique identifiers** to mark dimension fields as part of the primary key (e.g. `date`, `label`, `website_id`) — they collectively form the unique identifier of each row

Once all fields are mapped, click **Save** to create the custom report table.
