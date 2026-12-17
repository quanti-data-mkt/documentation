---
title: Effinity connector
lead: ''
date: 2020-11-16T12:59:39.000Z
lastmod: 2020-11-16T12:59:39.000Z
draft: false
images: []
menu:
  docs:
    parent: prologue
weight: 110
toc: true
description: 'Follow our setup guide to connect Effinity to QUANTI:'
---

# Effinity

<a href="https://dbdiagram.io/e/65577c543be149578735ccf9/65cf2b18ac844320ae4a3ed6" class="button primary" data-icon="table-tree">Prebuilt reports and definition  </a>

***

## <mark style="background-color:blue;">Prerequisites</mark>

To connect Effinity to QUANTI, you need an [Effinity](https://www.effinity.fr/?utm_source=quanti.io\&utm_medium=partnership\&utm_campaign=effinity_data_connector) account.

***

## <mark style="background-color:blue;">Setup instructions</mark>

### Find API key

1. Log in to your [Effinity account](https://sso.effinity.fr/auth/sign/affilieur?lg=fr).
2. In the top-right corner, in account parameters, you can find the API Key.
3. You can also request it directly to your account manager.
4. **Important: Keep Your API Key Secure.** You will need it for the configuration in QUANTI.

### Finish Quanti: configuration

1. Enter the API key from Step 1. You can add multiple keys if needed.
2. Enter the name of your choice.
3. Select the queries you want to sync.
4. Click Save. Quanti: will take it from here and sync your Effinity data.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with one pre-built report: a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

### Performances

Aggregated daily performance metrics. Track affiliate program performance (impressions, clicks, commissions, royalties) by program and publisher.

Table: `performances`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `lineid` | INTEGER | Row ID from the Effinity report line. |
| `date` (key) | STRING | Report date (YYYY-MM-DD). |
| `program_id` (key) | INTEGER | Effinity program (advertiser) ID. |
| `program` | STRING | Effinity program (advertiser) name. |
| `publisher_id` (key) | INTEGER | Effinity publisher (affiliate) ID. |
| `publisher` | STRING | Effinity publisher (affiliate) name. |
| `url` | STRING | Tracking URL for this report line. |
| `typeaffilie` (key) | STRING | Affiliation type segment. |
| `currency` (key) | STRING | Currency of the amounts in this line. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `shows` | INTEGER | Number of ad impressions (views). |
| `clics` | INTEGER | Number of clicks. |
| `com_traffic` | INTEGER | Traffic commission. |
| `roy_traffic` | FLOAT | Traffic royalty. |
| `nb_pending` | INTEGER | Number of pending transactions. |
| `ca_pending` | INTEGER | Pending revenue (CA). |
| `com_pending` | FLOAT | Pending commission. |
| `roy_pending` | FLOAT | Pending royalty. |
| `nb_canceled` | INTEGER | Number of canceled transactions. |
| `ca_canceled` | INTEGER | Canceled revenue (CA). |
| `com_canceled` | INTEGER | Canceled commission. |
| `roy_canceled` | FLOAT | Canceled royalty. |
| `nb_validated` | INTEGER | Number of validated transactions. |
| `ca_validated` | INTEGER | Validated revenue (CA). |
| `com_validated` | INTEGER | Validated commission. |
| `roy_validated` | FLOAT | Validated royalty. |
| `com_extra` | FLOAT | Extra commission. |
| `roy_extra` | FLOAT | Extra royalty. |

</details>

<!-- End of the pre-built reports -->
