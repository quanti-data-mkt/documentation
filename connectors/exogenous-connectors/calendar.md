---
description: 'Follow our setup guide to connect Calendar to QUANTI:'
---

# Calendar

<a href="https://dbdiagram.io/e/6a0c7e16697f99c167b3ae47/6a0c7e2e697f99c167b3afaa" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Overview

The Calendar connector enriches your data warehouse with daily calendar context by country — public holidays, school vacations, commercial events (Black Friday, sales periods), local events, and major sporting events. It is designed to be joined with your marketing and sales data for **marketing mix modeling (MMM)** and seasonality analysis.

No authentication is required. Simply select the countries you want to cover.

***

## Setup instructions

{% stepper %}
{% step %}
#### Select countries

Choose the countries you want to include. Each selected country generates one row per day in the output tables.

Available countries: **France**, **Germany**, **United Kingdom**, **Spain**, **Italy**, **Belgium**.
{% endstep %}

{% step %}
#### Select prebuilt reports

Review the available prebuilt reports and select the ones you want to activate.
{% endstep %}

{% step %}
#### Connector information

* **Connector Name**: Name your connector. It must be unique.
* **Dataset ID**: Define the ID of the dataset. It must not exist yet, as it will be created and data will be sent there.
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 2 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

### Calendar Days

Daily calendar flags by country: holidays, school vacations, commercial events, local events and sporting events. One row per day per country. Designed for easy JOIN with marketing data in MMM analysis. Join calendar flags with marketing data to analyze the impact of seasonality, holidays and events on campaign performance. Essential for Marketing Mix Modeling (MMM).

Table: `calendar_days`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Calendar date |
| `country` (key) | STRING | Country code (ISO 3166-1 alpha-2) |
| `zone` (key) | STRING | Sub-region or zone (e.g. A, B, C for France school zones) |
| `day_of_week` | INTEGER | Day of week (1=Monday, 7=Sunday) |
| `week_number` | INTEGER | ISO week number |
| `month` | INTEGER | Month (1-12) |
| `quarter` | INTEGER | Quarter (1-4) |
| `year` | INTEGER | Year |
| `is_weekend` | BOOLEAN | Whether the day is a weekend (Saturday or Sunday) |
| `is_holiday` | BOOLEAN | Whether the day is a public holiday |
| `is_school_vacation` | BOOLEAN | Whether the day falls within school vacation period |
| `is_commercial_event` | BOOLEAN | Whether the day is a commercial event (Black Friday, sales, etc.) |
| `is_local_event` | BOOLEAN | Whether the day is a local event (Braderie de Lille, Oktoberfest, etc.) |
| `is_sporting_event` | BOOLEAN | Whether the day falls within a major sporting event |

</details>

### Calendar Events

Detailed calendar events by country: one row per event per day. Includes event name, type and zone. Use for detailed event analysis or join with calendar_days for enriched context. Explore calendar events in detail: which events occurred on a given day, their type and zone. Use for granular event analysis or cross-reference with marketing data.

Table: `calendar_events`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Event date |
| `country` (key) | STRING | Country code (ISO 3166-1 alpha-2) |
| `event_id` (key) | STRING | Unique event identifier (slug) |
| `event_name` | STRING | Event display name |
| `event_type` | STRING | Event type: holiday, school_vacation, commercial, local, sporting |
| `zone` | STRING | Sub-region or zone (e.g. A, B, C for France school zones) |

</details>

<!-- End of the pre-built reports -->

## Notes

* **No authentication required**: The connector uses public data sources — no API key or OAuth is needed.
* **Sync frequency**: Data is refreshed **monthly**. Calendar data is stable by nature — events rarely change once published for the year.
* **Zone dimension**: For some countries, events are regional. In France, the `zone` field maps to school vacation zones (A, B, C). For countries without zones, `zone` contains the country code.
* **Joining with marketing data**: Use `calendar_days` as a dimension table — join on `date` and `country` to enrich any daily performance table with contextual flags.
* **Supported countries**: France, Germany, United Kingdom, Spain, Italy, Belgium. Additional countries can be added upon request.
