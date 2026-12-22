---
description: 'Follow our setup guide to connect Brevo to QUANTI:'
---

# Brevo

<a href="https://dbdiagram.io/e/694c1666b8f7d8688612560d/694c1685b8f7d86886125905" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Prerequisites

To connect Brevo to QUANTI, you need:

* An active [Brevo](https://app.brevo.com) account
* At least one email campaign created

***

## Setup instructions

{% stepper %}
{% step %}
#### Generate an API key

* In Brevo, go to **Settings** > **SMTP & API** > **API Keys & MCP**
* Click **Generate API Key**
* Enter a distinctive name (e.g. "QUANTI Integration") and select **No expiration**
* Click **Generate**
* Copy the value shown in the **API key** field — this is the only time it will be displayed

{% hint style="warning" %}
Do not enable the **Create MCP server API key** toggle. QUANTI requires a standard API key, not an MCP key.
{% endhint %}
{% endstep %}

{% step %}
#### Connect to QUANTI

* In QUANTI, click **Connect to Brevo**
* Paste your API key in the authentication field
* Click **Validate** to confirm the connection
{% endstep %}

{% step %}
#### Connector information

* **Connector Name**: Name your connector. It must be unique.
* **Dataset ID**: Define the ID of the dataset. It must not exist yet, as it will be created and data will be sent there.
{% endstep %}

{% step %}
#### Select prebuilt reports

Review the available prebuilt reports and select the ones you want to activate.
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 6 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Campaigns

Dimension table containing email campaign attributes.

Table: `campaigns`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Campaign ID |
| `name` | STRING | Campaign name |
| `subject` | STRING | Email subject |
| `preview_text` | STRING | Preview text |
| `type` | STRING | Campaign type (classic, trigger, automation) |
| `status` | STRING | Campaign status |
| `scheduled_at` | TIMESTAMP | Scheduled send date |
| `test_sent` | BOOLEAN | Test email sent |
| `ab_testing` | BOOLEAN | A/B testing enabled |
| `subject_a` | STRING | Subject variant A (A/B testing) |
| `subject_b` | STRING | Subject variant B (A/B testing) |
| `split_rule` | INTEGER | Split percentage (A/B testing) |
| `winner_criteria` | STRING | Winner criteria (A/B testing) |
| `winner_delay` | INTEGER | Winner delay (A/B testing) |
| `send_at_best_time` | BOOLEAN | Send at best time enabled |
| `sender_name` | STRING | Sender name |
| `sender_email` | STRING | Sender email |
| `sender_id` | INTEGER | Sender ID |
| `reply_to` | STRING | Reply-to email address |
| `to_field` | STRING | To field |
| `html_content` | STRING | HTML content |
| `share_link` | STRING | Share link URL |
| `tag` | STRING | Campaign tag |
| `created_at` | TIMESTAMP | Creation date |
| `modified_at` | TIMESTAMP | Last modification date |
| `inline_image_activation` | BOOLEAN | Inline images enabled |
| `mirror_active` | BOOLEAN | Mirror page active |
| `recurring` | BOOLEAN | Recurring campaign |
| `header` | STRING | Email header |
| `footer` | STRING | Email footer |
| `params` | STRING | Personalization params (JSON) |
| `utm_campaign` | STRING | UTM campaign value |
| `utm_source` | STRING | UTM source value |
| `utm_medium` | STRING | UTM medium value |
| `attached_files` | STRING | Attached files (JSON array) |
| `recipients_lists` | STRING | Recipient lists IDs (JSON array) |
| `recipients_exclusion_lists` | STRING | Exclusion lists IDs (JSON array) |

</details>

### Contact Lists

Contact lists with their metadata.

Table: `contact_lists`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | List ID |
| `name` | STRING | List name |
| `folder_id` | INTEGER | Parent folder ID |
| `created_at` | TIMESTAMP | Creation date |
| `dynamic_list` | BOOLEAN | Dynamic list flag |

</details>

### Contacts

Contacts with their attributes and subscription status.

Table: `contacts`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Contact ID |
| `email` | STRING | Email address |
| `email_blacklisted` | BOOLEAN | Email blacklisted |
| `sms_blacklisted` | BOOLEAN | SMS blacklisted |
| `created_at` | TIMESTAMP | Creation date |
| `modified_at` | TIMESTAMP | Last modification date |
| `list_ids` | STRING | List IDs (JSON array) |
| `list_unsubscribed` | STRING | Unsubscribed list IDs (JSON array) |
| `attributes` | STRING | Custom attributes (JSON) |

</details>

### Contacts in Lists

Many-to-many relationship between contacts and lists.

Table: `contacts_in_lists`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `list_id` (key) | INTEGER | List ID |
| `contact_id` (key) | INTEGER | Contact ID |
| `email` | STRING | Email address |
| `email_blacklisted` | BOOLEAN | Email blacklisted |
| `sms_blacklisted` | BOOLEAN | SMS blacklisted |
| `modified_at` | TIMESTAMP | Last modification date |
| `attributes` | STRING | Custom attributes (JSON) |
| `created_at` | TIMESTAMP | Contact creation date |
| `list_unsubscribed` | STRING | Unsubscription status for the list |

</details>

## Fact tables

### Campaign Lists Stats

Daily snapshot of mailing list campaign performance.

Table: `campaign_lists_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Campaign ID |
| `list_id` (key) | INTEGER | List ID |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `unique_clicks` | INTEGER | Unique clicks |
| `clickers` | INTEGER | Number of clickers |
| `complaints` | INTEGER | Spam complaints |
| `delivered` | INTEGER | Delivered emails |
| `sent` | INTEGER | Sent emails |
| `soft_bounces` | INTEGER | Soft bounces |
| `hard_bounces` | INTEGER | Hard bounces |
| `unique_views` | INTEGER | Unique views |
| `trackable_views` | INTEGER | Trackable views |
| `unsubscriptions` | INTEGER | Unsubscriptions |
| `viewed` | INTEGER | Total views |
| `apple_mpp_opens` | INTEGER | Apple MPP opens |
| `opens_rate` | FLOAT | Opens rate (%) |
| `deferred` | INTEGER | Deferred emails (unique to campaignStats) |

</details>

### Campaign Stats

Daily snapshot of campaign performance.

Table: `campaign_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Campaign ID |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `unique_clicks` | INTEGER | Unique clicks |
| `clickers` | INTEGER | Number of clickers |
| `complaints` | INTEGER | Spam complaints |
| `delivered` | INTEGER | Delivered emails |
| `sent` | INTEGER | Sent emails |
| `soft_bounces` | INTEGER | Soft bounces |
| `hard_bounces` | INTEGER | Hard bounces |
| `unique_views` | INTEGER | Unique views |
| `trackable_views` | INTEGER | Trackable views |
| `unsubscriptions` | INTEGER | Unsubscriptions |
| `viewed` | INTEGER | Total views |
| `apple_mpp_opens` | INTEGER | Apple MPP opens |
| `opens_rate` | FLOAT | Opens rate (%) |
| `trackable_views_rate` | FLOAT | Trackable views rate (%) |
| `estimated_views` | INTEGER | Estimated views |

</details>

<!-- End of the pre-built reports -->

## Historical data limitation

{% hint style="warning" %}
**`campaign_stats` only covers the last 6 months of data.**

This is an API-level constraint from Brevo: the list campaigns endpoint does not return statistics for events older than 6 months. Campaigns sent before that window will show `NULL` or `0` for all performance metrics — views, clicks, unsubscribes, bounces, etc. — regardless of their actual performance.

**If you need data beyond 6 months, use `campaign_lists_stats` instead.** This table fetches statistics per campaign individually via a dedicated Brevo endpoint, which is not subject to the 6-month restriction and provides full historical coverage.
{% endhint %}

***

## Notes

* **Rate limits**: Brevo enforces a limit of 600 requests per 10 minutes. QUANTI manages this automatically.
* **Incremental sync**: The `contacts` table uses incremental sync — only contacts modified since the last sync are fetched.
* **A/B testing**: Campaign dimensions include full A/B test configuration (subjects, split rule, winner criteria).
* **Custom attributes**: Contact attributes vary by account and are stored as JSON.
* **`deferred` metric**: Only available in `campaign_lists_stats`, not in `campaign_stats`.
* **Deprecated fields**: `totalBlacklisted`, `totalSubscribers`, and `uniqueSubscribers` are deprecated by Brevo and not collected.
* **`clickers` vs `clicks`**: The Brevo API exposes `clickers` (number of unique individuals who clicked at least once) and `unique_clicks` (total unique click count). There is no field named `clicks` in the API response — if you observe a `clicks` column returning `NULL` in your warehouse, it is an unmapped field. Refer to `clickers` or `unique_clicks` depending on the metric you need.
* **Deduplication**: If you use `campaign_stats` or `campaign_lists_stats` in a dashboard or aggregated model, filter on the most recent `_quanti_process_id` to avoid counting duplicate rows from multiple syncs on the same day.
