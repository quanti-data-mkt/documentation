---
description: 'Follow our setup guide to connect Apify to QUANTI:'
---

# Apify

{% hint style="info" %}
Sync your Apify actors and their run history (status, duration, compute usage and cost) into your warehouse.
{% endhint %}

***

## Prerequisites

* An Apify account.
* An Apify API token.

***

## Authentication

The connector uses an **API token**. Generate it in **Apify Console > Settings > API & Integrations** and paste it in the setup screen.

***

## Setup Instructions

{% stepper %}
{% step %}
**Enter your API token**

Paste your **Apify API Token**.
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
    actors {
        STRING actor_id PK
        STRING name
        INTEGER total_runs
    }
    actor_runs {
        STRING run_id PK
        STRING actor_id
        STRING status
        TIMESTAMP started_at
        FLOAT usage_total_usd
    }
    actors ||--o{ actor_runs : "runs"
```

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 2 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Actors

Current list of the user's Apify actors with metadata and run statistics.

Table: `actors`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `actor_id` (key) | STRING | Unique identifier of the actor |
| `name` | STRING | Internal actor slug name |
| `username` | STRING | Username of the actor owner |
| `title` | STRING | Display title of the actor |
| `description` | STRING | Description of what the actor does |
| `created_at` | TIMESTAMP | Timestamp when the actor was created |
| `modified_at` | TIMESTAMP | Timestamp of the last modification |
| `last_run_started_at` | TIMESTAMP | Timestamp of the most recent run |
| `is_public` | BOOLEAN | Whether the actor is publicly available on the Apify marketplace |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `total_runs` | INTEGER | Total number of runs for this actor |

</details>

## Fact tables

### Actor Runs

Daily history of Apify actor runs with execution metrics and compute usage.

Table: `actor_runs`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `run_id` (key) | STRING | Unique identifier of the actor run |
| `actor_id` | STRING | ID of the actor that was run |
| `user_id` | STRING | ID of the user who initiated the run |
| `actor_task_id` | STRING | ID of the actor task if run was triggered by a scheduled task |
| `status` | STRING | Final execution status (SUCCEEDED, FAILED, ABORTED, TIMED-OUT, etc.) |
| `started_at` | TIMESTAMP | Timestamp when the run started |
| `finished_at` | TIMESTAMP | Timestamp when the run finished |
| `build_id` | STRING | ID of the actor build used for this run |
| `build_number` | STRING | Version number of the actor build |
| `default_dataset_id` | STRING | ID of the default output dataset for this run |
| `meta_origin` | STRING | How the run was triggered (API, MANUAL, SCHEDULER, WEBHOOK, etc.) |
| `meta_schedule_id` | STRING | ID of the schedule that triggered this run, if any |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `usage_total_usd` | FLOAT | Total cost of the run in USD |
| `compute_units` | FLOAT | Compute units consumed by this run (Apify billing unit) |
| `duration_millis` | FLOAT | Total run wall-clock duration in milliseconds |
| `run_time_secs` | FLOAT | Active execution time in seconds |
| `mem_avg_bytes` | FLOAT | Average RAM usage in bytes during the run |
| `mem_max_bytes` | FLOAT | Peak RAM usage in bytes during the run |
| `net_rx_bytes` | FLOAT | Total network data received in bytes |
| `net_tx_bytes` | FLOAT | Total network data transmitted in bytes |
| `restart_count` | INTEGER | Number of times the actor process restarted |
| `resurrect_count` | INTEGER | Number of times the run was resurrected after failure |

</details>

<!-- End of the pre-built reports -->

## Scheduling

| Setting | Default | Options |
|---|---|---|
| **Frequency** | Daily | Daily, Weekly |
| **Sync time** | 3:00 AM | — |
| **Lookback window** | 5 days | 1, 3, 5 days |
| **Historical load** | Up to 1 year | 3 months, 6 months, 12 months or custom dates |
