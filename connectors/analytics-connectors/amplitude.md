---
description: 'Follow our setup guide to connect Amplitude to QUANTI:'
---

# Amplitude

{% hint style="info" %}
Sync your Amplitude product analytics (active users, new users, session length, events and cohorts) into your warehouse.
{% endhint %}

***

## Prerequisites

* An Amplitude project.
* The project's **API Key** and **Secret Key**.

***

## Authentication

The connector uses your project's **API Key** and **Secret Key**. Find both in **Amplitude > Settings > Projects > [your project] > General** and paste them in the setup screen.

***

## Setup Instructions

{% stepper %}
{% step %}
**Enter your keys**

Paste your Amplitude **API Key** and **Secret Key**.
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
    active_users {
        STRING segment_label PK
        INTEGER count
    }
    new_users {
        STRING segment_label PK
        INTEGER count
    }
    average_session_length {
        STRING segment_label PK
        FLOAT avg_session_seconds
    }
    events_list {
        STRING event_name PK
        INTEGER totals
    }
    cohorts {
        STRING id PK
        STRING name
        INTEGER size
    }
```

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 5 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Cohorts

List of behavioral cohorts defined in Amplitude.

Table: `cohorts`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Unique identifier of the cohort |
| `name` | STRING | Display name of the cohort |
| `cohort_type` | STRING | Type of the cohort (e.g. 'custom', 'predictive') |
| `created_at` | INTEGER | Unix timestamp (ms) when the cohort was created |
| `last_mod` | INTEGER | Unix timestamp (ms) when the cohort was last modified |
| `last_computed` | INTEGER | Unix timestamp (ms) when the cohort was last computed |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `size` | INTEGER | Number of users in the cohort |

</details>

### Events List

List of all tracked events with their metadata and total counts.

Table: `events_list`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `event_name` (key) | STRING | Event type name (e.g. 'AddedToCart') |
| `hidden` | BOOLEAN | Whether the event is hidden from charts |
| `deleted` | BOOLEAN | Whether the event has been deleted |
| `non_active` | BOOLEAN | Whether the event is considered non-active |
| `flow_hidden` | BOOLEAN | Whether the event is hidden from the user flows chart |
| `display_name` | STRING | Display name override for the event |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `totals` | INTEGER | Total number of times this event has been triggered |

</details>

## Fact tables

### Active Users

Daily count of active users per segment.

Table: `active_users`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `segment_label` (key) | STRING | Segment label (defaults to 'All Users' when no grouping is applied) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `count` | INTEGER | Number of active users |

</details>

### Average Session Length

Daily average session length in seconds.

Table: `average_session_length`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `segment_label` (key) | STRING | Segment label (defaults to 'All Users' when no grouping is applied) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `avg_session_seconds` | FLOAT | Average session length in seconds |

</details>

### New Users

Daily count of new users per segment.

Table: `new_users`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `segment_label` (key) | STRING | Segment label (defaults to 'All Users' when no grouping is applied) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `count` | INTEGER | Number of new users |

</details>

<!-- End of the pre-built reports -->

## Scheduling

| Setting | Default | Options |
|---|---|---|
| **Frequency** | Daily | Daily, Weekly |
| **Sync time** | 4:00 AM | — |
| **Lookback window** | 3 days | 1, 3, 7 days |
| **Historical load** | Up to 1 year | 3 months, 6 months, 12 months or custom dates |

***

## Notes

* In `cohorts`, `created_at`, `last_mod` and `last_computed` are Unix timestamps in milliseconds.
* Daily reports have no date column of their own: the reporting day is stored in the `_quanti_date` column added by QUANTI:.
