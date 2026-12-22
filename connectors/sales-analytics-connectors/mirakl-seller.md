---
description: 'Follow our setup guide to connect Mirakl Seller to QUANTI:'
---

# Mirakl Seller

{% hint style="warning" %}
This connector is currently in **beta**.
{% endhint %}

<a href="https://dbdiagram.io/e/69d8d8550f7c9ef2c0c6d4ad/69d8d890808962968466e347" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Prerequisites

To connect Mirakl to QUANTI, you need:

* Access to a [Mirakl](https://www.mirakl.com)-powered marketplace as a seller
* Your marketplace instance URL (e.g. `https://your-instance.mirakl.net`)
* A seller API key generated from your Mirakl seller dashboard

***

## Setup instructions

{% stepper %}
{% step %}
#### Authorize your account

Enter your credentials:

* **Marketplace URL**: The base URL of your Mirakl marketplace instance
* **API Key**: Your seller API key

To retrieve your API key, log in to your Mirakl seller dashboard and navigate to **My Account > API Key**.
{% endstep %}

{% step %}
#### Select pre-built reports

Review the available pre-built reports and select the ones you want to activate.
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

This connector comes with 8 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

### Catalog Status

Catalog publication status of products from Mirakl Catalog Manager (MCM): LIVE / NOT_LIVE with error and warning details. Requires the MCM module to be enabled on the marketplace instance. Monitor publication status of catalog products on the marketplace: identify products that are not LIVE and analyze the underlying error or warning reasons.

Table: `catalog_status`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `provider_unique_identifier` (key) | STRING | Shop SKU of the product (unique identifier for the seller) |
| `status` | STRING | Publication status of the product on the marketplace (LIVE or NOT_LIVE) |
| `errors` | STRING | JSON array of errors blocking publication (acceptance errors, synchronization errors, integration errors) |
| `warnings` | STRING | JSON array of warnings raised during publication |

</details>

### Category

Marketplace catalog category hierarchy. Reference table for catalog categories: join with offer_history to analyze performance by product category.

Table: `category`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `code` (key) | STRING | Unique code of the catalog category |
| `label` | STRING | Display label of the category in the default marketplace language |
| `level` | INTEGER | Depth level in the hierarchy (1 = root category) |
| `parent_code` | STRING | Code of the parent category (null for root categories) |
| `label_translations` | STRING | JSON array of label translations per locale (locale, value) |

</details>

### Offer History

History of offer status, price, stock and inactivity reasons per product (including refused, pending, and inactive offers). Track offer lifecycle: monitor price changes, stock levels, activation status and inactivity reasons across marketplace channels.

Table: `offer_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `offer_id` (key) | INTEGER | Unique identifier of the offer on the marketplace |
| `last_updated_date` (key) | TIMESTAMP | Date of the last modification of the offer (used for incremental sync) |
| `shop_sku` | STRING | Seller's own SKU for this offer |
| `product_sku` | STRING | Marketplace product SKU |
| `product_title` | STRING | Title of the product as displayed on the marketplace |
| `category_code` | STRING | Marketplace catalog category code (foreign key to category table) |
| `category_label` | STRING | Label of the marketplace catalog category |
| `state_code` | STRING | Condition state of the product (new, used, refurbished, etc.) |
| `active` | BOOLEAN | Whether the offer is currently active on the marketplace |
| `favorite_rank` | INTEGER | Rank of this offer among competing offers for the same product |
| `currency_iso_code` | STRING | ISO 4217 currency code of the offer price |
| `min_quantity_alert` | INTEGER | Minimum quantity threshold that triggers a stock alert |
| `lead_time_to_ship` | INTEGER | Handling time in days before shipment for this specific offer |
| `channels` | STRING | JSON array of channel codes where the offer is published |
| `inactivity_reasons` | STRING | JSON array of reasons why the offer is inactive (PRODUCT_STATUS_REJECTED, PRODUCT_STATUS_PENDING, ZERO_QUANTITY, etc.) |
| `date_created` | TIMESTAMP | Date the offer was first created |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `price` | FLOAT | Current unit price of the offer (tax excluded or included depending on marketplace config) |
| `origin_price` | FLOAT | Original price before any discount |
| `discount_price` | FLOAT | Discounted price if applicable |
| `quantity` | INTEGER | Available stock quantity for this offer |

</details>

### Order

Orders with status, amounts and customer shipping information. Analyze order volumes, revenue, acceptance rates, fulfillment performance and customer geography across marketplace channels.

Table: `order`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `order_id` (key) | STRING | Unique identifier of the order |
| `last_updated_date` (key) | TIMESTAMP | Date and time of the last status change or update on the order |
| `commercial_id` | STRING | Commercial order identifier grouping all order lines from the same cart |
| `created_date` | TIMESTAMP | Date and time the order was created |
| `order_state` | STRING | Current order state (STAGING, WAITING_ACCEPTANCE, WAITING_DEBIT, SHIPPING, SHIPPED, TO_COLLECT, RECEIVED, CLOSED, REFUSED, CANCELED) |
| `acceptance_decision_date` | TIMESTAMP | Date the shop accepted or refused the order |
| `customer_debited_date` | TIMESTAMP | Date the customer was charged |
| `channel_code` | STRING | Sales channel code of the order |
| `channel_label` | STRING | Sales channel label of the order |
| `currency_iso_code` | STRING | ISO 4217 currency code of all amounts in this order |
| `payment_workflow` | STRING | Payment workflow (PAY_ON_ACCEPTANCE, PAY_ON_DELIVERY, PAY_ON_DUE_DATE, PAY_ON_SHIPMENT, NO_CUSTOMER_PAYMENT_CONFIRMATION) |
| `customer_id` | STRING | Marketplace identifier of the customer |
| `customer_shipping_country_iso_code` | STRING | ISO 3166-1 country code of the shipping address |
| `customer_shipping_city` | STRING | City of the shipping address |
| `customer_shipping_zip_code` | STRING | Zip code of the shipping address |
| `delivery_date_earliest` | TIMESTAMP | Earliest expected delivery date |
| `delivery_date_latest` | TIMESTAMP | Latest expected delivery date |
| `fulfillment_center_code` | STRING | Code of the fulfillment center handling the order |
| `has_incident` | BOOLEAN | Whether at least one order line has an open incident |
| `has_invoice` | BOOLEAN | Whether an invoice is available for this order |
| `has_customer_message` | BOOLEAN | Whether the customer has sent a message related to this order |
| `fully_refunded` | BOOLEAN | Whether the cumulated refund amounts cover all remaining active order lines |
| `customer_directly_pays_seller` | BOOLEAN | Whether the customer pays the seller directly or via the marketplace operator |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `total_price` | FLOAT | Total order amount excluding shipping (tax excluded) |
| `total_shipping_price` | FLOAT | Total shipping amount for the order (tax excluded) |
| `total_price_incl_tax` | FLOAT | Total order amount excluding shipping, taxes included |
| `total_shipping_price_incl_tax` | FLOAT | Total shipping amount, taxes included |

</details>

### Order Line

Order line details with product, pricing, shipping and fulfillment information. Analyze order details at product level: SKU performance, commission costs, shipping methods, cancellations and refunds.

Table: `order_line`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `order_line_id` (key) | STRING | Unique identifier of the order line |
| `order_id` (key) | STRING | Identifier of the parent order (foreign key to order) |
| `last_updated_date` (key) | TIMESTAMP | Last update date of the parent order (propagated from order.last_updated_date) |
| `offer_id` | INTEGER | Identifier of the offer (foreign key to offer_history) |
| `offer_sku` | STRING | Seller's own SKU for the offer (shop-side reference) |
| `product_sku` | STRING | Marketplace product SKU |
| `product_title` | STRING | Title of the product as displayed on the marketplace |
| `order_line_state` | STRING | Current state of the order line (STAGING, WAITING_ACCEPTANCE, WAITING_DEBIT, SHIPPING, SHIPPED, RECEIVED, CLOSED, REFUSED, CANCELED) |
| `shipping_type_code` | STRING | Code of the shipping method selected for this line |
| `shipping_type_label` | STRING | Label of the shipping method selected for this line |
| `carrier_code` | STRING | Code of the carrier handling the shipment |
| `carrier_name` | STRING | Name of the carrier handling the shipment |
| `carrier_tracking_number` | STRING | Carrier tracking number for this order line |
| `carrier_tracking_url` | STRING | Tracking URL to follow the shipment |
| `shipped_date` | TIMESTAMP | Date the order line was marked as shipped |
| `cancellations` | STRING | JSON array of all cancellations on this line (id, amount, shipping_amount, reason_code, created_date, quantity) |
| `refunds` | STRING | JSON array of all refunds on this line (id, amount, shipping_amount, reason_code, created_date, quantity) |
| `can_refund` | BOOLEAN | Whether the full amount of this line can still be refunded |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `quantity` | INTEGER | Quantity of products ordered on this line |
| `price` | FLOAT | Unit price of the product (tax excluded) |
| `shipping_price` | FLOAT | Shipping price for this line (tax excluded) |
| `total_price` | FLOAT | Total line price: price x quantity (tax excluded) |
| `total_price_incl_tax` | FLOAT | Total line price including taxes |
| `shipping_price_incl_tax` | FLOAT | Shipping price including taxes |
| `commission_fee` | FLOAT | Commission amount charged by the marketplace operator on this line |
| `commission_vat` | FLOAT | VAT amount on the commission |

</details>

### Product Import

Product import history with integration statistics and error counts. Monitor product catalog imports: success rates, transformation errors, integration rejections and synchronization issues.

Table: `product_import`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `import_id` (key) | INTEGER | Unique identifier of the product import |
| `import_status` (key) | STRING | Current status of the import (TRANSFORMATION_WAITING, TRANSFORMATION_RUNNING, TRANSFORMATION_FAILED, WAITING, RUNNING, SENT, COMPLETE, CANCELLED, FAILED) |
| `date_created` | TIMESTAMP | Date and time the import was created |
| `shop_id` | INTEGER | Identifier of the shop that submitted the import |
| `reason_status` | STRING | Message explaining the reason for the current import status |
| `has_error_report` | BOOLEAN | Whether an error report file is available for this import |
| `has_new_product_report` | BOOLEAN | Whether a new product report file is available for this import |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `transform_lines_read` | INTEGER | Total number of lines read during transformation |
| `transform_lines_in_success` | INTEGER | Number of lines successfully transformed |
| `transform_lines_in_error` | INTEGER | Number of lines in error during transformation |
| `transform_lines_with_warning` | INTEGER | Number of lines with warnings during transformation |
| `products_successfully_synchronized` | INTEGER | Number of products successfully synchronized on the operator system |
| `rejected_products` | INTEGER | Number of products rejected by the operator system |
| `invalid_products` | INTEGER | Number of products with invalid data |
| `products_with_synchronization_issues` | INTEGER | Number of products with synchronization issues |
| `products_with_wrong_identifiers` | INTEGER | Number of products with unrecognized identifiers |
| `products_reimported` | INTEGER | Number of products overwritten by a more recent import |
| `products_not_accepted_in_time` | INTEGER | Number of products not accepted by the operator within the required time |

</details>

### Shop History

History of shop settings, status and configuration. Track shop configuration changes over time: status updates, suspensions, legal information and shipping settings.

Table: `shop_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `shop_id` (key) | INTEGER | Unique identifier of the shop on the marketplace instance |
| `last_updated_date` (key) | TIMESTAMP | Date of the last modification of the shop settings |
| `shop_name` | STRING | Display name of the shop on the marketplace |
| `date_created` | TIMESTAMP | Date the shop was created on the marketplace |
| `currency_iso_code` | STRING | ISO 4217 currency code of the shop (e.g. EUR, USD) |
| `is_professional` | BOOLEAN | Whether the shop is registered as a professional seller |
| `suspension_reason` | STRING | Reason for shop suspension if applicable (MANUAL, PENDING_APPROVAL, INCOMPLETE_PROFILE, AUTOMATIC_SUSPENSION) |
| `closed_from` | TIMESTAMP | Start date of a scheduled shop closure |
| `closed_to` | TIMESTAMP | End date of a scheduled shop closure |
| `lead_time_to_ship` | INTEGER | Default handling time in days before shipment |
| `shipping_country` | STRING | ISO 3166-1 alpha-3 country code of the shop's shipping origin |
| `contact_email` | STRING | Contact email address of the shop |
| `contact_country` | STRING | ISO 3166-1 alpha-3 country code of the shop contact address |
| `channels` | STRING | JSON array of channel codes the shop is associated with |
| `company_registration_name` | STRING | Legal company name as registered (professional shops only) |
| `company_registration_number` | STRING | Company registration number (SIRET, VAT ID, etc.) |
| `vat_number` | STRING | VAT or GST number of the shop (professional shops only) |
| `billing_default_language` | STRING | Default language of the shop used for invoicing purposes |

</details>

### Shop Stats

Daily aggregated shop performance metrics (acceptance rate, refusal rate, incident rate, revenue). Monitor seller quality score and marketplace KPIs: acceptance rate, incidents, refunds, shipping delays and revenue trends by channel.

Table: `shop_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `collected_date` (key) | DATE | Date of the snapshot collection (YYYY-MM-DD) |
| `shop_id` (key) | INTEGER | Unique identifier of the shop |
| `channel_code` (key) | STRING | Sales channel code (null stored as __all__ for cross-channel stats) |
| `last_updated_date` | TIMESTAMP | Date and time when these statistics were last calculated by Mirakl |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `approval_rate` | FLOAT | Ratio of accepted order lines to total accepted and rejected order lines |
| `approval_delay` | INTEGER | Average time in seconds for the shop to accept or refuse an order |
| `auto_refused_rate` | FLOAT | Ratio of automatically rejected order lines to total order lines submitted for approval |
| `consecutive_refused_orders_count` | INTEGER | Number of consecutive orders refused by the shop (cross-channel only) |
| `orders_count` | INTEGER | Total count of debited orders |
| `cancelation_rate` | FLOAT | Ratio of accepted order lines with at least one cancellation to total accepted order lines |
| `incident_rate` | FLOAT | Ratio of order lines with at least one incident to total accepted order lines |
| `refund_rate` | FLOAT | Ratio of order lines with at least one refund to total accepted order lines |
| `return_rate` | FLOAT | Ratio of order lines with at least one return to total returnable order lines |
| `late_shipment_rate` | FLOAT | Ratio of orders shipped after the shipping deadline to total orders |
| `valid_tracking_rate` | FLOAT | Ratio of orders with a valid carrier tracking number to total shipped orders |
| `shipping_delay` | INTEGER | Average time in seconds between order acceptance and actual shipment |
| `order_messages_response_delay` | INTEGER | Average time in seconds to respond to a customer order-related message |
| `grade` | FLOAT | Average customer evaluation grade (0 to 5) |
| `evaluations_count` | INTEGER | Total number of customer evaluations received |
| `total_revenue` | FLOAT | Total accepted order revenue including taxes |
| `average_cart` | FLOAT | Average order value (tax included) divided by total accepted orders |
| `average_cart_with_shipping` | FLOAT | Average order value including shipping (tax included) |
| `offers_count` | INTEGER | Total count of active offers (cross-channel only) |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Lookback window**: Default lookback is **7 days**. Orders and offers are re-synced over the lookback window to capture status updates (e.g. an order accepted or shipped after the initial sync).
* **Differential sync for offers**: The `offer_history` table uses a differential sync mode — only offers modified since the last sync are fetched.
* **catalog\_status requires MCM**: The `catalog_status` table is only available if the Mirakl Catalog Manager (MCM) module is enabled on your marketplace instance.
* **Beta status**: This connector is in beta — some features or report fields may evolve.
