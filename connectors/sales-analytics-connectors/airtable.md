---
description: 'Follow our setup guide to connect Airtable to QUANTI:'
---

# Airtable

{% hint style="info" %}
Sync the structure of your Airtable workspace (bases and tables) into your warehouse.
{% endhint %}

***

## Prerequisites

* An Airtable account with access to the bases you want to sync.
* A Personal Access Token with the `schema.bases:read` scope.

***

## Authentication

The connector uses a **Personal Access Token**. Create it at **airtable.com/create/tokens** (**Create new token**) and paste it in the setup screen.

***

## Setup Instructions

{% stepper %}
{% step %}
**Enter your token**

Paste your Airtable **Personal Access Token**.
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
    bases {
        STRING id PK
        STRING name
        STRING permission_level
    }
    tables {
        STRING id PK
        STRING base_id PK
        STRING name
    }
    bases ||--o{ tables : "contains"
```

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 2 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

### Bases

Dimension table listing all Airtable bases accessible by the authenticated token.

Table: `bases`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Unique base identifier (appXXXXXXXX) |
| `name` | STRING | Base name |
| `permission_level` | STRING | Permission level for the authenticated user (none, read, comment, edit, create) |

</details>

### Tables

Dimension table listing all tables across all accessible Airtable bases, including field count and view count.

Table: `tables`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Unique table identifier (tblXXXXXXXX) |
| `base_id` (key) | STRING | Parent base identifier (appXXXXXXXX) |
| `name` | STRING | Table name |
| `description` | STRING | Table description |
| `primary_field_id` | STRING | Primary field identifier for this table |

</details>

<!-- End of the pre-built reports -->

## Scheduling

| Setting | Default | Options |
|---|---|---|
| **Frequency** | Daily | Daily, Weekly |
| **Sync time** | 3:00 AM | — |
| **Lookback window** | — | Not available |
| **Historical load** | — | Not available |

***

## Notes

* The connector syncs workspace metadata only (bases and tables), not the records stored in the tables.
