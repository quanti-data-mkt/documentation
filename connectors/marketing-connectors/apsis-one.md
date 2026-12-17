---
description: 'Follow our setup guide to connect Apsis One to QUANTI:'
---

# Apsis One

{% hint style="info" %}
Sync your Apsis One audience data (sections, segments and daily segment profile counts) into your warehouse.
{% endhint %}

***

## Prerequisites

* An Apsis One user with **Admin** rights.
* An API key (Client ID and Client Secret).

***

## Authentication

The connector uses **OAuth 2.0 client credentials**. Create an API key in **Profile icon > Account settings > API Management**, then enter its **Client ID** and **Client Secret**. The secret is shown only once at creation.

***

## Setup Instructions

{% stepper %}
{% step %}
**Enter your API key**

Enter your **Client ID** and **Client Secret**, then select your **Region**: Europe (`api.apsis.one`) or Asia-Pacific (`api-apac.apsis.one`).
{% endstep %}

{% step %}
**Choose your reports**

Select the reports to sync.
{% endstep %}
{% endstepper %}

***

## Data Model

```mermaid
erDiagram
    sections {
        STRING discriminator PK
        STRING name
    }
    segments {
        STRING discriminator PK
        STRING name
    }
    segment_trends {
        STRING section_discriminator PK
        STRING segment_discriminator PK
        INTEGER known_profiles
        INTEGER unknown_profiles
    }
    sections ||--o{ segment_trends : "section"
    segments ||--o{ segment_trends : "segment"
```

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 3 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Sections

List of Apsis One audience sections (subscription groups / workspaces).

Table: `sections`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `discriminator` (key) | STRING | Unique section identifier (slug) |
| `name` | STRING | Section display name |
| `description` | STRING | Section description |
| `id` | STRING | Section numeric identifier |

</details>

### Segments

List of Apsis One audience segments (dynamic audience subsets).

Table: `segments`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `discriminator` (key) | STRING | Unique segment identifier (slug) |
| `name` | STRING | Segment display name |
| `description` | STRING | Segment description |

</details>

## Fact tables

### Segment Trends

Daily snapshot of matching profile counts per section and segment.

Table: `segment_trends`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `section_discriminator` (key) | STRING | Section identifier the segment trend was measured in |
| `segment_discriminator` (key) | STRING | Segment identifier |
| `segment_name` | STRING | Segment display name |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `known_profiles` | INTEGER | Number of identified profiles matching the segment in this section |
| `unknown_profiles` | INTEGER | Number of anonymous profiles matching the segment in this section |

</details>

<!-- End of the pre-built reports -->

## Scheduling

| Setting | Default | Options |
|---|---|---|
| **Frequency** | Daily | Daily, Weekly |
| **Sync time** | 3:00 AM | — |
| **Lookback window** | 5 days | 1, 3, 5 days |
| **Historical load** | Up to 1 year | 3 months, 6 months, 12 months or custom dates |

***

## Notes

* Daily reports have no date column of their own: the reporting day is stored in the `_quanti_date` column added by QUANTI:.
