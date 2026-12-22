---
description: 'Bring your Webflow orders, form leads and CMS content into QUANTI: with a single site API token.'
---

# Webflow

{% hint style="info" %}
Put your Webflow site next to your marketing data: see which campaigns bring the orders and the form leads, and how your pages and products evolve over time. The connector uses the [Webflow Data API v2](https://developers.webflow.com/data/reference/) with a **site API token**: one token, one site.
{% endhint %}

***

## Overview

The Webflow connector pulls the data of a Webflow site into your data warehouse: site settings, pages and their SEO metadata, CMS collections and items, forms and their submissions, and, on sites with Webflow Ecommerce, products, variants, inventory and orders.

Data is split into two types:

* **Current-state tables** (`orders`, `orders_purchased_items`, `form_submissions`) are fully reloaded at each sync: the table always reflects what Webflow shows today.
* **Append-only tables** (all the others) add the rows read at each sync, which keeps the history of each object. Historized tables carry a `last_updated` column to tell versions apart.

***

## Prerequisites

* A **Webflow site**, and an account with the **site administrator** role on it (only site administrators can create a site token)
* For the e-commerce reports: a site with **Webflow Ecommerce** enabled

***

## Authentication

The connector authenticates with a **site API token** generated in Webflow.

{% stepper %}
{% step %}
**Open the site settings**

In your Webflow dashboard, click the **gear icon** of the site you want to connect. Use the settings of the **site**, not those of the workspace.
{% endstep %}

{% step %}
**Generate the token**

In the left sidebar, select **Apps & integrations**, scroll down to **API access** and click **Generate API token**.
{% endstep %}

{% step %}
**Choose the scopes**

Name the token (for example `QUANTI:`) and give it **read** access to **Sites**, **Pages**, **CMS**, **Forms** and **Ecommerce**. Then click **Generate token** and copy it.
{% endstep %}
{% endstepper %}

{% hint style="warning" %}
**A token generated from the workspace settings does not work.** Its permissions (Workspace, Workspace Members, Libraries…) do not include site data, and the connection fails with a 403 error. Generate the token from the site settings as described above.
{% endhint %}

{% hint style="info" %}
**One token = one site.** To sync several Webflow sites, generate one token per site and create one connector per site. A token expires after 365 consecutive days without use; daily syncs keep it active.
{% endhint %}

***

## Setup Instructions

{% stepper %}
{% step %}
**Enter your site API token**

Paste the site API token generated in Webflow (see [Authentication](#authentication)). QUANTI: checks it immediately. The site is deduced from the token: there is no site to select.
{% endstep %}

{% step %}
**Select your Prebuilt reports**

Choose which prebuilt reports to activate. See [Prebuilt Reports](#pre-built-reports) for the content of each table.
{% endstep %}

{% step %}
**Name your connector**

Give the connector a unique name within your QUANTI: project, then click **Create**.
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 11 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

{% hint style="info" %}
**Amounts are in the currency base unit.** All `*_value` amount columns are integers in the smallest unit of the currency (cents for EUR or USD): divide by 100 to get `19.99` from `1999`.
{% endhint %}

{% hint style="info" %}
The e-commerce tables stay **empty on a site without Webflow Ecommerce**. The other tables keep syncing.
{% endhint %}

### Collection Items

CMS items of all collections with their custom fields.

Table: `collection_items`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `collection_id` (key) | STRING | Parent collection ID |
| `item_id` (key) | STRING | CMS item ID |
| `cms_locale_id` (key) | STRING | CMS locale ID |
| `last_updated` (key) | TIMESTAMP | Last update time (historization key) |
| `site_id` | STRING | Webflow site ID |
| `name` | STRING | Item name (fieldData.name) |
| `slug` | STRING | Item slug (fieldData.slug) |
| `is_archived` | BOOLEAN | Whether the item is archived |
| `is_draft` | BOOLEAN | Whether the item is a draft |
| `created_on` | TIMESTAMP | Item creation time |
| `last_published` | TIMESTAMP | Last publication time |
| `field_data` | STRING | All item custom fields as JSON string |

</details>

### Collections

CMS collections of your sites.

Table: `collections`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `site_id` (key) | STRING | Webflow site ID |
| `collection_id` (key) | STRING | Collection ID |
| `last_updated` (key) | TIMESTAMP | Last update time (historization key) |
| `display_name` | STRING | Collection display name (plural) |
| `singular_name` | STRING | Collection singular name |
| `slug` | STRING | Collection slug |
| `created_on` | TIMESTAMP | Collection creation time |

</details>

### Form Submissions

Leads and submissions received through your forms.

Table: `form_submissions`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `site_id` (key) | STRING | Webflow site ID |
| `submission_id` (key) | STRING | Form submission ID |
| `date_submitted` | TIMESTAMP | Submission time |
| `form_id` | STRING | Form ID |
| `display_name` | STRING | Form name at submission time |
| `workspace_id` | STRING | Webflow workspace ID |
| `locale_id` | STRING | Locale of the submitted page |
| `form_response` | STRING | Submitted field values (field name to value) as JSON string |

</details>

### Forms

Site forms and their field definitions.

Table: `forms`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `site_id` (key) | STRING | Webflow site ID |
| `form_id` (key) | STRING | Form ID |
| `last_updated` (key) | TIMESTAMP | Last update time (historization key) |
| `display_name` | STRING | Form name |
| `form_element_id` | STRING | Form element ID (shared by all instances of a form component) |
| `page_id` | STRING | Page hosting the form |
| `page_name` | STRING | Name of the page hosting the form |
| `site_domain_id` | STRING | Site domain ID |
| `workspace_id` | STRING | Webflow workspace ID |
| `fields` | STRING | Form field definitions (displayName, type, placeholder, userVisible) as JSON string |
| `response_settings` | STRING | Response settings (redirect, confirmation email) as JSON string |
| `created_on` | TIMESTAMP | Form creation time |

</details>

### Inventory

Stock levels per SKU.

Table: `inventory`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `site_id` (key) | STRING | Webflow site ID |
| `sku_id` (key) | STRING | SKU/variant ID |
| `inventory_type` (key) | STRING | Inventory tracking type (infinite or finite) |
| `quantity_limit` | INTEGER | Maximum purchasable quantity per order |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `quantity` | FLOAT | Current stock quantity (finite inventory only) |

</details>

### Orders

E-commerce orders with customer, shipping and payment details.

Table: `orders`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `site_id` (key) | STRING | Webflow site ID |
| `order_id` (key) | STRING | Order ID |
| `status` | STRING | Order status (pending, unfulfilled, fulfilled, disputed, dispute-lost, refunded) |
| `accepted_on` | TIMESTAMP | Order acceptance (placement) time |
| `fulfilled_on` | TIMESTAMP | Fulfillment time |
| `refunded_on` | TIMESTAMP | Refund time |
| `disputed_on` | TIMESTAMP | Dispute opening time |
| `dispute_updated_on` | TIMESTAMP | Last dispute update time |
| `dispute_last_status` | STRING | Last dispute status |
| `currency` | STRING | Order currency (ISO 4217, from customerPaid.unit) |
| `totals_extras` | STRING | Order extras (tax, shipping, discounts with name, description, price) as JSON array string |
| `customer_full_name` | STRING | Customer full name |
| `customer_email` | STRING | Customer email |
| `is_customer_deleted` | BOOLEAN | Whether the customer has been deleted |
| `shipping_addressee` | STRING | Shipping addressee |
| `shipping_line1` | STRING | Shipping address line 1 |
| `shipping_line2` | STRING | Shipping address line 2 |
| `shipping_city` | STRING | Shipping city |
| `shipping_state` | STRING | Shipping state / region |
| `shipping_postal_code` | STRING | Shipping postal code |
| `shipping_country` | STRING | Shipping country code |
| `billing_addressee` | STRING | Billing addressee |
| `billing_line1` | STRING | Billing address line 1 |
| `billing_line2` | STRING | Billing address line 2 |
| `billing_city` | STRING | Billing city |
| `billing_state` | STRING | Billing state / region |
| `billing_postal_code` | STRING | Billing postal code |
| `billing_country` | STRING | Billing country code |
| `is_shipping_required` | BOOLEAN | Whether the order requires shipping |
| `shipping_provider` | STRING | Shipping provider |
| `shipping_tracking` | STRING | Shipping tracking number |
| `shipping_tracking_url` | STRING | Shipping tracking URL |
| `has_downloads` | BOOLEAN | Whether the order contains downloadable items |
| `payment_processor` | STRING | Payment processor (e.g. stripe, paypal) |
| `stripe_payment_method` | STRING | Stripe payment method |
| `stripe_payment_intent_id` | STRING | Stripe PaymentIntent ID |
| `stripe_customer_id` | STRING | Stripe customer ID |
| `stripe_charge_id` | STRING | Stripe charge ID |
| `stripe_subscription_id` | STRING | Stripe subscription ID |
| `stripe_dispute_id` | STRING | Stripe dispute ID |
| `stripe_refund_id` | STRING | Stripe refund ID |
| `stripe_refund_reason` | STRING | Refund reason |
| `card_brand` | STRING | Payment card brand |
| `card_last4` | STRING | Payment card last 4 digits |
| `card_owner_name` | STRING | Payment card owner name |
| `card_expires_month` | INTEGER | Payment card expiry month |
| `card_expires_year` | INTEGER | Payment card expiry year |
| `comment` | STRING | Internal comment on the order |
| `order_comment` | STRING | Comment left by the customer |
| `custom_data` | STRING | Custom checkout fields as JSON array string |
| `metadata` | STRING | Order metadata (isBuyNow…) as JSON string |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `customer_paid_value` | INTEGER | Amount paid by the customer in currency base unit |
| `net_amount_value` | INTEGER | Net amount received in currency base unit |
| `application_fee_value` | INTEGER | Webflow application fee in currency base unit |
| `subtotal_value` | INTEGER | Order subtotal in currency base unit |
| `total_value` | INTEGER | Order total in currency base unit |
| `purchased_items_count` | INTEGER | Number of purchased items |

</details>

### Orders Purchased Items

Order lines with product, variant, quantity and price.

Table: `orders_purchased_items`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `site_id` (key) | STRING | Webflow site ID |
| `order_id` (key) | STRING | Parent order ID |
| `variant_id` (key) | STRING | Purchased SKU ID |
| `product_id` | STRING | Product ID |
| `product_name` | STRING | Product name at order time |
| `product_slug` | STRING | Product slug |
| `variant_name` | STRING | Variant name at order time |
| `variant_slug` | STRING | Variant slug |
| `variant_sku` | STRING | Merchant SKU code |
| `variant_price_unit` | STRING | Unit price currency |
| `row_total_unit` | STRING | Line total currency |
| `weight` | FLOAT | Item weight |
| `width` | FLOAT | Item width |
| `height` | FLOAT | Item height |
| `length` | FLOAT | Item length |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `count` | INTEGER | Quantity purchased |
| `variant_price_value` | INTEGER | Unit price in currency base unit |
| `row_total_value` | INTEGER | Line total in currency base unit |

</details>

### Pages

Site pages with SEO and Open Graph metadata.

Table: `pages`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `site_id` (key) | STRING | Webflow site ID |
| `page_id` (key) | STRING | Page ID |
| `last_updated` (key) | TIMESTAMP | Last update time (historization key) |
| `title` | STRING | Page title in the Designer |
| `slug` | STRING | Page slug |
| `published_path` | STRING | Published URL path |
| `locale_id` | STRING | Page locale ID |
| `archived` | BOOLEAN | Whether the page is archived |
| `draft` | BOOLEAN | Whether the page is a draft |
| `can_branch` | BOOLEAN | Whether the page can be branched |
| `is_branch` | BOOLEAN | Whether the page is a branch |
| `branch_id` | STRING | Branch ID |
| `seo_title` | STRING | SEO title tag |
| `seo_description` | STRING | SEO meta description |
| `og_title` | STRING | Open Graph title |
| `og_title_copied` | BOOLEAN | Whether the OG title is copied from the SEO title |
| `og_description` | STRING | Open Graph description |
| `og_description_copied` | BOOLEAN | Whether the OG description is copied from the SEO description |
| `created_on` | TIMESTAMP | Page creation time |

</details>

### Products

E-commerce products.

Table: `products`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `site_id` (key) | STRING | Webflow site ID |
| `product_id` (key) | STRING | Product ID |
| `last_updated` (key) | TIMESTAMP | Last update time (historization key) |
| `cms_locale_id` | STRING | CMS locale ID |
| `name` | STRING | Product name |
| `slug` | STRING | Product slug |
| `description` | STRING | Product description |
| `shippable` | BOOLEAN | Whether the product requires shipping |
| `ec_product_type` | STRING | Product type (physical, digital, service, membership) |
| `tax_category` | STRING | Tax category |
| `default_sku` | STRING | Default SKU ID |
| `sku_properties` | STRING | Variant properties (id, name, enum values) as JSON array string |
| `is_archived` | BOOLEAN | Whether the product is archived |
| `is_draft` | BOOLEAN | Whether the product is a draft |
| `created_on` | TIMESTAMP | Product creation time |
| `last_published` | TIMESTAMP | Last publication time |

</details>

### Products Skus

Product variants (SKUs) with prices.

Table: `products_skus`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `site_id` (key) | STRING | Webflow site ID |
| `sku_id` (key) | STRING | SKU ID |
| `last_updated` (key) | TIMESTAMP | Last update time (historization key) |
| `product_id` | STRING | Parent product ID |
| `cms_locale_id` | STRING | CMS locale ID |
| `name` | STRING | SKU name |
| `slug` | STRING | SKU slug |
| `sku` | STRING | Merchant SKU code |
| `price_unit` | STRING | Price currency (ISO 4217) |
| `compare_at_price_unit` | STRING | Compare-at price currency |
| `sku_values` | STRING | Variant property values as JSON string |
| `billing_method` | STRING | Billing method (one-time or subscription) |
| `subscription_plan` | STRING | Subscription plan settings (interval, frequency, trial, plans) as JSON string |
| `main_image_file_id` | STRING | Main image file ID |
| `created_on` | TIMESTAMP | SKU creation time |
| `last_published` | TIMESTAMP | Last publication time |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `price_value` | INTEGER | Price in currency base unit |
| `compare_at_price_value` | INTEGER | Compare-at (strikethrough) price in currency base unit |

</details>

### Sites

Site settings, domains, locales and time zone.

Table: `sites`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `site_id` (key) | STRING | Webflow site ID |
| `workspace_id` | STRING | Webflow workspace ID |
| `display_name` | STRING | Site display name |
| `short_name` | STRING | Site short name (webflow.io subdomain) |
| `preview_url` | STRING | Site preview image URL |
| `time_zone` | STRING | Site time zone |
| `parent_folder_id` | STRING | Workspace folder ID |
| `custom_domains` | STRING | Custom domains (id, url, lastPublished) as JSON array string |
| `locales` | STRING | Primary and secondary locales as JSON string |
| `data_collection_enabled` | BOOLEAN | Whether data collection is enabled on the site |
| `data_collection_type` | STRING | Data collection type |
| `created_on` | TIMESTAMP | Site creation time |
| `last_published` | TIMESTAMP | Last publication time |

</details>

<!-- End of the pre-built reports -->

## Scheduling

| Setting | Default | Options |
|---|---|---|
| **Frequency** | Daily | Daily, Weekly, Monthly |
| **Sync time** | 4:00 AM | — |
| **Lookback window** | 7 days | 1, 3, 7, 14, 30 days |
| **Historical load** | — | 3, 6, 12 months or custom dates |

{% hint style="info" %}
Webflow tables are not filtered by date: each sync reads the current state of the site. The lookback window and the historical load do not change the data retrieved. `orders`, `orders_purchased_items` and `form_submissions` are replaced at each sync (**delete-insert**). The other tables are **append-only**: each sync adds the rows it reads, which keeps the history of every object.
{% endhint %}

***

## Troubleshooting

<details>

<summary>403 error when entering the token</summary>

The token was most likely generated from the **workspace** settings, or without the required scopes. Generate a new token from the **site** settings (**Apps & integrations > API access**) with read access to Sites, Pages, CMS, Forms and Ecommerce, then paste it again.

</details>

<details>

<summary>I want to sync several sites</summary>

A site token only covers the site it was created on. Generate one token per site and create one connector per site.

</details>

<details>

<summary>The e-commerce tables are empty</summary>

`products`, `products_skus`, `inventory`, `orders` and `orders_purchased_items` are only filled on sites with **Webflow Ecommerce** enabled. Also check that the token has read access to **Ecommerce**.

</details>

<details>

<summary>Historized tables contain several rows for the same object</summary>

This is expected: `pages`, `collections`, `collection_items`, `forms`, `products`, `products_skus`, `sites` and `inventory` are append-only, and each sync adds the rows it reads. To get the latest version of each object, keep the most recent row per primary key (for example the most recent `last_updated` per `page_id`).

</details>

<details>

<summary>Need help?</summary>

Contact QUANTI: support at support@quanti.io or consult our documentation at https://www.quanti.io/learn

</details>

### access_token — Where to find your Webflow site API token

The site API token lets QUANTI: read the data of one Webflow site (pages, CMS, forms, e-commerce). It replaces any login: QUANTI: deduces the site from the token, so there is no site to select afterwards.

**Where to find it**

In Webflow, click the gear icon of the SITE you want to connect, then open Apps & integrations in the left sidebar. In the API access section, click Generate API token, give it read access to Sites, Pages, CMS, Forms and Ecommerce, generate it and copy it. Only site administrators can create one. One token covers one site: to sync several sites, create one token and one connector per site.

**Why it matters**

Generating the token from the WORKSPACE settings instead of the site settings. A workspace token only offers workspace permissions (Workspace, Workspace Members, Libraries) and no access to site data, so the token check fails with a 403 error. Generate a new token from the site's gear icon.
