---
description: 'Follow our setup guide to connect Google Ads Transparency to QUANTI:'
---

# Google Ads Transparency

<a href="https://dbdiagram.io/d/[Google-Ad-Transparency-Center]-6afec9dc03a79fafab019113" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Overview

The Google Ads Transparency connector gives you the ads served through Google in the European Economic Area (EEA), Türkiye and Brazil, as published by Google in the [Google Ads Transparency Center](https://adstransparency.google.com/): advertiser, ad format, serving countries, first and last serving dates, impression ranges and audience selection criteria. Use it to see which competitors advertise on Google, where, since when and with which targeting.

{% hint style="info" %}
Google Ads Transparency is a **Market Insights** connector: QUANTI loads Google's public dataset once a day for all clients, and your project reads it through views limited to the advertisers you follow. Nothing runs in your project and no data is copied into it.
{% endhint %}

No authentication is required.

***

## How a shared insight differs from a regular connector

| | Regular connector | Google Ads Transparency (shared insight) |
|---|---|---|
| **Who loads the data** | Your connector, in your project | QUANTI, once a day for all clients |
| **What lands in your dataset** | Tables | Views on the data shared by QUANTI |
| **Scheduling** | You choose frequency, hour and lookback | Nothing to schedule: QUANTI refreshes the shared dataset once a day |
| **Your choices** | Accounts, reports | Your scope: the advertisers you follow and the reports |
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
#### Enter the advertisers to follow

In the **Advertisers** step, type the ID of each advertiser you want to follow. To find it, search the advertiser on [adstransparency.google.com](https://adstransparency.google.com/) and copy the ID from the page URL: `adstransparency.google.com/advertiser/AR06997959995430010881` → `AR06997959995430010881`.

An ID always starts with `AR` followed by 20 digits.

{% hint style="info" %}
A brand can advertise under several advertiser IDs (one per legal entity or agency account). Add each ID you want to follow.
{% endhint %}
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

Once created, open the **Share** tab of the connector to see the shared dataset, your views and the date of the last update by QUANTI. To follow other advertisers later, edit the list in the **Advertisers** tab: your views follow.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with one pre-built report: a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

### Creative Stats

Snapshot of the ads served through Google in the European Economic Area, Türkiye and Brazil (Google Ads Transparency Center public dataset), rewritten every day by Google. One row per ad. Track competitors' Google ads: which formats they run, in which countries, since when and with which audience criteria.

Table: `creative_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `advertiser_id` (key) | STRING | Unique identifier of the advertiser. Clustering column of the table. |
| `creative_id` (key) | STRING | Unique identifier of the ad. |
| `creative_page_url` | STRING | Link to the ad page in the Google Ads Transparency Center. |
| `ad_format_type` | STRING | Ad format: TEXT, IMAGE or VIDEO. |
| `advertiser_disclosed_name` | STRING | Advertiser name used for transparency disclosures. |
| `advertiser_legal_name` | STRING | Legal name of the advertiser. |
| `advertiser_location` | STRING | Advertiser country (ISO 3166-1 alpha-2 code, e.g. FR). |
| `advertiser_verification_status` | STRING | Whether the advertiser has verified its identity with Google. |
| `region_stats` | JSON | Repeated record in the warehouse (read it with UNNEST): one entry per serving region with region_code, first_shown, last_shown, times_shown lower/upper bounds and their date range, and surface_serving_stats. Regions covered: European Economic Area, Türkiye and Brazil. Impressions are counted since March 1, 2023: an ad first shown earlier reports March 1, 2023 as first_shown. times_shown is NULL when the ad had no impression in the reporting period. |
| `audience_selection_approach_info` | JSON | Record in the warehouse: how demographic_info, geo_location, contextual_signals, customer_lists and topics_of_interest were used to select the audience (CRITERIA_INCLUDED, CRITERIA_EXCLUDED, CRITERIA_INCLUDED_AND_EXCLUDED, CRITERIA_UNUSED). |
| `topic` | STRING | Topic of the ad. |
| `is_funded_by_google_ad_grants` | BOOLEAN | True if the ad is funded by a Google Ad Grants in-kind donation. |
| `ad_funded_by` | STRING | Payer of the ad when different from the advertiser disclosed name. |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Coverage**: all ads (not only political ones) shown in the EEA, Türkiye and Brazil since March 1, 2023. An advertiser that does not advertise in these regions does not appear.
* **Refresh**: QUANTI reloads the full dataset once a day. Serving dates (`first_shown`, `last_shown`) go up to the previous day.
* **Impressions are published late**: Google publishes impression ranges about 90 days after serving (`times_shown_availability_date`). Use serving dates for recent activity, impressions for older periods.
* **No history**: the table is replaced on every load and reflects Google's current state.
* **`EEA` region**: the `EEA` entry aggregates the whole area. Exclude it when you sum by country, or you will count impressions twice.
* **Dates are text**: date fields are `STRING` in `YYYY-MM-DD` format, as in Google's dataset. Cast them with `DATE()` before comparing.
* **Overseas territories**: French overseas territories (RE, GP, MQ, GF, YT, MF) have their own region code.
* **No authentication required**: the Google Ads Transparency Center dataset is public.
