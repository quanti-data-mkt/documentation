---
description: Follow our setup guide to connect Stripe to QUANTI.
---

# Stripe

<a href="https://dbdiagram.io/e/698c5794bd82f5fce25fed7f/698c5875bd82f5fce26009fe" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Prerequisites

Before connecting Stripe to QUANTI, ensure you have:

* **Stripe Account**: An active Stripe account (Standard or Express)
* **API Access**: Administrator access to your Stripe Dashboard
* **API Keys**: Ability to generate restricted API keys with read permissions
* **Live Mode**: For production data, ensure you're using live mode API keys (test mode is also supported for development)

***

## Setup Instructions

{% stepper %}
{% step %}
#### Generate Stripe API Key

* Log into your [Stripe Dashboard](https://dashboard.stripe.com/)
* Navigate to **Developers** > **API keys**
* Click on **Create restricted key**
* Stripe asks how you will use the key — choose **Send this key to a third-party application**. QUANTI is the third party
* Stripe then asks for the **name** and the **URL** of that third party: enter `QUANTI Integration` and `https://app.quanti.io`. Both are labels — Stripe stores them next to the key in your API keys list so you can tell later who holds which key. Neither of them restricts where the key can be used
* Tick **Customise permissions for this key**, then configure the following read permissions:
  * Account: Read — **required**. QUANTI calls `/v1/account` to verify the key and identify your account; without this permission Stripe returns a 403 and the key is rejected as invalid
  * Customers: Read
  * Payment Intents: Read
  * Refunds: Read
  * Disputes: Read
  * Setup Intents: Read
  * Products: Read
  * Prices: Read
  * Shipping Rates: Read
  * Subscriptions: Read
  * Subscription Items: Read
  * Usage Records: Read — needed by the **usage_record_summaries** report
  * Orders: Read — needed by the **order_returns** report
* Both reports are selected by default. If you leave out one of these two permissions, deselect the matching report at the next step, otherwise it fails with a 403 on every sync
* Leave every other permission on **None**
* Copy and securely store the generated API key
{% endstep %}

{% step %}
#### Connect to QUANTI

* In QUANTI, navigate to **Connectors**
* Select **Stripe** from the available connectors
* Paste your Stripe API key in the authentication field
* Choose your environment:
  * **Live mode**: For production data
  * **Test mode**: For development and testing
* Click **Verify Connection**
{% endstep %}

{% step %}
#### Select Prebuilt reports

* Review the available Prebuilt reports (see section below for details)
* All tables are selected by default - you can deselect tables you don't need
* Recommended tables for most use cases:
  * **Customers**: Customer master data
  * **Payment Intents**: All payment transactions
  * **Subscriptions**: Recurring revenue tracking
  * **Refunds**: Refund analysis
* Click **Next**
{% endstep %}

{% step %}
#### Finish setup

* Define a sync period and a lookback window
* Click **Save**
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

This connector comes with 15 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Customers

Stripe customers with their billing, shipping and discount details.

Table: `customers`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Unique customer identifier |
| `name` | STRING | Customer name |
| `email` | STRING | Customer email |
| `phone` | STRING | Phone number |
| `currency` | STRING | Default currency |
| `description` | STRING | Description |
| `delinquent` | BOOLEAN | Customer has an overdue payment |
| `livemode` | BOOLEAN | Live mode versus test mode |
| `created` | TIMESTAMP | Creation date |
| `address_city` | STRING | City |
| `address_country` | STRING | Country (ISO code) |
| `address_line1` | STRING | Address line 1 |
| `address_line2` | STRING | Address line 2 |
| `address_postal_code` | STRING | Postal code |
| `address_state` | STRING | State or region |
| `default_source` | STRING | Default payment source ID |
| `invoice_prefix` | STRING | Invoice number prefix |
| `invoice_settings_default_payment_method` | STRING | Default payment method for invoices |
| `invoice_settings_footer` | STRING | Invoice footer |
| `next_invoice_sequence` | INTEGER | Next invoice sequence number |
| `preferred_locales` | STRING | Preferred locales (JSON) |
| `shipping_name` | STRING | Shipping recipient name |
| `shipping_phone` | STRING | Shipping phone number |
| `shipping_address_city` | STRING | Shipping city |
| `shipping_address_country` | STRING | Shipping country |
| `shipping_address_line1` | STRING | Shipping address line 1 |
| `shipping_address_line2` | STRING | Shipping address line 2 |
| `shipping_address_postal_code` | STRING | Shipping postal code |
| `shipping_address_state` | STRING | Shipping state or region |
| `tax_exempt` | STRING | Tax exemption status |
| `test_clock` | STRING | Test clock ID |
| `discount_id` | STRING | Discount ID |
| `discount_coupon_id` | STRING | Coupon ID |
| `discount_start` | TIMESTAMP | Discount start |
| `discount_end` | TIMESTAMP | Discount end |
| `discount_promotion_code` | STRING | Applied promotion code |
| `metadata` | STRING | Metadata |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `balance` | INTEGER | Current balance in cents |
| `discount_coupon_percent_off` | FLOAT | Discount percentage |
| `discount_coupon_amount_off` | INTEGER | Discount amount in cents |

</details>

### Prices

Product prices (replaces SKU).

Table: `prices`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Unique identifier |
| `product` | STRING | Related product ID |
| `unit_amount_decimal` | STRING | Decimal unit amount |
| `currency` | STRING | Currency |
| `active` | BOOLEAN | Active |
| `type` | STRING | Type (one_time, recurring) |
| `billing_scheme` | STRING | Billing scheme (per_unit, tiered) |
| `lookup_key` | STRING | Lookup key |
| `nickname` | STRING | Internal nickname |
| `recurring_interval` | STRING | Recurring interval |
| `recurring_interval_count` | INTEGER | Number of intervals |
| `recurring_usage_type` | STRING | Usage type (licensed, metered) |
| `recurring_meter` | STRING | Usage meter ID |
| `tax_behavior` | STRING | Tax behavior |
| `tiers_mode` | STRING | Pricing tiers mode |
| `transform_quantity_divide_by` | INTEGER | Quantity divider |
| `transform_quantity_round` | STRING | Rounding mode |
| `livemode` | BOOLEAN | Live mode |
| `created` | TIMESTAMP | Creation date |
| `metadata` | STRING | Metadata |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `unit_amount` | INTEGER | Unit amount in cents |

</details>

### Products

Stripe product catalog.

Table: `products`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Unique identifier |
| `name` | STRING | Product name |
| `description` | STRING | Description |
| `active` | BOOLEAN | Active |
| `type` | STRING | Type (good, service) |
| `default_price` | STRING | Default price ID |
| `images` | STRING | Image URLs (JSON) |
| `marketing_features` | STRING | Marketing features (JSON) |
| `package_dimensions_height` | FLOAT | Package height (inches) |
| `package_dimensions_length` | FLOAT | Package length (inches) |
| `package_dimensions_weight` | FLOAT | Package weight (ounces) |
| `package_dimensions_width` | FLOAT | Package width (inches) |
| `shippable` | BOOLEAN | Shippable physical good |
| `statement_descriptor` | STRING | Statement descriptor |
| `tax_code` | STRING | Tax code |
| `unit_label` | STRING | Unit label |
| `url` | STRING | Public product URL |
| `livemode` | BOOLEAN | Live mode |
| `created` | TIMESTAMP | Creation date |
| `updated` | TIMESTAMP | Update date |
| `metadata` | STRING | Metadata |

</details>

### Shipping Rates

Shipping rates configured on the account.

Table: `shipping_rates`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Unique identifier |
| `display_name` | STRING | Display name |
| `active` | BOOLEAN | Active |
| `type` | STRING | Calculation type |
| `fixed_amount_currency` | STRING | Currency |
| `delivery_estimate_minimum_unit` | STRING | Minimum delivery estimate unit |
| `delivery_estimate_minimum_value` | INTEGER | Minimum delivery estimate value |
| `delivery_estimate_maximum_unit` | STRING | Maximum delivery estimate unit |
| `delivery_estimate_maximum_value` | INTEGER | Maximum delivery estimate value |
| `tax_behavior` | STRING | Tax behavior |
| `tax_code` | STRING | Tax code |
| `livemode` | BOOLEAN | Live mode |
| `created` | TIMESTAMP | Creation date |
| `metadata` | STRING | Metadata |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `fixed_amount_amount` | INTEGER | Amount in cents |

</details>

### Subscription Items

Individual items making up each subscription.

Table: `subscription_items`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Unique identifier |
| `subscription` | STRING | Parent subscription ID |
| `price_id` | STRING | Price ID |
| `price_product` | STRING | Product ID |
| `price_active` | BOOLEAN | Price is active |
| `price_currency` | STRING | Price currency |
| `price_type` | STRING | Price type |
| `price_recurring_interval` | STRING | Recurring interval |
| `price_recurring_interval_count` | INTEGER | Number of intervals |
| `price_recurring_usage_type` | STRING | Usage type |
| `billing_thresholds_usage_gte` | INTEGER | Usage threshold triggering an invoice |
| `current_period_start` | TIMESTAMP | Current period start |
| `current_period_end` | TIMESTAMP | Current period end |
| `discounts` | STRING | Applied discounts (JSON) |
| `created` | TIMESTAMP | Creation date |
| `metadata` | STRING | Metadata |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `price_unit_amount` | INTEGER | Unit amount in cents |
| `quantity` | INTEGER | Quantity |

</details>

## Fact tables

### Disputes

Payment disputes and chargebacks.

Table: `disputes`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Unique identifier |
| `currency` | STRING | Currency |
| `status` | STRING | Dispute status |
| `reason` | STRING | Dispute reason |
| `charge` | STRING | Disputed charge ID |
| `payment_intent` | STRING | PaymentIntent ID |
| `is_charge_refundable` | BOOLEAN | Charge is refundable |
| `balance_transactions` | STRING | Balance transactions (JSON) |
| `evidence_due_by` | TIMESTAMP | Evidence submission deadline |
| `evidence_has_evidence` | BOOLEAN | Evidence submitted |
| `evidence_past_due` | BOOLEAN | Evidence deadline passed |
| `evidence_submission_count` | INTEGER | Evidence submission count |
| `network_reason_code` | STRING | Card network reason code |
| `livemode` | BOOLEAN | Live mode |
| `created` | TIMESTAMP | Creation date |
| `metadata` | STRING | Metadata |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `amount` | INTEGER | Disputed amount in cents |

</details>

### Invoice Payments

Stripe invoice payments, one per payment attempt linked to an invoice.

Table: `invoice_payments`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Unique identifier |
| `invoice` | STRING | Invoice ID |
| `status` | STRING | Status: open, paid or canceled |
| `currency` | STRING | Three-letter ISO currency code |
| `is_default` | BOOLEAN | Whether this is the invoice's default payment |
| `payment_type` | STRING | Payment type: charge, payment_intent or payment_record |
| `payment_intent` | STRING | PaymentIntent ID |
| `charge` | STRING | Charge ID, set only when the charge has no PaymentIntent |
| `payment_record` | STRING | Payment record ID |
| `paid_at` | TIMESTAMP | Payment date |
| `canceled_at` | TIMESTAMP | Cancellation date |
| `livemode` | BOOLEAN | Live mode |
| `created` | TIMESTAMP | Creation date |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `amount_requested` | INTEGER | Amount requested in cents |
| `amount_paid` | INTEGER | Amount paid in cents, empty until paid |

</details>

### Invoices

Stripe invoices, one per invoice.

Table: `invoices`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Unique identifier |
| `number` | STRING | Invoice number shown to the customer |
| `customer` | STRING | Customer ID |
| `customer_email` | STRING | Customer email at finalization |
| `customer_name` | STRING | Customer name at finalization |
| `status` | STRING | Status: draft, open, paid, uncollectible or void |
| `billing_reason` | STRING | Reason the invoice was created |
| `collection_method` | STRING | Collection method: charge_automatically or send_invoice |
| `currency` | STRING | Three-letter ISO currency code |
| `starting_balance` | INTEGER | Customer balance before the invoice in cents |
| `ending_balance` | INTEGER | Customer balance after the invoice in cents |
| `attempt_count` | INTEGER | Number of payment attempts |
| `attempted` | BOOLEAN | Whether a payment attempt was made |
| `auto_advance` | BOOLEAN | Whether Stripe advances the invoice automatically |
| `description` | STRING | Description |
| `subscription` | STRING | Parent subscription ID |
| `quote` | STRING | Parent quote ID |
| `parent_type` | STRING | Parent type: subscription_details or quote_details |
| `default_payment_method` | STRING | Default payment method ID |
| `on_behalf_of` | STRING | Account the invoice is issued for |
| `discounts` | STRING | Discount IDs |
| `total_taxes` | STRING | Taxes applied, as JSON |
| `hosted_invoice_url` | STRING | Hosted invoice page URL |
| `invoice_pdf` | STRING | Invoice PDF URL |
| `period_start` | TIMESTAMP | Usage period start |
| `period_end` | TIMESTAMP | Usage period end |
| `due_date` | TIMESTAMP | Due date |
| `effective_at` | TIMESTAMP | Date the invoice takes effect |
| `finalized_at` | TIMESTAMP | Finalization date |
| `paid_at` | TIMESTAMP | Payment date |
| `voided_at` | TIMESTAMP | Void date |
| `marked_uncollectible_at` | TIMESTAMP | Date marked uncollectible |
| `livemode` | BOOLEAN | Live mode |
| `created` | TIMESTAMP | Creation date |
| `metadata` | STRING | Metadata |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `amount_due` | INTEGER | Amount due in cents |
| `amount_paid` | INTEGER | Amount paid in cents |
| `amount_remaining` | INTEGER | Amount remaining in cents |
| `amount_overpaid` | INTEGER | Amount overpaid in cents |
| `amount_shipping` | INTEGER | Shipping amount in cents |
| `subtotal` | INTEGER | Subtotal before discounts and taxes in cents |
| `subtotal_excluding_tax` | INTEGER | Subtotal excluding tax in cents |
| `total` | INTEGER | Total after discounts and taxes in cents |
| `total_excluding_tax` | INTEGER | Total excluding tax in cents |

</details>

### Meter Event Summaries

Usage summaries for subscriptions billed through Billing Meters, the system that replaced usage records.

Table: `meter_event_summaries`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Unique identifier |
| `meter` | STRING | Usage meter ID |
| `customer` | STRING | Billed customer ID |
| `subscription_item` | STRING | Parent subscription item ID |
| `subscription` | STRING | Parent subscription ID |
| `start_time` | TIMESTAMP | Aggregation window start |
| `end_time` | TIMESTAMP | Aggregation window end |
| `livemode` | BOOLEAN | Live mode |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `aggregated_value` | FLOAT | Usage aggregated over the window |

</details>

### Order Returns

Order returns (beta API).

Table: `order_returns`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Unique identifier |
| `order` | STRING | Order ID |
| `currency` | STRING | Currency |
| `refund` | STRING | Refund ID |
| `livemode` | BOOLEAN | Live mode |
| `created` | TIMESTAMP | Creation date |
| `items` | STRING | Returned items (JSON) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `amount` | INTEGER | Returned amount in cents |

</details>

### Payment Intents

Stripe payment intents, one per transaction.

Table: `payment_intents`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Unique identifier |
| `currency` | STRING | Currency |
| `status` | STRING | Status |
| `customer` | STRING | Customer ID |
| `payment_method` | STRING | Payment method ID |
| `description` | STRING | Description |
| `application` | STRING | Connect application ID |
| `canceled_at` | TIMESTAMP | Cancellation date |
| `cancellation_reason` | STRING | Cancellation reason |
| `capture_method` | STRING | Capture method |
| `confirmation_method` | STRING | Confirmation method |
| `latest_charge` | STRING | Latest charge ID |
| `on_behalf_of` | STRING | Account the charge is made on behalf of |
| `receipt_email` | STRING | Receipt email |
| `setup_future_usage` | STRING | Intended future usage |
| `statement_descriptor` | STRING | Statement descriptor |
| `statement_descriptor_suffix` | STRING | Statement descriptor suffix |
| `transfer_group` | STRING | Transfer group |
| `shipping_name` | STRING | Recipient name |
| `shipping_phone` | STRING | Shipping phone number |
| `shipping_address_city` | STRING | Shipping city |
| `shipping_address_country` | STRING | Shipping country |
| `shipping_address_line1` | STRING | Shipping address line 1 |
| `shipping_address_postal_code` | STRING | Shipping postal code |
| `livemode` | BOOLEAN | Live mode |
| `created` | TIMESTAMP | Creation date |
| `metadata` | STRING | Metadata |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `amount` | INTEGER | Total amount in cents |
| `amount_capturable` | INTEGER | Capturable amount |
| `amount_received` | INTEGER | Amount received |
| `application_fee_amount` | INTEGER | Application fee in cents |

</details>

### Refunds

Refunds issued to customers.

Table: `refunds`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Unique identifier |
| `currency` | STRING | Currency |
| `status` | STRING | Status |
| `charge` | STRING | Refunded charge ID |
| `payment_intent` | STRING | PaymentIntent ID |
| `reason` | STRING | Refund reason |
| `description` | STRING | Description |
| `balance_transaction` | STRING | Balance transaction ID |
| `failure_balance_transaction` | STRING | Adjustment balance transaction after failure |
| `failure_reason` | STRING | Failure reason |
| `instructions_email` | STRING | Email the refund instructions are sent to |
| `receipt_number` | STRING | Receipt number |
| `source_transfer_reversal` | STRING | Source transfer reversal ID |
| `transfer_reversal` | STRING | Transfer reversal ID |
| `created` | TIMESTAMP | Creation date |
| `metadata` | STRING | Metadata |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `amount` | INTEGER | Refunded amount in cents |

</details>

### Setup Intents

Payment methods being saved for later use, one record per setup.

Table: `setup_intents`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Unique identifier |
| `status` | STRING | Status |
| `customer` | STRING | Customer ID |
| `payment_method` | STRING | Payment method ID |
| `usage` | STRING | Usage (on_session, off_session) |
| `description` | STRING | Description |
| `application` | STRING | Connect application ID |
| `attach_to_self` | BOOLEAN | Attached to the Stripe account itself |
| `cancellation_reason` | STRING | Cancellation reason |
| `latest_attempt` | STRING | Latest attempt ID |
| `mandate` | STRING | Mandate ID |
| `on_behalf_of` | STRING | The account the setup is intended for |
| `single_use_mandate` | STRING | Single-use mandate ID |
| `livemode` | BOOLEAN | Live mode |
| `created` | TIMESTAMP | Creation date |
| `metadata` | STRING | Metadata |

</details>

### Subscriptions

Customer subscriptions and their billing cycle.

Table: `subscriptions`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Unique identifier |
| `customer` | STRING | Customer ID |
| `status` | STRING | Subscription status |
| `currency` | STRING | Currency |
| `description` | STRING | Description |
| `application` | STRING | Connect application ID |
| `automatic_tax_enabled` | BOOLEAN | Automatic tax enabled |
| `billing_cycle_anchor` | TIMESTAMP | Billing cycle anchor |
| `collection_method` | STRING | Collection method |
| `days_until_due` | INTEGER | Days until due |
| `default_payment_method` | STRING | Default payment method |
| `default_source` | STRING | Default payment source |
| `cancel_at` | TIMESTAMP | Scheduled cancellation date |
| `cancel_at_period_end` | BOOLEAN | Cancel at period end |
| `canceled_at` | TIMESTAMP | Cancellation date |
| `cancellation_details_reason` | STRING | Cancellation reason |
| `cancellation_details_feedback` | STRING | Customer cancellation feedback |
| `cancellation_details_comment` | STRING | Cancellation comment |
| `ended_at` | TIMESTAMP | End date |
| `latest_invoice` | STRING | Latest invoice ID |
| `on_behalf_of` | STRING | Account the charge is made on behalf of |
| `pending_setup_intent` | STRING | Pending SetupIntent |
| `schedule` | STRING | Attached schedule ID |
| `start_date` | TIMESTAMP | Start date |
| `trial_start` | TIMESTAMP | Trial start |
| `trial_end` | TIMESTAMP | Trial end |
| `test_clock` | STRING | Test clock ID |
| `livemode` | BOOLEAN | Live mode |
| `created` | TIMESTAMP | Creation date |
| `metadata` | STRING | Metadata |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `application_fee_percent` | FLOAT | Application fee percentage |

</details>

### Usage Record Summaries

Usage summaries for metered subscriptions.

Table: `usage_record_summaries`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Unique identifier |
| `subscription_item` | STRING | Parent subscription item ID |
| `invoice` | STRING | Invoice ID |
| `period_start` | TIMESTAMP | Period start |
| `period_end` | TIMESTAMP | Period end |
| `livemode` | BOOLEAN | Live mode |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `total_usage` | INTEGER | Total usage for the period |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Historical Data**: Stripe's API provides access to all historical data without date limitations. However, initial syncs of large datasets may take several hours.

***

## Troubleshooting

<details>

<summary>Connection Issues</summary>

* Verify your API key is correct and has not been revoked
* Ensure the API key has the required read permissions for all selected tables
* Check that you're using the correct mode (test vs live) matching your API key
* Confirm your Stripe account is active and not restricted

</details>

<details>

<summary>Missing Data</summary>

* Some objects may be filtered by Stripe's API based on account configuration
* Verify the date range for your sync includes the expected time period

</details>

<details>

<summary>Sync Performance</summary>

* Large datasets (millions of records) may require several hours for initial sync
* Consider reducing the lookback period for faster incremental syncs
* Deselect unused tables to improve sync performance

</details>

<details>

<summary>Need Help?</summary>

Contact QUANTI support at [support@quanti.io](mailto:support@quanti.io) or consult our comprehensive documentation at [www.quanti.io/learn](https://www.quanti.io/learn)

For Stripe-specific API questions, refer to [Stripe's official documentation](https://stripe.com/docs/api)

</details>

### apiKey — Which Stripe key to create, and with which permissions

Authenticates every call QUANTI makes to the Stripe API; the connector only ever reads, and never writes anything back to your Stripe account.

**Where to find it**

Stripe Dashboard > Developers > API keys > Create restricted key. Stripe first asks how you will use the key: choose **Send this key to a third-party application** — QUANTI is the third party. It then asks for that third party's **name** and **URL**: enter `QUANTI Integration` and `https://app.quanti.io`. Both are labels Stripe keeps next to the key in your API keys list; neither restricts where the key can be used. Then tick **Customise permissions for this key** and grant **Read** on: Account, Customers, PaymentIntents, Refunds, Disputes, SetupIntents, Products, Prices, Shipping rates, Subscriptions, Subscription items, Usage records and Orders. Usage records feeds the **usage_record_summaries** report and Orders feeds the **order_returns** report; both reports are selected by default, so if you leave one of these permissions out, deselect the matching report when you choose your prebuilt reports. Leave every other permission on **None**. Copy the key, which starts with `rk_live_` (or `rk_test_` in test mode). **Account: Read is not optional**: QUANTI calls `/v1/account` at the verification step to identify and name your Stripe account, so a key that cannot read account information is rejected as an invalid key.

**Why it matters**

Skipping **Usage records** or **Orders** because they look optional. The key is accepted and most reports sync, so the setup looks finished — but the usage_record_summaries and order_returns reports fail on every run with a 403 "Permission denied", and Stripe's error names the missing permission (`usage_record_read`, `order_read`). Add the permission to the existing key from Stripe's API keys page, or deselect the report. Pasting the plain secret key (`sk_live_...`) instead of a restricted one: QUANTI's field accepts it and the sync works perfectly, so nothing ever signals a problem — but that key carries full write access to your Stripe account, and it now sits inside a third-party integration. In the very first dialog, **Power an integration you built** and **Authorize an AI agent** both produce a usable key, so the wrong choice never surfaces as an error — only **Send this key to a third-party application** describes what QUANTI actually is, and keeps your Stripe audit trail truthful about who holds the key. Finally, the **URL** field looks like a security setting, so people either fill in their own website — which makes the key list unreadable the day they audit who holds what — or stop and ask support. It is a label, nothing more; what limits the key is the set of permissions you granted.

