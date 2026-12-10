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

Choose which prebuilt reports to activate. You can enable all reports or select only those relevant to your use case. See the [Prebuilt Reports](#prebuilt-reports) section for a description of each table.
{% endstep %}

{% step %}
**Name your connector**

Give the connector a unique name within your QUANTI: project, then click **Create**.
{% endstep %}
{% endstepper %}

***

## Prebuilt Reports

The connector provides **13 prebuilt tables** organized into five groups: consent events, banner configuration, account structure, vendor catalog, and daily analytics.

### Data model

<a href="https://dbdiagram.io/e/6a9ad2b050ad2c46dc41cbd5/6a9ad2fb5450bea1bef0b272" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

```mermaid
erDiagram
    consents {
        date date PK
        string event_id PK
        string project_id
        string token
        string collection
        string identifier
        boolean accept
        timestamp created_at
        string country
        string origin
        json value
        json preferences
    }
    cookies {
        string cookie_configuration_id PK
        timestamp created_at PK
        string state
        string project_id
        string language
        string name
        string title
        json groups
        json settings
    }
    cookies_steps {
        string cookie_configuration_id PK
        string step_name PK
        string label
        string layout
        boolean has_vendors
        boolean allow_opt_out
        json strings
        json vendors
    }
    projects {
        string project_id PK
        timestamp modified_at PK
        timestamp created_at
        boolean active
        string configuration_name
    }
    organizations {
        string organization_id PK
        timestamp created_at
        string company_name
        string country
        string subscription_status
    }
    organization_users {
        string organization_id PK
        string user_id PK
        string display_name
        string email
        string country
        string preferred_language
    }
    vendors {
        string vendor_id PK
        string project_id PK
        timestamp created_at
        string name
        string title
        string domain
        string type
        string policy_url
    }
    vendor_categories {
        string vendor_category_id PK
        string name
        string parent_category
        json title
        json description
    }
    vendor_solutions {
        string vendor_solution_id PK
        string company_id
        integer iab_id
        boolean consent_exemption
        string name
        json title
        json short_description
        json policy_url
    }
    stats_daily {
        date date PK
        string project_id PK
        integer accept
        integer partial
        integer reject
        integer visitor
        integer new_visitor
    }
    stats_summary {
        date date PK
        string project_id PK
        integer pageview
        integer visitor
        integer suspected_bots
        float consent_rate
        float interaction_rate
        float opt_in_rate
        float quick_bounce_rate
    }
    stats_by_dimension {
        date date PK
        string project_id PK
        string device PK
        integer visitor
        integer accept
        integer partial
        integer reject
        float consent_rate
    }
    stats_by_country {
        date date PK "UTC day"
        string project_id PK
        string country PK "ISO 3166-1 alpha-2"
        string device PK
        string config_version PK
        integer pageview
        integer visitor
        integer suspected_bots
        integer could_interact
        integer widget_display
        integer interaction
        integer consent
        integer partial
        integer reject
        integer bounce
        integer quick_bounce
    }

    projects ||--o{ consents : "project_id"
    projects ||--o{ cookies : "project_id"
    projects ||--o{ vendors : "project_id"
    projects ||--o{ stats_daily : "project_id"
    projects ||--o{ stats_summary : "project_id"
    projects ||--o{ stats_by_dimension : "project_id"
    projects ||--o{ stats_by_country : "project_id"
    cookies ||--o{ cookies_steps : "cookie_configuration_id"
    organizations ||--o{ organization_users : "organization_id"
    vendor_categories ||--o{ vendor_categories : "parent_category"
    vendor_categories }o--o{ vendor_solutions : "category_ids"
```

### Consent Events

| Table | Description |
|---|---|
| `consents` | Individual consent events per project — one row per event. Contains accept/refuse choice, visitor token (pseudonymous), collection type, origin domain, country, and granular preferences. Refreshed daily by delete-insert. |

### Banner Configuration

| Table | Description |
|---|---|
| `cookies` | Cookie consent widget configurations per project — historized on `created_at` (SCD Type 2). Tracks name, state (draft/published), language, groups, strings, and UI settings. |
| `cookies_steps` | Steps of the cookie consent widget — one row per step of a parent `cookies` configuration. Joined to `cookies` on `cookie_configuration_id`. Inherits the same append insert rule. |

### Account Structure

| Table | Description |
|---|---|
| `projects` | Axeptio projects (websites/apps) accessible to the connected account — historized on `modified_at` to track configuration and activation changes over time. |
| `organizations` | Organizations (billing entities) the authenticated user belongs to — historized to track subscription status changes over time. |
| `organization_users` | Users with access to each organization — historized. Useful for access auditing and governance. |

### Vendor Catalog

| Table | Description |
|---|---|
| `vendors` | Custom vendors (third-party trackers) declared manually per project — historized to keep the full change history. Distinct from the global Axeptio catalog. |
| `vendor_categories` | Global catalog of vendor categories used to classify vendor solutions. Hierarchical via `parent_category`. Historized. |
| `vendor_solutions` | Global catalog of Axeptio-referenced vendor solutions, with IAB Global Vendor List ID, consent exemption flag, and multi-language descriptions. Historized. |

### Daily Analytics

Stats tables provide **daily metrics per project**, refreshed by delete-insert on the lookback window.

| Table | Description |
|---|---|
| `stats_daily` | Daily consent volume: accepts, partial consents, refusals, and unique visitors (bots excluded). |
| `stats_summary` | Daily consent KPIs: consent rate, opt-in rate, interaction rate, quick bounce rate, with mobile/desktop split. Also exposes `suspected_bots` (already counted in `visitor`). |
| `stats_by_dimension` | Daily consent stats broken down by device type (desktop, mobile, tablet, smarttv…). Summing devices slightly exceeds the daily total for visitors seen on multiple devices. |
| `stats_by_country` | Daily consent stats per **country**, device and banner configuration, with the full banner funnel: pageviews, visitors, banner displays, visitors who could interact, interactions, consent choices (full, partial, refusal) and bounces. Days are in **UTC**. |

{% hint style="warning" %}
**visitor counts differ between stats tables.** `stats_daily.visitor` **excludes** suspected bots; `stats_summary.visitor`, `stats_by_dimension.visitor` and `stats_by_country.visitor` **include** them. Use `visitor - suspected_bots` to get the bot-free figure from `stats_summary` or `stats_by_country`.
{% endhint %}

{% hint style="warning" %}
**Unique visitors cannot be added up across days.** Axeptio counts unique visitors over the day requested. Summing several days counts a returning visitor once per day, so a weekly or monthly total is higher than the unique visitors Axeptio shows for the same period. This applies to every stats table. The gap stays small over short periods; for unique visitors over a whole period, refer to the Axeptio dashboard.
{% endhint %}

#### stats\_by\_country

**Dimensions**

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Day the stats are aggregated on, in **UTC** |
| `project_id` | STRING | Axeptio project id |
| `country` | STRING | Visitor country, ISO 3166-1 alpha-2 code |
| `device` | STRING | Device segment (desktop, mobile, tablet) |
| `config_version` | STRING | Cookie configuration id the visitor was served |

**Metrics**

| Column | Type | Description |
|---|---|---|
| `pageview` | INTEGER | Pageviews |
| `visitor` | INTEGER | Unique visitors within the row (country, device and banner configuration), suspected bots included |
| `suspected_bots` | INTEGER | Visitors flagged as bots by Axeptio, already counted in `visitor` |
| `could_interact` | INTEGER | Visitors who could interact with the consent banner |
| `widget_display` | INTEGER | Consent banner displays |
| `interaction` | INTEGER | Banner interactions (any choice made) |
| `consent` | INTEGER | Full consent acceptances — same measure as `accept` in the other stats tables |
| `partial` | INTEGER | Partial consents |
| `reject` | INTEGER | Consent refusals |
| `bounce` | INTEGER | Visitors who left without interacting with the banner |
| `quick_bounce` | INTEGER | Visitors who left quickly without interacting with the banner |

{% hint style="info" %}
**Good to know about `stats_by_country`**

* **UTC days.** This table comes from Axeptio's headless stats API, which has no timezone setting. The other stats tables follow the timezone chosen at setup, so daily totals can differ slightly between them.
* **`consent`, not `accept`.** Full acceptances are named `consent` here; it is the same measure as `accept` in `stats_daily` and `stats_by_dimension`.
* **Summing rows slightly overcounts visitor columns.** `visitor`, `suspected_bots`, `could_interact` and `bounce` are deduplicated within each row only: a visitor seen in two rows on the same day (two countries, devices or banner configurations) counts in both. Event columns (`pageview`, `widget_display`, `interaction`, `consent`, `partial`, `reject`) add up to the same daily totals as Axeptio's summary.
* **Daily unique visitors.** For the number of unique visitors per day, use `stats_summary.visitor`, which is deduplicated over the whole day. Use `stats_by_country` for breakdowns by country, device or banner configuration.
{% endhint %}

#### Computing consent rates

`stats_by_country` stores counts only. Rates are not additive: sum the counts over the scope you need (day, period, country, device…), then divide. Axeptio computes its rates as follows:

| Rate | Formula |
|---|---|
| Interaction rate | `interaction / could_interact` |
| Consent rate | `(consent + partial) / interaction` |
| Opt-in rate | `(consent + partial) / could_interact` |
| Bounce rate | `bounce / visitor` |
| Quick bounce rate | `quick_bounce / visitor` |

Consent rate only uses event columns, so it matches Axeptio exactly. Rates that divide by a visitor column (interaction rate, opt-in rate, bounce rate, quick bounce rate) can differ slightly when computed on summed rows, for the reasons above.

***

<a href="https://dbdiagram.io/e/6a9ad2b050ad2c46dc41cbd5/6a9ad2fb5450bea1bef0b272" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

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

Contact QUANTI: support at support@quanti.io or consult our documentation at https://docs.quanti.io

</details>
