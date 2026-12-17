---
title: Affilae connector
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
description: Follow our setup guide to connect your Affilae connector
---

# Affilae

<a href="https://dbdiagram.io/e/682704361227bdcb4e9c9d5b/6827045e1227bdcb4e9ca579" class="button primary" data-icon="table-tree">Prebuilt reports and definition  </a>

***

## <mark style="background-color:blue;">Prerequisites</mark>

To connect Affilae to QUANTI:, you need an [Affilae](https://affilae.com/fr/logiciel-affiliation/?utm_source=quanti.io\&utm_medium=partnership) account.

***

## <mark style="background-color:blue;">Setup instructions</mark>

### Find API key

1. Log in to your [Affilae account](https://app.affilae.com/fr/login).
2.  In the bottom-left corner, click on "**My account**", then select "**API keys**".\
    <br>

    <figure><img src="../../.gitbook/assets/affilae1.png" alt="Access path to API key on Affilae interface" width="325"><figcaption><p>Access path to API key on Affilae interface</p></figcaption></figure>


3. You'll find in this section your API key. If the permission level is not appropriated, please make a request to your account manager.
4. keep your API key to finish your configuration in QUANTI:.

### Connector configuration

1. In the connector setup form, enter the **name** of your choice.
2. Enter the **API key** found in Step 1.
3. Click on "**Save & Test**"

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 2 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Partnerships history

Contains details about advertiser-publisher partnerships, including affiliate profiles, programs, tracking, and status information. List advertiser-publisher partnerships with their programs, tracking and status for dimension analysis.

Table: `partnerships_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `partnership_id` (key) | STRING | Partnership identifier |
| `advertiser` | STRING | Advertiser identifier |
| `publisher` | STRING | Publisher identifier |
| `affiliate_profile_id` | STRING | Affiliate profile identifier |
| `affiliate_profile_name` | STRING | Affiliate profile name |
| `program_id` | STRING | Program identifier |
| `program_name` | STRING | Program name |
| `program_currency` | STRING | Program currency |
| `group_id` | STRING | Group identifier |
| `group_name` | STRING | Group name |
| `tracking_id` | STRING | Tracking identifier |
| `weight` | FLOAT | Partnership weight |
| `minimum_amount` | FLOAT | Minimum amount |
| `has_custom_rules` | STRING | Whether the partnership has custom rules |
| `created_at` | TIMESTAMP | Creation date |
| `deleted_at` | TIMESTAMP | Deletion date |
| `status_updated_at` | TIMESTAMP | Status last update date |
| `status` | STRING | Partnership status |

</details>

## Fact tables

### Commissions

Records performance metrics for partnerships such as clicks, conversions, commissions, impressions, and revenue by date and affiliate profile. Track daily affiliate performance (clicks, conversions, commissions, revenue) by partnership and program.

Table: `commissions`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `affiliate_profile_id` (key) | STRING | Affiliate profile identifier |
| `affiliate_profile_name` | STRING | Affiliate profile name |
| `partnership_id` (key) | STRING | Partnership identifier |
| `program_id` (key) | STRING | Program identifier |
| `program_name` | STRING | Program name |
| `currency` (key) | STRING | Currency of the monetary metrics |
| `date` | DATE | Statistics date |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `clicks` | INTEGER | Number of clicks |
| `commissions_cpc` | FLOAT | Cost-per-click commissions amount |
| `commissions_total` | FLOAT | Total commissions amount |
| `conversions_cpa` | INTEGER | Number of cost-per-acquisition conversions |
| `conversions_cpl` | INTEGER | Number of cost-per-lead conversions |
| `conversions_total` | INTEGER | Total number of conversions |
| `impressions` | INTEGER | Number of impressions |
| `revenue` | FLOAT | Revenue generated |

</details>

<!-- End of the pre-built reports -->
