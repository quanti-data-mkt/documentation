---
description: 'Follow our setup guide to connect Tune to QUANTI:'
---

# Tune

{% hint style="info" %}
This connector uses the [Tune (HasOffers) Affiliate API](https://developers.tune.com/affiliate/) with API key authentication. It pulls data from the **affiliate/partner point of view** within the advertiser's network.
{% endhint %}

***

## Overview

The Tune connector pulls affiliate performance data from your Tune (HasOffers) partner account into your data warehouse. It covers approved offers, daily aggregated stats, and individual conversion records.

Data is split into two types:

* **Dimension table** (`offers`) — list of approved offers for this partner account, refreshed on each run using append-only insertion.
* **Performance tables** (`stats`, `conversions`) — daily stats and individual conversion events, refreshed with a configurable lookback window using delete-insert.

***

## Prerequisites

* An active **Tune / HasOffers affiliate account**
* Your **Network ID** — the subdomain part of `NETWORKID.api.hasoffers.com`
* A **Partner API Key** — request it from your affiliate account (network admin approval may be required)

***

## Setup Instructions

{% stepper %}
{% step %}
**Enter your API credentials**

Provide your **Network ID** and **Partner API Key**. The network ID is the subdomain of your HasOffers instance (e.g. `mynetwork` in `mynetwork.api.hasoffers.com`).
{% endstep %}

{% step %}
**Select your Prebuilt reports**

Choose which prebuilt reports to activate. You can enable all reports or select only those relevant to your use case. See the [Prebuilt Reports](#pre-built-reports) section for a description of each table.
{% endstep %}

{% step %}
**Name your connector**

Give the connector a unique name within your QUANTI: project, then click **Create**.
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 3 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Offers

List of offers approved for this partner account, with payout details and status.

Table: `offers`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Offer ID |
| `name` | STRING | Offer name |
| `status` | STRING | Offer status (active, paused, deleted) |
| `payout_type` | STRING | Payout type (cpa_flat, cpa_percentage, cpc, cpm) |
| `default_payout` | FLOAT | Default payout amount |

</details>

## Fact tables

### Conversions

Individual conversion records with offer, payout, and tracking details.

Table: `conversions`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Unique conversion ID |
| `datetime` | TIMESTAMP | Conversion timestamp (YYYY-MM-DD HH:MM:SS) |
| `offer_id` | INTEGER | Offer ID |
| `status` | STRING | Conversion status (approved, pending, rejected) |
| `advertiser_info` | STRING | Custom advertiser tracking info |
| `affiliate_info1` | STRING | Custom affiliate tracking parameter 1 |
| `session_datetime` | TIMESTAMP | Click session timestamp |
| `currency` | STRING | Currency code (ISO 4217) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `payout` | FLOAT | Payout amount for this conversion |

</details>

### Stats

Daily partner performance statistics grouped by offer.

Table: `stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `stat_date` | DATE | Date of the stats record |
| `offer_id` (key) | INTEGER | Offer ID |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of ad impressions |
| `clicks` | INTEGER | Number of clicks |
| `conversions` | INTEGER | Number of conversions |
| `payout` | FLOAT | Total payout amount to affiliates |
| `cpa` | FLOAT | Cost per action |
| `cpc` | FLOAT | Cost per click |
| `ctr` | FLOAT | Click-through rate |

</details>

<!-- End of the pre-built reports -->

## Scheduling

| Setting | Options |
|---|---|
| **Frequency** | Daily (recommended) or Weekly |
| **Lookback window** | 1, 3, or 5 days (default: 5) |
| **Historical load** | Up to 730 days (≈2 years) |

{% hint style="info" %}
`stats` and `conversions` use a **delete-insert** strategy on the lookback window to account for late status changes (e.g. conversions moving from `pending` to `approved` or `rejected`). The `offers` table uses **append-only** insertion.
{% endhint %}

***

## Troubleshooting

<details>

<summary>Authentication error — invalid credentials</summary>

Double-check your **Network ID** (subdomain only, without `.api.hasoffers.com`) and your **Partner API Key**. API keys are network-scoped — a key from one network will not work on another. If the error persists, regenerate your API key from your affiliate account or contact your network admin.

</details>

<details>

<summary>conversions table only shows pending conversions</summary>

The lookback window controls how far back conversions are re-fetched. If you need to capture status changes (e.g. a pending conversion approved after several days), use a lookback of at least 5 days or trigger a historical reload covering the full expected approval window.

</details>

<details>

<summary>stats or conversions table is empty after the first run</summary>

Verify that your partner account has activity within the configured lookback window. If your account was recently approved or if the selected offers have no traffic yet, the tables will be empty. Extend the lookback window or trigger a historical load.

</details>

<details>

<summary>Need help?</summary>

Contact QUANTI: support at support@quanti.io or consult our documentation at https://www.quanti.io/learn

</details>
