---
description: Follow our setup guide to connect Shopify to QUANTI.
---

# Shopify

{% hint style="info" %}
Shopify is an all-in-one e-commerce platform powering millions of stores worldwide. The QUANTI: Shopify connector ingests your orders, products, inventory, transactions, refunds, and returns into BigQuery — giving you a comprehensive analytical view of your store performance.
{% endhint %}

***

## Prerequisites

* A Shopify store (any plan)
* Admin access to install apps from the Shopify App Store

***

## Authentication

The Shopify connector uses **OAuth2** authentication via the [Shopify App Store](https://apps.shopify.com/quanti?locale=fr). No manual API token or custom app creation is required — the authorization flow is fully handled when you install the QUANTI: app.

***

## Setup Instructions

{% stepper %}
{% step %}
**Connect your Shopify store**

Click **Continue with Shopify** to open the QUANTI: app listing on the Shopify App Store. Install the app and approve the requested permissions. Once authorized, you will be redirected back to QUANTI: automatically.
{% endstep %}
{% step %}
**Select your reports**

Choose which data tables to synchronize. You can enable or disable individual reports at any time after setup.
{% endstep %}
{% endstepper %}

***

## Data Model

```mermaid
erDiagram
    shop {
        STRING   id PK "quantiId"
        STRING   name
        STRING   domain
        STRING   myshopify_domain
        STRING   currency
        STRING   country_code
        STRING   iana_timezone
        DATETIME created_at
    }
    product {
        STRING   id PK "quantiId"
        STRING   title
        STRING   vendor
        STRING   product_type
        STRING   status
        DATETIME created_at
        DATETIME published_at
    }
    product_variant {
        STRING  id PK "quantiId"
        STRING  product_id FK
        STRING  inventory_item_id FK
        STRING  sku
        DECIMAL price
        DECIMAL compare_at_price
        INTEGER inventory_quantity
    }
    inventory_items {
        STRING   id PK "quantiId"
        STRING   sku
        DECIMAL  cost
        STRING   country_code_of_origin
        BOOLEAN  tracked
        DATETIME created_at
    }
    locations {
        STRING   id PK "quantiId"
        STRING   name
        STRING   city
        STRING   country
        BOOLEAN  active
        DATETIME created_at
    }
    daily_inventory_snapshot {
        DATE    snapshot_date PK
        STRING  inventory_item_id PK
        STRING  location_id PK
        INTEGER available
        INTEGER on_hand
        INTEGER committed
        INTEGER reserved
        INTEGER incoming
    }
    order {
        STRING   id PK "quantiId"
        INTEGER  order_number
        STRING   financial_status
        STRING   fulfillment_status
        DECIMAL  total_price
        DECIMAL  subtotal_price
        DECIMAL  total_discounts
        STRING   currency
        STRING   source_name
        STRING   utm_source
        STRING   utm_campaign
        DATETIME created_at
    }
    order_line {
        STRING  id PK
        STRING  order_id FK
        STRING  product_id FK
        STRING  sku
        INTEGER quantity
        DECIMAL price
        DECIMAL total_discount
    }
    transaction {
        STRING   id PK "quantiId"
        STRING   order_id FK
        DECIMAL  amount
        STRING   currency
        STRING   gateway
        STRING   kind
        STRING   status
        DATETIME created_at
    }
    refund {
        STRING   id PK "quantiId"
        STRING   order_id FK
        BOOLEAN  restock
        DATETIME created_at
        DATETIME processed_at
    }
    refund_line {
        STRING  id PK "quantiId"
        STRING  refund_id FK
        STRING  line_item_id FK
        INTEGER quantity
        DECIMAL subtotal
        DECIMAL total_tax
    }
    return {
        STRING   id PK "quantiId"
        STRING   order_id FK
        STRING   status
        INTEGER  total_quantity
        DATETIME created_at
    }
    return_line_item {
        STRING  id PK "quantiId"
        STRING  return_reason
        INTEGER quantity
        INTEGER refundable_quantity
        INTEGER refunded_quantity
    }

    product              ||--o{ product_variant           : "id = product_id"
    product_variant      ||--||  inventory_items          : "inventory_item_id = id"
    inventory_items      ||--o{ daily_inventory_snapshot  : "id = inventory_item_id"
    locations            ||--o{ daily_inventory_snapshot  : "id = location_id"
    order                ||--o{ order_line                : "id = order_id"
    order                ||--o{ transaction               : "id = order_id"
    order                ||--o{ refund                    : "id = order_id"
    order                ||--o{ return                    : "id = order_id"
    refund               ||--o{ refund_line               : "id = refund_id"
    order_line           ||--o{ refund_line               : "id = line_item_id"
```

<a href="https://dbdiagram.io/e/694439cfe4bb1dd3a9971e40/69443a24e4bb1dd3a99726ad" class="button primary" data-icon="table-tree">Open in dbdiagram</a>

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 14 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Inventory Items

Physical inventory items with SKU and cost details. Reference table for physical inventory items enabling cost analysis, margin calculation, and customs compliance tracking.

Table: `inventory_items`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Globally unique identifier in GID format for the inventory item |
| `sku` | STRING | Stock Keeping Unit identifier defined by merchant |
| `cost` | FLOAT | Unit cost of the item in shop currency |
| `country_code_of_origin` | STRING | ISO 3166-1 alpha-2 country code where item originates |
| `province_code_of_origin` | STRING | Province or state code where item originates |
| `harmonized_system_code` | STRING | HS code for international customs classification |
| `tracked` | BOOLEAN | Whether inventory levels are tracked for this item |
| `requires_shipping` | BOOLEAN | Whether item requires physical shipping |
| `created_at` | DATETIME | Item creation timestamp in ISO 8601 format |
| `updated_at` | DATETIME | Last modification timestamp in ISO 8601 format |

</details>

### Locations

Physical warehouse and store locations for inventory management. Reference table for warehouse and store locations enabling geographic inventory analysis and fulfillment routing optimization.

Table: `locations`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Globally unique identifier in GID format for the location |
| `name` | STRING | Location display name assigned by merchant |
| `address1` | STRING | First line of location postal address |
| `address2` | STRING | Second line of postal address |
| `city` | STRING | City where location is situated |
| `province` | STRING | State, province or region of location |
| `country` | STRING | Country where location operates |
| `zip` | STRING | Postal code of location |
| `phone` | STRING | Contact phone number for location |
| `active` | BOOLEAN | Whether location is currently active for fulfillment |
| `created_at` | DATETIME | Location creation timestamp in ISO 8601 format |

</details>

### Market Catalog Price

Per-market catalog prices from Shopify Markets (MarketCatalog + PriceList), one row per catalog x market x country x variant. Requires the read_markets scope (in addition to read_products) to resolve the countries covered by each market. Reference table for per-market, per-country catalog pricing, enabling country-level price comparisons alongside product_variant's default shop-currency price.

Table: `market_catalog_price`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `catalog_id` (key) | STRING | Globally unique identifier in GID format for the market catalog |
| `catalog_title` | STRING | Display name of the market catalog |
| `catalog_status` | STRING | Catalog state (ACTIVE, DRAFT, ARCHIVED) |
| `market_id` (key) | STRING | Globally unique identifier in GID format for the market associated with this catalog |
| `market_name` | STRING | Internal name of the market (not shown to customers) |
| `country_code` (key) | STRING | ISO 3166-1 country code covered by the market, resolved via Market.conditions.regionsCondition.regions. Empty when the market has no region-based condition. |
| `price_list_id` | STRING | Globally unique identifier in GID format for the price list backing this catalog |
| `currency` | STRING | Currency of the price list (ISO 4217) |
| `price_adjustment_type` | STRING | Type of relative price adjustment applied by the price list (e.g. PERCENTAGE_INCREASE, PERCENTAGE_DECREASE, FIXED_AMOUNT, FIXED_PRICE), empty for price lists without a relative adjustment |
| `price_adjustment_value` | FLOAT | Magnitude of the relative price adjustment |
| `variant_id` (key) | STRING | Globally unique identifier in GID format for the product variant |
| `origin_type` | STRING | Whether the price is FIXED (set directly on the price list) or RELATIVE (computed from the price list's adjustment) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `price` | FLOAT | Variant price on this market catalog, in the price list's currency |
| `compare_at_price` | FLOAT | Compare-at price of the variant on this market catalog |

</details>

### Product

Product catalog with descriptions, categories, and merchandising attributes. Reference table for product catalog enabling sales enrichment with product details and custom metafields.

Table: `product`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Globally unique identifier in GID format for the product |
| `title` | STRING | Product name displayed to customers |
| `handle` | STRING | URL-friendly unique identifier used in product URLs |
| `vendor` | STRING | Brand or manufacturer name |
| `product_type` | STRING | Custom product categorization |
| `status` | STRING | Product status: ACTIVE, ARCHIVED, DRAFT |
| `created_at` | DATETIME | Product creation date in ISO 8601 format |
| `updated_at` | DATETIME | Last product modification date in ISO 8601 format |
| `published_at` | DATETIME | Date when product was published to the storefront |
| `description` | STRING | Plain text product description |
| `tags` | STRING | Comma-separated list of product tags |
| `metafields` | STRING | JSON array of product metafields, each entry shaped as {"namespace": ..., "key": ..., "value": ..., "type": ...}. For complex types, value is itself a JSON-encoded string. Capped at the first 250 metafields per product (Shopify API limit per page). |

</details>

### Product Variant

Product variants with SKU, pricing, inventory, and option configurations. Reference table for product variants enabling SKU-based analyses and pricing comparisons.

Table: `product_variant`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Globally unique identifier in GID format for the variant |
| `title` | STRING | Display name combining product and variant options |
| `sku` | STRING | Stock Keeping Unit identifier |
| `inventory_quantity` | INT | Total available quantity across all locations |
| `product_id` (key) | STRING | Parent product identifier in GID format |
| `inventory_item_id` (key) | STRING | Inventory item identifier in GID format |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `price` | FLOAT | Current selling price in shop currency |
| `compare_at_price` | FLOAT | Original price before discount |
| `unit_price` | FLOAT | Unit price for products sold by weight or volume |

</details>

### Return Line Item

Return line items with customer notes and return reasons. Reference table for individual returned items with reasons, notes, and workflow quantities.

Table: `return_line_item`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Globally unique identifier in GID format for the return line item |
| `customer_note` | STRING | Customer's explanation for returning the item. Maximum 300 characters |
| `quantity` | INT | Total quantity of the item being returned |
| `refundable_quantity` | INT | Quantity eligible for refund processing |
| `refunded_quantity` | INT | Quantity already refunded to the customer |
| `return_reason` | STRING | Standardized reason code from ReturnReason enum |
| `return_reason_note` | STRING | Additional details about return reason. Maximum 255 characters |
| `processable_quantity` | INT | Quantity that can be processed for return |
| `processed_quantity` | INT | Quantity already processed in the return workflow |
| `unprocessed_quantity` | INT | Quantity not yet processed in the return workflow |

</details>

### Shop

Configuration table containing general information about the Shopify store. Contextualize e-commerce analyses by segmenting by merchant characteristics. Enables identification of active vs development stores, internationalization strategy analysis, and data filtering by tax jurisdiction.

Table: `shop`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Unique numeric identifier automatically assigned by Shopify to each store. |
| `name` (key) | STRING | Commercial name of the store defined by the merchant. |
| `email` (key) | STRING | Email address of the store owner used by Shopify for administrative communications. |
| `customer_email` (key) | STRING | Public contact email displayed to customers for customer service. |
| `domain` (key) | STRING | Custom primary domain of the store. |
| `myshopify_domain` (key) | STRING | Permanent domain assigned by Shopify in the format name.myshopify.com. |
| `address1` (key) | STRING | First line of the company headquarters postal address. |
| `address2` (key) | STRING | Address complement. |
| `city` (key) | STRING | City of the store headquarters. |
| `province` (key) | STRING | Region, state or province of the headquarters. |
| `province_code` (key) | STRING | 2-letter ISO code of the region/province. |
| `zip` (key) | STRING | Postal code of the company headquarters. |
| `country` (key) | STRING | Country of establishment. |
| `country_code` (key) | STRING | ISO 3166-1 alpha-2 country code. |
| `country_name` (key) | STRING | Country name in readable and normalized format. |
| `latitude` (key) | FLOAT | GPS latitude coordinate. |
| `longitude` (key) | FLOAT | GPS longitude coordinate. |
| `iana_timezone` (key) | STRING | Timezone in IANA format. |
| `currency` (key) | STRING | Primary currency of the store in ISO 4217 format. |
| `enabled_presentment_currencies` (key) | STRING | List of currencies enabled for display to customers. |
| `money_format` (key) | STRING | Price formatting template without currency code. |
| `money_with_currency_format` (key) | STRING | Formatting template including currency code. |
| `money_in_emails_format` (key) | STRING | Monetary format used in transactional emails. |
| `money_with_currency_in_emails_format` (key) | STRING | Complete monetary format for emails. |
| `checkout_api_supported` (key) | BOOLEAN | Boolean indicating whether the store supports the Checkout API for direct payments. |
| `eligible_for_payments` (key) | BOOLEAN | Boolean indicating whether the store can receive payments. |
| `has_discounts` (key) | BOOLEAN | Boolean indicating the presence of active discounts. |
| `has_gift_cards` (key) | BOOLEAN | Boolean indicating gift card activation. |
| `has_storefront` (key) | BOOLEAN | Boolean indicating the existence of an online storefront. |
| `password_enabled` (key) | BOOLEAN | Boolean indicating a password-protected store. |
| `county_taxes` (key) | BOOLEAN | Boolean indicating application of county taxes. |
| `auto_configure_tax_inclusivity` (key) | BOOLEAN | Automatic tax inclusion parameter based on customer location. |
| `created_at` (key) | DATETIME | Store creation date and time in ISO 8601 format. |
| `updated_at` | DATETIME | Last modification date and time of settings. |
| `google_apps_domain` (key) | STRING | Associated Google Workspace domain for authentication. |
| `google_apps_login_enabled` (key) | BOOLEAN | Boolean enabling Google Apps login. |
| `force_ssl` (key) | BOOLEAN | Boolean forcing HTTPS. |
| `finances` (key) | BOOLEAN | Boolean indicating access to financial data. |

</details>

## Fact tables

### Daily Inventory Snapshot

Daily inventory snapshots with stock levels across multiple states. Historical fact table tracking daily inventory levels across multiple states for stock evolution analysis, stockout detection, and replenishment planning.

Table: `daily_inventory_snapshot`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `snapshot_date` (key) | DATE | Date of the inventory snapshot |
| `inventory_item_id` (key) | STRING | Inventory item identifier in GID format |
| `location_id` (key) | STRING | Location identifier in GID format |
| `updated_at` | DATETIME | Last update timestamp from Shopify in ISO 8601 format |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `available` | INT | Quantity available for sale |
| `on_hand` | INT | Total physical stock quantity |
| `committed` | INT | Quantity committed to pending orders |
| `reserved` | INT | Quantity reserved in shopping carts and draft orders |
| `incoming` | INT | Quantity in transit from suppliers |
| `damaged` | INT | Quantity marked as damaged |
| `quality_control` | INT | Quantity undergoing quality inspection |
| `safety_stock` | INT | Minimum stock level threshold |

</details>

### Order

Central transactional table capturing the complete order lifecycle. Analyze revenue and average order value (AOV), measure marketing attribution by channel and campaign, track operational KPIs, calculate customer CLV, evaluate promotion ROI, and identify cancellation causes.

Table: `order`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Unique auto-generated identifier assigned by Shopify to each order. |
| `order_number` | INTEGER | Customer-facing calculated number. |
| `name` | STRING | Readable order reference. |
| `email` | STRING | Email address entered by the customer for the order (personal data). |
| `created_at` | DATETIME | Order creation date and time in ISO 8601 format. |
| `updated_at` | DATETIME | Last order modification date and time. |
| `processed_at` | DATETIME | Effective payment processing date and time. |
| `closed_at` | DATETIME | Order closure date and time. |
| `cancelled_at` | DATETIME | Order cancellation date and time in ISO 8601 format. |
| `cancel_reason` | STRING | Cancellation reason: customer, fraud, inventory, declined, or other. |
| `financial_status` | STRING | Payment status: pending, authorized, partially_paid, paid, partially_refunded, refunded, or voided. |
| `fulfillment_status` | STRING | Shipping status: null (not processed), partial, fulfilled, or restocked. |
| `tax_included` | BOOLEAN | Indicates whether taxes are included in the order prices. |
| `currency` | STRING | Store currency in ISO 4217 code. |
| `presentment_currency` | STRING | Currency displayed to customer at purchase in ISO 4217 code. |
| `source_name` | STRING | Order origin channel: web, pos, iphone, android, or app identifier. |
| `gateway` | STRING | The names of the payment gateways used for the order (paymentGatewayNames), e.g. Shopify Payments or Cash on Delivery. |
| `test` | BOOLEAN | Whether the order is a test order, created with the Bogus Gateway or a payment provider in test mode. |
| `confirmed` | BOOLEAN | Whether inventory has been reserved for the order's line items. |
| `buyer_accepts_marketing` | BOOLEAN | Boolean indicating whether customer accepted marketing communications. |
| `referring_site` | STRING | Full URL of external site that referred the customer to the store. |
| `landing_site` | STRING | Entry page URL path with UTM parameters. |
| `note` | STRING | Free text entered by customer or merchant about the order. |
| `tags` | STRING | Comma-separated tags assigned to the order. |
| `customer_id` | STRING | The ID of the customer who placed the order. Null for orders without customer authentication, such as guest checkouts. |
| `utm_source` | STRING | Traffic source from UTM parameters (e.g. google, facebook, newsletter). |
| `utm_medium` | STRING | Marketing medium from UTM parameters (e.g. cpc, email, social). |
| `utm_campaign` | STRING | Campaign name from UTM parameters. |
| `utm_content` | STRING | Content identifier from UTM parameters for A/B testing. |
| `utm_term` | STRING | Paid search keyword from UTM parameters. |
| `billing_address_city` | STRING | City of the order's billing address. |
| `billing_address_country` | STRING | Country name of the order's billing address. |
| `billing_address_country_code` | STRING | ISO 3166-1 alpha-2 country code of the order's billing address. |
| `shipping_address_city` | STRING | City of the order's shipping address. |
| `shipping_address_country` | STRING | Country name of the order's shipping address. |
| `shipping_address_country_code` | STRING | ISO 3166-1 alpha-2 country code of the order's shipping address. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `total_shipping` | FLOAT | The total shipping costs returned to the customer, in shop and presentment currencies. This includes fees and any related discounts that were refunded. |
| `total_price` | FLOAT | Original total order amount. |
| `subtotal_price` | FLOAT | Original product subtotal before discounts, excluding taxes and shipping. |
| `total_tax` | FLOAT | Original total tax amount on the order. |
| `total_discounts` | FLOAT | Original total discount amount applied at checkout. |
| `total_line_items_price` | FLOAT | Sum of unit prices of all lines before discounts. |

</details>

### Order Line

Transactional table detailing each product/variant purchased in an order. Analyze product performance, measure promotional campaign ROI through discount attribution, manage logistics, and understand product mix by vendor or category.

Table: `order_line`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` | STRING | Unique order line identifier. |
| `order_id` (key) | STRING | Parent order identifier. |
| `product_id` (key) | STRING | Product identifier (may be null if product deleted). |
| `variant_id` | STRING | Specific variant purchased identifier. |
| `title` | STRING | Product name at time of purchase (snapshot). |
| `variant_title` | STRING | Variant title. |
| `sku` | STRING | Stock Keeping Unit code defined by merchant. |
| `vendor` | STRING | Vendor/brand name of the product. |
| `quantity` | INTEGER | Ordered quantity. |
| `price` | FLOAT | Unit price before discounts in store currency. |
| `unit_cost` | FLOAT | Unit cost associated with the inventory item, in the shop's currency. |
| `unit_cost_currency` | STRING |  |
| `price_set` | STRING | Unit price in store currency AND customer currency (JSON object). |
| `total_discount` | FLOAT | Total line discount amount in store currency. |
| `total_discount_set` | STRING | Discount amount in multi-currency (JSON object). |
| `fulfillable_quantity` | INTEGER | Quantity remaining to be shipped after deducting returns and shipments. |
| `grams` | INTEGER | Item weight in grams. |
| `requires_shipping` | BOOLEAN | Boolean indicating whether item requires physical shipping. |
| `taxable` | BOOLEAN | Boolean indicating whether item is subject to taxation. |
| `tax_lines` | STRING | JSON array detailing each applied tax. |
| `discount_allocations` | STRING | JSON array of discounts broken down by promo code. |
| `properties` | STRING | JSON array of name/value pairs for customizations. |

</details>

### Refund

Refund transactions with adjustments and financial details. Track refund events with order adjustments for return analysis and financial reconciliation.

Table: `refund`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Unique refund identifier automatically assigned by Shopify |
| `order_id` (key) | STRING | Parent order identifier for which refund was issued |
| `created_at` | DATETIME | Refund creation date and time in ISO 8601 format |
| `processed_at` | DATETIME | Refund processing timestamp |
| `note` | STRING | Optional note about the refund |
| `restock` | BOOLEAN | Whether refunded items were restocked |

</details>

### Refund Line

Refund line items with product details and amounts. Track individual refunded items with financial amounts for product-level refund analysis.

Table: `refund_line`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Unique refund line item identifier |
| `refund_id` (key) | STRING | Parent refund identifier |
| `line_item_id` (key) | STRING | Original order line item being refunded |
| `quantity` | INT | Quantity of items refunded |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `subtotal` | FLOAT | Refunded amount excluding taxes |
| `total_tax` | FLOAT | Refunded tax amount |

</details>

### Return

Return requests with status and financial outcome details. Track customer return requests with workflow status for return management and financial impact analysis.

Table: `return`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Globally unique identifier in GID format for the return |
| `name` | STRING | Return reference number displayed to merchants |
| `status` | STRING | Return status: REQUESTED, OPEN, CLOSED, DECLINED, CANCELLED |
| `created_at` | DATETIME | Return creation date and time in ISO 8601 format |
| `total_quantity` | INTEGER | Total number of items being returned |
| `order_id` (key) | STRING | Parent order identifier in GID format |

</details>

### Transaction

Payment transactions with authorization and settlement details. Track payment transactions with authorization and settlement details for financial reconciliation and revenue analysis.

Table: `transaction`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Unique transaction identifier automatically assigned by Shopify |
| `order_id` (key) | STRING | Parent order identifier to which this transaction belongs |
| `created_at` | DATETIME | Transaction creation date and time in ISO 8601 format |
| `currency` | STRING | Transaction currency in ISO 4217 code |
| `gateway` | STRING | Payment gateway used for the transaction |
| `kind` | STRING | Transaction type: authorization, capture, sale, void, refund |
| `status` | STRING | Transaction status: pending, success, failure, error |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `amount` | FLOAT | Transaction amount in the order currency |

</details>

<!-- End of the pre-built reports -->

## Scheduling

| Setting | Default | Options |
|---|---|---|
| **Frequency** | Daily | Hourly (every 3h, 6h, or 12h), Daily, Weekly, Monthly |
| **Sync time** | 3:00 AM | Configurable |
| **Lookback window** | 1 day | — |
| **Historical load** | — | 3, 6, or 12 months, or custom date range |

***

## Notes

* **Product deletions**: The `product_id` field in `order_line` may be null if the product was deleted after the order was placed. Use `title` and `sku` for historical analysis in such cases.
* **Multi-currency**: Orders include both `currency` (store currency) and `presentment_currency` (customer's currency). Use `price_set` and `total_discount_set` in `order_line` for multi-currency analysis.
* **Returns vs Refunds**: `return` tracks the return workflow (request → approval), while `refund` tracks the financial event. A return may or may not result in a refund.
* **Inventory snapshots**: `daily_inventory_snapshot` uses a **snapshot append** strategy — one row per `(snapshot_date, inventory_item_id, location_id)` per day. Always filter on a specific `snapshot_date` to avoid double-counting stock.
