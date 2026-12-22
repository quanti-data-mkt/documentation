---
title: Awin connector
lead: ''
date: 2020-11-16T12:59:39.000Z
lastmod: 2020-11-16T12:59:39.000Z
draft: false
images: []
menu:
  docs:
    parent: prologue
weight: 110
toc: true
description: 'Follow our setup guide to connect Awin to QUANTI:'
---

# Awin

<a href="https://dbdiagram.io/e/682706f31227bdcb4e9d14aa/682707e41227bdcb4e9d3d4d" class="button primary" data-icon="table-tree">Prebuilt reports and definition  </a>

***

## <mark style="background-color:blue;">Prerequisites</mark>

To connect Awin to QUANTI, you need an [Awin](https://www.awin.com/fr?utm_source=quanti.io\&utm_medium=partnership) account with API access.

***

## <mark style="background-color:blue;">Setup instructions</mark>

### Find API token

1. Log in to your [Awin account](https://www.awin.com/fr?utm_source=quanti.io\&utm_medium=partnership\&utm_campaign=awin_connector).
2.  In the top-right corner, click your profile name, then select API Credentials.\
    <br>

    <figure><img src="../../.gitbook/assets/awin1.png" alt="Access path to API key on Awin interface" width="327"><figcaption><p>Access path to API key on Awin interface</p></figcaption></figure>


3. In the **Password** field, enter your login password.
4.  Click on  "**Show my API token**"\
    <br>

    <figure><img src="../../.gitbook/assets/awin2.png" alt=""><figcaption></figcaption></figure>


5. Keep and save your API token. It'll be needed to configure your connector in QUANTI:

### Find Advertiser ID

1. In the top-right corner, when you hover Dashboard tab, you can see the list of your accounts
2.  Numbers between brackets are your advertiser IDs needed.\
    <br>

    <figure><img src="../../.gitbook/assets/awin3.png" alt="Access path to find Advertiser ID"><figcaption><p>Access path to find Advertiser ID</p></figcaption></figure>


3. Make sure to keep the **Advertiser ID** safe, as it’s required to set up your connector in QUANTI:.

### Finish Quanti: configuration

1. In the connector setup form, enter the name of your choice.
2. Enter the API token you found in Step 1.
3. Enter your advertiser IDs you found in Step 2. You can add all of your ids separated by commas.
4. Click Save & Test. Quanti: will take it from here and sync your Awin data.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 3 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

### Stats By Creative Report

Statistics summarized by creative assets.

Table: `stats_by_creative_import`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `advertiser_id` (key) | INTEGER | Advertiser ID |
| `advertiser_name` | STRING | Advertiser name |
| `publisher_id` (key) | INTEGER | Publisher ID |
| `publisher_name` | STRING | Publisher name |
| `region` | STRING | Region |
| `currency` | STRING | Currency |
| `creative_id` (key) | INTEGER | Creative ID |
| `creative_name` | STRING | Creative name |
| `tag_name` | STRING | Tag name |
| `tags` | STRING | Tags |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Impressions |
| `clicks` | INTEGER | Clicks |
| `pending_no` | INTEGER | Pending number |
| `pending_value` | FLOAT | Pending value |
| `pending_comm` | FLOAT | Pending commission |
| `confirmed_no` | INTEGER | Confirmed number |
| `confirmed_value` | FLOAT | Confirmed value |
| `confirmed_comm` | FLOAT | Confirmed commission |
| `bonus_no` | INTEGER | Bonus number |
| `bonus_value` | FLOAT | Bonus value |
| `bonus_comm` | FLOAT | Bonus commission |
| `total_no` | INTEGER | Total number |
| `total_value` | FLOAT | Total value |
| `total_comm` | FLOAT | Total commission |
| `declined_no` | INTEGER | Declined number |
| `declined_value` | FLOAT | Declined value |
| `declined_comm` | FLOAT | Declined commission |

</details>

### Stats By Publisher Report

Performance metrics aggregated by affiliate publisher, including impressions, clicks, and transactions broken down by status (pending, confirmed, bonus, declined, total) with associated sale values and commissions. Enables performance comparison across publishers to steer the affiliate program. Used for: partner ranking and scoring, identifying top performers, computing validation rates per publisher, detecting publishers with high rejection rates, negotiating commercial terms, and executive reporting to marketing teams.

Table: `stats_by_publisher_import`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `advertiser_id` (key) | INTEGER | Advertiser ID |
| `advertiser_name` | STRING | Advertiser name |
| `publisher_id` (key) | INTEGER | Publisher ID |
| `publisher_name` | STRING | Publisher name |
| `region` | STRING | Region |
| `currency` | STRING | Currency |
| `tags` | STRING | Tags |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Impressions |
| `clicks` | INTEGER | Clicks |
| `pending_no` | INTEGER | Pending number |
| `pending_value` | FLOAT | Pending value |
| `pending_comm` | FLOAT | Pending commission |
| `confirmed_no` | INTEGER | Confirmed number |
| `confirmed_value` | FLOAT | Confirmed value |
| `confirmed_comm` | FLOAT | Confirmed commission |
| `bonus_no` | INTEGER | Bonus number |
| `bonus_value` | FLOAT | Bonus value |
| `bonus_comm` | FLOAT | Bonus commission |
| `total_no` | INTEGER | Total number |
| `total_value` | FLOAT | Total value |
| `total_comm` | FLOAT | Total commission |
| `declined_no` | INTEGER | Declined number |
| `declined_value` | FLOAT | Declined value |
| `declined_comm` | FLOAT | Declined commission |

</details>

### Transaction Report

Individual affiliate transactions with full metadata: stakeholder IDs, financial amounts, tracking data, timestamps, validation status, amendment history, and payment tracking. Granular conversion tracking per transaction. Used for publisher ROI analysis, Awin invoice reconciliation, declined/amended transaction audits, conversion path optimization, voucher attribution, and fraud detection.

Table: `transactions_import`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Unique transaction ID assigned by Awin. Primary key for each recorded conversion. |
| `url` | STRING | URL of the publisher page where the affiliate link was clicked. |
| `advertiser_id` | INTEGER | Unique numeric ID of the advertiser program in Awin. |
| `publisher_id` | INTEGER | Unique numeric ID of the publisher (affiliate) who generated the transaction. |
| `commission_sharing_publisher_id` | INTEGER | ID of the publisher receiving a shared commission. Null if no sharing applies. |
| `commission_sharing_selected_rate_publisher_id` | INTEGER | ID of the publisher whose commission rate was applied in a commission sharing scenario. |
| `campaign` | STRING | Campaign name passed via the &campaign= tracking parameter. |
| `site_name` | STRING | Publisher site name as registered in Awin. |
| `commission_status` | STRING | Commission validation status: pending, approved, declined, or deleted. |
| `commission_amount_currency` | STRING | ISO 3-letter currency code of the commission amount. |
| `sale_amount_currency` | STRING | ISO 3-letter currency code of the sale amount. May differ from commission currency. |
| `ip_hash` | STRING | GDPR-compliant hashed IP address of the customer. |
| `customer_country` | STRING | ISO 2-letter country code of the customer, determined by IP geolocation. |
| `click_ref` | STRING | Custom click reference set by the publisher via the &clickref= parameter. Up to 6 references available. |
| `click_date` | STRING | Date and time of the click on the affiliate link (ISO 8601). |
| `transaction_date` | STRING | Date and time of the conversion or validated action (ISO 8601). |
| `validation_date` | STRING | Date and time the transaction was approved or declined. Null if still pending. |
| `type` | STRING | Conversion type: Sale, Lead, Bonus, 2nd Tier, PPC, Mobile Sale, Mobile Lead, Mobile App Install, etc. |
| `decline_reason` | STRING | Reason provided by the advertiser when declining the transaction. |
| `voucher_code_used` | BOOLEAN | Boolean flag indicating whether a promo code was used in the transaction. |
| `voucher_code` | STRING | Promotional code applied by the customer. Null if none was used. |
| `lapse_time` | INTEGER | Time in seconds between the click and the transaction. |
| `amend_date` | STRING | Date and time of the last transaction amendment. Null if never modified. |
| `amended` | BOOLEAN | Boolean flag indicating whether the transaction was modified after initial recording. |
| `amend_reason` | STRING | Reason provided by the advertiser for amending the transaction. |
| `click_device` | STRING | Device type used for the affiliate link click. |
| `transaction_device` | STRING | Device type used at the time of the transaction. |
| `customer_acquisition` | STRING | Indicates whether the transaction represents a new customer acquisition. |
| `publisher_url` | STRING | URL of the publisher website associated with the transaction. |
| `advertiser_country` | STRING | Country of the advertiser program. |
| `order_ref` | STRING | Advertiser-side order reference passed via tracking. |
| `custom_parameters` | STRING | Additional custom tracking parameters passed by the advertiser. |
| `paid_to_publisher` | BOOLEAN | Boolean flag indicating whether the commission has been paid to the publisher. |
| `payment_id` | INTEGER | ID of the payment batch in which this commission was included. |
| `transaction_query_id` | INTEGER | ID of a transaction query (dispute or investigation) linked to this transaction. |
| `advertiser_cost_currency` | STRING | ISO 3-letter currency code of the advertiser cost. |
| `basket_products` | STRING | Serialized list of products in the transaction basket. |
| `network_fee_currency` | STRING | ISO 3-letter currency code of the network fee. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `commission_amount` | FLOAT | Commission amount awarded to the publisher for this transaction. |
| `sale_amount` | FLOAT | Total sale amount generated by the transaction. |
| `old_sale_amount` | FLOAT | Sale amount before the last amendment. Null if never modified. |
| `old_commission_amount` | FLOAT | Commission amount before the last amendment. Null if never modified. |
| `tracked_currency_amount` | FLOAT | Sale amount in the currency tracked at the time of conversion. |
| `original_sale_amount` | FLOAT | Original sale amount before any amendment. |
| `advertiser_cost` | FLOAT | Total cost charged to the advertiser for this transaction (commission + network fee). |
| `network_fee` | FLOAT | Awin network fee charged on top of the publisher commission. |

</details>

<!-- End of the pre-built reports -->
