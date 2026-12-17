---
title: Stylight connector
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
description: 'Follow our setup guide to connect Stylight to QUANTI:'
---

# Stylight

<a href="https://dbdiagram.io/e/65c0b938ac844320ae75cb9c/65ce2459ac844320ae3a1803" class="button primary" data-icon="table-tree">Prebuilt reports and definition  </a>

***

## <mark style="background-color:blue;">Prerequisites</mark>

To connect Stylight to QUANTI, you need a [Stylight](https://partner.stylight.com/?utm_source=quanti.io\&utm_medium=partnership) account with API access.

***

## <mark style="background-color:blue;">Setup instructions</mark>

### Find Email and Password

1. Email and Password needed are simply your account credentials used to connect to your [Stylight platform](https://partner.stylight.net/login).

### Finish Quanti: configuration

1. Enter your Account credentials you found in Step 1.
2. Enter the name of your choice.
3. Click Save & Test. Quanti: will take it from here and sync your Stylight data.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with one pre-built report: a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

### PPC Performance Report

Daily Stylight PPC performance: clickout volume and commission, broken down by product vertical and device type. Affiliate performance analysis on Stylight: track clickout volume and commission revenue per vertical and device over time.

Table: `ppc_performance`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `vertical` (key) | STRING | Product vertical (e.g. Fashion, Home, Beauty). |
| `device_type` (key) | STRING | Device type of the clickout (e.g. Desktop, Mobile, Tablet). |
| `currency` (key) | STRING | ISO currency code of the commission amount (may be empty for some partners). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `ppc_clickout_count` | INTEGER | Number of PPC clickouts (clicks sent to the advertiser) on this date for this vertical/device. |
| `ppc_commission` | FLOAT | PPC commission amount generated on this date for this vertical/device. |

</details>

<!-- End of the pre-built reports -->
