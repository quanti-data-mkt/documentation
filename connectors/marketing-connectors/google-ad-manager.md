---
description: Follow our setup guide to connect Google Ad Manager to QUANTI.
---

# Google Ad Manager

<a href="https://dbdiagram.io/e/6a427a9c36d348d120298fc8/6a427abe36d348d12029926f" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

{% hint style="info" %}
This connector is currently in **beta**. The Google Ad Manager REST API is itself in Open Beta — breaking changes may occur. Monitor the [release notes](https://developers.google.com/ad-manager/api/beta/docs/release-notes) before upgrading.
{% endhint %}

***

## Prerequisites

Before connecting Google Ad Manager to QUANTI, ensure you have:

* An active Google Ad Manager account (standard or 360)
* **Administrator** or **Ad Manager** role on the network
* API access enabled in GAM: **Admin** > **Global settings** > **Network settings** > enable **API access**

***

## Setup instructions

{% stepper %}
{% step %}
#### Connect your Google account

Click **Continue with Google** and authorize QUANTI to access your Ad Manager data. QUANTI requests the `admanager` OAuth scope, which covers both read operations and the report generation endpoint.
{% endstep %}

{% step %}
#### Select your network

QUANTI lists all Ad Manager networks accessible from your Google account. Select the network you want to sync. Each network syncs into its own dataset.
{% endstep %}

{% step %}
#### Select prebuilt reports

Choose which tables to activate. All 8 reports are selected by default. You can deselect tables you don't need.
{% endstep %}

{% step %}
#### Connector information

* **Connector Name**: Give your connector a unique name
* **Dataset ID**: The dataset will be created automatically, named `googleadmanager_{networkCode}`
* **Sync frequency**: Daily (default), weekly, or monthly
* **Lookback window**: 7 days by default (up to 30)
* **Historical data**: Up to 95 days back via the historical sync tab
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 9 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Ad Unit

Inventory hierarchy of ad units and their properties. Inventory hierarchy of ad units and their properties.

Table: `ad_unit`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `network_code` (key) | STRING | Unique numeric code identifying the Ad Manager network |
| `ad_unit_id` (key) | STRING | Unique identifier of the ad unit |
| `update_time` (key) | TIMESTAMP | [Historization key] Last modification timestamp |
| `display_name` | STRING | Human-readable name (max 255 characters) |
| `ad_unit_code` | STRING | Immutable serving code used in ad tags |
| `parent_ad_unit_id` | STRING | ID of the parent ad unit (null for root) |
| `status` | STRING | Status (ACTIVE, INACTIVE, ARCHIVED) |
| `has_children` | BOOLEAN | Whether the ad unit has child ad units |
| `explicitly_targeted` | BOOLEAN | If true, must be explicitly targeted by line items |
| `target_window` | STRING | Target window for ad link clicks (TOP, BLANK) |
| `description` | STRING | Optional description (max 65,535 characters) |
| `ad_unit_sizes` | STRING | JSON array of sizes (width, height, environment type) |

</details>

### Company

Advertiser and agency company directory. Advertiser and agency company directory.

Table: `company`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `network_code` (key) | STRING | Unique numeric code identifying the Ad Manager network |
| `company_id` (key) | STRING | Unique identifier of the company |
| `display_name` | STRING | Human-readable name of the company |
| `type` | STRING | Company type (ADVERTISER, AGENCY, HOUSE_ADVERTISER, ...) |
| `external_id` | STRING | External reference ID |
| `address` | STRING | Postal address |
| `email` | STRING | Primary contact email |
| `fax` | STRING | Fax number |
| `phone` | STRING | Phone number |
| `comment` | STRING | Free-text notes |
| `update_time` | TIMESTAMP | Last modification timestamp |

</details>

### Line Item

Line item delivery settings, targeting and budget. Line item delivery settings, targeting and budget.

Table: `line_item`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `network_code` (key) | STRING | Unique numeric code identifying the Ad Manager network |
| `line_item_id` (key) | STRING | Unique identifier of the line item |
| `order_id` | STRING | ID of the parent order |
| `display_name` | STRING | Human-readable name |
| `line_item_type` | STRING | Type (SPONSORSHIP, STANDARD, NETWORK, PRICE_PRIORITY, HOUSE, ...) |
| `status` | STRING | Serving status (DRAFT, NEEDS_CREATIVES, READY, DELIVERING, ...) |
| `start_time` | TIMESTAMP | Scheduled start time |
| `end_time` | TIMESTAMP | Scheduled end time (null if unlimited) |
| `unlimited_end_time` | BOOLEAN | Whether the line item has no end date |
| `cost_type` | STRING | Cost model (CPM, CPC, CPD, VCPM, FLAT_FEE) |
| `cost_per_unit` | STRING | JSON object {currencyCode, units, nanos} (Google Money format) |
| `currency_code` | STRING | ISO 4217 currency code |
| `units_bought` | INTEGER | Contracted volume (impressions, clicks, or days) |
| `unit_type` | STRING | Unit of reservation goal (IMPRESSIONS, CLICKS, DAYS) |
| `line_item_priority` | INTEGER | Serving priority (1 = highest) |
| `creative_rotation_type` | STRING | Rotation strategy (EVEN, OPTIMIZED, MANUAL, SEQUENTIAL) |
| `delivery_rate_type` | STRING | Pacing strategy (EVENLY, FRONTLOADED, AS_FAST_AS_POSSIBLE) |
| `targeting` | STRING | JSON object of inventory, geographic and custom targeting |
| `external_id` | STRING | External reference ID |

</details>

### Network

Configuration and settings of the Ad Manager network. Configuration and settings of the Ad Manager network.

Table: `network`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `network_code` (key) | STRING | Unique numeric code identifying the Ad Manager network |
| `display_name` | STRING | Human-readable name of the network |
| `property_code` | STRING | AdSense property code (e.g. ca-pub-XXXX) |
| `time_zone` | STRING | Timezone of the network (e.g. America/New_York) |
| `currency_code` | STRING | Primary ISO 4217 currency code |
| `secondary_currency_codes` | STRING | JSON array of secondary currency codes |
| `effective_root_ad_unit` | STRING | Resource name of the root ad unit |
| `test_network` | BOOLEAN | Whether this is a test network |
| `network_id` | STRING | Internal numeric ID (distinct from networkCode) |

</details>

### Order

Orders and advertiser/agency associations. Orders and advertiser/agency associations.

Table: `order`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `network_code` (key) | STRING | Unique numeric code identifying the Ad Manager network |
| `order_id` (key) | STRING | Unique identifier of the order |
| `update_time` (key) | TIMESTAMP | [Historization key] Last modification timestamp |
| `display_name` | STRING | Human-readable name (unique within network) |
| `status` | STRING | Status (DRAFT, PENDING_APPROVAL, APPROVED, PAUSED, CANCELED, ARCHIVED) |
| `start_time` | TIMESTAMP | Scheduled start time |
| `end_time` | TIMESTAMP | Scheduled end time (null if unlimited) |
| `unlimited_end_time` | BOOLEAN | Whether the order has no end date |
| `advertiser_id` | STRING | ID of the advertiser company |
| `agency_id` | STRING | ID of the agency company (null if no agency) |
| `trafficker_id` | STRING | ID of the user responsible for trafficking |
| `currency_code` | STRING | ISO 4217 currency code |
| `total_budget_amount` | FLOAT | Total budget in the order's currency |
| `external_order_id` | STRING | External reference ID |
| `po_number` | STRING | Purchase order number |
| `notes` | STRING | Free-text notes |
| `create_time` | TIMESTAMP | Order creation timestamp |

</details>

### Placement

Placement groups and their targeted ad units. Placement groups and their targeted ad units.

Table: `placement`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `network_code` (key) | STRING | Unique numeric code identifying the Ad Manager network |
| `placement_id` (key) | STRING | Unique identifier of the placement |
| `update_time` (key) | TIMESTAMP | [Historization key] Last modification timestamp |
| `display_name` | STRING | Human-readable name of the placement |
| `placement_code` | STRING | Unique code used in ad tags |
| `status` | STRING | Status (ACTIVE, INACTIVE, ARCHIVED) |
| `description` | STRING | Optional description |
| `targeted_ad_units` | STRING | JSON array of ad unit resource names |

</details>

## Fact tables

### Delivery Stats

Daily delivery performance across all traffic sources (Ad Server + AdSense + Ad Exchange) by ad unit. Daily delivery performance across all traffic sources (Ad Server + AdSense + Ad Exchange) by ad unit.

Table: `delivery_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Date of the metrics (YYYY-MM-DD) |
| `network_code` (key) | STRING | Unique numeric code identifying the Ad Manager network |
| `ad_unit_id` (key) | STRING | Unique identifier of the ad unit |
| `ad_unit_name` | STRING | Display name of the ad unit (native report dimension) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Total impressions across all sources (Ad Server, AdSense, Ad Exchange, yield partners) |
| `clicks` | INTEGER | Total clicks across all sources |
| `ctr` | FLOAT | Click-through rate across all sources (clicks / impressions) |
| `revenue` | FLOAT | Total CPM/CPC/CPD revenue across all sources (Ad Server, AdSense, Ad Exchange, Mediation) |
| `average_ecpm` | FLOAT | Average effective CPM across all sources (Ad Server, AdSense, Ad Exchange) |

</details>

### Delivery Stats by Creative

Daily delivery performance across all traffic sources (Ad Server + AdSense + Ad Exchange) by creative, line item and ad unit, with creative type, size and inventory format. Daily delivery performance across all traffic sources (Ad Server + AdSense + Ad Exchange) by creative, line item and ad unit, with creative type, size and inventory format.

Table: `delivery_stats_by_creative`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Date of the metrics (YYYY-MM-DD) |
| `network_code` (key) | STRING | Unique numeric code identifying the Ad Manager network |
| `line_item_id` (key) | STRING | Unique identifier of the line item |
| `ad_unit_id` (key) | STRING | Unique identifier of the ad unit |
| `creative_id` (key) | STRING | Unique identifier of the creative |
| `creative_target_ad_unit_size` (key) | STRING | Size of the ad unit the creative targets (e.g. 300 x 250) |
| `inventory_format_name` (key) | STRING | Format of the ad unit where the ad was requested (e.g. Banner) |
| `line_item_name` | STRING | Display name of the line item (native report dimension) |
| `ad_unit_name` | STRING | Display name of the ad unit (native report dimension) |
| `creative_name` | STRING | Display name of the creative (native report dimension) |
| `creative_type_name` | STRING | Creative type (e.g. Image, Third party, Programmatic) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Total impressions across all sources (Ad Server, AdSense, Ad Exchange, yield partners) |
| `clicks` | INTEGER | Total clicks across all sources |
| `ctr` | FLOAT | Click-through rate across all sources (clicks / impressions) |
| `revenue` | FLOAT | Total CPM/CPC/CPD revenue across all sources (Ad Server, AdSense, Ad Exchange, Mediation) |
| `average_ecpm` | FLOAT | Average effective CPM across all sources (Ad Server, AdSense, Ad Exchange) |

</details>

### Delivery Stats by Line Item

Daily delivery performance across all traffic sources (Ad Server + AdSense + Ad Exchange) by line item and ad unit. Daily delivery performance across all traffic sources (Ad Server + AdSense + Ad Exchange) by line item and ad unit.

Table: `delivery_stats_by_line_item`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Date of the metrics (YYYY-MM-DD) |
| `network_code` (key) | STRING | Unique numeric code identifying the Ad Manager network |
| `line_item_id` (key) | STRING | Unique identifier of the line item |
| `ad_unit_id` (key) | STRING | Unique identifier of the ad unit |
| `line_item_name` | STRING | Display name of the line item (native report dimension) |
| `ad_unit_name` | STRING | Display name of the ad unit (native report dimension) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Total impressions across all sources (Ad Server, AdSense, Ad Exchange, yield partners) |
| `clicks` | INTEGER | Total clicks across all sources |
| `ctr` | FLOAT | Click-through rate across all sources (clicks / impressions) |
| `revenue` | FLOAT | Total CPM/CPC/CPD revenue across all sources (Ad Server, AdSense, Ad Exchange, Mediation) |
| `average_ecpm` | FLOAT | Average effective CPM across all sources (Ad Server, AdSense, Ad Exchange) |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Rate limits**: Ad Manager standard networks are limited to 2 requests/second; Ad Manager 360 networks to 8 requests/second. QUANTI manages backoff automatically.
* **Historical data**: Maximum 95 days per historical sync run. For longer histories, run multiple historical syncs with different date ranges.
* **Lookback window**: Default 7 days. Increase to 30 days if your ad server has late-reporting traffic sources (AdSense, Ad Exchange).
* **JSON fields**: The following columns are stored as JSON strings and must be parsed in BigQuery: `ad_unit_sizes`, `targeted_ad_units`, `targeting`, `cost_per_unit`. To extract the cost per unit value: `CAST(JSON_VALUE(cost_per_unit, '$.units') AS FLOAT64) + CAST(JSON_VALUE(cost_per_unit, '$.nanos') AS FLOAT64) / 1e9`.
* **Ad unit hierarchy**: `ad_unit` is a tree structure (2–5 levels). Reconstruct the full path using recursive CTEs on `parent_ad_unit_id`.
* **SCD2 dimensions**: `ad_unit`, `placement`, `order`, and `line_item` are historized — each modification creates a new row. To get the current state, filter on the latest `update_time` per entity ID.
* **Reporting**: `delivery_stats` and `delivery_stats_item` use the asynchronous GAM Reporting API. The report is generated server-side and fetched once ready. This may add a few minutes to the sync time for large networks.
