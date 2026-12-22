---
description: 'Follow our setup guide to connect Amazon Selling Partner to QUANTI:'
---

# Amazon Selling Partner

{% hint style="info" %}
Sync your Amazon Seller Central data (orders, order lines, finances, FBA inventory and returns, sales & traffic, Brand Analytics search reports) or your Vendor Central data (purchase orders) into your warehouse, depending on your account type.
{% endhint %}

***

## Prerequisites

* An Amazon **Seller Central** or **Vendor Central** account.
* Permission to authorize third-party applications on that account.
* At least one active marketplace.
* For **Search Terms** and **Search Query Performance**: a brand enrolled in Amazon Brand Registry.

***

## Authentication

The connector uses **OAuth 2.0** through Login with Amazon. You authorize QUANTI: once from the setup screen; no API key to copy.

***

## Setup Instructions

{% stepper %}
{% step %}
**Authorize QUANTI:**

Pick your **Region** and **Account Type**, then click **Continue with Amazon** to authorize QUANTI:.
{% endstep %}

{% step %}
**Select your marketplaces**

Select the marketplace(s) to sync, and confirm your account type (Seller or Vendor).
{% endstep %}

{% step %}
**Choose your reports**

Choose the reports to sync. Seller accounts get orders, order lines, order metrics, finances, FBA inventory and returns, sales & traffic and Brand Analytics search reports; Vendor accounts get purchase orders and their items.
{% endstep %}
{% endstepper %}

***

## Data Model

```mermaid
erDiagram
    orders {
        STRING amazon_order_id PK
        TIMESTAMP purchase_date
        STRING order_status
        STRING marketplace_id
        FLOAT order_total_amount
    }
    order_metrics {
        STRING interval PK
        INTEGER order_count
        FLOAT total_sales_amount
    }
    fba_inventory {
        STRING asin PK
        STRING fn_sku PK
        STRING seller_sku PK
        INTEGER fulfillable_quantity
    }
    order_items {
        STRING order_item_id PK
        STRING amazon_order_id FK
        TIMESTAMP purchase_date
        STRING sku
        STRING asin
    }
    order_item_financials {
        STRING line_id PK
        STRING amazon_order_id FK
        TIMESTAMP posted_date
        FLOAT amount
    }
    account_financials {
        STRING line_id PK
        TIMESTAMP posted_date
        FLOAT amount
    }
    fba_customer_returns {
        STRING license_plate_number PK
        TIMESTAMP return_date
        STRING asin
    }
    sales_traffic_by_date {
        DATE date PK
        INTEGER sessions
        FLOAT ordered_product_sales_amount
    }
    sales_traffic_by_asin {
        DATE date
        STRING child_asin PK
        INTEGER sessions
        INTEGER units_ordered
    }
    search_terms {
        DATE date
        STRING search_term PK
        STRING clicked_asin PK
        FLOAT click_share
    }
    search_query_performance {
        DATE start_date "week, Sunday"
        STRING asin PK
        STRING search_query PK
        INTEGER asin_click_count
    }
    purchase_orders {
        STRING purchase_order_number PK
        STRING purchase_order_state
        TIMESTAMP purchase_order_date
    }
    purchase_order_items {
        STRING purchase_order_number PK
        STRING item_sequence_number PK
        INTEGER ordered_quantity_amount
        FLOAT net_cost_amount
    }
    orders ||--o{ order_items : "contains"
    orders ||--o{ order_item_financials : "amounts"
    sales_traffic_by_asin ||--o{ search_terms : "clicked_asin"
    sales_traffic_by_asin ||--o{ search_query_performance : "asin"
    purchase_orders ||--o{ purchase_order_items : "contains"
```

<a href="https://dbdiagram.io/d/[AMAZON-SP]-6b0ecf234af980b2fbdc9a29" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 13 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

{% hint style="warning" %}
**Requires the Brand Analytics permission.** These reports need the *Brand Analytics* role on the QUANTI: application. Accounts connected before December 2026 must be re-authorized (**Reinstall** in the connector settings) to get it. Amazon may take one to two hours to activate it after the re-authorization: a report refused with a 403 error in the meantime is expected.
{% endhint %}

{% hint style="info" %}
**Weekly table.** Amazon does not provide this report by day. A week runs from **Sunday to Saturday**: `start_date` (the row date) is the Sunday, `end_date` the Saturday. Only finished weeks are loaded, and every daily sync reloads the weeks of its date range, so late corrections from Amazon are picked up.

To compare with the daily tables, group them by Amazon week: `DATE_TRUNC(date, WEEK(SUNDAY))`. Shares and rates must be recomputed from the counts, never summed. Requires a brand enrolled in **Amazon Brand Registry**.
{% endhint %}

### Account Financials

One row per account-level amount not tied to an order: FBA storage and other service fees, reimbursements and adjustments, by posted date. Region-wide fees land on a single marketplace of the region.

Table: `account_financials`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `line_id` (key) | STRING | Technical key of the amount row: event, date, fee type, store, reason, order, SKU and rank |
| `event_type` | STRING | Financial event type: ServiceFee or Adjustment |
| `posted_date` | TIMESTAMP | Date and time the event was posted (service fees: the posting day at midnight UTC, Amazon gives no time) |
| `store_name` | STRING | Store of the event as given by Amazon |
| `reason` | STRING | Service fee reason or adjustment type (FBAInventoryReimbursement...) |
| `fee_type` | STRING | Fee type (FBAStorageFee, Subscription...) or adjustment type |
| `amazon_order_id` | STRING | Order the service fee relates to, when given |
| `seller_sku` | STRING | Seller SKU, when given |
| `fn_sku` | STRING | Fulfillment network SKU, when given |
| `asin` | STRING | Amazon Standard Identification Number, when given |
| `description` | STRING | Fee description or product description |
| `transaction_number` | STRING | Amazon transaction number of the adjusted item |
| `currency` | STRING | Currency of the amount |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `quantity` | INTEGER | Units of the adjusted item |
| `amount` | FLOAT | Signed amount: money received is positive, fees are negative |

</details>

### FBA Customer Returns

One row per unit returned to an Amazon fulfillment center, with its condition and reason, by return date. Region-wide: the rows land on a single marketplace of the region.

Table: `fba_customer_returns`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `license_plate_number` (key) | STRING | Identifier of the returned unit at the fulfillment center |
| `return_date` | TIMESTAMP | Date and time of the return |
| `order_id` | STRING | Amazon order identifier, joins order_items.amazon_order_id |
| `sku` | STRING | Seller SKU of the returned item |
| `asin` | STRING | Amazon Standard Identification Number |
| `fnsku` | STRING | Fulfillment network SKU |
| `product_name` | STRING | Name of the product |
| `fulfillment_center_id` | STRING | Fulfillment center that received the return |
| `detailed_disposition` | STRING | Condition of the returned unit (SELLABLE, DEFECTIVE, CUSTOMER_DAMAGED...) |
| `reason` | STRING | Return reason given by the customer |
| `status` | STRING | Status of the return |
| `customer_comments` | STRING | Comment left by the customer |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `quantity` | INTEGER | Units returned |

</details>

### FBA Inventory

Snapshot of FBA inventory levels per SKU and ASIN, appended at each sync: a day can hold several snapshots, keep the latest _quanti_loaded_at. With Pan-European FBA, every EU marketplace returns the same pooled stock: do not sum marketplaces.

Table: `fba_inventory`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `asin` (key) | STRING | Amazon Standard Identification Number of the product |
| `fn_sku` (key) | STRING | Fulfillment network SKU identifier assigned by Amazon |
| `seller_sku` (key) | STRING | Seller-assigned SKU of the item |
| `condition` | STRING | Condition of the item (NewItem, UsedGood, etc.) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `total_quantity` | INTEGER | Total number of units in inbound shipment or fulfillment centers |
| `fulfillable_quantity` | INTEGER | Units available for picking and shipping to customers |
| `inbound_working_quantity` | INTEGER | Units in notified inbound shipments that have not yet been received |
| `inbound_shipped_quantity` | INTEGER | Units in shipments with a tracking number provided |
| `reserved_quantity_total` | INTEGER | Total units reserved and not available for purchase |

</details>

### Order Item Financials

One row per amount of the order financial events (shipments, refunds, claims, chargebacks): price, tax, Amazon and FBA fees, promotions, by posted date.

Table: `order_item_financials`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `line_id` (key) | STRING | Technical key of the amount row: event, order, item, posted date, category, type and rank |
| `event_type` | STRING | Financial event type: Shipment, Refund, GuaranteeClaim, Chargeback |
| `posted_date` | TIMESTAMP | Date and time the event was posted to the seller account |
| `amazon_order_id` | STRING | Amazon-defined order identifier, joins order_items.amazon_order_id |
| `seller_order_id` | STRING | Seller-defined order identifier |
| `order_item_id` | STRING | Amazon-defined order line identifier, joins order_items.order_item_id (empty for order-level amounts) |
| `order_adjustment_item_id` | STRING | Identifier of the refunded or adjusted line (refunds, claims, chargebacks) |
| `seller_sku` | STRING | Seller SKU of the item, joins order_items.sku |
| `marketplace_name` | STRING | Marketplace of the event (Amazon.fr, Amazon.de...) |
| `quantity` | INTEGER | Units shipped or refunded on the item. Repeated on every amount row of the item: do not sum it across rows |
| `amount_category` | STRING | Kind of amount: charge, charge_adjustment, fee, fee_adjustment, promotion, promotion_adjustment, tax_withheld, direct_payment, points |
| `amount_type` | STRING | Amazon amount type: Principal, Tax, Commission, FBAPerUnitFulfillmentFee... |
| `promotion_id` | STRING | Identifier of the promotion, for promotion rows |
| `currency` | STRING | Currency of the amount |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `amount` | FLOAT | Signed amount: money received is positive, fees and refunds are negative |

</details>

### Order Items

One row per order line, with SKU, ASIN, price, tax and shipping country, by purchase date.

Table: `order_items`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `order_item_id` (key) | STRING | Amazon-defined identifier of the order line |
| `amazon_order_id` | STRING | Amazon-defined order identifier |
| `merchant_order_id` | STRING | Seller-defined order identifier |
| `purchase_date` | TIMESTAMP | Date and time the order was placed |
| `last_updated_date` | TIMESTAMP | Date and time the order was last updated |
| `order_status` | STRING | Current status of the order (Pending, Shipped, Cancelled...) |
| `fulfillment_channel` | STRING | Who fulfills the order: Amazon (FBA) or Merchant |
| `sales_channel` | STRING | Marketplace where the order was placed (Amazon.fr, Amazon.de...) |
| `ship_service_level` | STRING | Shipping service level of the order |
| `is_business_order` | BOOLEAN | True when the order was placed by an Amazon Business customer |
| `sku` | STRING | Seller SKU of the item |
| `asin` | STRING | Amazon Standard Identification Number of the item |
| `product_name` | STRING | Name of the product |
| `item_status` | STRING | Status of the order line (Unshipped, Shipped, Cancelled...) |
| `currency` | STRING | Currency of the amounts of this line |
| `promotion_ids` | STRING | Identifiers of the promotions applied |
| `ship_country` | STRING | Country code of the shipping address |
| `ship_state` | STRING | State or region of the shipping address |
| `ship_postal_code` | STRING | Postal code of the shipping address |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `quantity` | INTEGER | Number of units ordered on this line |
| `item_price` | FLOAT | Price paid for the units of this line, tax included |
| `item_tax` | FLOAT | Tax on the item price (empty until the order is confirmed) |
| `shipping_price` | FLOAT | Shipping price charged for this line |
| `shipping_tax` | FLOAT | Tax on the shipping price |
| `gift_wrap_price` | FLOAT | Gift wrap price charged for this line |
| `item_promotion_discount` | FLOAT | Promotion discount applied to the item price |
| `ship_promotion_discount` | FLOAT | Promotion discount applied to the shipping price |

</details>

### Order Metrics

Daily aggregated sales metrics: units sold, order count, and revenue.

Table: `order_metrics`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `interval` (key) | STRING | Time interval covered by this metric entry (ISO 8601 interval format) |
| `average_unit_price_currency_code` | STRING | Currency code of the average unit price |
| `total_sales_currency_code` | STRING | Currency code of total sales |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `unit_count` | INTEGER | Number of units sold during the interval |
| `order_item_count` | INTEGER | Number of order items placed during the interval |
| `order_count` | INTEGER | Number of orders placed during the interval |
| `average_unit_price_amount` | FLOAT | Average selling price per unit during the interval |
| `total_sales_amount` | FLOAT | Total sales revenue during the interval |

</details>

### Orders

Daily list of orders created on the seller's Amazon marketplace.

Table: `orders`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `amazon_order_id` (key) | STRING | Amazon-defined order identifier |
| `purchase_date` | TIMESTAMP | Date the order was placed (ISO 8601) |
| `last_update_date` | TIMESTAMP | Date the order was last updated (ISO 8601) |
| `order_status` | STRING | Current status of the order (Pending, Unshipped, Shipped, Canceled, etc.) |
| `fulfillment_channel` | STRING | Fulfillment source: AFN (Amazon) or MFN (Merchant) |
| `sales_channel` | STRING | Sales channel where the order was placed |
| `ship_service_level` | STRING | Shipping service tier selected by the buyer |
| `order_total_currency_code` | STRING | Currency code of the order total (e.g. USD, EUR) |
| `payment_method` | STRING | Payment method used for the order (Other, COD, CVS) |
| `marketplace_id` | STRING | Amazon marketplace identifier where the order was placed |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `order_total_amount` | FLOAT | Total order amount (monetary value as string-encoded decimal) |
| `number_of_items_shipped` | INTEGER | Number of items that have been shipped |
| `number_of_items_unshipped` | INTEGER | Number of items that have not yet been shipped |

</details>

### Purchase Order Items

Line items within vendor purchase orders: ASIN, vendor SKU, ordered quantity and unit cost.

Table: `purchase_order_items`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `purchase_order_number` (key) | STRING | Purchase order number (foreign key to purchase_orders table) |
| `purchase_order_date` | TIMESTAMP | Date and time when the parent purchase order was created (ISO 8601) |
| `item_sequence_number` (key) | STRING | Sequence number of the item within the purchase order |
| `amazon_product_identifier` | STRING | Amazon Standard Identification Number (ASIN) of the product |
| `vendor_product_identifier` | STRING | Vendor-assigned product identifier (SKU or EAN) |
| `ordered_quantity_unit_of_measure` | STRING | Unit of measure for the ordered quantity (Cases, Eaches, etc.) |
| `ordered_quantity_unit_size` | INTEGER | Number of individual units per ordered unit (e.g. units per case) |
| `is_back_order_allowed` | BOOLEAN | Indicates whether the item can be fulfilled on backorder |
| `net_cost_currency_code` | STRING | Currency code for the net cost (e.g. USD, EUR) |
| `list_price_currency_code` | STRING | Currency code for the list price |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `ordered_quantity_amount` | INTEGER | Number of units ordered by Amazon |
| `net_cost_amount` | FLOAT | Net cost per unit agreed between vendor and Amazon |
| `list_price_amount` | FLOAT | List price per unit |

</details>

### Purchase Orders

Vendor purchase orders from Amazon Buyer: order state, payment method and party identifiers.

Table: `purchase_orders`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `purchase_order_number` (key) | STRING | Unique purchase order number assigned by Amazon |
| `purchase_order_state` | STRING | Current state of the purchase order (New, Acknowledged, Closed) |
| `purchase_order_date` | TIMESTAMP | Date and time when the purchase order was created (ISO 8601) |
| `purchase_order_changed_date` | TIMESTAMP | Date and time when the purchase order was last modified |
| `purchase_order_state_changed_date` | TIMESTAMP | Date and time when the purchase order state last changed |
| `purchase_order_type` | STRING | Type of purchase order (RegularOrder, ConsignedOrder, NewProductIntroduction, RushOrder, DropShip) |
| `payment_method` | STRING | Payment method for the order (Invoice, Consignment, CreditCard, Prepaid) |
| `buying_party_id` | STRING | Identifier of the buying party (Amazon) |
| `selling_party_id` | STRING | Identifier of the selling party (vendor) |
| `ship_to_party_id` | STRING | Identifier of the ship-to party (Amazon fulfillment center) |
| `bill_to_party_id` | STRING | Identifier of the bill-to party |
| `ship_window` | STRING | Expected ship window as ISO 8601 interval (start--end) |
| `delivery_window` | STRING | Expected delivery window as ISO 8601 interval (start--end) |

</details>

### Sales & Traffic by ASIN

One row per day and child ASIN with traffic or sales: units, ordered product sales, sessions, page views, buy box percentage and unit session percentage (conversion), B2B included. From Amazon's Sales and Traffic business report. Percentages are already computed by Amazon: recompute them from the counts when grouping days, never sum them.

Table: `sales_traffic_by_asin`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Day of the data (marketplace's Amazon reporting day). |
| `parent_asin` | STRING | The Amazon Standard Identification Number of the parent product. |
| `child_asin` (key) | STRING | The Amazon Standard Identification Number of the child product. |
| `ordered_product_sales_currency_code` | STRING | Currency of ordered_product_sales_amount (ISO 4217). |
| `ordered_product_sales_b2b_currency_code` | STRING | Currency of ordered_product_sales_b2b_amount (ISO 4217). |
| `browser_session_percentage` | FLOAT | The percentage of browser sessions that contain at least one page view for a particular SKU/ASIN relative to the total number of browser sessions for all products. |
| `browser_session_percentage_b2b` | FLOAT | The percentage of browser sessions that contain at least one page view by an Amazon Business customer for a particular SKU/ASIN relative to the total number of browser sessions by Amazon Business customers for all products. |
| `mobile_app_session_percentage` | FLOAT | The percentage of mobile app sessions that contain at least one page view for a particular SKU/ASIN relative to the total number of mobile app sessions for all products. |
| `mobile_app_session_percentage_b2b` | FLOAT | The percentage of mobile app sessions that contain at least one page view by an Amazon Business customer for a particular SKU/ASIN relative to the total number of mobile app sessions by Amazon Business customers for all products. |
| `session_percentage` | FLOAT | The percentage of sessions that contain at least one page view for a particular SKU/ASIN relative to the total number of sessions for all products. |
| `session_percentage_b2b` | FLOAT | The percentage of sessions that contain at least one page view by an Amazon Business customer for a particular SKU/ASIN relative to the total number of sessions by Amazon Business customers for all products. |
| `browser_page_views_percentage` | FLOAT | The percentage of browser views that a particular SKU/ASIN receives relative to the total number of browser page views for all products. |
| `browser_page_views_percentage_b2b` | FLOAT | The percentage of browser views by Amazon Business customers that a particular SKU/ASIN receives relative to the total number of browser page views by Amazon Business customers for all products. |
| `mobile_app_page_views_percentage` | FLOAT | The percentage of mobile page views that a particular SKU/ASIN receives relative to the total number of mobile page views for all products. |
| `mobile_app_page_views_percentage_b2b` | FLOAT | The percentage of mobile page views by Amazon Business customers that a particular SKU/ASIN receives relative to the total number of mobile page views by Amazon Business customers for all products. |
| `page_views_percentage` | FLOAT | The percentage of page views that a particular SKU/ASIN receives relative to the total number of page views for all products. |
| `page_views_percentage_b2b` | FLOAT | The percentage of page views by Amazon Business customers that a particular SKU/ASIN receives relative to the total number of page views by Amazon Business customers for all products. |
| `buy_box_percentage` | FLOAT | The percentage of page views where the buy box (the add to shopping cart link) appeared on the page for customers to add your product to their cart. |
| `buy_box_percentage_b2b` | FLOAT | The percentage of page views by Amazon Business customers where the buy box (the add to shopping cart link) appeared on the page for customers to add your product to their cart. |
| `unit_session_percentage` | FLOAT | The percentage conversion metric indicating how many units were purchased relative to the number of people who viewed the products, calculated by dividing unitsOrdered by sessions. |
| `unit_session_percentage_b2b` | FLOAT | The percentage conversion metric indicating how many units were purchased by Amazon Business customers relative to the number of Amazon Business customers who viewed the products, calculated by dividing unitsOrderedB2B by sessions. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `units_ordered` | INTEGER | The number of units ordered. |
| `units_ordered_b2b` | INTEGER | The number of units ordered by Amazon Business customers. |
| `ordered_product_sales_amount` | FLOAT | The amount of ordered product sales, calculated by multiplying the price of products and the number of units sold for the selected time period. |
| `ordered_product_sales_b2b_amount` | FLOAT | The amount of ordered product sales to Amazon Business customers, calculated by multiplying the price of products and the number of units sold for the selected time period. |
| `total_order_items` | INTEGER | The number of items that were ordered for the selected time period. |
| `total_order_items_b2b` | INTEGER | The number of items that were ordered by Amazon Business customers for the selected time period. |
| `browser_sessions` | INTEGER | Browser sessions are visits to your Amazon.com browser pages by any user. |
| `browser_sessions_b2b` | INTEGER | Browser B2B sessions are visits to your Amazon.com browser pages by an Amazon Business customer. |
| `mobile_app_sessions` | INTEGER | Mobile app sessions are visits to your Amazon.com mobile app pages by any user. |
| `mobile_app_sessions_b2b` | INTEGER | Mobile app B2B sessions are visits to your Amazon.com mobile app pages by an Amazon Business customer. |
| `sessions` | INTEGER | Sessions are visits to your Amazon.com pages using mobile app or browser by any user. |
| `sessions_b2b` | INTEGER | B2B sessions are visits to your Amazon.com pages by Amazon Business customers using mobile app or browser. |
| `browser_page_views` | INTEGER | Browser page views are the number of times any user visited your Amazon.com browser pages for the selected time period. |
| `browser_page_views_b2b` | INTEGER | Browser B2B page views are the number of times an Amazon Business customer visited your Amazon.com browser pages for the selected time period. |
| `mobile_app_page_views` | INTEGER | Mobile app page views are the number of times any user visited your Amazon.com mobile app pages for the selected time period. |
| `mobile_app_page_views_b2b` | INTEGER | Mobile app B2B page views are the number of times an Amazon Business customer visited your Amazon.com mobile app pages for the selected time period. |
| `page_views` | INTEGER | Page views are the number of times any user visited your Amazon.com pages using browser or mobile app for the selected time period. |
| `page_views_b2b` | INTEGER | B2B page views are the number of times an Amazon Business customer visited your Amazon.com pages using browser or mobile app for the selected time period. |

</details>

### Sales & Traffic by Date

One row per day for the whole catalogue of the marketplace: sales (units, ordered product sales, refunds, B2B) and traffic (sessions, page views, buy box percentage, conversion). From Amazon's Sales and Traffic business report. Percentages and averages are already computed by Amazon: recompute them from the counts when grouping days, never sum them.

Table: `sales_traffic_by_date`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the data (marketplace's Amazon reporting day). |
| `ordered_product_sales_currency_code` | STRING | Currency of ordered_product_sales_amount (ISO 4217). |
| `ordered_product_sales_b2b_currency_code` | STRING | Currency of ordered_product_sales_b2b_amount (ISO 4217). |
| `average_sales_per_order_item_amount` | FLOAT | The average ordered product sales, calculated by dividing orderedProductSales by totalOrderItems for the selected time period. |
| `average_sales_per_order_item_currency_code` | STRING | Currency of average_sales_per_order_item_amount (ISO 4217). |
| `average_sales_per_order_item_b2b_amount` | FLOAT | The average ordered product sales to Amazon Business customers, calculated by dividing orderedProductSalesB2B by totalOrderItemsB2B for the selected time period. |
| `average_sales_per_order_item_b2b_currency_code` | STRING | Currency of average_sales_per_order_item_b2b_amount (ISO 4217). |
| `average_units_per_order_item` | FLOAT | The average number of units in each order item for the selected time period. |
| `average_units_per_order_item_b2b` | FLOAT | The average number of units in each order item ordered by Amazon Business customers for the selected time period. |
| `average_selling_price_amount` | FLOAT | The average price of the units sold in the selected time period, calculated by dividing the orderedProductSales by unitsOrdered for the selected time period. |
| `average_selling_price_currency_code` | STRING | Currency of average_selling_price_amount (ISO 4217). |
| `average_selling_price_b2b_amount` | FLOAT | The average price of the units sold to Amazon Business customers, calculated by dividing the orderedProductSalesB2B by unitsOrderedB2B for the selected time period. |
| `average_selling_price_b2b_currency_code` | STRING | Currency of average_selling_price_b2b_amount (ISO 4217). |
| `refund_rate` | FLOAT | The percentage conversion metric indicating how many orders were refunded by the seller, calculated by dividing unitsRefunded by unitsOrdered in the selected time period. |
| `claims_amount_currency_code` | STRING | Currency of claims_amount_amount (ISO 4217). |
| `shipped_product_sales_currency_code` | STRING | Currency of shipped_product_sales_amount (ISO 4217). |
| `buy_box_percentage` | FLOAT | The percentage of page views where the buy box (the add to shopping cart link) appeared on the page for customers to add your product to their cart. |
| `buy_box_percentage_b2b` | FLOAT | The percentage of page views by Amazon Business customers where the buy box (the add to shopping cart link) appeared on the page for customers to add your product to their cart. |
| `order_item_session_percentage` | FLOAT | The percentage conversion metric indicating how many order items were generated relative to the number of people who viewed the products. |
| `order_item_session_percentage_b2b` | FLOAT | The percentage conversion metric indicating how many order items were generated by Amazon Business customers relative to the number of Amazon Business customers who viewed the products. |
| `unit_session_percentage` | FLOAT | The percentage conversion metric indicating how many units were purchased relative to the number of people who viewed the products. |
| `unit_session_percentage_b2b` | FLOAT | The percentage conversion metric indicating how many units were purchased by Amazon Business customers relative to number of Amazon Business customers who viewed the products. |
| `average_offer_count` | INTEGER | The average number of offers listed for sale in the selected time period. |
| `average_parent_items` | INTEGER | The average number of parent items listed for sale in the selected time period. |
| `received_negative_feedback_rate` | FLOAT | The negative feedback rate is the number of orders that have received a negative feedback divided by the number of orders in the selected time period. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `ordered_product_sales_amount` | FLOAT | The amount of ordered product sales, calculated by multiplying the price of products and the number of units sold for the selected time period. |
| `ordered_product_sales_b2b_amount` | FLOAT | The amount of ordered product sales to Amazon Business customers, calculated by multiplying the price of products and the number of units sold for the selected time period. |
| `units_ordered` | INTEGER | The number of units ordered for the selected time period. |
| `units_ordered_b2b` | INTEGER | The number of units ordered by Amazon Business customers for the selected time period. |
| `total_order_items` | INTEGER | The number of items that were ordered for the selected time period. |
| `total_order_items_b2b` | INTEGER | The number of items that were ordered by Amazon Business customers for the selected time period. |
| `units_refunded` | INTEGER | The number of units refunded in the selected time period. |
| `claims_granted` | INTEGER | The number of A-to-z guarantee claims granted. |
| `claims_amount` | FLOAT | Monetary amount of filed A-to-z guarantee claims. |
| `shipped_product_sales_amount` | FLOAT | The amount of ordered product sales shipped for the selected time period. |
| `units_shipped` | INTEGER | The number of units shipped in the selected time period. |
| `orders_shipped` | INTEGER | The number of orders shipped in the selected time period. |
| `browser_page_views` | INTEGER | Browser page views are the number of times any user visited your Amazon.com browser pages for the selected time period. |
| `browser_page_views_b2b` | INTEGER | Browser B2B page views are the number of times an Amazon Business customer visited your Amazon.com browser pages for the selected time period. |
| `mobile_app_page_views` | INTEGER | Mobile app page views are the number of times any user visited your Amazon.com mobile app pages for the selected time period. |
| `mobile_app_page_views_b2b` | INTEGER | Mobile app B2B page views are the number of times an Amazon Business customer visited your Amazon.com mobile app pages for the selected time period. |
| `page_views` | INTEGER | Page views are the number of times any user visited your Amazon.com pages using browser or mobile app for the selected time period. |
| `page_views_b2b` | INTEGER | B2B page views are the number of times an Amazon Business customer visited your Amazon.com pages using browser or mobile app for the selected time period. |
| `browser_sessions` | INTEGER | Browser sessions are visits to your Amazon.com browser pages by any user. |
| `browser_sessions_b2b` | INTEGER | Browser B2B sessions are visits to your Amazon.com browser pages by an Amazon Business customer. |
| `mobile_app_sessions` | INTEGER | Mobile app sessions are visits to your Amazon.com mobile app pages by any user. |
| `mobile_app_sessions_b2b` | INTEGER | Mobile app B2B sessions are visits to your Amazon.com mobile app pages by an Amazon Business customer. |
| `sessions` | INTEGER | Sessions are visits to your Amazon.com pages using browser or mobile app by any user. |
| `sessions_b2b` | INTEGER | B2B sessions are visits to your Amazon.com pages using browser or mobile app by an Amazon Business customer. |
| `feedback_received` | INTEGER | The number of customer feedback received in the selected time period. |
| `negative_feedback_received` | INTEGER | The number of negative customer feedback received in the selected time period. |

</details>

### Search Query Performance (weekly)

WEEKLY table: Amazon does not provide this report by day. One row per ASIN and search query for each Sunday to Saturday week: search volume, then impressions, clicks, cart adds and purchases of the ASIN against the whole search query (counts, shares, rates, median prices). The row date (_quanti_date) is the Sunday that starts the week (start_date), end_date is its Saturday. Only finished weeks are loaded; every daily sync reloads the weeks of its date range (delete and re-insert), so late corrections from Amazon are picked up. To compare with daily tables, group them by Amazon week: DATE_TRUNC(date, WEEK(SUNDAY)). Shares and rates must be recomputed from the counts, never summed. Requires the Brand Analytics role and a brand enrolled in Amazon Brand Registry.

Table: `search_query_performance`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `start_date` | DATE | The start date of the data for the ASIN that you specify. |
| `end_date` | DATE | The end date of the data for the ASIN that you specify. |
| `asin` (key) | STRING | A space-separated list of ASINs for which you can request the report. |
| `search_query` (key) | STRING | A buying customer’s search query that is relevant to your branded catalog. |
| `search_query_score` | INTEGER | The rank for a search query in comparison to other queries for the ASIN. |
| `asin_impression_share` | FLOAT | The fraction of impressions for the ASIN in comparison to the total impression count for the query. |
| `total_click_rate` | FLOAT | For a search query, the number of clicks divided by the search query volume. |
| `asin_click_share` | FLOAT | The fraction of clicks for the current ASIN in comparison to the total click count for the query. |
| `total_median_click_price_amount` | FLOAT | Represents an amount of money in a specific currency. |
| `total_median_click_price_currency_code` | STRING | Currency of total_median_click_price_amount (ISO 4217). |
| `asin_median_click_price_amount` | FLOAT | Represents an amount of money in a specific currency. |
| `asin_median_click_price_currency_code` | STRING | Currency of asin_median_click_price_amount (ISO 4217). |
| `total_cart_add_rate` | FLOAT | For a search query, the number of cart-adds across all ASINs divided by the search query volume. |
| `asin_cart_add_share` | FLOAT | The fraction of cart-adds for the ASIN in comparison to the total cart-add count for the query. |
| `total_median_cart_add_price_amount` | FLOAT | Represents an amount of money in a specific currency. |
| `total_median_cart_add_price_currency_code` | STRING | Currency of total_median_cart_add_price_amount (ISO 4217). |
| `asin_median_cart_add_price_amount` | FLOAT | Represents an amount of money in a specific currency. |
| `asin_median_cart_add_price_currency_code` | STRING | Currency of asin_median_cart_add_price_amount (ISO 4217). |
| `total_purchase_rate` | FLOAT | For a search query, the number of purchases divided by the search query volume. |
| `asin_purchase_share` | FLOAT | The fraction of purchase actions for the ASIN in comparison to the total purchase count for the query. |
| `total_median_purchase_price_amount` | FLOAT | Represents an amount of money in a specific currency. |
| `total_median_purchase_price_currency_code` | STRING | Currency of total_median_purchase_price_amount (ISO 4217). |
| `asin_median_purchase_price_amount` | FLOAT | Represents an amount of money in a specific currency. |
| `asin_median_purchase_price_currency_code` | STRING | Currency of asin_median_purchase_price_amount (ISO 4217). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `search_query_volume` | INTEGER | The number of times customers search for a query at a select time period. |
| `total_query_impression_count` | INTEGER | The total number of impressions that originate from the search results page for all ASINs with the current query. |
| `asin_impression_count` | INTEGER | The total number of impressions that originate from the search results page for the current ASIN with the current query. |
| `total_click_count` | INTEGER | For a search query, the number of ASIN clicks that originate from the search results page for any ASIN. |
| `asin_click_count` | INTEGER | For a search query, the number of clicks for the current ASIN. |
| `total_same_day_shipping_click_count` | INTEGER | The number of times customers click on any ASIN with the same-day delivery message from the search results page for the specific query. |
| `total_one_day_shipping_click_count` | INTEGER | The number of times customers click on any ASIN with the one-day delivery message from the search results page for the specific query. |
| `total_two_day_shipping_click_count` | INTEGER | The number of times customers click on any ASIN with the two-day delivery message from the search results page for the specific query. |
| `total_cart_add_count` | INTEGER | For a search query, the number of cart-adds that originate from the search result page across all ASINs. |
| `asin_cart_add_count` | INTEGER | For a search query, the number of cart-adds for the ASIN that originates from the search results page. |
| `total_same_day_shipping_cart_add_count` | INTEGER | The number of times customers add any ASIN with the same-day delivery message to a cart from the search results page for the specific query. |
| `total_one_day_shipping_cart_add_count` | INTEGER | The number of times customers add any ASIN with the one-day delivery message to a cart from the search results page for the specific query. |
| `total_two_day_shipping_cart_add_count` | INTEGER | The number of times customers add any ASIN with the two-day delivery message to a cart from the search results page for the specific query. |
| `total_purchase_count` | INTEGER | For a search query, the number of purchases that originate from the search result for any ASIN. |
| `asin_purchase_count` | INTEGER | For a search query, the number of purchases for the current ASIN. |
| `total_same_day_shipping_purchase_count` | INTEGER | The number of times customers purchase any ASIN with the same-day delivery message from the search results page for the specific query. |
| `total_one_day_shipping_purchase_count` | INTEGER | The number of times customers purchase any ASIN with a one-day delivery message from the search results page for the specific query. |
| `total_two_day_shipping_purchase_count` | INTEGER | The number of times customers purchase any ASIN with a two-day delivery message from the search results page for the specific query. |

</details>

### Search Terms

One row per day, department, search term and clicked ASIN, kept only when the clicked ASIN is one of the seller's (child or parent ASIN with traffic or sales that day). Amazon's Brand Analytics Search Terms report: search frequency rank, click share and conversion share among the top 3 clicked products of each search term. Shares and ranks only, no absolute volumes: days cannot be added up into a week. Requires the Brand Analytics role and a brand enrolled in Amazon Brand Registry.

Table: `search_terms`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Day of the data (marketplace's Amazon reporting day). |
| `department_name` (key) | STRING | The name of the Amazon search department the searchTerm was searched within. |
| `search_term` (key) | STRING | The term the customer used when searching for products. |
| `search_frequency_rank` | INTEGER | The relative ranking of the searchTerm within a departmentName based on frequency of searches for the specified reportPeriod. |
| `clicked_asin` (key) | STRING | The Amazon Standard Identification Number of a product that the customer clicked on after using the searchTerm within a departmentName. |
| `click_share_rank` | INTEGER | The relative ranking of the clickedAsin based on clickShare. |
| `click_share` | FLOAT | The fraction of clicks that the product received compared to the total clicks for the searchTerm within the departmentName for the specified reportPeriod. |
| `conversion_share` | FLOAT | The fraction of conversions that the product achieved in comparison to the total conversions that resulted from the departmentName and searchTerm in the respective reportPeriod. |

</details>

<!-- End of the pre-built reports -->

## Scheduling

| Setting | Default | Options |
|---|---|---|
| **Frequency** | Daily | Daily, Weekly, Monthly |
| **Sync time** | 5:00 AM | — |
| **Lookback window** | 7 days | 1, 3, 5, 7, 14, 30 days |
| **Historical load** | Up to 2 years | 3, 6, 12, 24 months or custom dates |

***

## Notes

* Seller and Vendor reports are exclusive: the reports offered depend on the account type chosen at setup.
* Report-based tables (order items, FBA customer returns, sales & traffic, Brand Analytics) go through Amazon's report quota of about one new report per minute: a sync with many marketplaces and days can take over an hour.
* Search Query Performance is the only weekly table; every other table has one row set per day.
