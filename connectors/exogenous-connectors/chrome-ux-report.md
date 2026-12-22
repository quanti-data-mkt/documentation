---
description: 'Follow our setup guide to connect Chrome UX Report to QUANTI:'
---

# Chrome UX Report

<a href="https://dbdiagram.io/d/[Chrome-UX-Report]-6afdd823d4a729077d2de1ef" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Overview

The Chrome UX Report connector gives you the real-user web performance of the websites you follow, yours and your competitors', as measured by Google on Chrome users through the [Chrome UX Report](https://developer.chrome.com/docs/crux) (CrUX) API. Use it to track your Core Web Vitals (LCP, INP, CLS) day by day, see how they evolved over the last 9 months, compare your loading speed and responsiveness with your competitors', and relate them to your SEO and conversion results.

{% hint style="info" %}
Chrome UX Report is a **Market Insights** connector that runs in your own project: it uses **your** Google API key and loads the data into your own dataset, like a regular connector.
{% endhint %}

***

## Prerequisites

* A Google Cloud project where you can enable APIs and create credentials.
* The websites to follow must be public and receive enough Chrome traffic. Google does not publish the threshold: a site below it returns no data.

***

## Authentication

The connector authenticates with a Google API key. The same key reads the daily Chrome UX Report API and its History API. Both are free and share a quota of 150 queries per minute per Google Cloud project.

{% stepper %}
{% step %}
#### How to enable the API?

In the [Google Cloud Console](https://console.cloud.google.com/), open **APIs & Services > Library**, search for **Chrome UX Report API** and click **Enable**.
{% endstep %}

{% step %}
#### How to create the key?

Open **APIs & Services > Credentials**, click **Create credentials > API key** and copy the key (it starts with `AIza`).
{% endstep %}

{% step %}
#### How to restrict the key?

Click the key, set **API restrictions** to **Restrict key**, select **Chrome UX Report API** and save. The key then cannot be used for any other Google API.
{% endstep %}
{% endstepper %}

***

## Setup instructions

{% stepper %}
{% step %}
#### Enter your API key

Paste your Google API key. QUANTI checks it with a test query before going further.
{% endstep %}

{% step %}
#### Add the websites to follow

Add each website as an **origin**: `https://` followed by the exact host, without any path, e.g. `https://www.example.com`. Chrome UX Report treats `https://www.example.com` and `https://example.com` as two different websites: enter the one your visitors actually land on.
{% endstep %}

{% step %}
#### Select prebuilt reports

Review the available prebuilt reports and select the ones you want to activate.
{% endstep %}

{% step %}
#### Connector information

* **Connector Name**: Name your connector. It must be unique.
* **Dataset ID**: Define the ID of the dataset. It must not exist yet, as it will be created and your tables will be placed there.
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 3 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

{% hint style="info" %}
Every run is **appended**: two runs that see the same window give several copies of the same row. A new week comes out once a week, so the daily runs in between load the same week again. Keep the latest copy per website, device and window before aggregating:

```sql
SELECT * FROM core_web_vitals_weekly
QUALIFY ROW_NUMBER() OVER (
  PARTITION BY _quanti_ad_account, form_factor, collection_last_date
  ORDER BY _quanti_loaded_at DESC) = 1
```

For `crux_metrics`, add `metric` and `bin_label` to the `PARTITION BY`.
{% endhint %}

### Core Web Vitals

Core Web Vitals of each website you follow, measured by Google on real Chrome users over a rolling 28-day window. One row per website, device and day: 75th percentile and good / needs improvement / poor shares of LCP, INP, CLS, FCP and TTFB. Google updates the window daily with about two days of delay; past days cannot be reloaded. Follow your site's real loading speed and responsiveness day by day and compare it with your competitors'.

Table: `core_web_vitals`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `form_factor` (key) | STRING | Device the measure covers: PHONE, DESKTOP, TABLET, or ALL for every device together. |
| `collection_first_date` | DATE | First day of the 28-day window Google aggregated (Pacific time). |
| `collection_last_date` (key) | DATE | Last day of the 28-day window Google aggregated (Pacific time). Also the row's _quanti_date. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `lcp_p75` | FLOAT | Largest Contentful Paint at the 75th percentile (ms): 75% of page loads did at least this well. |
| `lcp_good` | FLOAT | Share of page loads with a good Largest Contentful Paint (below 2500 ms), between 0 and 1. |
| `lcp_needs_improvement` | FLOAT | Share of page loads with a Largest Contentful Paint needing improvement (from 2500 ms to 4000 ms), between 0 and 1. |
| `lcp_poor` | FLOAT | Share of page loads with a poor Largest Contentful Paint (above 4000 ms), between 0 and 1. |
| `inp_p75` | FLOAT | Interaction to Next Paint at the 75th percentile (ms): 75% of page loads did at least this well. |
| `inp_good` | FLOAT | Share of page loads with a good Interaction to Next Paint (below 200 ms), between 0 and 1. |
| `inp_needs_improvement` | FLOAT | Share of page loads with an Interaction to Next Paint needing improvement (from 200 ms to 500 ms), between 0 and 1. |
| `inp_poor` | FLOAT | Share of page loads with a poor Interaction to Next Paint (above 500 ms), between 0 and 1. |
| `cls_p75` | FLOAT | Cumulative Layout Shift at the 75th percentile (unitless score): 75% of page loads did at least this well. |
| `cls_good` | FLOAT | Share of page loads with a good Cumulative Layout Shift (below 0.1), between 0 and 1. |
| `cls_needs_improvement` | FLOAT | Share of page loads with a Cumulative Layout Shift needing improvement (from 0.1 to 0.25), between 0 and 1. |
| `cls_poor` | FLOAT | Share of page loads with a poor Cumulative Layout Shift (above 0.25), between 0 and 1. |
| `fcp_p75` | FLOAT | First Contentful Paint at the 75th percentile (ms): 75% of page loads did at least this well. |
| `fcp_good` | FLOAT | Share of page loads with a good First Contentful Paint (below 1800 ms), between 0 and 1. |
| `fcp_needs_improvement` | FLOAT | Share of page loads with a First Contentful Paint needing improvement (from 1800 ms to 3000 ms), between 0 and 1. |
| `fcp_poor` | FLOAT | Share of page loads with a poor First Contentful Paint (above 3000 ms), between 0 and 1. |
| `ttfb_p75` | FLOAT | Time to First Byte at the 75th percentile (ms): 75% of page loads did at least this well. |
| `ttfb_good` | FLOAT | Share of page loads with a good Time to First Byte (below 800 ms), between 0 and 1. |
| `ttfb_needs_improvement` | FLOAT | Share of page loads with a Time to First Byte needing improvement (from 800 ms to 1800 ms), between 0 and 1. |
| `ttfb_poor` | FLOAT | Share of page loads with a poor Time to First Byte (above 1800 ms), between 0 and 1. |

</details>

### Core Web Vitals (weekly history)

Weekly history of the Core Web Vitals of each website you follow, from the Chrome UX Report History API. One row per website, device and week: 75th percentile and good / needs improvement / poor shares of LCP, INP, CLS, FCP and TTFB, each over a 28-day window ending on a Saturday. A daily run appends the latest week Google published; a history run appends the weeks ending in its range, up to the last 40 weeks (about 9 months). The same week can be appended several times, so keep the latest _quanti_loaded_at per website, device and collection_last_date; a week without enough Chrome traffic is left empty. See how your site's real loading speed and responsiveness evolved over the last months, and compare it with your competitors', from the first run.

Table: `core_web_vitals_weekly`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `form_factor` (key) | STRING | Device the measure covers: PHONE, DESKTOP, TABLET, or ALL for every device together. |
| `collection_first_date` | DATE | First day of the 28-day window Google aggregated (Pacific time). |
| `collection_last_date` (key) | DATE | Last day of the 28-day window Google aggregated (Pacific time). Also the row's _quanti_date. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `lcp_p75` | FLOAT | Largest Contentful Paint at the 75th percentile (ms): 75% of page loads did at least this well. |
| `lcp_good` | FLOAT | Share of page loads with a good Largest Contentful Paint (below 2500 ms), between 0 and 1. |
| `lcp_needs_improvement` | FLOAT | Share of page loads with a Largest Contentful Paint needing improvement (from 2500 ms to 4000 ms), between 0 and 1. |
| `lcp_poor` | FLOAT | Share of page loads with a poor Largest Contentful Paint (above 4000 ms), between 0 and 1. |
| `inp_p75` | FLOAT | Interaction to Next Paint at the 75th percentile (ms): 75% of page loads did at least this well. |
| `inp_good` | FLOAT | Share of page loads with a good Interaction to Next Paint (below 200 ms), between 0 and 1. |
| `inp_needs_improvement` | FLOAT | Share of page loads with an Interaction to Next Paint needing improvement (from 200 ms to 500 ms), between 0 and 1. |
| `inp_poor` | FLOAT | Share of page loads with a poor Interaction to Next Paint (above 500 ms), between 0 and 1. |
| `cls_p75` | FLOAT | Cumulative Layout Shift at the 75th percentile (unitless score): 75% of page loads did at least this well. |
| `cls_good` | FLOAT | Share of page loads with a good Cumulative Layout Shift (below 0.1), between 0 and 1. |
| `cls_needs_improvement` | FLOAT | Share of page loads with a Cumulative Layout Shift needing improvement (from 0.1 to 0.25), between 0 and 1. |
| `cls_poor` | FLOAT | Share of page loads with a poor Cumulative Layout Shift (above 0.25), between 0 and 1. |
| `fcp_p75` | FLOAT | First Contentful Paint at the 75th percentile (ms): 75% of page loads did at least this well. |
| `fcp_good` | FLOAT | Share of page loads with a good First Contentful Paint (below 1800 ms), between 0 and 1. |
| `fcp_needs_improvement` | FLOAT | Share of page loads with a First Contentful Paint needing improvement (from 1800 ms to 3000 ms), between 0 and 1. |
| `fcp_poor` | FLOAT | Share of page loads with a poor First Contentful Paint (above 3000 ms), between 0 and 1. |
| `ttfb_p75` | FLOAT | Time to First Byte at the 75th percentile (ms): 75% of page loads did at least this well. |
| `ttfb_good` | FLOAT | Share of page loads with a good Time to First Byte (below 800 ms), between 0 and 1. |
| `ttfb_needs_improvement` | FLOAT | Share of page loads with a Time to First Byte needing improvement (from 800 ms to 1800 ms), between 0 and 1. |
| `ttfb_poor` | FLOAT | Share of page loads with a poor Time to First Byte (above 1800 ms), between 0 and 1. |

</details>

### CrUX Metrics (detailed)

Full distribution of every Chrome UX Report metric for each website you follow, over a rolling 28-day window. One row per website, device, day, metric and bucket: histogram buckets with their share and the 75th percentile, plus fraction metrics such as navigation types. Google updates the window daily with about two days of delay; past days cannot be reloaded. Go beyond the Core Web Vitals: see the whole distribution of each metric and how visitors navigate your site.

Table: `crux_metrics`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `form_factor` (key) | STRING | Device the measure covers: PHONE, DESKTOP, TABLET, or ALL for every device together. |
| `metric` (key) | STRING | CrUX metric name as returned by Google (e.g. largest_contentful_paint, navigation_types). |
| `bin_label` (key) | STRING | Bucket of the distribution: 'start-end' for a histogram (e.g. 0-2500, 4000+), or the category name for a fraction metric (e.g. navigate, reload). |
| `bin_start` | FLOAT | Lower bound of the histogram bucket, in the metric's unit. Empty for fraction metrics. |
| `bin_end` | FLOAT | Upper bound of the histogram bucket, in the metric's unit. Empty for the last bucket and for fraction metrics. |
| `p75` | FLOAT | 75th percentile of the metric, repeated on each of its buckets. Empty for fraction metrics. |
| `collection_first_date` | DATE | First day of the 28-day window Google aggregated (Pacific time). |
| `collection_last_date` (key) | DATE | Last day of the 28-day window Google aggregated (Pacific time). Also the row's _quanti_date. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `density` | FLOAT | Share of page loads in this bucket, between 0 and 1. The buckets of one metric add up to about 1. |

</details>

<!-- End of the pre-built reports -->

## Scheduling

| Setting | Default | Options |
|---|---|---|
| **Frequency** | Daily | Daily |
| **Sync time** | 6:00 AM | — |
| **Lookback window** | — | Not available |
| **Historical load** | — | 3, 6, 9 months or custom dates, up to 280 days (40 weeks). Past weeks only go to `core_web_vitals_weekly` |

{% hint style="warning" %}
The Chrome UX Report API only returns the current 28-day window, with no date parameter. The daily history of `core_web_vitals` and `crux_metrics` starts on the day you create the connector, and a day that is not loaded cannot be reloaded later. For the past, launch a historical load: it fills `core_web_vitals_weekly` with the weekly points of the range you choose.
{% endhint %}

***

## Notes

* **No data for a website or device**: Google only publishes websites with enough Chrome traffic. A website or device below the threshold is skipped and gets no row for the day; the sync still succeeds.
* **Real users only**: the values come from Chrome users who opted in to share usage statistics, not from lab tests like PageSpeed Insights scores.
* **Rounding**: Google rounds the shares to 4 decimal places.
* **Attribution**: Chrome UX Report data by Google is licensed under [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/). Mention "Chrome UX Report, Google" when you share it.
