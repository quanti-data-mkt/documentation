---
description: 'Follow our setup guide to connect RTB House to QUANTI:'
---

# RTB House

<a href="https://dbdiagram.io/e/65bcd2efac844320ae4e9293/65ce242eac844320ae3a13b6" class="button primary" data-icon="table-tree">Prebuilt reports and definition  </a>

***

## <mark style="background-color:blue;">Prerequisites</mark>

To connect RTB House to QUANTI, you need an [RTB House](https://www.rtbhouse.com/?utm_source=quanti.io\&utm_medium=partnership) account with API access.

***

## <mark style="background-color:blue;">Setup instructions</mark>

### Finish Quanti: configuration

1. Enter your Account credentials.
2. Enter the name of your choice.
3. Select your Advertiser Id(s).
4. Select an attribution mode.
5. Select the queries you want to sync.
6. Click Save. Quanti: will take it from here and sync your RTB House data.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 2 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Campaigns history

Campaign metadata (snapshot appended at each run).

Table: `campaigns_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_name` (key) | STRING |  |
| `campaign_id` (key) | STRING |  |
| `creative_id` (key) | STRING |  |
| `status` (key) | STRING |  |
| `updated_at` (key) | TIMESTAMP |  |
| `rate_card_id` (key) | STRING |  |
| `is_editable` (key) | BOOLEAN |  |
| `advertiser_hash` (key) | STRING |  |

</details>

## Fact tables

### Performances

Aggregated daily campaign performance metrics.

Table: `performances`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `user_segment` (key) | STRING |  |
| `creative_id` (key) | STRING |  |
| `device_type` (key) | STRING |  |
| `subcampaign` (key) | STRING |  |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `cr` | FLOAT |  |
| `roas` | FLOAT |  |
| `conversions_value` | FLOAT |  |
| `clicks_count` | INTEGER |  |
| `ctr` | FLOAT |  |
| `imps_count` | INTEGER |  |
| `campaign_cost` | FLOAT |  |
| `conversions_count` | INTEGER |  |
| `ecpm` | FLOAT |  |
| `ecpc` | FLOAT |  |
| `ecpa` | FLOAT |  |
| `ecps` | FLOAT |  |
| `video_complete_views` | FLOAT |  |
| `ecpv` | FLOAT |  |
| `vcr` | FLOAT |  |
| `viewability` | FLOAT |  |
| `user_frequency` | FLOAT |  |
| `user_reach` | FLOAT |  |

</details>

<!-- End of the pre-built reports -->
