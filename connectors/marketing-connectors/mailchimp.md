---
description: 'Follow our setup guide to connect Mailchimp to QUANTI:'
---

# Mailchimp

<a href="https://dbdiagram.io/e/684ae5df1dff20a534caede9/684ae84a1dff20a534cb4a46" class="button primary" data-icon="table-tree">Prebuilt reports and definition  </a>

***

## <mark style="background-color:blue;">Prerequisites</mark>

To connect Mailchimp to Quanti:, you need to access a [Mailchimp](https://login.mailchimp.com/?locale=en) account.

***

## <mark style="background-color:blue;">Setup instructions</mark>

* Authorize your account : Connect your Mailchimp account to permit Quanti: to access to your data
* Connector information
  1. Connector Name : Name your connector. It must be unique.
  2. Dataset ID : Define the ID of the dataset. It must not exist yet, as it will be created and data will be sent there.
* Select queries: You can select pre-built queries that you want to sync.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 5 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Campaigns history

Table containing the full configuration and metadata of all email campaigns (newsletters, promotions, A/B tests, RSS). Stores attributes including campaign type, sending parameters, tracking options, personalization settings and multivariate test results.

Table: `campaigns_history`

<details>
<summary>Columns</summary>

</details>

### Lists history

Contains historical information about email lists/audiences including contact details, campaign defaults, and subscription settings.

Table: `lists_history`

<details>
<summary>Columns</summary>

</details>

## Fact tables

### Campaign recipient activity

Records actions taken by recipients on email campaigns including opens, clicks, bounces with timestamps and IP addresses.

Table: `campaigns_recipient_activity`

<details>
<summary>Columns</summary>

</details>

### Campaign recipient history

Lists recipients targeted by each campaign with their campaign, member and list associations.

Table: `campaigns_recipient_history`

<details>
<summary>Columns</summary>

</details>

### Members history

Tracks subscriber details and their list associations including email, location, subscription status and engagement metrics.

Table: `members_history`

<details>
<summary>Columns</summary>

</details>

<!-- End of the pre-built reports -->
