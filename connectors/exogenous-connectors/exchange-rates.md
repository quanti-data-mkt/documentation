---
description: 'Follow our setup guide to connect Exchange Rates to QUANTI:'
---

# Exchange Rates

<a href="https://dbdiagram.io/d/[Exchange-rate-currency]-6af5f32cdec310ec25f2c0ed" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Overview

The Exchange Rates connector gives you the daily reference exchange rates published by the [European Central Bank](https://data.ecb.europa.eu/data/datasets/EXR) (ECB) for 29 currencies, expressed against the base currency of your choice. Use it to convert revenue and media spend across currencies directly in your warehouse, for consolidated financial reporting or as a control variable in marketing mix modeling (MMM).

{% hint style="info" %}
Exchange Rates is a **Market Insights** connector: QUANTI loads the ECB rates once a day for all clients, and your project reads them through views limited to your base currency and the currencies you select. Nothing runs in your project and no data is copied into it.
{% endhint %}

No authentication is required.

***

## How a shared insight differs from a regular connector

| | Regular connector | Exchange Rates (shared insight) |
|---|---|---|
| **Who loads the data** | Your connector, in your project | QUANTI, once a day for all clients |
| **What lands in your dataset** | Tables | Views on the data shared by QUANTI |
| **Scheduling** | You choose frequency, hour and lookback | Nothing to schedule: QUANTI refreshes the shared dataset once a day |
| **Your choices** | Accounts, reports | Your scope: base currency, destination currencies and reports |
| **Connector page** | Logs tab with each run | **Share** tab: shared dataset, your views, region, last update by QUANTI |
| **Warehouse** | BigQuery, Snowflake… | BigQuery only for now |

{% hint style="warning" %}
The insight must be available in the region of your BigQuery project. If it is not, the setup stops with "This insight is not available yet in the region of your project": contact us to open it.
{% endhint %}

***

## Setup instructions

The setup page opens with a **Shared by Quanti** banner: you only pick your scope.

{% stepper %}
{% step %}
#### Choose your currencies

In the **Currencies** step, first choose your **base currency**: the currency all rates are expressed against (default **EUR**), `1 base_currency = rate quote_currency`. EUR or any of the 29 currencies below can be the base.

Then select your **destination currencies**: the currencies you want rates for. Your rate views only show these currencies, against your base currency.

Available currencies: USD, JPY, CZK, DKK, GBP, HUF, PLN, RON, SEK, CHF, ISK, NOK, TRY, AUD, BRL, CAD, CNY, HKD, IDR, ILS, INR, KRW, MXN, MYR, NZD, PHP, SGD, THB, ZAR.
{% endstep %}

{% step %}
#### Select prebuilt reports

Review the available prebuilt reports and select the ones you want to activate.
{% endstep %}

{% step %}
#### Connector information

* **Connector Name**: Name your connector. It must be unique.
* **Dataset ID**: Define the ID of the dataset. It must not exist yet, as it will be created and your views will be placed there.
{% endstep %}
{% endstepper %}

Once created, open the **Share** tab of the connector to see the shared dataset, your views and the date of the last update by QUANTI. To change your scope later, edit the base currency and the currencies in the **Currencies** tab, or the reports in the **Reports** tab: your views follow, history included.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 3 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Currencies

Reference list of currencies with ISO code and official English name, filtered to the currencies covered by this connector (selected currencies + EUR). Lookup table mapping currency ISO codes to their official name. Join with exchange_rates_daily or other connectors' currency codes for readable labels.

Table: `currencies`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `currency_code` (key) | STRING | Currency ISO 4217 code (e.g. SEK) |
| `currency_name` | STRING | Official English name of the currency (e.g. Swedish krona) |
| `is_ecb_reference` | BOOLEAN | Whether the ECB currently publishes a daily reference rate against EUR for this currency |

</details>

### Exchange Rates Latest

Latest reference exchange rate sourced from the European Central Bank for each selected currency, expressed against the base currency chosen in your settings. One row per currency — always the most recent publication, refreshed on every run. Convert a current amount into your chosen base currency using the latest known ECB rate, without having to compute a forward-fill (QUALIFY ROW_NUMBER) over exchange_rates_daily yourself. Ideal for a quick dashboard conversion or a live cross-currency total.

Table: `exchange_rates_latest`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` | DATE | Publication date of this latest rate (TARGET working day) |
| `base_currency` (key) | STRING | Currency the rate is expressed against (ISO 4217). Every base is loaded; your view keeps the base chosen in the connector settings (default EUR). |
| `quote_currency` (key) | STRING | Quoted currency ISO 4217 code (e.g. SEK, USD) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `rate` | FLOAT | Units of quote currency for 1 unit of base currency (1 base_currency = rate quote_currency) |
| `inverse_rate` | FLOAT | Units of base currency for 1 unit of quote currency (1 quote_currency = inverse_rate base_currency). Computed by the proc as 1/rate, not returned by the API. |

</details>

## Fact tables

### Exchange Rates Daily

Daily ECB reference rates for the currencies you selected, expressed against your base currency (Currencies tab). One row per ECB publication day and currency: 1 base_currency = rate quote_currency. No row on weekends and TARGET holidays: use the last available rate for those days. Rates for a non-EUR base are computed through EUR. Convert amounts in foreign currency (orders, ad spend) into your chosen base currency day by day, using official ECB reference rates.

Table: `exchange_rates_daily`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Day of the ECB publication (working days only). |
| `base_currency` (key) | STRING | Currency the rate is expressed against (ISO 4217), as chosen in the Currencies tab (default EUR). |
| `quote_currency` (key) | STRING | Quoted currency ISO 4217 code (e.g. SEK, USD) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `rate` | FLOAT | Units of quote currency for 1 unit of base currency (1 base_currency = rate quote_currency) |
| `inverse_rate` | FLOAT | Units of base currency for 1 unit of quote currency (1/rate). |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Refresh**: QUANTI loads the new rates once a day, in the evening after the ECB publication. Each load re-reads the last day.
* **History**: 3 years of daily rates are available from the start.
* **Base currency as destination**: a currency never has a row against itself (the rate would always be 1).
* **Missing days**: to convert amounts dated on a weekend or holiday, use the last available rate before that date.
* **No authentication required**: the ECB data portal is public.
