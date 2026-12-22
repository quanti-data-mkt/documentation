# Prestashop par API

<a href="https://dbdiagram.io/e/69a05484a3f0aa31e131c8fc/69a054e9a3f0aa31e131d5fd" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Prerequisites

Before connecting PrestaShop to QUANTI, ensure you have:

* **PrestaShop Webservice Access**: The Webservice API must be enabled in your PrestaShop back-office (**Advanced Parameters > Webservice**)
* **API Key**: A Webservice API key with read permissions on the required resources
* **PrestaShop Version**: PrestaShop 1.7+ recommended for full compatibility
* **Store URL**: The base URL of your PrestaShop store (e.g. `https://yourstore.com`)

***

## Setup Instructions

{% stepper %}
{% step %}
#### Authorize PrestaShop Connection

* Click on **Connect to PrestaShop**
* Enter your store URL (e.g. `https://yourstore.com`)
* Enter your Webservice API key
* Click **Connect** to validate the connection
{% endstep %}

{% step %}
#### Select Prebuilt reports

* Review the available Prebuilt reports (see section below for details)
* All tables are selected by default — you can deselect tables you don't need
* Recommended: Keep all tables enabled for complete e-commerce analytics
* Click **Next**
{% endstep %}

{% step %}
#### **Finish setup**

* Define a sync period and a lookback window — Click save
* For the first sync, you have the following options:
  * Activate auto-sync for recurring syncs based on your sync settings by clicking the switch button
  * Launch a historical data recovery by choosing your desired dates in the historical data tab
  * Launch a manual sync immediately by clicking the Sync now button
* Wait for the sync to complete. Then navigate to your data warehouse to verify that tables are populated
* Check the connector dashboard for sync status and any potential errors
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 13 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Addresses

Addresses from PrestaShop (addresses API resource). Address dimension table: postal address, geo (country/state/city/postcode) and phone numbers, linked to customers via id_customer.

Table: `address`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id_address` (key) | INTEGER | Unique address identifier |
| `id_customer` | INTEGER | Customer this address belongs to |
| `id_country` | INTEGER | Country ID |
| `id_state` | INTEGER | State/region ID |
| `alias` | STRING | Address alias/label (e.g. Home, Work) |
| `company` | STRING | Company name |
| `lastname` | STRING | Recipient last name |
| `firstname` | STRING | Recipient first name |
| `address1` | STRING | Address line 1 |
| `address2` | STRING | Address line 2 |
| `postcode` | STRING | Postal/ZIP code |
| `city` | STRING | City |
| `phone` | STRING | Landline phone number |
| `phone_mobile` | STRING | Mobile phone number |
| `date_add` | TIMESTAMP | Address creation date |
| `date_upd` | TIMESTAMP | Address last update date |

</details>

### Carriers

Carriers from PrestaShop (carriers API resource). Carrier dimension table: shipping providers, delivery methods, costs.

Table: `carrier`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id_carrier` (key) | INTEGER | Unique carrier identifier |
| `id_reference` | INTEGER | Reference carrier ID (stays the same across carrier updates) |
| `name` | STRING | Carrier name |
| `delay` | STRING | Delivery delay description (translated) |
| `active` | INTEGER | Whether the carrier is active (1=yes, 0=no) |
| `deleted` | INTEGER | Whether the carrier is soft-deleted (1=deleted, 0=active) |
| `is_free` | INTEGER | Whether shipping is free with this carrier (1=free, 0=paid) |
| `shipping_handling` | INTEGER | Whether handling charges apply (1=yes, 0=no) |
| `shipping_method` | INTEGER | Shipping calculation method (0=default, 1=by weight, 2=by price) |
| `position` | INTEGER | Display position |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `max_weight` | FLOAT | Maximum weight this carrier can handle |

</details>

### Cart Rules

Cart rules (discounts/coupons) from PrestaShop (cart_rules API resource). Cart rule dimension table: discount codes, promotions, free shipping rules.

Table: `cart_rule`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id_cart_rule` (key) | INTEGER | Unique cart rule identifier |
| `name` | STRING | Cart rule name (translated) |
| `code` | STRING | Coupon code (empty = automatic rule) |
| `reduction_tax` | INTEGER | Whether reduction amount includes tax (1=yes, 0=no) |
| `free_shipping` | INTEGER | Whether this rule provides free shipping (1=yes, 0=no) |
| `active` | INTEGER | Whether the rule is active (1=yes, 0=no) |
| `date_from` | TIMESTAMP | Rule validity start date |
| `date_to` | TIMESTAMP | Rule validity end date |
| `date_add` | TIMESTAMP | Rule creation date |
| `date_upd` | TIMESTAMP | Rule last update date |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `reduction_percent` | FLOAT | Percentage discount |
| `reduction_amount` | FLOAT | Fixed discount amount |
| `quantity` | INTEGER | Total number of times the rule can be used |
| `quantity_per_user` | INTEGER | Number of times a single customer can use the rule |
| `minimum_amount` | FLOAT | Minimum cart amount to activate the rule |

</details>

### Categories

Categories from PrestaShop (categories API resource). Category dimension table: hierarchical product classification with parent-child relationships.

Table: `category`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id_category` (key) | INTEGER | Unique category identifier |
| `id_parent` | INTEGER | Parent category ID |
| `name` | STRING | Category name (translated) |
| `description` | STRING | Category description (translated) |
| `level_depth` | INTEGER | Depth level in the category tree |
| `active` | INTEGER | Whether the category is active (1=yes, 0=no) |
| `position` | INTEGER | Display position within parent category |
| `date_add` | TIMESTAMP | Category creation date |
| `date_upd` | TIMESTAMP | Category last update date |

</details>

### Currencies

Daily snapshot of shop currencies from PrestaShop (currencies API resource). Lookup table id_currency -> iso_code/name and daily history of the exchange rate configured in the shop. Join with order.id_currency; to convert an order's amounts, use order.conversion_rate (frozen at the order date), not currency.conversion_rate. Append table (no _quanti_date column on this connector's dimensions): deduplicate on read on (id_currency, snapshot_date), keeping the row with the most recent _quanti_loaded_at.

Table: `currency`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id_currency` (key) | INTEGER | PrestaShop currency identifier (join key with order.id_currency) |
| `iso_code` | STRING | Code ISO 4217 (EUR, SEK, NOK…) |
| `numeric_iso_code` | STRING | Numeric ISO code (752 = SEK…) |
| `name` | STRING | Currency name (multilingual since PS 1.7.6, first language via flattenLanguageFields) |
| `active` | INTEGER | Whether the currency is active (1/0) |
| `deleted` | INTEGER | Deleted currency (soft delete) — kept for historical orders |
| `snapshot_date` (key) | DATE | Actual collection date (injected by the proc, never the requested run date) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `conversion_rate` | FLOAT | Rate configured in the shop on the collection date. To convert an order, use order.conversion_rate (frozen at the order date), not this field (tracks changes to the configured rate) |

</details>

### Customers

Customers from PrestaShop (customers API resource). Customer dimension table: demographics, registration info, newsletter subscription, guest vs registered.

Table: `customer`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id_customer` (key) | INTEGER | Unique customer identifier |
| `firstname` | STRING | Customer first name |
| `lastname` | STRING | Customer last name |
| `email` | STRING | Customer email address |
| `id_gender` | INTEGER | Gender ID (1=Male, 2=Female) |
| `birthday` | DATE | Customer birthday |
| `newsletter` | INTEGER | Newsletter subscription (1=subscribed, 0=not) |
| `optin` | INTEGER | Marketing opt-in (1=opted in, 0=not) |
| `active` | INTEGER | Whether the account is active (1=yes, 0=no) |
| `is_guest` | INTEGER | Whether this is a guest account (1=guest, 0=registered) |
| `id_default_group` | INTEGER | Default customer group ID |
| `date_add` | TIMESTAMP | Customer registration date |
| `date_upd` | TIMESTAMP | Customer last update date |

</details>

### Product Variants

Product variants/combinations from PrestaShop (combinations API resource). Product variant dimension table: variant-level pricing, references, weight impacts.

Table: `product_variant`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id_product_attribute` (key) | INTEGER | Unique variant identifier |
| `id_product` | INTEGER | Parent product ID |
| `reference` | STRING | Variant SKU/reference |
| `ean13` | STRING | Variant EAN13 barcode |
| `upc` | STRING | Variant UPC barcode |
| `default_on` | INTEGER | Whether this is the default variant (1=default, NULL=not) |
| `available_date` | DATE | Date when the variant becomes available |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `price` | FLOAT | Price impact (added to base product price) |
| `wholesale_price` | FLOAT | Variant wholesale/cost price |
| `weight` | FLOAT | Weight impact (added to base product weight) |
| `minimal_quantity` | INTEGER | Minimum order quantity for this variant |

</details>

### Products

Products from PrestaShop (products API resource). Product catalog dimension table: names, prices, references, categories, manufacturers.

Table: `product`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id_product` (key) | INTEGER | Unique product identifier |
| `name` | STRING | Product name (translated) |
| `reference` | STRING | Product SKU/reference |
| `ean13` | STRING | EAN13 barcode |
| `upc` | STRING | UPC barcode |
| `id_category_default` | INTEGER | Default category ID |
| `id_manufacturer` | INTEGER | Manufacturer/brand ID |
| `id_supplier` | INTEGER | Supplier ID |
| `active` | INTEGER | Whether the product is active (1=yes, 0=no) |
| `condition` | STRING | Product condition (new, used, refurbished) |
| `date_add` | TIMESTAMP | Product creation date |
| `date_upd` | TIMESTAMP | Product last update date |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `price` | FLOAT | Base price (tax excluded) |
| `wholesale_price` | FLOAT | Wholesale/cost price |
| `weight` | FLOAT | Product weight |
| `quantity` | INTEGER | Stock quantity (deprecated in 1.7+, use stock_availables) |

</details>

### Specific Prices

Specific prices (product-level promotions, crossed-out prices, customer-specific prices) from PrestaShop (specific_prices API resource). Product-level promotions: crossed-out prices, customer-specific prices, quantity discounts. Join with product table on id_product.

Table: `specific_price`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id_specific_price` (key) | INTEGER | Unique specific price identifier |
| `id_product` | INTEGER | Product ID |
| `id_product_attribute` | INTEGER | Product variant ID (0 = all variants) |
| `id_customer` | INTEGER | Customer ID (0 = all customers, public promo) |
| `id_group` | INTEGER | Customer group ID (0 = all groups) |
| `id_cart` | INTEGER | Cart ID (0 = not cart-specific) |
| `id_specific_price_rule` | INTEGER | Specific price rule ID (0 = manually set) |
| `from_quantity` | INTEGER | Minimum quantity to trigger the specific price |
| `reduction_tax` | INTEGER | Whether reduction includes tax (1=yes, 0=no) |
| `reduction_type` | STRING | Type of reduction: 'amount' or 'percentage' |
| `from` | TIMESTAMP | Promotion start date |
| `to` | TIMESTAMP | Promotion end date |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `price` | FLOAT | Fixed price override (-1 = keep catalog price and apply reduction) |
| `reduction` | FLOAT | Reduction value (amount or percentage depending on reduction_type) |

</details>

## Fact tables

### Order Cart Rules

Cart rules applied to orders from PrestaShop (order_cart_rules API resource). Track which cart rules (discounts/coupons) were applied to each order, with discount values.

Table: `order_cart_rule`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id_order_cart_rule` (key) | INTEGER | Unique identifier for the order-cart rule association |
| `id_order` | INTEGER | Order ID |
| `id_cart_rule` | INTEGER | Cart rule ID applied |
| `name` | STRING | Cart rule name at time of order |
| `free_shipping` | INTEGER | Whether this rule provided free shipping for the order (1=yes, 0=no) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `value` | FLOAT | Discount value (tax included) |
| `value_tax_excl` | FLOAT | Discount value (tax excluded) |

</details>

### Order Lines

Order line items from PrestaShop (order_details API resource). Analyze order details at the line item level: product sales, quantities, prices, discounts.

Table: `order_line`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id_order_detail` (key) | INTEGER | Unique order line identifier |
| `id_order` | INTEGER | Parent order ID |
| `product_id` | INTEGER | Product ID |
| `product_attribute_id` | INTEGER | Product variant (attribute combination) ID |
| `product_name` | STRING | Product name at time of order |
| `product_reference` | STRING | Product SKU/reference |
| `product_ean13` | STRING | Product EAN13 barcode |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `product_quantity` | INTEGER | Quantity ordered |
| `product_quantity_refunded` | INTEGER | Quantity refunded |
| `product_quantity_return` | INTEGER | Quantity returned |
| `product_price` | FLOAT | Unit price (tax excluded) |
| `unit_price_tax_incl` | FLOAT | Unit price (tax included) |
| `unit_price_tax_excl` | FLOAT | Unit price (tax excluded) |
| `total_price_tax_incl` | FLOAT | Total line price (tax included) |
| `total_price_tax_excl` | FLOAT | Total line price (tax excluded) |
| `reduction_percent` | FLOAT | Discount percentage applied |
| `reduction_amount_tax_incl` | FLOAT | Discount amount (tax included) |
| `reduction_amount_tax_excl` | FLOAT | Discount amount (tax excluded) |

</details>

### Orders

Orders from PrestaShop (orders API resource). Analyze orders: revenue, payment methods, discounts, shipping costs. Track order trends over time.

Table: `order`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id_order` (key) | INTEGER | Unique order identifier |
| `reference` | STRING | Order reference code |
| `id_customer` | INTEGER | Customer ID who placed the order |
| `id_currency` | INTEGER | Currency ID used for the order |
| `current_state` | INTEGER | Current order state ID |
| `payment` | STRING | Payment method used |
| `id_carrier` | INTEGER | Carrier ID used for shipping |
| `id_cart` | INTEGER | Cart ID associated with the order |
| `valid` | INTEGER | Whether the order is valid (1=yes, 0=no) |
| `date_add` (key) | TIMESTAMP | Order creation date |
| `date_upd` | TIMESTAMP | Order last update date |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `conversion_rate` | FLOAT | Conversion rate between the order currency and the shop's default currency, frozen at the order date. Calculation: default_currency_amount = amount / conversion_rate |
| `total_discounts` | FLOAT | Total discount amount (tax included) |
| `total_discounts_tax_excl` | FLOAT | Total discount amount (tax excluded) |
| `total_paid` | FLOAT | Total amount paid (tax included) |
| `total_paid_tax_excl` | FLOAT | Total amount paid (tax excluded) |
| `total_paid_real` | FLOAT | Total amount actually paid |
| `total_products` | FLOAT | Total products amount (tax excluded) |
| `total_products_wt` | FLOAT | Total products amount (tax included) |
| `total_shipping` | FLOAT | Total shipping cost (tax included) |
| `total_shipping_tax_excl` | FLOAT | Total shipping cost (tax excluded) |
| `total_wrapping` | FLOAT | Total gift wrapping cost (tax included) |

</details>

### Transactions

Payment transactions from PrestaShop (order_payments API resource). Analyze payment transactions: amounts, payment methods, conversion rates.

Table: `transaction`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id_order_payment` (key) | INTEGER | Unique payment transaction identifier |
| `order_reference` | STRING | Order reference linked to this payment |
| `payment_method` | STRING | Payment method name |
| `transaction_id` | STRING | External transaction ID from payment gateway |
| `id_currency` | INTEGER | Currency ID of the payment |
| `date_add` (key) | TIMESTAMP | Payment date |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `amount` | FLOAT | Payment amount |
| `conversion_rate` | FLOAT | Currency conversion rate at time of payment. Unreliable: payment modules often record the order_payment without a currency, so PrestaShop defaults this to 1 even for non-default-currency orders. Use order.conversion_rate for conversion. |

</details>

<!-- End of the pre-built reports -->
