---
description: 'Follow our setup guide to connect Kwanko to QUANTI:'
---

# Kwanko

<a href="https://dbdiagram.io/e/689b4f0c1d75ee360a4021c3/689b50301d75ee360a40615a" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Prerequisites

To connect Kwanko to QUANTI, you need an active [Kwanko](https://advertiser.kwanko.com/#/dashboard) advertiser account.

***

## Setup instructions

{% stepper %}
{% step %}
#### Find your API token

* Log in to your [Kwanko account](https://advertiser.kwanko.com/#/dashboard)
* In the top-right corner, click **Tools** then **API**
* Copy the API token displayed on this screen
{% endstep %}

{% step %}
#### Connect to QUANTI

* In QUANTI, click **Connect to Kwanko**
* Paste your API token in the authentication field
* Click **Validate** to confirm the connection
{% endstep %}

{% step %}
#### Connector information

* **Connector Name**: Name your connector. It must be unique.
* **Dataset ID**: Define the ID of the dataset. It must not exist yet, as it will be created and data will be sent there.
{% endstep %}

{% step %}
#### Select prebuilt reports

Review the available prebuilt reports and select the ones you want to activate.
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 2 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

### Campaign Stats

Kwanko affiliate campaign performance statistics by day, including impressions, clicks, leads, sales and spending. Analyze Kwanko affiliate campaign performance (impressions, clicks, leads, sales, spending). Compare performance by campaign, publisher website and promotional method.

Table: `campaign_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Statistics date |
| `campaign_id` (key) | INTEGER | Campaign ID |
| `campaign_name` | STRING | Campaign name |
| `campaign_currency` | STRING | Campaign currency |
| `website_id` (key) | INTEGER | Publisher website ID |
| `website_name` | STRING | Publisher website name |
| `promotional_method` | STRING | Promotional method |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions_total` | INTEGER | Total number of impressions |
| `clicks_total` | INTEGER | Total number of clicks |
| `leads_approved` | INTEGER | Number of approved leads |
| `leads_pending` | INTEGER | Number of pending leads |
| `leads_spending_approved` | FLOAT | Approved leads spending |
| `leads_spending_pending` | FLOAT | Pending leads spending |
| `sales_approved` | INTEGER | Number of approved sales |
| `sales_pending` | INTEGER | Number of pending sales |
| `sales_spending_approved` | FLOAT | Approved sales spending |
| `sales_spending_pending` | FLOAT | Pending sales spending |
| `downloads_approved` | INTEGER | Number of approved downloads |
| `downloads_pending` | INTEGER | Number of pending downloads |
| `downloads_spending_approved` | FLOAT | Approved downloads spending |
| `bonus_approved` | INTEGER | Number of approved bonuses |
| `bonus_spending_approved` | FLOAT | Approved bonuses spending |
| `spending_approved` | FLOAT | Total approved spending |
| `spending_pending` | FLOAT | Total pending spending |

</details>

### Transactions

Kwanko conversion/transaction details with publisher information, conversion type, status and amounts. Analyze detailed Kwanko conversions with publisher attribution. Track sales, leads and downloads with their validation status.

Table: `transactions`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Conversion date |
| `kwanko_id` (key) | INTEGER | Kwanko internal ID |
| `order_id` | STRING | Order ID |
| `unique_conversion_id` | STRING | Unique conversion ID |
| `type` | STRING | Conversion type (lead, sale, download) |
| `state` | STRING | Conversion status (approved, pending, refused) |
| `refusal_reason` | STRING | Refusal reason if applicable |
| `completed_at` | DATETIME | Completion date/time |
| `campaign_id` | INTEGER | Campaign ID |
| `campaign_name` | STRING | Campaign name |
| `currency` | STRING | Currency |
| `tracking_pixel` | STRING | Tracking pixel |
| `device_type` | STRING | Device type |
| `tracking_origin` | STRING | Tracking origin |
| `website_id` (key) | STRING | Publisher website ID |
| `website_name` | STRING | Publisher website name |
| `promotional_method` | STRING | Promotional method |
| `achievement` | INTEGER | Achievement level |
| `last_touchpoint_type` | STRING | Last touchpoint type |
| `last_touchpoint_activated_at` | DATETIME | Last touchpoint activation date |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `spending_value` | FLOAT | Spending amount |
| `spending_countervalue` | FLOAT | Spending countervalue |

</details>

<!-- End of the pre-built reports -->
