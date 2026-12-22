---
title: TimeOne connector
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
description: 'Follow our setup guide to connect TimeOne to QUANTI:'
---

# TimeOne

<a href="https://dbdiagram.io/e/682b50671227bdcb4efffd62/682b50e91227bdcb4e00141e" class="button primary" data-icon="table-tree">Prebuilt reports and definition  </a>

***

## <mark style="background-color:blue;">Prerequisites</mark>

To connect TimeOne to QUANTI, you need a [TimeOne](https://www.timeone.io/en/?utm_source=quanti.io\&utm_medium=partnership) account.

***

## <mark style="background-color:blue;">Setup instructions</mark>

### Find your credentials

1. Connect to your [TimeOne platform](https://login.timeonegroup.com/).
2.  Your Advertiser Id is shown on the header bar when you arrive in Dashboard home.\
    <br>

    <figure><img src="../../.gitbook/assets/timeone1.png" alt="Advertiser ID"><figcaption><p>Advertiser ID</p></figcaption></figure>


3. Your uniqId is given by your Account Manager. please, referre to him.

### Finish Quanti: configuration

1. In the connector setup form, enter the name of your choice.
2. Enter your credentials found in Step 1.
3. Click Save & Test. Quanti: will take it from here and sync your TimeOne data.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 2 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

### Performances

Aggregated daily statistics for affiliate programs (impressions, clicks, sales, leads, commissions) broken down by publisher and program. Analyze TimeOne affiliate daily performances (impressions, clicks, sales, leads, commissions). Compare results by publisher and program.

Table: `performances`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `action_date` (key) | DATE | Statistics date |
| `devise` | STRING | Currency |
| `partid` (key) | INTEGER | Publisher ID |
| `country` | STRING | Country code |
| `nomsite` | STRING | Publisher site name |
| `typologie` | STRING | Publisher typology |
| `progid` (key) | INTEGER | Program ID |
| `group_name` | STRING | Group name |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `stat_imp` | INTEGER | Number of impressions |
| `stat_clic` | INTEGER | Total number of clicks |
| `stat_clic_p` | INTEGER | Paid clicks |
| `stat_clic_p_value` | FLOAT | Paid clicks value |
| `stat_d_b` | INTEGER | Database leads count |
| `stat_d_b_value` | FLOAT | Database leads value |
| `stat_vente_pc` | INTEGER | Sales count post-click |
| `stat_vente_value_pc` | FLOAT | Sales value post-click |
| `stat_vente_cancel_pc` | INTEGER | Cancelled sales count post-click |
| `stat_vente_value_cancel_pc` | FLOAT | Cancelled sales value post-click |
| `stat_vente_pw` | INTEGER | Sales count post-view |
| `stat_vente_value_pw` | FLOAT | Sales value post-view |
| `stat_vente_cancel_pw` | INTEGER | Cancelled sales count post-view |
| `stat_vente_value_cancel_pw` | FLOAT | Cancelled sales value post-view |
| `stat_form_pc` | INTEGER | Form leads count post-click |
| `stat_form_value_pc` | FLOAT | Form leads value post-click |
| `stat_form_cancel_pc` | INTEGER | Cancelled form leads count post-click |
| `stat_form_value_cancel_pc` | FLOAT | Cancelled form leads value post-click |
| `stat_form_pw` | INTEGER | Form leads count post-view |
| `stat_form_value_pw` | FLOAT | Form leads value post-view |
| `stat_form_cancel_pw` | INTEGER | Cancelled form leads count post-view |
| `stat_form_value_cancel_pw` | FLOAT | Cancelled form leads value post-view |
| `stat_coreg` | INTEGER | Co-registration count |
| `stat_coreg_value` | FLOAT | Co-registration value |
| `stat_coreg_cancel` | INTEGER | Cancelled co-registration count |
| `stat_coreg_value_cancel` | FLOAT | Cancelled co-registration value |
| `stat_total_value` | FLOAT | Total stat value |
| `stat_total_value_cancel` | FLOAT | Total cancelled value |
| `ca_value_pc` | FLOAT | Revenue post-click |
| `ca_value_pw` | FLOAT | Revenue post-view |
| `ca_value_cancel_pc` | FLOAT | Cancelled revenue post-click |
| `ca_value_cancel_pw` | FLOAT | Cancelled revenue post-view |
| `ipt` | INTEGER | Inactive page tracking count |
| `stat_bonus` | INTEGER | Bonus events count |
| `stat_bonus_value` | FLOAT | Bonus events value |
| `stat_cpm` | INTEGER | CPM count |
| `stat_cpm_value` | FLOAT | CPM value |
| `stat_vente_wait_pc` | INTEGER | Pending sales count post-click |
| `stat_vente_wait_value_pc` | FLOAT | Pending sales value post-click |
| `stat_vente_wait_pw` | INTEGER | Pending sales count post-view |
| `stat_vente_wait_value_pw` | FLOAT | Pending sales value post-view |
| `stat_form_wait_pc` | INTEGER | Pending form leads count post-click |
| `stat_form_wait_value_pc` | FLOAT | Pending form leads value post-click |
| `stat_form_wait_pw` | INTEGER | Pending form leads count post-view |
| `stat_form_wait_value_pw` | FLOAT | Pending form leads value post-view |
| `stat_vente` | INTEGER | Total sales count |
| `stat_vente_cancel` | INTEGER | Total cancelled sales count |
| `stat_form` | INTEGER | Total form leads count |
| `stat_form_cancel` | INTEGER | Total cancelled form leads count |
| `stat_vente_value` | FLOAT | Total sales value |
| `stat_vente_value_cancel` | FLOAT | Total cancelled sales value |
| `stat_form_value` | FLOAT | Total form leads value |
| `stat_form_value_cancel` | FLOAT | Total cancelled form leads value |
| `stat_vente_wait` | INTEGER | Pending sales count |
| `stat_form_wait` | INTEGER | Pending form leads count |
| `stat_vente_wait_value` | FLOAT | Pending sales value |
| `stat_form_wait_value` | FLOAT | Pending form leads value |
| `stat_coreg_wait` | INTEGER | Pending co-registration count |
| `stat_coreg_wait_value` | FLOAT | Pending co-registration value |
| `ca_wait_value_pc` | FLOAT | Pending revenue post-click |
| `ca_wait_value_pw` | FLOAT | Pending revenue post-view |
| `ca_value` | FLOAT | Total revenue |
| `ca_wait_value` | FLOAT | Total pending revenue |
| `ca_value_cancel` | FLOAT | Total cancelled revenue |

</details>

### Transactions

Detailed affiliate transactions: sales/leads with publisher info, prices, commission and validation status. Analyze TimeOne affiliate transactions in detail (sales/leads with commissions, validation status) per publisher and program.

Table: `transactions`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `action_date` (key) | DATE | Report date (transaction processing day) |
| `progid` (key) | INTEGER | Program ID |
| `progname` | STRING | Program name |
| `data` | STRING | Transaction extra data payload |
| `partid` (key) | INTEGER | Publisher ID |
| `country` | STRING | Country code |
| `nomsite` | STRING | Publisher site name |
| `devise` | STRING | Currency |
| `etat` | STRING | Transaction status |
| `buydate` | DATETIME | Buy date |
| `date_cookie` | DATETIME | Cookie set date |
| `vdate` | DATETIME | Validation date |
| `refus_date` | STRING | Refusal date |
| `postview` | INTEGER | Post-view flag (1 if conversion attributed to a view) |
| `title` | STRING | Transaction title |
| `uniqid` (key) | INTEGER | Unique transaction ID |
| `comid` (key) | INTEGER | Commission ID |
| `group_name` | STRING | Group name |
| `promoid` (key) | INTEGER | Promotion ID |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `com_total_value` | FLOAT | Total commission amount |
| `price` | FLOAT | Sale price |

</details>

<!-- End of the pre-built reports -->
