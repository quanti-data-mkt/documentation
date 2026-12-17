---
description: 'Follow our setup guide to connect INSEE Conjoncture to QUANTI:'
---

# INSEE Conjoncture

{% hint style="info" %}
**Exogenous connector** — French macroeconomic indicators from INSEE (household confidence, consumer prices, business climate, distance-selling turnover). Each report is one official monthly series, identical for all projects. Join them by date to explain sales variations, or use them as control variables for Marketing Mix Modeling (MMM).
{% endhint %}

***

## Prerequisites

* None: no account or credentials are needed.

***

## Authentication

No authentication is required.

***

## Setup Instructions

{% stepper %}
{% step %}
**Select the country**

Select the country for the macroeconomic indicators. **France** is the only option.
{% endstep %}

{% step %}
**Choose your indicators**

Choose the indicators to sync. Each indicator is one monthly series.
{% endstep %}

{% step %}
**Name your connector**

Give the connector a name, then click **Create**.
{% endstep %}
{% endstepper %}

***

## Data Model

Each report is an independent monthly series. Join them to your own data on `period` (first day of the month).

```mermaid
erDiagram
    household_confidence {
        STRING idbank PK
        DATE period PK
        FLOAT value
    }
    consumer_price_index {
        STRING idbank PK
        DATE period PK
        FLOAT value
    }
    business_climate {
        STRING idbank PK
        DATE period PK
        FLOAT value
    }
    distance_selling_turnover {
        STRING idbank PK
        DATE period PK
        FLOAT value
    }
```

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 4 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

### Business climate (France)

Business climate composite indicator — all sectors, metropolitan France (INSEE, base 100 = long-term average). One row per month, value = climate index. Monthly series published by INSEE around the end of each month; refreshed monthly in Quanti, so the most recent month may not yet be available. idBank 001565530. Gauge the overall economic mood in France. Useful as a macro context layer for storytelling and as an exogenous control variable in MMM.

Table: `business_climate`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `idbank` (key) | STRING | INSEE series identifier (idBank) |
| `title_en` | STRING | INSEE series English title |
| `period` (key) | DATE | Observation month, first day of the month (YYYY-MM-01) |
| `freq` | STRING | Series frequency (M = monthly) |
| `obs_status` | STRING | Observation status (A = normal/final) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `value` | FLOAT | Business climate index value (base 100 = long-term average) |

</details>

### Consumer Price Index (France)

Consumer Price Index (CPI) — all households, France, all items, seasonally adjusted (INSEE, base 2025, eCOICOPv2). One row per month, value = price index. Monthly series published by INSEE mid-month (provisional, then final ~2 weeks later); refreshed monthly in Quanti, so the most recent month may not yet be available. idBank 011814131. Measure inflation and purchasing power. Deflate your revenue in constant euros, or explain average basket evolution against the price context.

Table: `consumer_price_index`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `idbank` (key) | STRING | INSEE series identifier (idBank) |
| `title_en` | STRING | INSEE series English title |
| `period` (key) | DATE | Observation month, first day of the month (YYYY-MM-01) |
| `freq` | STRING | Series frequency (M = monthly) |
| `obs_status` | STRING | Observation status (A = normal/final) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `value` | FLOAT | CPI value (index, base 100 = year 2025) |

</details>

### Distance-selling turnover (France)

Distance-selling turnover index — France, mail order & internet retail (INSEE, NAF 47.91). One row per month, value = turnover index (raw, not seasonally adjusted). Monthly series with a ~30-40 day lag; refreshed monthly in Quanti, so the most recent month may not yet be available. idBank 010770790. Benchmark your own online sales against the French distance-selling / e-commerce market trend. Open INSEE substitute for FEVAD sector figures.

Table: `distance_selling_turnover`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `idbank` (key) | STRING | INSEE series identifier (idBank) |
| `title_en` | STRING | INSEE series English title |
| `period` (key) | DATE | Observation month, first day of the month (YYYY-MM-01) |
| `freq` | STRING | Series frequency (M = monthly) |
| `obs_status` | STRING | Observation status (DEF = definitive, SD = semi-definitive) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `value` | FLOAT | Turnover index value (base 100) |

</details>

### Household confidence (France)

Household confidence synthetic indicator (INSEE monthly consumer survey, CVS, base 100 = long-term average). One row per month, value = confidence index. Monthly series published by INSEE around the end of each month; refreshed monthly in Quanti, so the most recent month may not yet be available. idBank 001587668. Proxy for purchasing intent. Correlate with your sales or use as an exogenous control variable in Marketing Mix Modeling (MMM) to account for consumer sentiment.

Table: `household_confidence`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `idbank` (key) | STRING | INSEE series identifier (idBank) |
| `title_en` | STRING | INSEE series English title |
| `period` (key) | DATE | Observation month, first day of the month (YYYY-MM-01) |
| `freq` | STRING | Series frequency (M = monthly) |
| `obs_status` | STRING | Observation status (A = normal/final) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `value` | FLOAT | Confidence index value (base 100 = long-term average) |

</details>

<!-- End of the pre-built reports -->

## Scheduling

| Setting | Default | Options |
|---|---|---|
| **Frequency** | Monthly | — |
| **Sync time** | 3:00 AM | — |

***

## Notes

* Data is refreshed monthly: the most recent month may not be available yet.
* Publication timing differs by series: household confidence and business climate around the end of each month, consumer prices mid-month (provisional, then final about two weeks later), distance-selling turnover with a 30 to 40 day lag.
