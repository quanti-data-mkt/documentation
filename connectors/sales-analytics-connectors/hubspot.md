---
description: 'Follow our setup guide to connect Hubspot to QUANTI:'
---

# Hubspot

<a href="https://dbdiagram.io/e/67aa29e6263d6cf9a0a7bd09/67aa2dd5263d6cf9a0a82d44" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Prerequisites

Before connecting HubSpot to QUANTI, ensure you have:

* **HubSpot Account Access**: You need access to a [HubSpot](https://app.hubspot.com/login) account with appropriate permissions
* **Super Admin or Marketing/Sales Hub Access**: Sufficient permissions to authorize third-party applications and access CRM data
* **Active CRM Data**: At least some contacts, deals, or other CRM objects in your HubSpot account
* **Marketing Hub** (Optional): Required for accessing forms and form submission data

***

## Setup Instructions

{% stepper %}
{% step %}
#### Authorize HubSpot Connection

* Click on **Connect to HubSpot**
* You will be redirected to HubSpot's authorization page
* Log in with your HubSpot account credentials
* Review and accept the requested permissions to allow QUANTI to access your HubSpot data
* Select the HubSpot account you want to connect (if you have multiple accounts)
* Click **Grant access** to authorize
{% endstep %}

{% step %}
#### Configure Connector

* **Connector Name**: Enter a unique name for this connector (e.g., "HubSpot CRM - Production")
* **Dataset ID**: Define the BigQuery dataset ID where data will be stored (will be created automatically if it doesn't exist)
{% endstep %}

{% step %}
#### Select Prebuilt reports

* Review the available Prebuilt reports (see section below for details)
* Select the tables you want to synchronize:
  * **Core CRM**: Deals, Contacts, Leads (essential)
  * **Associations**: Deal-Contact, Lead-Contact relationships (recommended for relationship analysis)
  * **Pipeline**: Deal Pipeline stages (recommended for sales funnel analysis)
  * **Marketing**: Forms and Form Submissions (if using HubSpot Marketing Hub)
* Click **Next**
{% endstep %}

{% step %}
#### Finish Setup

* Define a sync period and lookback window
* For the first sync, you have the following options:
  * Activate auto-sync for recurring syncs based on your sync settings by clicking the switch button
  * Launch a historical data recovery by choosing your desired dates in the historical data tab
  * Launch a manual sync immediately by clicking the **Sync now** button
* Wait for the sync to complete, then navigate to your data warehouse to verify that tables are populated
* Check the connector dashboard for sync status and any potential errors
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 8 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

{% hint style="warning" %}
**Dynamic Schema Notice**: Some tables (Deals, Contacts, Leads) have dynamic schemas that depend on the native and custom properties configured in your HubSpot account. The actual fields in these tables will vary based on your HubSpot configuration. All standard HubSpot properties are included, plus any custom properties you've created.
{% endhint %}

### Contacts

The contacts list from your HubSpot account.

Table: `contacts`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `hubspot_id` (key) | INTEGER | HubSpot contact identifier |
| `archived` | BOOLEAN | Whether the contact is archived |

</details>

### Deal Contact Associations

The list of associations between deals and contacts.

Table: `deal_contact`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `deal_id` (key) | INTEGER | Deal identifier from association |
| `contact_id` (key) | INTEGER | Contact identifier from association |

</details>

### Deal Pipeline

The pipeline and current stage of your deals.

Table: `deal_pipeline`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Pipeline unique identifier |
| `label` | STRING | Pipeline display label |
| `display_order` | INTEGER | Pipeline display order |
| `stage_id` (key) | STRING | Stage unique identifier |
| `stage_label` | STRING | Stage display label |
| `stage_display_order` | INTEGER | Stage display order |

</details>

### Deals

The deals list from your HubSpot account.

Table: `deals`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `hubspot_id` (key) | INTEGER | HubSpot deal identifier |
| `archived` | BOOLEAN | Whether the deal is archived |

</details>

### Form Submissions

Form submission events with field values and page context.

Table: `form_submissions`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `form_guid` (key) | STRING | Form unique identifier (foreign key to forms table) |
| `conversion_id` (key) | STRING | Unique identifier for the form submission |
| `submitted_at` | TIMESTAMP | Timestamp when the form was submitted |
| `values` | STRING | Form field values submitted as JSON string |
| `page_url` | STRING | URL of the page where the form was submitted |

</details>

### Forms

Marketing and non-marketing forms configuration and metadata.

Table: `forms`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `portal_id` | INTEGER | HubSpot portal identifier |
| `guid` (key) | STRING | Unique identifier for the form |
| `name` | STRING | Name of the form |
| `form_type` | STRING | Type of the form (marketing, non-marketing) |
| `created_at` | TIMESTAMP | Timestamp when the form was created |
| `updated_at` | TIMESTAMP | Timestamp when the form was last updated |
| `is_published` | BOOLEAN | Whether the form is published |
| `submit_text` | STRING | Text displayed on the submit button |
| `redirect` | STRING | Redirect URL after form submission |
| `captcha_enabled` | BOOLEAN | Whether CAPTCHA is enabled |
| `deletable` | BOOLEAN | Whether the form can be deleted |
| `cloneable` | BOOLEAN | Whether the form can be cloned |
| `editable` | BOOLEAN | Whether the form can be edited |

</details>

### Lead Contact Associations

The list of associations between leads and contacts.

Table: `lead_contact`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `lead_id` (key) | INTEGER | Lead identifier from association |
| `contact_id` (key) | INTEGER | Contact identifier from association |

</details>

### Leads

The leads list from your HubSpot account.

Table: `leads`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `hubspot_id` (key) | INTEGER | HubSpot lead identifier |
| `archived` | BOOLEAN | Whether the lead is archived |

</details>

<!-- End of the pre-built reports -->

## Troubleshooting

<details>

<summary>Connection Issues</summary>

* Verify that your HubSpot account has proper permissions (Super Admin recommended)
* Check that the account is active and not suspended
* Ensure you're authorizing with the correct HubSpot account if you have multiple
* Try disconnecting and reconnecting the HubSpot authorization
* Verify that API access is enabled in your HubSpot account settings

</details>

<details>

<summary>Need Help?</summary>

Contact QUANTI support at [support@quanti.io](mailto:support@quanti.io) or consult our comprehensive documentation at [www.quanti.io/learn](https://www.quanti.io/learn)

</details>

### hubId — Which HubSpot portal this connector reads

Identifies the HubSpot portal (Hub ID) whose CRM data this connector synchronizes; the same value is written to the adAccount column of every synced row.

**Where to find it**

In HubSpot, the top-right account menu shows the Hub ID under your account name, and it appears in every app URL (app.hubspot.com/contacts/<hubId>). QUANTI: reads it automatically from the token returned at authorization — you never type it.

**Why it matters**

Authorizing while your browser is logged into another portal — a sandbox, a partner or agency portal, or a second brand. The consent screen binds the connector to that portal silently: the sync succeeds, the tables fill, and the mismatch only surfaces later as unknown record IDs and a foreign Hub ID in the adAccount column. Log into the intended portal in HubSpot before clicking Continue with HubSpot; switching portal afterwards means creating a new connector, not editing this one.

### scopes — Permissions requested at authorization

The set of HubSpot scopes QUANTI: requests — read access to contacts, deals, leads, companies and their schemas, plus forms and business-intelligence.

**Where to find it**

Listed on the HubSpot consent screen when you click Continue with HubSpot, and afterwards in HubSpot under Settings → Integrations → Connected Apps → QUANTI:.

**Why it matters**

Letting a user without Marketing Hub access grant the consent: the forms scope is not granted, and the Forms and Form Submissions reports fail with a 403 at every run while the CRM tables keep filling normally. The connector looks healthy and those two tables stay empty. Grant access with a Super Admin whose account covers every hub you intend to read.

### form-submissions — Form Submissions depends on Forms

Syncs form submission events — conversion ID, submission timestamp, page URL and submitted field values — for each form in your portal.

**Where to find it**

Selected in the report list at the Prebuilt reports step; in HubSpot, the same data sits under Marketing → Forms, in the submissions tab of each form.

**Why it matters**

Enabling Form Submissions without enabling Forms. Submissions are fetched form by form, from the form GUIDs the Forms report collects during the same run: with Forms disabled there is no GUID list, the run still ends in success, and the form_submissions table stays empty. Keep both enabled — disabling Forms later has the same effect.

### lookback — What the lookback window actually filters

Sets how many days back each scheduled sync re-reads, so records updated after they were first synced are picked up again.

**Where to find it**

Last setup step, next to the sync frequency; editable afterwards in the connector's scheduling settings.

**Why it matters**

Reading it as a window on the close date or the create date. The filter is on hs_lastmodifieddate: a deal created last year and edited yesterday comes back in today's sync, while a deal closed yesterday and untouched since does not. Related limit: HubSpot's search API returns at most 10,000 records per window — the connector bisects the window down to one minute, so a bulk workflow or CSV import that touches more than 10,000 records within the same minute leaves the excess unretrieved.
