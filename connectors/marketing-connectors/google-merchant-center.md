---
description: 'Follow our setup guide to connect Google Merchant Center to QUANTI:'
---

# Google Merchant Center

<a href="https://dbdiagram.io/e/698b4b39bd82f5fce2470793/698b4dddbd82f5fce2476a9a" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Prerequisites

Before connecting Google Merchant Center to QUANTI, ensure you have:

* **Google Merchant Center Account**: An active Google Merchant Center account with product feeds configured
* **Google Account Access**: Owner or Admin access to the Merchant Center account
* **Product Feed**: At least one product feed with approved products
* **API Access**: Ensure API access is enabled for your Merchant Center account

***

## Setup Instructions

{% stepper %}
{% step %}
#### Authorize Google Connection

* Click on **Connect to Google**
* You will be redirected to Google's authorization page
* Log in with your Google account credentials
* Review and accept the requested permissions:
  * View and manage your Google Merchant Center accounts
  * Access product and performance data
* Click **Allow** to grant access
{% endstep %}

{% step %}
#### Select Merchant Center Account(s)

* After authorization, you'll see a list of your Merchant Center accounts
* Select the account(s) you want to connect to QUANTI
* You can select multiple accounts to track products from different sources
* Click **Next**
{% endstep %}

{% step %}
#### Select Prebuilt reports

* Review the available Prebuilt reports (see section below for details)
* All tables are selected by default - you can deselect tables you don't need
* Recommended: Keep all tables enabled for complete product tracking and performance analysis
* Click **Next**
{% endstep %}

{% step %}
#### Finish Setup

* Define a sync period and a lookback window - Click **Save**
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

This connector comes with 3 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

{% hint style="info" %}
### **The Parent-Child Relationship between `product` & `item_issue`**

`item_issues` is a nested object within the `product` table, representing a one-to-many relationship between products and their issues. Each product can have multiple issues associated with it. To link issues to their respective products, use the `_quanti_id` field present in both tables - this field enables the join between the two tables and ensures each issue is correctly associated with its parent product record.
{% endhint %}

## Dimension tables

### Product Issues

Product diagnostics and issues from Merchant Center. Each product issue is denormalized into a separate row for detailed analysis.

Table: `item_issue`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `today` (key) | STRING | Snapshot date |
| `account_id` | STRING | Merchant Center account ID |
| `account_name` | STRING | Merchant Center account name |
| `product_id` | STRING | Product identifier |
| `id` (key) | STRING | Product ID |
| `title` | STRING | Product title |
| `thumbnail_link` | STRING | Product thumbnail image URL |
| `status` | STRING | Aggregated reporting context status |
| `issue_code` (key) | STRING | Issue type code |
| `issue_attribute_name` | STRING | Attribute causing the issue |
| `issue_description` | STRING | Issue description |
| `issue_detail` | STRING | Detailed issue information |
| `issue_resolution` | STRING | Issue resolution type |
| `issue_servability` | STRING | Aggregated severity of the issue |
| `issue_documentation` | STRING | URL to Google documentation about this issue |
| `issue_destination` | STRING | Reporting context affected |
| `issue_applicable_countries` | STRING | Countries affected by the issue (JSON array) |
| `creation_date` | STRING | Product creation date |
| `last_update_date` (key) | STRING | Snapshot date (same as today) |
| `google_expiration_date` | STRING | Product expiration date in Google |

</details>

### Products

Product catalog with attribute change historization (SCD Type 2). Each product modification creates a new row with the updated last_update_date.

Table: `product`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` | STRING | Merchant Center account ID |
| `account_name` | STRING | Merchant Center account name |
| `product_id` (key) | STRING | Unique product identifier in Merchant Center |
| `item_id` | STRING | Item ID (same as product_id) |
| `offer_id` | STRING | Merchant's unique product offer ID |
| `title` | STRING | Product title |
| `brand` | STRING | Product brand |
| `description` | STRING | Product description |
| `availability` | STRING | Product availability status (in stock, out of stock, preorder) |
| `condition` | STRING | Product condition (new, refurbished, used) |
| `price` | STRING | Product price as JSON (value + currency) |
| `channel` | STRING | Product channel (online, local) |
| `language` | STRING | Product content language code |
| `target_country` | STRING | Target country for the product |
| `product_link` | STRING | URL of the product on the merchant's website |
| `image_link` | STRING | URL of the product image |
| `google_product_category` | STRING | Google product taxonomy category |
| `product_type` | STRING | Merchant's product type (first level) |
| `gtin` | STRING | Global Trade Item Number |
| `mpn` | STRING | Manufacturer Part Number |
| `item_group_id` | STRING | Item group ID for product variants |
| `custom_label_zero` | STRING | Custom label 0 |
| `custom_label_one` | STRING | Custom label 1 |
| `custom_label_two` | STRING | Custom label 2 |
| `custom_label_three` | STRING | Custom label 3 |
| `custom_label_four` | STRING | Custom label 4 |
| `shipping_label` | STRING | Shipping label |
| `feed_label` | STRING | Feed label |
| `tax_category` | STRING | Tax category |
| `source` | STRING | Product data source |
| `currency` | STRING | Price currency code |
| `creation_date` | STRING | Product creation date in Merchant Center |
| `last_update_date` (key) | STRING | Last product update date (used for SCD Type 2 partitioning) |
| `google_expiration_date` | STRING | Product expiration date in Google |

</details>

## Fact tables

### Product Performance

Daily product performance metrics including clicks, impressions, conversions and revenue breakdown by product, category and marketing method.

Table: `product_performance`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date |
| `account_id` (key) | STRING | Merchant Center account ID |
| `account_name` | STRING | Merchant Center account name |
| `product_id` (key) | STRING | Product offer ID |
| `title` | STRING | Product title |
| `brand` | STRING | Product brand |
| `currency_code` | STRING | Currency code |
| `program` (key) | STRING | Marketing method (SHOPPING_ADS, FREE_LISTINGS, etc.) |
| `customer_country_code` | STRING | Customer country code |
| `product_category_one` | STRING | Product category level 1 |
| `product_category_two` | STRING | Product category level 2 |
| `product_category_three` | STRING | Product category level 3 |
| `product_category_four` | STRING | Product category level 4 |
| `product_category_five` | STRING | Product category level 5 |
| `product_type_one` | STRING | Merchant product type level 1 |
| `product_type_two` | STRING | Merchant product type level 2 |
| `product_type_three` | STRING | Merchant product type level 3 |
| `product_type_four` | STRING | Merchant product type level 4 |
| `product_type_five` | STRING | Merchant product type level 5 |
| `custom_label_zero` | STRING | Custom label 0 |
| `custom_label_one` | STRING | Custom label 1 |
| `custom_label_two` | STRING | Custom label 2 |
| `custom_label_three` | STRING | Custom label 3 |
| `custom_label_four` | STRING | Custom label 4 |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `clicks` | INTEGER | Number of clicks |
| `impressions` | INTEGER | Number of impressions |
| `click_through_rate` | FLOAT | Click-through rate |
| `conversions` | INTEGER | Number of conversions |
| `conversion_rate` | FLOAT | Conversion rate |
| `conversion_value` | FLOAT | Conversion value (revenue) |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Historical Limitations**: Google's API allows historical data retrieval up to 18 months for performance metrics.
* **Merchant API v1**: Since October 2026 the connector uses Google's Merchant API v1 (Content API for Shopping was sunset by Google).
  * `availability` and `condition` are stored as returned by the API (e.g. `IN_STOCK`, `NEW`); older rows use the legacy format (`in stock`, `new`).
  * `price` is stored as returned by the API: `{"amountMicros": "...", "currencyCode": "..."}`.
  * `channel`, `target_country` and `tax_category` no longer exist in the Merchant API and are left empty.
  * In `item_issue`, the `link` column was replaced by `thumbnail_link` (product image URL).
