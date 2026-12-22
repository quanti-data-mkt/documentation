---
description: 'Follow our setup guide to connect Axeptio to QUANTI:'
---

# Axeptio

{% hint style="info" %}
This connector is currently in **beta**. It uses the [Axeptio API](https://swagger-ui.axeptio.eu/) with API key authentication (Client ID + Client Secret).
{% endhint %}

***

## Overview

The Axeptio connector pulls consent management data from your Axeptio account into your data warehouse. It covers the full consent lifecycle — individual consent events, banner configurations, vendor catalogs, account structure, and daily analytics.

Data is split into two types:

* **Dimension tables** (SCD Type 2) — capture changes to banner configurations, projects, organizations, vendors, and catalogs over time using append-only insertion.
* **Stats & events tables** — consent events and daily aggregates refreshed with a configurable lookback window using delete-insert.

***

## Prerequisites

* An active **Axeptio account**
* A valid **Client ID** and **Client Secret** (available in your Axeptio account settings)

***

## Setup Instructions

{% stepper %}
{% step %}
**Enter your API credentials**

Provide your Axeptio **Client ID**, **Client Secret**, and select your **timezone** (used to align consent timestamps with your reporting timezone).
{% endstep %}

{% step %}
**Select your Projects**

Choose one or more Axeptio projects (websites/apps) to sync. Each selected project will be synchronized independently.
{% endstep %}

{% step %}
**Select your Prebuilt reports**

Choose which prebuilt reports to activate. You can enable all reports or select only those relevant to your use case. See the [Prebuilt Reports](#pre-built-reports) section for a description of each table.
{% endstep %}

{% step %}
**Name your connector**

Give the connector a unique name within your QUANTI: project, then click **Create**.
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 12 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

{% hint style="warning" %}
**visitor counts differ between stats tables.** `stats_daily.visitor` **excludes** suspected bots; `stats_summary.visitor`, `stats_by_dimension.visitor` and `stats_by_country.visitor` **include** them. Use `visitor - suspected_bots` to get the bot-free figure from `stats_summary` or `stats_by_country`.
{% endhint %}

{% hint style="warning" %}
**Unique visitors cannot be added up across days.** Axeptio counts unique visitors over the day requested. Summing several days counts a returning visitor once per day, so a weekly or monthly total is higher than the unique visitors Axeptio shows for the same period. This applies to every stats table. The gap stays small over short periods; for unique visitors over a whole period, refer to the Axeptio dashboard.
{% endhint %}

{% hint style="info" %}
**Good to know about `stats_by_country`**

* **UTC days.** This table comes from Axeptio's headless stats API, which has no timezone setting. The other stats tables follow the timezone chosen at setup, so daily totals can differ slightly between them.
* **`consent`, not `accept`.** Full acceptances are named `consent` here; it is the same measure as `accept` in `stats_daily` and `stats_by_dimension`.
* **Summing rows slightly overcounts visitor columns.** `visitor`, `suspected_bots`, `could_interact` and `bounce` are deduplicated within each row only: a visitor seen in two rows on the same day (two countries, devices or banner configurations) counts in both. Event columns (`pageview`, `widget_display`, `interaction`, `consent`, `partial`, `reject`) add up to the same daily totals as Axeptio's summary.
* **Daily unique visitors.** For the number of unique visitors per day, use `stats_summary.visitor`, which is deduplicated over the whole day. Use `stats_by_country` for breakdowns by country, device or banner configuration.
{% endhint %}

## Dimension tables

### Cookies

Cookie consent widget configurations per project (content read from states.<state>.data). Historized on created_at. Steps exploded into child table cookies_steps. Compliance history of the published cookie banner configurations and their steps.

Table: `cookies`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `cookie_configuration_id` (key) | STRING | Unique id of the cookie configuration |
| `created_at` (key) | TIMESTAMP | [Historization key] Creation date of this configuration version |
| `created_by` | STRING | Author of this configuration version |
| `state` | STRING | Active state key (draft, published, default...) |
| `project_id` | STRING | Axeptio project id |
| `language` | STRING | Default language |
| `about_us_id` | STRING | Linked about-us document id |
| `name` | STRING | Internal name |
| `title` | STRING | Display title |
| `groups` | JSON | Group identifiers (JSON) |
| `strings` | JSON | Free-form UI strings (JSON) |
| `a11y_strings` | JSON | Accessibility strings (JSON) |
| `settings` | JSON | Settings object (JSON) |
| `ui_settings` | JSON | UI settings object (JSON) |
| `version` | JSON | Version metadata (JSON) |
| `states` | JSON | Raw states object (JSON) |
| `steps` | SUBRECORDS | Widget steps (exploded into cookies_steps) |

</details>

### Organization Users

Users with access to a given organization. Iterated per organization; user-scoped (empty if no organization). Historized. Audit of access and governance across organizations.

Table: `organization_users`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `organization_id` (key) | STRING | ID of the parent organization |
| `user_id` (key) | STRING | Unique identifier of the user |
| `display_name` (key) | STRING | Display name of the user |
| `email` (key) | STRING | Email address of the user |
| `country` (key) | STRING | User declared country |
| `preferred_language` (key) | STRING | User preferred language |
| `preferred_locale` (key) | STRING | User preferred locale |

</details>

### Organizations

Organizations (billing/account entities) the authenticated user belongs to. User-scoped: empty if the user has no organization. Historized. Track the organizations attached to the account and their subscription over time.

Table: `organizations`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `organization_id` (key) | STRING | Unique identifier of the organization |
| `created_at` | TIMESTAMP | Organization creation date |
| `created_by` | STRING | ID of the user who created the organization (API field: createBy, no d) |
| `company_name` (key) | STRING | Legal company name |
| `country` (key) | STRING | Country of the organization |
| `subscription_status` (key) | STRING | Subscription status (e.g. incomplete, active) |
| `subscription_start_date` (key) | STRING | Subscription start date |
| `subscription_items` | JSON | Subscription line items (JSON) |

</details>

### Projects

Axeptio projects (websites/apps) accessible to the authenticated account; historized on modified_at to track configuration/status changes over time. Track the account projects and their activation state over time.

Table: `projects`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `project_id` (key) | STRING | Unique identifier of the Axeptio project |
| `modified_at` (key) | TIMESTAMP | [Historization key] Last modification date of the project |
| `created_at` | TIMESTAMP | Project creation date |
| `active` | BOOLEAN | Whether the project is currently active |
| `configuration_name` | STRING | Name set in the project configuration |
| `configuration_documents` | JSON | Configuration documents (JSON array) |
| `configuration_processing_activities` | JSON | Configuration processing activities (JSON array) |

</details>

### Vendor Categories

Global catalog of vendor categories used to classify vendor solutions (hierarchical via parent_category). Reference catalog of vendor categories; historized to track catalog changes over time.

Table: `vendor_categories`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `vendor_category_id` (key) | STRING | Unique identifier of the vendor category |
| `created_at` | TIMESTAMP | Creation date of the category |
| `created_by` | STRING | ID of the user who created the category |
| `name` (key) | STRING | Internal machine name of the category |
| `parent_category` (key) | STRING | ID of the parent category, if hierarchical |
| `title` (key) | JSON | Multi-language title (JSON {__lang:{...}}) |
| `description` (key) | JSON | Multi-language description (JSON {__lang:{...}}) |
| `short_description` (key) | JSON | Multi-language short description (JSON {__lang:{...}}) |
| `banner` | JSON | Banner asset reference (JSON) |
| `functional_icon` | JSON | Functional icon asset reference (JSON) |
| `illustrated_icon` | JSON | Illustrated icon asset reference (JSON) |

</details>

### Vendor Solutions

Global catalog of Axeptio-referenced vendor solutions (project-independent reference of trackers with IAB id, categories and consent exemption). Reference catalog of vendor solutions to enrich consent and cookie data; historized to track catalog changes over time.

Table: `vendor_solutions`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `vendor_solution_id` (key) | STRING | Unique identifier of the vendor solution |
| `created_at` | TIMESTAMP | Creation date of the vendor solution entry |
| `created_by` | STRING | ID of the user who created the entry |
| `creator_display_name` | STRING | Display name of the creator |
| `creator_email` | STRING | Email of the creator |
| `creator_id` | STRING | ID of the creator (read from creator._id). Currently empty: the Axeptio API does not return it. Use created_by instead. |
| `categories` | JSON | Category names (JSON array) |
| `category_ids` | JSON | Category IDs (JSON array) |
| `company_id` (key) | STRING | ID of the company behind the vendor |
| `consent_exemption` (key) | BOOLEAN | Whether the vendor is exempt from consent requirements |
| `iab_id` (key) | INTEGER | IAB Global Vendor List ID, if applicable (0 = not applicable) |
| `logo` | JSON | Logo asset reference (JSON) |
| `name` (key) | STRING | Internal machine name of the vendor solution |
| `title` (key) | JSON | Multi-language title (JSON {__lang:{...}}) |
| `long_description` (key) | JSON | Multi-language long description (JSON {__lang:{...}}) |
| `short_description` (key) | JSON | Multi-language short description (JSON {__lang:{...}}) |
| `policy_url` (key) | JSON | Multi-language privacy policy URL (JSON {__lang:{...}}) |
| `website` (key) | JSON | Multi-language website URL (JSON {__lang:{...}}) |
| `enabled` | BOOLEAN | Whether the vendor solution is enabled in the catalog |

</details>

### Vendors

Custom vendors (third-party trackers) declared manually per project (distinct from the global Axeptio catalog). Track custom vendors declared per project; historized to keep the change history.

Table: `vendors`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `vendor_id` (key) | STRING | Unique identifier of the custom vendor |
| `project_id` (key) | STRING | ID of the project this custom vendor belongs to |
| `created_at` | TIMESTAMP | Creation date of the vendor declaration |
| `created_by` | STRING | ID of the user who created the vendor |
| `creator_display_name` | STRING | Display name of the creator |
| `creator_email` | STRING | Email of the creator |
| `creator_id` | STRING | ID of the creator (read from creator._id). Currently empty: the Axeptio API does not return it. Use created_by instead. |
| `name` (key) | STRING | Internal machine name of the vendor |
| `title` (key) | STRING | Display title of the vendor |
| `domain` (key) | STRING | Domain associated with the vendor cookies |
| `type` (key) | STRING | Vendor type |
| `policy_url` (key) | STRING | URL to the vendor privacy policy |
| `short_description` (key) | STRING | Short description of the vendor |
| `long_description` (key) | STRING | Long description of the vendor |

</details>

## Fact tables

### Consents

Individual consent events per project (flat event log). start/end required on the API; one row per event. IPs and technical headers excluded for GDPR (only country + origin kept). Consent proof register: who accepted/refused what and when, per project.

Table: `consents`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Event day |
| `event_id` (key) | STRING | Unique event id (_id) |
| `project_id` | STRING | Axeptio project id |
| `token` | STRING | Visitor token (pseudonymous visitor id) |
| `collection` | STRING | Service/collection (cookies, contractsV2...) |
| `identifier` | STRING | Config identifier active at the event |
| `accept` | BOOLEAN | Whether the visitor accepted at this event |
| `created_at` | TIMESTAMP | Event timestamp |
| `country` | STRING | Visitor country (cf-ipcountry) — non identifying |
| `origin` | STRING | Origin (site/domain) of the consent |
| `value` | JSON | Raw value payload (JSON) |
| `preferences` | JSON | Granular consent state: config + vendors map (JSON) |

</details>

### Stats By Country

Daily consent stats per country, device and banner configuration, from the Axeptio headless stats API (UTC days). Compare consent choices and the banner funnel across countries, devices and banner configurations.

Table: `stats_by_country`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day the stats are aggregated on, in UTC. The headless API has no timezone setting, unlike the other stats_* tables which follow the connector timezone, so daily totals can differ slightly from them. |
| `project_id` (key) | STRING | Axeptio project id (from request context) |
| `country` (key) | STRING | Visitor country, ISO 3166-1 alpha-2 code |
| `device` (key) | STRING | Device segment (desktop, mobile, tablet) |
| `config_version` (key) | STRING | Cookie configuration id the visitor was served |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `pageview` | INTEGER | Pageviews |
| `visitor` | INTEGER | Unique visitors for this row, INCLUDING suspected bots (same basis as stats_summary.visitor). A visitor seen in two rows (two devices, countries or configurations) counts in both, so summing rows slightly overcounts: +0.09% on 2026-11-29 for one project. |
| `suspected_bots` | INTEGER | Visitors Axeptio flagged as bots, already counted in visitor |
| `could_interact` | INTEGER | Visitors who could interact with the consent banner |
| `widget_display` | INTEGER | Consent banner displays |
| `interaction` | INTEGER | Banner interactions (any choice made) |
| `consent` | INTEGER | Full consent acceptances (same measure as accept in the other stats_* tables) |
| `partial` | INTEGER | Partial consents |
| `reject` | INTEGER | Consent refusals |
| `bounce` | INTEGER | Visitors who left without interacting with the banner |
| `quick_bounce` | INTEGER | Visitors who left quickly without interacting with the banner |

</details>

### Stats By Dimension

The number of visitors who accepted, partially accepted, or refused the consent banner each day, broken down by device type. Compare consent choices across devices.

Table: `stats_by_dimension`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day the stats are aggregated on (request date, in the connector timezone) |
| `project_id` (key) | STRING | Axeptio project id (from request context) |
| `device` (key) | STRING | Device segment (desktop, mobile, tablet, smarttv...) |
| `host` | STRING | Host the consent was collected on. Only served on some rows (observed on the device=other bucket), null on the main device rows. |
| `config` | STRING | Cookie configuration id the consent was collected under. Only served on some rows (observed on the device=other bucket), null on the main device rows. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `visitor` | INTEGER | Unique visitors for this device on that day, INCLUDING suspected bots (same basis as stats_summary, not as stats_daily). Deduplicated per device, so summing devices slightly exceeds the daily total for visitors seen on two devices. |
| `new_visitor` | INTEGER | New visitors for this device on that day, suspected bots included. |
| `accept` | INTEGER | Full consent acceptances |
| `partial` | INTEGER | Partial consents |
| `reject` | INTEGER | Consent refusals |
| `consent_rate` | FLOAT | Consent rate for this dimension value |

</details>

### Stats Daily

The number of visitors who accepted, partially accepted, or refused the consent banner each day, along with the traffic volume behind those choices. Measure the volume of consent choices collected every day.

Table: `stats_daily`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Date of the metrics |
| `project_id` (key) | STRING | Axeptio project id (from request context) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `accept` | INTEGER | Full consent acceptances |
| `partial` | INTEGER | Partial (granular) consents |
| `reject` | INTEGER | Consent refusals |
| `visitor` | INTEGER | Unique visitors on that day, EXCLUDING suspected bots. Not comparable to stats_summary.visitor / stats_by_dimension.visitor, which count bots in: on 2026-08-10 this field was 5941 against 9254, the 3313 gap being the suspectedBots of globalStats. Deduplicated over the day, so summing days overcounts returning visitors. |
| `new_visitor` | INTEGER | New visitors on that day. Unlike visitor, this one INCLUDES suspected bots, which is why it can exceed visitor on the same row (7681 against 5941 on 2026-08-10). Axeptio's own inconsistency, not a mapping error. |

</details>

### Stats Summary

The consent banner KPIs for each day: consent rate, opt-in rate, interaction rate and quick bounce rate, with a mobile vs desktop split, plus the traffic they are computed on. Follow how well the consent banner converts, day after day.

Table: `stats_summary`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day the stats are aggregated on (request date, in the connector timezone) |
| `project_id` (key) | STRING | Axeptio project id (from request context) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `pageview` | INTEGER | Pageviews over the window |
| `visitor` | INTEGER | Unique visitors on that day, INCLUDING the suspected_bots counted in the next column. Subtract it to match stats_daily.visitor, which filters bots out. Deduplicated over the day, so summing days overcounts returning visitors. |
| `suspected_bots` | INTEGER | Visitors Axeptio flagged as bots on that day, already counted in the visitor column above. Subtracting it gives the bot-free figure stats_daily.visitor reports: 9254 - 3313 = 5941 on 2026-08-10. |
| `consent_rate` | FLOAT | Overall consent rate |
| `interaction_rate` | FLOAT | Overall banner interaction rate |
| `opt_in_rate` | FLOAT | Overall opt-in rate |
| `interaction_rate_mobile` | FLOAT | Interaction rate mobile |
| `consent_rate_mobile` | FLOAT | Consent rate mobile |
| `interaction_rate_desktop` | FLOAT | Interaction rate desktop |
| `consent_rate_desktop` | FLOAT | Consent rate desktop |
| `quick_bounce_rate` | FLOAT | Quick bounce rate |

</details>

<!-- End of the pre-built reports -->

## Scheduling

| Setting | Options |
|---|---|
| **Frequency** | Daily (recommended) or Weekly |
| **Lookback window** | 1, 3, 5, 7, 14, 30, or 90 days (default: 5) |
| **Historical load** | Up to 365 days (1, 3, or 6 month quick options) |

{% hint style="info" %}
Stats and event tables (`consents`, `stats_daily`, `stats_summary`, `stats_by_dimension`, `stats_by_country`) use a **delete-insert** strategy on the lookback window. Dimension tables (`cookies`, `projects`, `organizations`, etc.) use **append-only** insertion — a new row is added each time the record changes.
{% endhint %}

***

## Troubleshooting

<details>

<summary>Authentication error on first connection</summary>

Double-check that your **Client ID** and **Client Secret** are copied correctly from your Axeptio account settings. Credentials are case-sensitive. If the error persists, regenerate your API credentials in Axeptio and update the connector from its **Settings** tab.

</details>

<details>

<summary>consents table is empty after the first run</summary>

The `consents` table requires a `start` and `end` date on the API. On the first run, QUANTI: uses the configured lookback window. If your account has no consent events in that window, the table will be empty. Extend the lookback window or trigger a historical load to pull older data.

</details>

<details>

<summary>organization_users or organizations tables are empty</summary>

These tables are user-scoped and only populated if the authenticated account belongs to at least one organization. If you connected with a personal (non-organization) account, these tables will remain empty.

</details>

<details>

<summary>stats_by_country is empty</summary>

When Axeptio refuses access to its stats for a project, QUANTI: logs a warning and leaves the table empty for that project; the other tables keep syncing. Check with Axeptio that the statistics option is enabled on your plan for that project.

</details>

<details>

<summary>Stats show a discrepancy with the Axeptio dashboard</summary>

Axeptio applies late attribution corrections within a short window. Use a lookback of at least 5 days. Also note that `stats_daily.visitor` excludes bots while `stats_summary.visitor` includes them — make sure you are comparing like-for-like figures. `stats_by_country` is bucketed on UTC days, so its daily totals can differ from the other stats tables if your connector uses another timezone.

</details>

<details>

<summary>Visitor totals are higher than in the Axeptio dashboard</summary>

Two effects add up, and both only affect visitor columns (`visitor`, `suspected_bots`, `could_interact`, `bounce`):

* **Within a day**, summing the rows of `stats_by_country` counts a visitor once per country, device and banner configuration they were seen in. Use `stats_summary.visitor` for daily unique visitors.
* **Across several days**, summing daily rows counts a returning visitor once per day. The connector stores daily figures, so unique visitors over a whole period cannot be rebuilt from them.

Event counts (pageviews, banner displays, interactions, consents, refusals) are not affected and match the Axeptio dashboard.

</details>

<details>

<summary>Need help?</summary>

Contact QUANTI: support at support@quanti.io or consult our documentation at https://www.quanti.io/learn

</details>
