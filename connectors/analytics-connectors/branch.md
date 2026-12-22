---
description: 'Follow our setup guide to connect Branch to QUANTI:'
---

# Branch

{% hint style="info" %}
Sync your Branch mobile attribution data (daily clicks, installs and app opens) into your warehouse for campaign performance, install and engagement analysis.
{% endhint %}

***

## Prerequisites

* A Branch user with the **Aggregate Data** access level.

***

## Authentication

The connector uses an **Access Token** and your numeric **App ID** to read the analytics data export APIs. The setup screen also asks for your **Branch Key** and **Branch Secret**.

***

## Setup Instructions

{% stepper %}
{% step %}
**Enter your Branch credentials**

Enter your **Branch Key** and **Branch Secret** (Branch Dashboard > **Account Settings > Profile**), and your **Access Token** (**Configuration > Security & Access > Credentials**).
{% endstep %}

{% step %}
**Enter your App ID**

Enter the numeric **App ID** of your application, found in **Settings > Profile > About your app**.
{% endstep %}

{% step %}
**Choose your reports**

Choose the reports to enable.
{% endstep %}
{% endstepper %}

***

## Data Model

```mermaid
erDiagram
    clicks {
        STRING ad_partner PK
        STRING campaign PK
        STRING os PK
        STRING country_code PK
        INTEGER total_count
    }
    installs {
        STRING ad_partner PK
        STRING campaign PK
        STRING os PK
        STRING country_code PK
        INTEGER total_count
    }
    opens {
        STRING os PK
        STRING country_code PK
        INTEGER total_count
    }
```

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 3 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

### App Opens

Daily app opens grouped by OS and country.

Table: `opens`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `os` (key) | STRING | Operating system of the device (IOS or ANDROID) |
| `country_code` (key) | STRING | ISO 3166-1 alpha-2 country code of the user |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `total_count` | INTEGER | Total number of app opens for this dimension combination |

</details>

### Clicks

Daily clicks grouped by ad partner, campaign, OS and country.

Table: `clicks`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_partner` (key) | STRING | Advertising partner / network name (e.g. Facebook Ads, Google Ads) |
| `campaign` (key) | STRING | Campaign name as reported by the ad network |
| `os` (key) | STRING | Operating system of the device (IOS or ANDROID) |
| `country_code` (key) | STRING | ISO 3166-1 alpha-2 country code of the user |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `total_count` | INTEGER | Total number of clicks for this dimension combination |

</details>

### Installs

Daily attributed installs grouped by ad partner, campaign, OS and country.

Table: `installs`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_partner` (key) | STRING | Advertising partner / network name (e.g. Facebook Ads, Google Ads) |
| `campaign` (key) | STRING | Campaign name as reported by the ad network |
| `os` (key) | STRING | Operating system of the device (IOS or ANDROID) |
| `country_code` (key) | STRING | ISO 3166-1 alpha-2 country code of the user |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `total_count` | INTEGER | Total number of attributed installs for this dimension combination |

</details>

<!-- End of the pre-built reports -->

## Scheduling

| Setting | Default | Options |
|---|---|---|
| **Frequency** | Daily | Daily, Weekly |
| **Sync time** | 6:00 AM | — |
| **Lookback window** | 3 days | 1, 3, 7 days |
| **Historical load** | Up to 365 days | 3, 6, 12 months or custom dates |

***

## Notes

* The three reports are daily aggregates: they contain counts, not individual events.
