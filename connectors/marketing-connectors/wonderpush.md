---
title: Wonderpush connector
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
description: 'Follow our setup guide to connect Wonderpush to QUANTI:'
---

# Wonderpush

<a href="https://dbdiagram.io/e/65c356a8ac844320aea34431/65ce2477ac844320ae3a1b28" class="button primary" data-icon="table-tree">Prebuilt reports and definition  </a>

***

## <mark style="background-color:blue;">Prerequisites</mark>

To connect Wonderpush to QUANTI, you need a [Wonderpush](https://www.wonderpush.com/fr/?utm_source=quanti.io\&utm_medium=partnership) account.

***

## <mark style="background-color:blue;">Setup instructions</mark>

### Find API key

1. Log in to your [Wonderpush account](https://partner.wonderpush.net/login).
2. In the top-right corner, click on your profile. Next, click on Settings > API credentials.
3. Make a note of the Access token. You will need it to configure QUANTI:.

### Finish Quanti: configuration

1. Enter your Access token you found in Step 1.
2. Enter the name of your choice.
3. Select the queries you want to sync.
4. Click Save. Quanti: will take it from here and sync your Wonderpush data.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 3 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Campaign List

Stores unique WonderPush campaign identifiers and their names. Maintain a reference list of all WonderPush campaigns with their IDs and names.

Table: `campaign_list`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | STRING | Campaign ID |
| `campaign_name` | STRING | Campaign name |

</details>

## Fact tables

### Notifications

WonderPush push notification campaign statistics by day, including sent, received and opened counts per campaign. Analyze WonderPush push notification performance per campaign. Track sent, received and opened counts to optimize your notification strategy.

Table: `notifications`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Statistics date |
| `campaign_id` (key) | STRING | Campaign ID |
| `platform` (key) | STRING | Platform (Web, iOS, Android) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `count_sended` | INTEGER | Number of notifications sent |
| `count_recieved` | INTEGER | Number of notifications received |
| `count_opened` | INTEGER | Number of notifications opened |

</details>

### Subscriptions

WonderPush daily subscription statistics tracking opt-in and opt-out counts. Track WonderPush subscriber growth with daily opt-in and opt-out counts to monitor push notification audience changes.

Table: `subscriptions`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Statistics date |
| `platform` (key) | STRING | Platform (Web, iOS, Android) |
| `subtype` (key) | STRING | Subscription subtype (new, soft, invalidated, etc.) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `optin_in_count` | INTEGER | Number of new opt-in subscribers |
| `optin_out_count` | INTEGER | Number of opt-out unsubscribers |

</details>

<!-- End of the pre-built reports -->
