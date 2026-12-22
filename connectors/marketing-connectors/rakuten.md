---
title: Rakuten connector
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
description: 'Follow our setup guide to connect Rakuten to QUANTI:'
---

# Rakuten Advertising

<a href="https://dbdiagram.io/e/68371607c07db17e778a23a0/68371711c07db17e778a5f0a" class="button primary" data-icon="table-tree">Prebuilt reports and definition  </a>

***

## <mark style="background-color:blue;">Prerequisites</mark>

To connect Rakuten to QUANTI, you need an [Rakuten Advertising](https://rakutenadvertising.com/fr-fr/?utm_source=quanti.io\&utm_medium=partnership) account. In the last version of this connector, you cannot retrieve datas from any reports. You have to follow steps below including respect fields requested on the rakuten report.

***

## <mark style="background-color:blue;">Setup instructions</mark>

### Create a Rakuten Report and find the generated link

1. Log in to your [Rakuten account](https://auth.rakutenmarketing.com/auth/realms/rakuten-advertising/protocol/openid-connect/auth?client_id=security-admin-console\&redirect_uri=https%3A%2F%2Fauth.rakutenmarketing.com%2Fauth%2Fadmin%2Frakuten-advertising%2Fconsole%2F\&state=0bfc7308-d6d6-411a-a3a2-c858f86852ac\&response_mode=fragment\&response_type=code\&scope=openid\&nonce=37498c3d-5f4c-4dbd-826f-da13d0cb7827\&code_challenge=isEfEnMMx8QHWhWZptlAkdHIxfB3UrcJcjFMuWFf07o\&code_challenge_method=S256).
2.  Click on tab Reporting > Statistics\
    <br>

    <figure><img src="../../.gitbook/assets/rakuten1.png" alt="Access path to custom report tool"><figcaption><p>Access path to custom report tool</p></figcaption></figure>


3.  Click on the button "+ Build a new report"\
    <br>

    <figure><img src="../../.gitbook/assets/rakuten2.png" alt="Build a new report" width="563"><figcaption><p>Build a new report</p></figcaption></figure>


4.  Click on button "Add and Remove columns" and add the only and entire list below :<br>

    * Transaction Date
    * \# of impressions
    * \# of Clicks
    * \# of orders
    * Gross Commissions
    * Total Commissions
    * Sales
    * Order ID
    * Sub-Publihser ID
    * Sub-Publisher Name
    * Sub-Publisher URL
    * Publisher Group ID
    * Publisher Group Name
    * Publisher ID
    * Publisher Name
    * Publisher URL
    * Offer ID
    * Offer Name
    * Link Id
    * Link Name<br>

    <figure><img src="../../.gitbook/assets/rakuten3.png" alt="&#x22;Add and Remove Columns&#x22; pop-in" width="306"><figcaption><p>"Add and Remove Columns" pop-in</p></figcaption></figure>


5.  Near the blue button "View Report", click on the arrow and "Get API" and copy the url generated.\
    <br>

    <figure><img src="../../.gitbook/assets/rakuten4.png" alt="Access path to the generated link"><figcaption><p>Access path to the generated link</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/LinkShare-08-01-2025_03_31_PM.png" alt=""><figcaption></figcaption></figure>

### Important information

If you have several Rakuten accounts and want to fill a unique table, you have to create several Rakuten connectors of course and especially respect the list's order and metrics's names. You can change the list order by moving column headings.\
<br>

<figure><img src="../../.gitbook/assets/rakuten5.png" alt="" width="563"><figcaption></figcaption></figure>

### Finish Quanti: configuration

```bash
//ran-reporting.rakutenmarketing.com/en/reports/[<API-REPORT>]/filters?
date_range=this-month&include_summary=Y&tz=GMT&date_type=transaction&token=[<API-KEY>]
```



1. In the connector setup form, enter the name of your choice.
2. Paste the Report key from the URL generated.
3. Paste the API token from the URL generated.

<figure><img src="../../.gitbook/assets/Quanti-App-08-01-2025_03_29_PM.png" alt=""><figcaption></figcaption></figure>

1. Settings : In most cases, you will need use&#x20;
   1. Date type : transaction
   2. Timezone : UTC
2. Click Save & Test. Quanti: will take it from here and sync your Rakuten data.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with one pre-built report: a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

### Affiliate Report

Rakuten affiliate performance report with impressions, clicks, orders, commissions and publisher details. Analyze Rakuten affiliate performance (impressions, clicks, orders, commissions). Compare performance by publisher, offer and tracking link.

Table: `affiliate_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `transactionDate` (key) | DATE | Report date |
| `linkId` (key) | STRING | Tracking link ID |
| `linkName` | STRING | Tracking link name |
| `offerId` (key) | INTEGER | Offer ID |
| `orderId` (key) | STRING | Order ID |
| `publisherGroupId` (key) | INTEGER | Publisher group ID |
| `publisherGroupName` | STRING | Publisher group name |
| `publisherId` (key) | INTEGER | Publisher ID |
| `publisherName` | STRING | Publisher name |
| `publisherUrl` | STRING | Publisher URL |
| `subPublisherId` (key) | STRING | Sub-publisher ID |
| `subPublisherName` | STRING | Sub-publisher name |
| `subPublisherUrl` | STRING | Sub-publisher URL |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of impressions |
| `clicks` | INTEGER | Number of clicks |
| `orders` | INTEGER | Number of orders |
| `sales` | FLOAT | Sales amount |
| `grossCommissions` | FLOAT | Gross commissions amount |
| `totalCommission` | FLOAT | Total commission amount |

</details>

<!-- End of the pre-built reports -->
