---
description: 'Follow our setup guide to connect Lengow Orders to QUANTI:'
---

# Lengow Orders

{% hint style="warning" %}
This connector is currently in **beta**.
{% endhint %}

<a href="https://dbdiagram.io/e/69df52558089629684a0502f/69df52710f7c9ef2c0005210" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Prerequisites

To connect Lengow to QUANTI, you need:

* A [Lengow](https://www.lengow.com) account with at least one marketplace configured
* Your Lengow **Access Token** and **Secret**, available in your Lengow back office under **Settings** > **API**

***

## Setup instructions

{% stepper %}
{% step %}
#### Authorize your account

Enter your Lengow API credentials:

* **Access Token**: Your Lengow access token
* **Secret**: Your Lengow secret key

Click **Next** to validate your credentials and load your marketplaces.
{% endstep %}

{% step %}
#### Select marketplaces

Select the marketplaces you want to sync data from. Each selected marketplace will be used as the account scope for the prebuilt reports.
{% endstep %}

{% step %}
#### Select prebuilt reports

Review the available prebuilt reports and select the ones you want to activate.
{% endstep %}

{% step %}
#### Connector information

* **Connector Name**: Name your connector. It must be unique.
* **Dataset ID**: Define the ID of the dataset. It must not exist yet, as it will be created and data will be sent there.
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 3 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Marketplace

Reference catalog of marketplaces connected to the account with their allowed actions and carriers. Reference table for marketplace channels: join with order data to enrich with marketplace names, countries and operational constraints.

Table: `marketplace`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` (key) | INTEGER | Lengow account ID |
| `marketplace_code` (key) | STRING | Unique marketplace identifier used as key across all Lengow endpoints |
| `marketplace_name` | STRING | Human-readable display name of the marketplace |
| `marketplace_country` | STRING | ISO 3166-1 alpha-2 country code of the marketplace |
| `marketplace_currency` | STRING | ISO 4217 default currency code of the marketplace |
| `allowed_actions` | STRING | JSON array of allowed order actions with their required and optional parameters |
| `allowed_carriers` | STRING | JSON array of carrier codes and labels accepted by the marketplace for ship actions |
| `valid_statuses` | STRING | JSON array of valid order statuses recognized by the marketplace and their Lengow equivalents |

</details>

### Order Tracking

Shipment tracking information per order package (carrier, tracking number, relay point). Analyze shipment logistics: carriers, delivery methods, tracking coverage and marketplace fulfillment (FBA/ZFS) rates.

Table: `order_tracking`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` (key) | INTEGER | Lengow account ID |
| `marketplace` (key) | STRING | Marketplace code (e.g. amazon, zalando, cdiscount) |
| `marketplace_order_id` (key) | STRING | Marketplace-assigned order identifier |
| `tracking_number` (key) | STRING | Shipment tracking number assigned by the carrier |
| `carrier` | STRING | Carrier name (e.g. UPS, DPD, La Poste) |
| `method` | STRING | Shipping method label as provided by the marketplace |
| `tracking_url` | STRING | Carrier tracking URL for this shipment |
| `is_delivered_by_marketplace` | BOOLEAN | Whether the package is fulfilled and delivered by the marketplace (e.g. Amazon FBA, Zalando ZFS) |
| `shipped_at` | TIMESTAMP | Date and time the package was shipped (UTC) |
| `relay` | STRING | JSON object with relay point details (id, name, type) — null if home delivery |
| `updated_at` | TIMESTAMP | Date and time the parent order was last updated in Lengow |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `parcel_weight` | FLOAT | Package weight as declared at shipment |

</details>

## Fact tables

### Order

Marketplace orders with status, amounts and order lines across all connected channels. Analyze multi-marketplace sales: revenue, commissions, shipping costs, discounts and order status across all connected channels.

Table: `order`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` (key) | INTEGER | Lengow account ID |
| `marketplace` (key) | STRING | Marketplace code (e.g. amazon, zalando, cdiscount) |
| `marketplace_order_id` (key) | STRING | Marketplace-assigned order identifier |
| `marketplace_order_line_id` (key) | STRING | Marketplace-assigned order line identifier |
| `marketplace_order_date` | TIMESTAMP | Order creation date on the marketplace (UTC) |
| `lengow_status` | STRING | Normalized Lengow order status (waiting_shipment, shipped, closed, canceled, refunded, etc.) |
| `marketplace_status` | STRING | Raw status as reported by the marketplace |
| `marketplace_country_iso2` | STRING | ISO 3166-1 alpha-2 country code of the marketplace |
| `currency` | STRING | ISO 4217 currency code of the account |
| `original_currency` | STRING | ISO 4217 currency code of the marketplace |
| `merchant_order_id` | STRING | Merchant's internal order identifier |
| `marketplace_product_id` | STRING | Marketplace product identifier for this order line |
| `merchant_product_id` | STRING | Merchant's internal product identifier for this order line |
| `product_title` | STRING | Product title as stored in the merchant's catalog |
| `line_lengow_status` | STRING | Lengow status at order line level |
| `max_shipping_date` | TIMESTAMP | Shipping deadline for this line (UTC) |
| `payments` | STRING | JSON array of payment objects (id, type, status, settled_at) |
| `tax` | STRING | JSON object of marketplace tax information |
| `imported_at` | TIMESTAMP | Date and time the order was first imported into Lengow |
| `updated_at` | TIMESTAMP | Date and time the order was last updated in Lengow |
| `anonymized` | BOOLEAN | Whether personal data has been anonymized (GDPR) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `total_order` | FLOAT | Total order amount including shipping and taxes (account currency) |
| `total_tax` | FLOAT | Total tax amount on the order (account currency) |
| `commission` | FLOAT | Marketplace commission amount (account currency) |
| `shipping` | FLOAT | Total shipping amount paid by the buyer (account currency) |
| `discount` | FLOAT | Total discount amount on the order (account currency) |
| `original_total_order` | FLOAT | Total order amount in marketplace currency |
| `line_quantity` | INTEGER | Ordered quantity for this line |
| `line_amount` | FLOAT | Total line amount (unit price x quantity, account currency) |
| `line_tax` | FLOAT | Tax amount for this line (account currency) |
| `line_shipping` | FLOAT | Shipping fees for this line (account currency) |
| `line_discount` | FLOAT | Discount amount for this line (account currency) |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Lookback window**: Default lookback is **7 days**. Orders updated within the lookback window are re-synced to capture status changes (e.g. shipped, delivered, cancelled).
* **Historical data**: Up to **24 months** of history can be loaded on initial setup, or a custom date range can be defined.
* **Marketplace scope**: Each selected marketplace is synced independently. Add multiple marketplaces to consolidate all your order data in one dataset.
