---
description: 'Follow our setup guide to connect Semrush to QUANTI:'
---

# Semrush

{% hint style="info" %}
The Semrush connector is currently in **beta**. Reach out to your CSM to enable it for your project.
{% endhint %}

## Overview

The Semrush connector retrieves SEO visibility data from the [Semrush Analytics API](https://developer.semrush.com/api/): organic keyword rankings, traffic estimates, and competitor analysis — scoped to a single domain.

## Prerequisites

Before setting up the Semrush connector, ensure you have:

* A **Semrush account** with API access enabled
* Your **Semrush API key** — available from _Subscription info → API units_ in your Semrush dashboard
* The **domain to analyze** (without protocol, e.g. `example.com`)

## Setup Instructions

{% stepper %}
{% step %}
**Authorize your Semrush Connection**

Enter your Semrush credentials to allow QUANTI: to query the API on your behalf:

* **API Key**: Your Semrush API key — found in _Subscription info → API units_
* **Domain**: The domain to analyze, without protocol (e.g. `example.com`) — all reports are scoped to this domain
* **Regional database** _(optional)_: The Semrush regional database code for single-database reports (e.g. `us`, `fr`, `uk` — default: `us`)

Click **Next**
{% endstep %}

{% step %}
**Choose Reports**

Select the Semrush reports to sync into BigQuery:

* **Domain Overview (All Databases)** — daily visibility snapshot across all regional databases
* **Organic Search Keywords** — daily keyword ranking report with positions, search volume and traffic share
* **Organic Competitors** — daily competitive landscape with shared keywords and traffic estimates

{% hint style="info" %}
You can activate multiple reports in a single connector. Each report creates its own BigQuery table.
{% endhint %}

Click **Next**
{% endstep %}

{% step %}
**Finish Setup**

* Define your connector name and BigQuery dataset
* Save your sync settings
* You can now activate auto-sync or launch a first sync manually
{% endstep %}
{% endstepper %}

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 3 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

### Domain Overview (All Databases)

Daily snapshot of a domain's Semrush visibility across all regional databases: rank, organic and paid keywords, traffic and cost. Track a domain's overall SEO/SEA footprint on Semrush over time and compare visibility across regional databases.

Table: `domain_ranks`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `database` (key) | STRING | Semrush regional database code (e.g. us, fr, uk). |
| `domain` | STRING | Analyzed domain. |
| `rank` | INTEGER | Semrush rank of the domain in the given regional database. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `organic_keywords` | INTEGER | Number of keywords the domain ranks for in organic search. |
| `organic_traffic` | INTEGER | Estimated monthly organic search traffic to the domain. |
| `organic_cost` | FLOAT | Estimated monetary value of the domain's organic traffic. |
| `adwords_keywords` | INTEGER | Number of keywords the domain buys in paid search. |
| `adwords_traffic` | INTEGER | Estimated monthly paid search traffic to the domain. |
| `adwords_cost` | FLOAT | Estimated monthly paid search budget of the domain. |
| `pla_keywords` | INTEGER | Number of keywords the domain promotes via Product Listing Ads. |
| `pla_uniques` | INTEGER | Number of unique Product Listing Ads for the domain. |

</details>

### Organic Competitors

Daily snapshot of domains competing with the analyzed domain in organic search, with relevance and shared keywords. Map the organic competitive landscape of a domain: identify rivals, shared keywords and their traffic strength.

Table: `domain_organic_competitors`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `competitor_domain` (key) | STRING | Competing domain in organic search. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `competitor_relevance` | FLOAT | Competition level between the analyzed domain and the competitor (0-1). |
| `common_keywords` | INTEGER | Number of keywords both domains rank for in organic search. |
| `organic_keywords` | INTEGER | Total number of organic keywords the competitor ranks for. |
| `organic_traffic` | INTEGER | Estimated monthly organic traffic of the competitor. |
| `organic_cost` | FLOAT | Estimated monetary value of the competitor's organic traffic. |
| `adwords_keywords` | INTEGER | Number of paid keywords the competitor buys in paid search. |

</details>

### Organic Search Keywords

Daily snapshot of the keywords a domain ranks for in Google's top organic results, with position, search volume, CPC and traffic share. Monitor the organic keyword portfolio of a domain: positions, search volume and traffic share, to steer SEO strategy.

Table: `domain_organic`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `phrase` (key) | STRING | Keyword phrase the domain ranks for. |
| `position` | INTEGER | Current position of the domain in organic results for the keyword. |
| `previous_position` | INTEGER | Position of the domain for the keyword in the previous period. |
| `url` | STRING | Ranking URL of the domain for the keyword. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `search_volume` | INTEGER | Average monthly number of searches for the keyword. |
| `cpc` | FLOAT | Average cost-per-click for the keyword in paid search. |
| `traffic_percent` | FLOAT | Share of the domain's organic traffic driven by this keyword (%). |
| `traffic_cost_percent` | FLOAT | Share of the domain's organic traffic cost driven by this keyword (%). |
| `competition` | FLOAT | Competitive density of advertisers bidding on the keyword (0-1). |
| `number_of_results` | INTEGER | Number of organic results returned by the search engine for the keyword. |

</details>

<!-- End of the pre-built reports -->

## Scheduling

* **Frequency**: Daily or Weekly (Daily recommended for tracking position changes)
* **Lookback window**: 1, 3, 5, 7, 14, or 30 days (default: 7 days)
* **Historical data**: Up to 3 years — load by 3, 6, or 12-month increments, or with a custom date range

## Notes

* **One domain per connector**: Each connector instance analyzes a single domain. Create multiple connectors to monitor several domains.
* **API unit consumption**: Each sync consumes Semrush API units. Monitor your usage in _Subscription info → API units_.
* **Regional database**: The `database` field in `domain_ranks` indicates which Semrush regional database the row belongs to. The optional credential restricts single-database reports to a specific region; if left empty, `us` is used.
* **Display limit**: Organic keywords and competitors reports return up to 1,000 rows per sync date.

## Troubleshooting

<details>

<summary>Authentication error / Invalid API key</summary>

* Verify your API key is correct and active in your Semrush account
* Ensure your Semrush subscription includes API access (API units must be > 0)

</details>

<details>

<summary>No data returned</summary>

* Check that the domain is entered without protocol (`example.com`, not `https://example.com`)
* Verify the domain exists in the selected Semrush regional database
* Ensure your Semrush plan includes access to the requested report type

</details>

<details>

<summary>Need Help?</summary>

Contact QUANTI: support at support@quanti.io or consult our documentation at https://www.quanti.io/learn

</details>
