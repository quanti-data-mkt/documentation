---
description: 'Follow our setup guide to connect Weather to QUANTI:'
---

# Weather

<a href="https://dbdiagram.io/e/6a0c7f169f1f8ec47b538ce9/6a0c7f22697f99c167b3bdab" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Overview

The Weather connector loads daily weather data from [Open-Meteo](https://open-meteo.com) into your data warehouse — temperature, precipitation, sunshine hours, wind speed and a pre-computed bad weather indicator by country. It is designed to be joined with your marketing and sales data for **marketing mix modeling (MMM)** and climate impact analysis.

No authentication is required.

***

## Setup instructions

{% stepper %}
{% step %}
#### Select countries

Choose the countries for which you want to load weather data. Each selected country generates one row per day in the output table.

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

This connector comes with one pre-built report: a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

### Weather Daily

Daily weather metrics by country: temperature (avg/min/max), precipitation, sunshine hours, wind speed and bad weather indicator. One row per day per country. Designed for easy JOIN with marketing data in MMM analysis. Join weather metrics with marketing data to analyze the impact of climate conditions on campaign performance. Essential for Marketing Mix Modeling (MMM) as an exogenous variable.

Table: `weather_daily`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Weather observation date |
| `country` (key) | STRING | Country code (ISO 3166-1 alpha-2) |
| `is_bad_weather` | BOOLEAN | Whether the day had bad weather conditions (heavy rain >10mm, low sunshine <2h, or strong wind >50km/h) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `temperature_avg` | FLOAT | Average daily temperature in degrees Celsius |
| `temperature_min` | FLOAT | Minimum daily temperature in degrees Celsius |
| `temperature_max` | FLOAT | Maximum daily temperature in degrees Celsius |
| `precipitation` | FLOAT | Total daily precipitation in millimeters |
| `sunshine_hours` | FLOAT | Total sunshine duration in hours |
| `wind_speed_max` | FLOAT | Maximum daily wind speed in km/h |

</details>

<!-- End of the pre-built reports -->

## Notes

* **No authentication required**: The connector uses [Open-Meteo](https://open-meteo.com), a free and open weather API — no API key is needed.
* **Sync frequency**: Daily (default) or weekly. Weather data is updated daily as new observations become available.
* **Historical data**: Up to **36 months** of history can be loaded on initial setup, or a custom date range can be defined.
* **`is_bad_weather` flag**: Pre-computed convenience indicator — `true` if precipitation > 10 mm **or** sunshine < 2 hours **or** wind speed > 50 km/h. Useful for quick segmentation in MMM models without manually combining conditions.
* **Geographic aggregation**: Weather data is aggregated at country level using a representative station. For country-level MMM analysis this provides a reliable signal; for highly regional use cases, granularity may be limited.
* **Joining with marketing data**: Join `weather_daily` on `date` and `country` to enrich any daily performance table with climate context.
* **Supported countries**: France, Germany, United Kingdom, Spain, Italy, Belgium. Additional countries can be added upon request.
