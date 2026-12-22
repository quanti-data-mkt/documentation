---
description: Follow our setup guide to connect Pennylane to QUANTI.
---

# Pennylane

<a href="https://dbdiagram.io/e/69443722e4bb1dd3a996db63/69443737e4bb1dd3a996dd95" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Prerequisites

Before connecting Pennylane to QUANTI, ensure you have:

* **Pennylane Account**: An active Pennylane account with appropriate access level
* **API Access**: Administrator or Accountant role to generate API credentials
* **Active Company**: At least one company configured in your Pennylane account
* **Financial Data**: Existing invoices, transactions, or accounting data to synchronize

***

## Setup Instructions

{% stepper %}
{% step %}
**Generate API Token**

* Log in to your Pennylane account
* Navigate to **Settings** > **Connectivity** > **data sharing**
* Click on **Generate new API token**
* Copy the generated token immediately (it will only be shown once)
* Store it securely

You will also need your **Company ID** to complete the QUANTI connector setup. You can find it directly in the URL when navigating in the Pennylane app:

```
https://app.pennylane.com/companies/{company-id}/...
```
{% endstep %}

{% step %}
**Connect to QUANTI**

* In QUANTI, click on **Connect to Pennylane**
* Paste your API token in the authentication field
* Click **Validate** to verify the connection
* Select the company you want to synchronize data from
* Click **Next**
{% endstep %}

{% step %}
**Connector Information**

* **Connector Name**: Define a unique name for your connector
* **Dataset ID**: Specify the BigQuery dataset ID where tables will be created
  * The dataset will be created automatically if it doesn't exist
* Click **Next**
{% endstep %}

{% step %}
**Select Prebuilt reports**

* Review the available Prebuilt reports (see section below for details)
* All tables are selected by default - you can deselect tables you don't need
* Recommended: Keep all tables enabled for complete financial data tracking
* Click **Next**
{% endstep %}

{% step %}
**Finish setup**

* Define a sync period and a lookback window - Click save
* For the first sync, you have the following options:
  * Activate auto-sync for recurring syncs based on your sync settings by clicking the switch button
  * Launch a historical data recovery by choosing your desired dates in the historical data tab
  * Launch a manual sync immediately by clicking the Sync now button
* Wait for the sync to complete. Then navigate to your data warehouse to verify that tables are populated
* Check the connector dashboard for sync status and any potential errors
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 13 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Bank accounts

Bank accounts linked to Pennylane. Bank accounts linked to Pennylane.

Table: `bank_accounts`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Unique ID of the bank account. |
| `company_id` | INTEGER | Unique Pennylane ID of the company, referencing companies.id. |
| `company_name` | STRING | Company name in Pennylane. |
| `establishment_id` | INTEGER | Unique ID of the bank that holds the account. |
| `establishment_name` | STRING | Name of the bank that holds the account. |
| `name` | STRING | Name of the bank account in Pennylane. |
| `connection` | STRING | Account connection type (e.g. EBICS, JeDeclare). Null means a manual account with no automatic sync. |
| `accounting_plan_item_id` | INTEGER | Unique ID of the accounting account linked to the bank account. |
| `accounting_plan_item_number` | STRING | Number of the accounting account linked to the bank account, starting with 512. |
| `accounting_plan_item_label` | STRING | Label of the accounting account linked to the bank account. |
| `currency` | STRING | Currency (e.g. EUR, USD). |
| `is_visible` | BOOLEAN | Whether the account is marked as visible in the Pennylane interface. |
| `is_synchronized` | BOOLEAN | Whether the account is set to sync automatically with Pennylane. |
| `balance` | FLOAT | Current account balance as provided by the bank. |
| `last_sync_success` | BOOLEAN | Whether the last sync succeeded. Null if the account has never been synced. |
| `last_sync_at` | TIMESTAMP | Date and time of the last sync. Null if the account has never been synced. |
| `created_at` | TIMESTAMP | Date and time the record was created in Pennylane. |
| `updated_at` | TIMESTAMP | Date and time the record was last updated in Pennylane. |
| `synchronized_at` | TIMESTAMP | Last synchronization time with the Pennylane app. |
| `deleted_at` | TIMESTAMP | Deletion date and time. Null if not deleted. |

</details>

### Companies

Legal entities with registration details and platform configuration. Legal entities with registration details and platform configuration.

Table: `companies`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Unique Pennylane identifier for the company. |
| `name` | STRING | Company name in Pennylane, used for display and search; may differ from the legal name. |
| `trade_name` | STRING | Trade name in Pennylane, which may differ from the legal name and the Pennylane name. |
| `registration_number` | STRING | Official registration number (such as the SIREN number in France). |
| `vat_number` | STRING | Intra-community VAT number, if applicable. |
| `country_alpha2` | STRING | Two-letter country code of the address. |
| `city` | STRING | City of the address. |
| `postal_code` | STRING | Postal code. |
| `saas_plan` | STRING | Pennylane plan the company subscribes to. |
| `cash_based_accounting` | BOOLEAN | True if the company uses cash-basis accounting, false if accrual accounting. |
| `vat_frequency` | STRING | How often VAT returns are filed (e.g. monthly, quarterly, yearly, not applicable). |
| `vat_day_of_month` | INTEGER | Day of the month VAT returns are due; relevant only when VAT frequency is monthly. |
| `fiscal_category` | STRING | French tax category (e.g. BIC-IS, BNC, SCM). |
| `fiscal_regime` | STRING | French tax regime (e.g. simplified or normal); may be empty. |
| `registration_date` | DATE | Date the company was officially registered. |
| `activity_code` | STRING | Business activity code defined by INSEE (NAF), if available. |
| `activity_sector` | STRING | Business sector derived from the activity code. |
| `legal_form_code` | STRING | Official INSEE legal form code. |
| `legal_form` | STRING | Legal form of the company, corresponding to the legal form code. |
| `created_at` | TIMESTAMP | Date and time the record was created in Pennylane. |
| `updated_at` | TIMESTAMP | Date and time the record was last updated in Pennylane. |
| `synchronized_at` | TIMESTAMP | Last synchronization time with the Pennylane app. |
| `deleted_at` | TIMESTAMP | Deletion date and time. Null if not deleted. |

</details>

### Company users

Users associated with companies. Users associated with companies.

Table: `company_users`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `user_id` (key) | INTEGER | Pennylane application ID of the user. |
| `company_id` (key) | INTEGER | Unique Pennylane ID of the company, referencing companies.id. |
| `company_name` | STRING | Company name in Pennylane. |
| `user_email` | STRING | The user's email address. |
| `user_first_name` | STRING | The user's first name. |
| `user_last_name` | STRING | The user's last name. |
| `user_last_activity` | DATE | Last date the user was active on Pennylane across all their companies. Null if they never logged in. |
| `role` | STRING | The user's role in the company, which determines their data-sharing permissions. |
| `firm_id` | INTEGER | ID of the accounting firm that produces the company's accounting documents. Null if accounting is handled in-house. |
| `firm_name` | STRING | Name of the accounting firm. Null if accounting is handled in-house. |
| `eligible_to_datasharing` | BOOLEAN | Whether the user's role allows them to enable data sharing. |
| `user_created_at` | TIMESTAMP | When the user was created in Pennylane. |
| `user_updated_at` | TIMESTAMP | When the user was last updated in Pennylane. |
| `synchronized_at` | TIMESTAMP | Last synchronization time with the Pennylane app. |
| `deleted_at` | TIMESTAMP | Deletion date and time. Null if not deleted. |
| `user_invitation_sent_at` | TIMESTAMP | When the invitation was sent to the user in Pennylane. |
| `user_invitation_accepted_at` | TIMESTAMP | When the user accepted the invitation in Pennylane. |

</details>

### Customers

Client data with identification and location. Client data with identification and location.

Table: `customers`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Unique identifier of the customer in Pennylane. |
| `name` | STRING | Customer name in Pennylane, which may differ from the legal name. |
| `company_id` | INTEGER | Unique Pennylane ID of the company, referencing companies.id. |
| `company_name` | STRING | Company name in Pennylane. |
| `vat_rate` | STRING | VAT rate applied to the third party, used as an automation rule by Pennylane OCR (e.g. FR_200, exempt). |
| `plan_item_number` | STRING | Account 411 number associated with the customer. |
| `pnl_plan_item_number` | STRING | Number of the third party's profit-and-loss account in the chart of accounts (class 7 for customers, class 6 for suppliers). |
| `postal_code` | STRING | Postal code. |
| `country_alpha2` | STRING | Two-letter country code of the address. |
| `city` | STRING | City of the address. |
| `registration_number` | STRING | Official registration number (such as the SIREN number in France). |
| `vat_number` | STRING | Intra-community VAT number, if applicable. |
| `activity_code` | STRING | Business activity code defined by INSEE (NAF), if available. |
| `legal_name` | STRING | Registered legal name, which may differ from the display name. |
| `registration_country_alpha2` | STRING | Country code of the registration address. Together with the registration number, it uniquely identifies the third party. |
| `synchronized_at` | TIMESTAMP | Last synchronization time with the Pennylane app. |
| `deleted_at` | TIMESTAMP | Deletion date and time. Null if not deleted. |

</details>

### Fiscal years

Fiscal year periods. Fiscal year periods.

Table: `fiscal_years`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Unique Pennylane ID of the fiscal year. |
| `company_id` | INTEGER | Unique Pennylane ID of the company, referencing companies.id. |
| `company_name` | STRING | Company name in Pennylane. |
| `company_external_id` | STRING | External ID of the company, referencing companies.external_id. |
| `start_year` | INTEGER | Calendar year in which the fiscal year starts. |
| `start_date` | DATE | First day of the fiscal year. |
| `end_date` | DATE | Last day of the fiscal year. |
| `descriptor` | STRING | Fiscal year label: a single year (e.g. 2022) if it starts and ends in the same year, otherwise a range (e.g. 2022-2023). |
| `closed_at` | TIMESTAMP | When the fiscal year was closed. |
| `updated_at` | TIMESTAMP | Date and time the record was last updated in Pennylane. |
| `synchronized_at` | TIMESTAMP | Last synchronization time with the Pennylane app. |
| `deleted_at` | TIMESTAMP | Deletion date and time. Null if not deleted. |

</details>

### Suppliers

Vendor legal entities. Vendor legal entities.

Table: `suppliers`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Unique supplier identifier in Pennylane. |
| `name` | STRING | Supplier's display name in Pennylane, which may differ from its legal name. |
| `company_id` | INTEGER | Unique Pennylane ID of the company, referencing companies.id. |
| `company_name` | STRING | Company name in Pennylane. |
| `vat_rate` | STRING | VAT rate applied to the third party, used as an automation rule by Pennylane OCR (e.g. FR_200, exempt). |
| `plan_item_number` | STRING | The supplier's 401 account number. |
| `pnl_plan_item_number` | STRING | Number of the third party's profit-and-loss account in the chart of accounts (class 7 for customers, class 6 for suppliers). |
| `postal_code` | STRING | Postal code. |
| `country_alpha2` | STRING | Two-letter country code of the address. |
| `city` | STRING | City of the address. |
| `registration_number` | STRING | Official registration number (such as the SIREN number in France). |
| `vat_number` | STRING | Intra-community VAT number, if applicable. |
| `activity_code` | STRING | Business activity code defined by INSEE (NAF), if available. |
| `legal_name` | STRING | Registered legal name, which may differ from the display name. |
| `registration_country_alpha2` | STRING | Country code of the registration address. Together with the registration number, it uniquely identifies the third party. |
| `synchronized_at` | TIMESTAMP | Last synchronization time with the Pennylane app. |
| `deleted_at` | TIMESTAMP | Deletion date and time. Null if not deleted. |

</details>

### Tags

All accounting entries with analytical tags at the most granular level. All accounting entries with analytical tags at the most granular level.

Table: `tags`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `company_id` (key) | INTEGER | Unique Pennylane ID of the company, referencing companies.id. |
| `analytical_ledger_id` (key) | INTEGER |  |
| `tag_label` (key) | STRING | Label of the analytical tag. |
| `tag_group` (key) | STRING | Name of the analytical tag group the tag belongs to. |
| `tag_weight` (key) | FLOAT | Weight of the tag, from 0 to 1. Weights of tags in the same group sum to 1 for an entry. |
| `deleted_at` (key) | TIMESTAMP | Deletion date and time. Null if not deleted. |

</details>

### Tax declarations

Tax declarations submitted to tax authorities. Tax declarations submitted to tax authorities.

Table: `tax_declarations`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Unique ID of the declaration in Pennylane. |
| `company_id` | INTEGER | Unique Pennylane ID of the company, referencing companies.id. |
| `company_name` | STRING | Company name in Pennylane. |
| `declaration_type` | STRING | Type of tax declaration: TVA, DAS2, IS, CVAE, RCM or Liasse. |
| `form` | STRING | Form number of the declaration. |
| `declaration_id` | INTEGER | ID of the declaration in Télédec. |
| `declaration_period_start_at` | DATE | Start date of the declaration period. |
| `declaration_period_end_at` | DATE | End date of the declaration period. |
| `declaration_status` | STRING | Declaration status: created, sent, accepted, rejected or error. |
| `is_declaration_validated` | BOOLEAN | True if the declaration is validated. |
| `is_payment_validated` | BOOLEAN | True if the payment is validated. |
| `payment_amount` | FLOAT | Payment amount shown on the tax declaration. |
| `reason_for_rejection` | STRING | If the declaration is in error, the reason Télédec gave for rejecting it. |
| `created_at` | TIMESTAMP | Date and time the record was created in Pennylane. |
| `updated_at` | TIMESTAMP | Date and time the record was last updated in Pennylane. |
| `synchronized_at` | TIMESTAMP | Last synchronization time with the Pennylane app. |
| `deleted_at` | TIMESTAMP | Deletion date and time. Null if not deleted. |

</details>

## Fact tables

### Analytical ledger

All accounting entries with analytical tags at the most granular level. All accounting entries with analytical tags at the most granular level.

Table: `analytical_ledger`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `company_id` (key) | INTEGER | Unique Pennylane ID of the company, referencing companies.id. |
| `company_name` | STRING | Company name in Pennylane. |
| `id` (key) | INTEGER | Unique ID of the general ledger entry, referencing general_ledger.id. |
| `date` | DATE | Entry date. |
| `lettering` | INTEGER | ID shared by entries grouped together through lettering. Null if the entry is not lettered. |
| `label` | STRING | Entry label, defaulting to the label of the attached document. |
| `credit` | FLOAT | Credit amount of the entry. |
| `plan_item_number` | STRING | Standard account number in the chart of accounts. |
| `plan_item_label` | STRING | Account label in the chart of accounts. |
| `journal_code` | STRING | Short code of the journal the entry belongs to. |
| `journal_label` | STRING | Name of the journal the entry belongs to. |
| `document_id` | INTEGER | ID of the linked document, such as an invoice, bank transaction or miscellaneous operation. |
| `document_label` | STRING | Label of the linked document. |
| `invoice_number` | STRING | Invoice number, when the linked document is an invoice. |
| `invoice_link` | STRING | Link to the invoice in the Pennylane app, when the linked document is an invoice. |
| `fec_pieceref` | STRING | Unique identifier of each accounting entry, used for tracking and audit. Unlike the ID, it appears in FEC files. |
| `document_created_at` | TIMESTAMP | Creation date of the linked document. |
| `document_updated_at` | TIMESTAMP | Last update date of the linked document. |
| `thirdparty_id` | INTEGER | ID of the supplier or customer, referencing suppliers.id or customers.id. May be inherited from the document for 4xx and 5xx accounts. |
| `thirdparty_plan_item_number` | STRING | Third party's 401 or 411 account number in the chart of accounts. |
| `thirdparty_plan_item_label` | STRING | Label of the third party's account. |
| `analytical_code` | STRING | Analytical code of the tag. |
| `deleted_at` (key) | TIMESTAMP | Deletion date and time. Null if not deleted. |
| `synchronized_at` | TIMESTAMP | Last synchronization time with the Pennylane app. |
| `fiscal_start_date` | DATE | Start date of the fiscal year containing this entry |
| `fiscal_end_date` | DATE | End date of the fiscal year containing this entry |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `debit` | FLOAT | Debit amount of the entry. |

</details>

### Bank transactions

Bank transactions with execution dates and payment status. Bank transactions with execution dates and payment status.

Table: `bank_transactions`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Unique identifier of the transaction. |
| `execution_date` | DATE | Date the transaction was executed. |
| `company_id` | INTEGER | Unique Pennylane ID of the company, referencing companies.id. |
| `thirdparty_name` | STRING | Name of the supplier or customer (third party) in Pennylane. |
| `thirdparty_id` | INTEGER | ID of the supplier or customer, referencing suppliers.id or customers.id. May be inherited from the document for 4xx and 5xx accounts. |
| `label` | STRING | Transaction label as provided by the bank. |
| `amount_eur` | FLOAT | Amount in euros (bank_transactions: transaction amount; invoices: total including taxes, currency conversions apply when populated). |
| `outstanding_balance` | FLOAT | Amount still due on the invoice (for bank_transactions, the invoice linked to the transaction). 0 for fully paid invoices. |
| `currency` | STRING | Currency (e.g. EUR, USD). |
| `currency_amount` | FLOAT | Transaction amount in its original currency. |
| `source` | STRING | Origin of the record (bank_transactions: e.g. Fintecture, Connectors, Bridge, Stripe; invoices: import source e.g. Email, Google Drive, Dropbox, FEC). |
| `is_potential_duplicate` | BOOLEAN | Flags a transaction that matches another in amount, account and execution date. |
| `sftp_ebics_files_filename` | STRING | Name of the SFTP EBICS file. Applies only to EBICS connector transactions. |
| `sftp_ebics_files_created_at` | TIMESTAMP | Creation date of the SFTP EBICS file. |
| `accountants_view_status` | STRING | Transaction status in the accountant view: Waiting details, Deleted, Pre-processed, To be processed or Processed. |
| `proof_status` | STRING | Supporting-document status: available, missing, optional or lost. |
| `synchronized_at` | TIMESTAMP | Last synchronization time with the Pennylane app. |
| `deleted_at` | TIMESTAMP | Deletion date and time. Null if not deleted. |

</details>

### Customer invoices

Invoices issued to customers. Invoices issued to customers.

Table: `customer_invoices`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Unique invoice identifier in Pennylane. |
| `created_date` | DATE | Date the invoice was created in Pennylane. It may differ from the issue date. |
| `issue_date` | DATE | Invoice issue date. If received after the books close, defaults to the first day of the next open period. |
| `deadline` | DATE | Invoice due date. |
| `company_id` | INTEGER | Unique Pennylane ID of the company, referencing companies.id. |
| `customer_id` | INTEGER | ID of the company's customer in Pennylane, referencing customers.id. |
| `customer_name` | STRING | Customer name as configured in Pennylane. May differ slightly from the name on the invoice. |
| `amount_eur` | FLOAT | Amount in euros (bank_transactions: transaction amount; invoices: total including taxes, currency conversions apply when populated). |
| `amount_eur_excl_taxes` | FLOAT | Total invoice amount in euros, excluding taxes. Currency conversions apply when populated. |
| `currency` | STRING | Currency (e.g. EUR, USD). |
| `label` | STRING | Invoice label as displayed in Pennylane. |
| `invoice_number` | STRING | Invoice number as stated on the invoice. Unique per company_id. |
| `source` | STRING | Origin of the record (bank_transactions: e.g. Fintecture, Connectors, Bridge, Stripe; invoices: import source e.g. Email, Google Drive, Dropbox, FEC). |
| `is_paid` | BOOLEAN | True if the invoice has been matched to its payment, false otherwise. |
| `outstanding_balance` | FLOAT | Amount still due on the invoice (for bank_transactions, the invoice linked to the transaction). 0 for fully paid invoices. |
| `created_at` | TIMESTAMP | Date and time the record was created in Pennylane. |
| `updated_at` | TIMESTAMP | Date and time the record was last updated in Pennylane. |
| `deleted_at` | TIMESTAMP | Deletion date and time. Null if not deleted. |
| `synchronized_at` | TIMESTAMP | Last synchronization time with the Pennylane app. |

</details>

### General ledger

All journal entries at the most granular level for comprehensive accounting records. All journal entries at the most granular level for comprehensive accounting records.

Table: `general_ledger`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `company_id` | INTEGER | Unique Pennylane ID of the company, referencing companies.id. |
| `company_name` | STRING | Company name in Pennylane. |
| `id` (key) | INTEGER | Unique ID of the general ledger entry. |
| `date` | DATE | Entry date. |
| `lettering` | INTEGER | ID shared by entries grouped together through lettering. Null if the entry is not lettered. |
| `label` | STRING | Entry label, defaulting to the label of the attached document. |
| `debit` | FLOAT | Debit amount of the entry. |
| `credit` | FLOAT | Credit amount of the entry. |
| `plan_item_number` | STRING | Standard account number in the chart of accounts. Accounts with different VAT rates can share a number. |
| `plan_item_label` | STRING | Account label in the chart of accounts. |
| `journal_code` | STRING | Short code of the journal the entry belongs to. |
| `journal_label` | STRING | Name of the journal the entry belongs to. |
| `document_id` | INTEGER | ID of the linked document, such as an invoice, bank transaction or miscellaneous operation. |
| `document_label` | STRING | Label of the linked document. |
| `invoice_number` | STRING | Invoice number, when the document attached to the entry is an invoice. |
| `fec_pieceref` | STRING | Unique identifier of each accounting entry, used for tracking and audit. Unlike the ID, it appears in FEC files. |
| `thirdparty_id` | INTEGER | ID of the supplier or customer, referencing suppliers.id or customers.id. May be inherited from the document for 4xx and 5xx accounts. |
| `thirdparty_plan_item_number` | STRING | Third party's 401 or 411 account number in the chart of accounts. |
| `thirdparty_plan_item_label` | STRING | Label of the third party's account. |
| `invoice_link` | STRING | Link to the invoice in the Pennylane app, when the linked document is an invoice. |
| `created_by` | STRING | Email of the user who created the accounting entry. |
| `document_created_at` | TIMESTAMP | Creation date of the linked document. |
| `document_updated_at` | TIMESTAMP | Last update date of the linked document. |
| `synchronized_at` | TIMESTAMP | Last synchronization time with the Pennylane app. |
| `deleted_at` | TIMESTAMP | Deletion date and time. Null if not deleted. |

</details>

### Supplier invoices

Supplier invoices received through various channels. Supplier invoices received through various channels.

Table: `supplier_invoices`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Unique identifier of the invoice in Pennylane. |
| `created_date` | DATE | Date the invoice was created in Pennylane. It may differ from the issue date. |
| `issue_date` | DATE | Invoice issue date. If received after the books close, defaults to the first day of the next open period. |
| `deadline` | DATE | Invoice due date. |
| `company_id` | INTEGER | Unique Pennylane ID of the company, referencing companies.id. |
| `supplier_id` | INTEGER | Unique Pennylane supplier ID, referencing suppliers.id. |
| `supplier_name` | STRING | Supplier name as configured in Pennylane. May differ slightly from the name on the invoice. |
| `amount_eur` | FLOAT | Amount in euros (bank_transactions: transaction amount; invoices: total including taxes, currency conversions apply when populated). |
| `amount_eur_excl_taxes` | FLOAT | Total invoice amount in euros, excluding taxes. Currency conversions apply when populated. |
| `currency` | STRING | Currency (e.g. EUR, USD). |
| `label` | STRING | Invoice label as displayed in Pennylane. |
| `invoice_number` | STRING | Invoice number as stated on the invoice. Unique per supplier. |
| `source` | STRING | Origin of the record (bank_transactions: e.g. Fintecture, Connectors, Bridge, Stripe; invoices: import source e.g. Email, Google Drive, Dropbox, FEC). |
| `is_paid` | BOOLEAN | True if the invoice has been matched to its payment, false otherwise. |
| `created_at` | TIMESTAMP | Date and time the record was created in Pennylane. |
| `updated_at` | TIMESTAMP | Date and time the record was last updated in Pennylane. |
| `deleted_at` | TIMESTAMP | Deletion date and time. Null if not deleted. |
| `synchronized_at` | TIMESTAMP | Last synchronization time with the Pennylane app. |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Data Refresh**: Pennylane data can be synchronized multiple times per day depending on your subscription plan
* **Historical Data**: Full historical data is available with no API limitations on date ranges
* **Real-time Sync**: For critical financial operations, use manual sync to get the most up-to-date data
* **Currency**: All amounts are stored in the company's default currency as configured in Pennylane
* **VAT Rates**: VAT rates are stored as decimal values (e.g., 0.20 for 20%)
* **Invoice Status**: Invoice statuses include: draft, pending, paid, partially\_paid, late, cancelled
* **Payment Terms**: Payment terms are stored in days (e.g., 30 for "30 days net")
* **API Rate Limits**: Pennylane enforces rate limits on API requests. QUANTI automatically manages these limits to ensure reliable data extraction
* **Accounting Standards**: Data follows French accounting standards (Plan Comptable Général)

{% hint style="warning" %}
**`general_ledger` and `analytical_ledger` — only new entries are picked up automatically**

These two tables use `document_created_at` as the synchronization date field. The incremental sync only captures entries whose linked document was **created** within the sync window — entries that are **modified** after their initial creation are not re-synced automatically, even if the values change (correction, reclassification, lettering update…).

To capture updates to existing entries, go to the connector's **Historical data** tab and launch a reload over the affected period.
{% endhint %}

***

## Troubleshooting

<details>

<summary>Connection Issues</summary>

* Verify that your API token is valid and hasn't expired
* Ensure your Pennylane account has Administrator or Accountant permissions
* Check that API access is enabled in your Pennylane subscription plan
* Verify that the selected company is active in Pennylane

</details>

<details>

<summary>Missing Data</summary>

* Draft invoices may not be synchronized by default
* Archived transactions or documents may be excluded
* Check date filters in your sync configuration
* Some data may require specific Pennylane modules to be activated

</details>

<details>

<summary>Data Discrepancies</summary>

* Ensure all invoices are validated/finalized in Pennylane before sync
* Check that journal entries are posted (not in draft status)
* Verify that the sync period covers the expected date range
* Compare amounts in the base currency if multi-currency is enabled

</details>

<details>

<summary>Need Help?</summary>

Contact QUANTI support at [support@quanti.io](mailto:support@quanti.io) or consult our comprehensive documentation at [www.quanti.io/learn](https://www.quanti.io/learn)

</details>
