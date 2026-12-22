---
description: 'Follow our setup guide to connect Google Business Profile to QUANTI:'
---

# Google Business Profile

<a href="https://dbdiagram.io/e/6a0c63899f1f8ec47b5182ca/6a0c63e99f1f8ec47b518a1d" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Prerequisites

To connect Google Business Profile to QUANTI, you need:

* A [Google Business Profile](https://business.google.com) account with at least one verified location
* A Google account with **Owner** or **Manager** access to the Business Profile

***

## Setup instructions

{% stepper %}
{% step %}
#### Authorize your Google account

* Click **Continue with Google**
* You will be redirected to Google's authorization page
* Log in with your Google account credentials
* Review and accept the requested permissions
* You will be redirected back to QUANTI automatically
{% endstep %}

{% step %}
#### Select your Business Account

Select the Business Account you want to sync. Each Business Account can contain multiple locations.

{% hint style="info" %}
Only one Business Account can be selected per connector. To sync multiple Business Accounts, create one connector per account.
{% endhint %}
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

### Locations

Business location information with address, categories, hours and metadata. Maintain an up-to-date catalogue of all business locations with their addresses, categories, opening hours, and Google metadata. Enables location-level analysis and serves as the reference table for Reviews and Performance Metrics.

Table: `location`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `name` (key) | STRING | Unique Google identifier (format: locations/{location_id}) |
| `language_code` | STRING | Language of the location (immutable) |
| `store_code` | STRING | External unique identifier for your own systems |
| `title` | STRING | Location name as displayed on the storefront |
| `primary_phone` | STRING | Primary phone number |
| `additional_phones` | STRING | Additional phone numbers (JSON array) |
| `primary_category_name` | STRING | Primary category ID (e.g. gcid:restaurant) |
| `primary_category_display_name` | STRING | Primary category display name |
| `additional_categories` | STRING | Additional categories (JSON array) |
| `storefront_address_region_code` | STRING | Country/region code (e.g. FR, US) |
| `storefront_address_postal_code` | STRING | Postal code |
| `storefront_address_administrative_area` | STRING | State, province, or department |
| `storefront_address_locality` | STRING | City (e.g. Paris) |
| `storefront_address_address_lines` | STRING | Unstructured address lines (JSON array) |
| `website_uri` | STRING | Website URL of the location |
| `regular_hours` | STRING | Regular opening hours (JSON object) |
| `special_hours` | STRING | Special hours for holidays and exceptions (JSON object) |
| `latlng_latitude` | FLOAT | Latitude (-90.0 to +90.0) |
| `latlng_longitude` | FLOAT | Longitude (-180.0 to +180.0) |
| `open_info_status` | STRING | Opening status (OPEN, CLOSED, etc.) |
| `metadata` | STRING | Full metadata object (placeId, mapsUri, canDelete, etc.) as JSON |
| `profile_description` | STRING | Merchant-provided description of the location |
| `labels` | STRING | Custom tags not visible to customers (JSON array) |
| `service_items` | STRING | Services offered by the merchant (JSON array) |

</details>

### Reviews

Customer reviews with ratings, comments and merchant replies. Track customer reviews across all locations, monitor ratings and merchant response rates. Enables sentiment analysis and identification of improvement areas.

Table: `review`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `name` (key) | STRING | Resource name (format: accounts/{accountId}/locations/{locationId}/reviews/{reviewId}) |
| `review_id` (key) | STRING | Unique encrypted review identifier |
| `location_id` | STRING | Location identifier extracted from name (for join with location table) |
| `star_rating` | STRING | Star rating (ONE, TWO, THREE, FOUR, FIVE) |
| `comment` | STRING | Review text |
| `create_time` | TIMESTAMP | Review creation timestamp (ISO 8601) |
| `update_time` | TIMESTAMP | Review last update timestamp (ISO 8601) |
| `reviewer_display_name` | STRING | Reviewer display name |
| `reviewer_profile_photo_url` | STRING | Reviewer profile photo URL |
| `reviewer_is_anonymous` | BOOLEAN | Whether the reviewer is anonymous |
| `review_reply_comment` | STRING | Merchant reply text |
| `review_reply_update_time` | TIMESTAMP | Merchant reply last update timestamp (ISO 8601) |

</details>

## Fact tables

### Location Insight

Daily performance metrics by location (impressions, clicks, actions). Analyze daily performance of business locations including impressions on Search and Maps, call clicks, website clicks, direction requests, and bookings. One row per location per day per metric (denormalized structure).

Table: `location_insight`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `location_id` (key) | STRING | Location identifier (extracted from API path parameter) |
| `date` (key) | DATE | Report date |
| `daily_metric` (key) | STRING | Metric type (BUSINESS_IMPRESSIONS_DESKTOP_MAPS, CALL_CLICKS, WEBSITE_CLICKS, etc.) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `value` | INTEGER | Metric value for this day |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Lookback window**: Default lookback is **7 days**. Metrics and reviews are re-synced over the lookback window to capture retroactive updates.
* **Historical data**: Up to **18 months** (540 days) of history can be loaded on initial setup.
* **`location_insight` granularity**: Metrics are stored in a narrow (unpivoted) format — one row per metric per day per location. Use a pivot in your BI tool or a SQL `CASE WHEN` to reshape the data by metric type.
