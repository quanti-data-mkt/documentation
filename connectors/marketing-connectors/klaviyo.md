# Klaviyo

<a href="https://dbdiagram.io/e/69a05c95a3f0aa31e132e756/69a05df0a3f0aa31e13313b7" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Prerequisites

Before connecting Klaviyo to QUANTI, ensure you have:

* **Klaviyo Account**: An active Klaviyo account with at least one campaign sent
* **API Key**: A Private API Key with read access — generate it from **Klaviyo > Account > Settings > API Keys**
* **Permissions**: The key must have read permissions on Campaigns, Lists, Segments, Profiles, and Metrics

***

## Setup Instructions

{% stepper %}
{% step %}
#### Authorize Klaviyo Connection

* Click on **Connect to Klaviyo**
* Enter your Klaviyo Private API Key
* Click **Connect** to validate the connection
{% endstep %}

{% step %}
#### Select Prebuilt reports

* Review the available Prebuilt reports (see section below for details)
* All tables are selected by default — you can deselect tables you don't need
* Recommended: Keep all tables enabled for complete email marketing analytics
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

This connector comes with 5 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Campaigns

Email marketing campaigns with targeting and scheduling details. Track email campaigns, their configuration, audiences, and send status for marketing performance analysis.

Table: `campaign`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` (key) | STRING | Klaviyo account ID |
| `id` (key) | STRING | Campaign unique identifier |
| `name` | STRING | Campaign name |
| `status` | STRING | Campaign status (Draft, Scheduled, Sending, Sent, Paused, Canceled) |
| `archived` | BOOLEAN | Whether the campaign is archived |
| `channel` | STRING | Communication channel (email) |
| `created_at` | TIMESTAMP | Campaign creation timestamp |
| `scheduled_at` | TIMESTAMP | Scheduled send timestamp |
| `send_time` | TIMESTAMP | Actual send timestamp |
| `updated_at` | TIMESTAMP | Last update timestamp |
| `audiences` | STRING | JSON array of targeted lists and segments |
| `send_options` | STRING | JSON object with send configuration details |
| `tracking_options` | STRING | JSON object with tracking settings |

</details>

### Lists

Contact lists for email marketing segmentation. Organize and manage contact lists for targeted email campaigns.

Table: `list`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` (key) | STRING | Klaviyo account ID |
| `id` (key) | STRING | List unique identifier |
| `name` | STRING | List name |
| `created` | TIMESTAMP | List creation timestamp |
| `updated` | TIMESTAMP | Last update timestamp |
| `opt_in_process` | STRING | Opt-in process type (single_opt_in or double_opt_in) |

</details>

### Profiles

Customer profiles with contact information and attributes. Store and manage customer contact data, preferences and custom attributes for personalization.

Table: `profile`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` (key) | STRING | Klaviyo account ID |
| `id` (key) | STRING | Profile unique identifier |
| `email` | STRING | Email address |
| `phone_number` | STRING | Phone number |
| `external_id` | STRING | External system identifier |
| `first_name` | STRING | First name |
| `last_name` | STRING | Last name |
| `organization` | STRING | Organization name |
| `title` | STRING | Job title |
| `image` | STRING | Profile image URL |
| `created` | TIMESTAMP | Profile creation timestamp |
| `updated` | TIMESTAMP | Last update timestamp |
| `location` | STRING | JSON object with location details |
| `properties` | STRING | JSON object with custom profile attributes |
| `subscriptions` | STRING | JSON object with subscription status by channel |

</details>

### Segments

Dynamic audience segments based on rules and conditions. Define and manage dynamic segments for automated targeting and personalization.

Table: `segment`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` (key) | STRING | Klaviyo account ID |
| `id` (key) | STRING | Segment unique identifier |
| `name` | STRING | Segment name |
| `created` | TIMESTAMP | Segment creation timestamp |
| `updated` | TIMESTAMP | Last update timestamp |
| `definition` | STRING | JSON object with segmentation rules |
| `is_active` | BOOLEAN | Whether the segment is active |
| `is_processing` | BOOLEAN | Whether the segment is currently processing |

</details>

## Fact tables

### Campaign Performance

Aggregated campaign metrics with delivery and engagement rates. Analyze campaign effectiveness with aggregated performance metrics and calculated rates.

Table: `campaign_performance_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` (key) | STRING | Klaviyo account ID |
| `campaign_id` (key) | STRING | Campaign unique identifier |
| `campaign_name` | STRING | Campaign name |
| `send_date` | DATE | Campaign send date |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `recipients` | INTEGER | Total recipients (sent to) |
| `delivered` | INTEGER | Successfully delivered |
| `opened` | INTEGER | Email opens + Push opens |
| `opened_unique` | INTEGER | Unique email opens + Unique push opens |
| `clicked` | INTEGER | Email clicks + SMS clicks |
| `clicked_unique` | INTEGER | Unique email clicks + Unique SMS clicks |
| `unsubscribed` | INTEGER | Unique unsubscribes |
| `spam_complaints` | INTEGER | Spam complaints |
| `open_rate` | FLOAT | Open rate (opened / delivered) |
| `click_rate` | FLOAT | Click rate (clicked / delivered) |
| `bounce_rate` | FLOAT | Bounce rate (bounced / recipients) |
| `unsubscribe_rate` | FLOAT | Unsubscribe rate (unsubscribed / delivered) |

</details>

<!-- End of the pre-built reports -->
