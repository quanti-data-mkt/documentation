---
description: 'Follow our setup guide to connect Pennylane to QUANTI: via the public REST API'
---

# Pennylane API

{% hint style="info" %}
This connector uses the [Pennylane public REST API](https://pennylane.readme.io/docs/oauth-20-walkthrough) with **OAuth2** authentication. It is distinct from the **Pennylane** connector (which uses Redshift Data Sharing) and targets clients who prefer or require API access. One connection = one Pennylane company.
{% endhint %}

***

## Overview

The Pennylane API connector centralizes your accounting and financial data into your data warehouse. It covers the full accounting scope accessible via the Pennylane REST API: ledger entries, invoices, bank transactions, customers, suppliers, bank accounts, fiscal years, and analytical tags.

Data is split into two types:

* **Dimension tables** (append-only) — reference data fetched in full on every run: `companies`, `fiscal_years`, `customers`, `suppliers`, `bank_accounts`, `quotes`, `tags` (`quotes` is replaced in full on every run instead of appended)
* **Transaction tables** (delete-insert on `_quanti_date`) — fact data fetched day by day using a lookback window: `bank_transactions`, `customer_invoices`, `customer_invoice_lines`, `supplier_invoices`, `general_ledger`, `analytical_ledger`

{% hint style="warning" %}
**`_quanti_date` semantics differ from the Pennylane (Redshift) connector.** On this connector, `_quanti_date` maps to the **accounting or issue date** (the date field used as the API filter), not the record creation timestamp. A migration from the Redshift connector may produce gaps or overlaps on historical data for ledger and invoice tables.
{% endhint %}

***

## Data Model

<a href="https://dbdiagram.io/e/6aa01a38ff72c756bc0c4146/6aa01a71ff72c756bc0c45d2" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

```mermaid
erDiagram
    companies {
        int id PK
        string name
        string registration_number
    }
    fiscal_years {
        int id PK
        date start_date
        date end_date
        string status
        timestamp created_at
        timestamp updated_at
    }
    customers {
        int id PK
        string name
        string customer_type
        int ledger_account_id
        string country_alpha2
        timestamp created_at
        timestamp updated_at
    }
    suppliers {
        int id PK
        string name
        int ledger_account_id
        string country_alpha2
        timestamp created_at
        timestamp updated_at
    }
    bank_accounts {
        int id PK
        string name
        string currency
        float balance
        int journal_id
        int ledger_account_id
        timestamp created_at
        timestamp updated_at
    }
    tags {
        int analytical_ledger_id FK
        string tag_label
        string tag_group
        float tag_weight
    }
    quotes {
        int id PK
        string quote_number
        date quote_date
        date expiry_date
        int customer_id FK
        float amount
        string status
        timestamp created_at
        timestamp updated_at
    }
    bank_transactions {
        int id PK
        date execution_date
        float amount
        string currency
        int bank_account_id FK
        int customer_id FK
        int supplier_id FK
        timestamp created_at
        timestamp updated_at
    }
    customer_invoices {
        int id PK
        date issue_date
        date deadline
        int customer_id FK
        int quote_id FK
        float amount
        string status
        timestamp created_at
        timestamp updated_at
    }
    customer_invoice_lines {
        int id PK
        int invoice_id FK
        date issue_date
        int product_id
        float quantity
        float amount
        date imputation_start_date
        date imputation_end_date
        timestamp created_at
        timestamp updated_at
    }
    supplier_invoices {
        int id PK
        date issue_date
        date deadline
        int supplier_id FK
        float amount
        string payment_status
        timestamp created_at
        timestamp updated_at
    }
    general_ledger {
        int id PK
        date date
        float debit
        float credit
        string plan_item_number
        string journal_code
        int document_id
        timestamp document_created_at
        timestamp document_updated_at
    }
    analytical_ledger {
        int id PK
        date date
        float debit
        float credit
        string plan_item_number
        string journal_code
        int document_id
        string analytical_code
        date fiscal_start_date
        date fiscal_end_date
    }

    bank_accounts ||--o{ bank_transactions : "bank_account_id"
    customers ||--o{ bank_transactions : "customer_id"
    suppliers ||--o{ bank_transactions : "supplier_id"
    customers ||--o{ quotes : "customer_id"
    customers ||--o{ customer_invoices : "customer_id"
    quotes ||--o{ customer_invoices : "quote_id"
    customer_invoices ||--o{ customer_invoice_lines : "invoice_id"
    suppliers ||--o{ supplier_invoices : "supplier_id"
    analytical_ledger ||--o{ tags : "analytical_ledger_id"
    fiscal_years ||--o{ analytical_ledger : "fiscal dates"
```

***

## Prerequisites

* An active **Pennylane account** with at least one company configured
* A user role of **Administrator** or **Accountant** in the target company

No API token or manual credential generation is required — authentication is handled via OAuth2.

***

## Setup Instructions

{% stepper %}
{% step %}
**Authorize your Pennylane account**

Click **Continue with Pennylane**. You will be redirected to Pennylane to authorize QUANTI: to access your accounting data in read-only mode.

QUANTI: requests the following scopes: `fiscal_years`, `customers`, `suppliers`, `bank_accounts`, `transactions`, `customer_invoices`, `supplier_invoices`, `ledger_entries`, `journals`, `categories`, `quotes` — all read-only.

{% hint style="info" %}
**Refresh token rotation**: Pennylane invalidates the refresh token on every use and issues a new one. QUANTI: automatically persists the new token after each renewal — no manual re-authorization is needed as long as runs occur at least once every 90 days.
{% endhint %}
{% endstep %}

{% step %}
**Select your Prebuilt reports**

Choose which tables to activate. You can enable all reports or select only those relevant to your use case. See the [Prebuilt Reports](#pre-built-reports) section for a description of each table.
{% endstep %}

{% step %}
**Name your connector**

Give the connector a unique name within your QUANTI: project, then click **Create**.
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 13 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

{% hint style="info" %}
`amount` is always in the invoice `currency`. The Pennylane API does not expose an EUR-converted amount for foreign-currency invoices — for multi-currency analysis, apply your own exchange rate conversion.
{% endhint %}

{% hint style="warning" %}
**`general_ledger` and `analytical_ledger` — modifications to existing entries are not automatically re-synced**

The accounting date (`date`) used as `_quanti_date` is set when the entry is created and **does not change** when the entry is later modified (correction, reclassification, lettering…). If the modification's accounting date falls outside the current lookback window, it will not be captured by the next incremental run.

To capture updates to existing entries, go to the connector's **Historical data** tab and launch a reload over the affected period.
{% endhint %}

## Dimension tables

### Bank accounts

Bank accounts linked to Pennylane. Bank accounts linked to Pennylane. Fetched in full on every run - the bank_accounts endpoint has no filter param at all.

Table: `bank_accounts`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Bank account identifier |
| `name` | STRING | Bank account name |
| `currency` | STRING | Account currency |
| `bank_establishment_id` | INTEGER | Bank establishment identifier |
| `journal_id` | INTEGER | Linked journal identifier |
| `ledger_account_id` | INTEGER | Linked ledger account identifier |
| `created_at` | TIMESTAMP | Creation timestamp |
| `updated_at` | TIMESTAMP | Last update timestamp |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `balance` | FLOAT | Current account balance |

</details>

### Companies

Legal entity for the connected company. Identify the Pennylane company this connection is scoped to. The public API only exposes the current company profile via /me (id, name, registration number) - it has no company detail/list endpoint, so this table is intentionally thin compared to the Data Sharing 'companies' export.

Table: `companies`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Company identifier |
| `name` | STRING | Company legal name |
| `registration_number` | STRING | Company registration number (SIREN/SIRET or local equivalent) |

</details>

### Customers

Client data with identification and location. Client data with identification and location. Fetched in full on every run - the customers endpoint has no documented date filter.

Table: `customers`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Customer identifier |
| `name` | STRING | Customer name |
| `customer_type` | STRING | 'company' or 'individual' |
| `ledger_account_id` | INTEGER | Linked ledger account identifier |
| `registration_number` | STRING | Customer registration number |
| `vat_number` | STRING | Customer VAT number |
| `postal_code` | STRING | Billing address postal code |
| `city` | STRING | Billing address city |
| `country_alpha2` | STRING | Billing address country (ISO alpha-2) |
| `external_reference` | STRING | External system reference |
| `created_at` | TIMESTAMP | Creation timestamp |
| `updated_at` | TIMESTAMP | Last update timestamp |

</details>

### Fiscal years

Fiscal year periods. Fiscal year periods, used to bound accounting reports to a closed or open exercise.

Table: `fiscal_years`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Fiscal year identifier |
| `start_date` | DATE | Fiscal year start date |
| `end_date` | DATE | Fiscal year end date |
| `status` | STRING | Fiscal year status: open, reopen, closed or frozen |
| `created_at` | TIMESTAMP | Creation timestamp |
| `updated_at` | TIMESTAMP | Last update timestamp |

</details>

### Quotes

Customer quotes with status and amounts. Join to customer_invoices on customer_invoices.quote_id = quotes.id. Customer quotes, to follow quote -> invoice -> payment via customer_invoices.quote_id. Fetched in full on every run - the quotes endpoint only filters on id, customer_id and status.

Table: `quotes`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Quote identifier |
| `quote_number` | STRING | Quote number |
| `label` | STRING | Quote label |
| `external_reference` | STRING | External system reference |
| `customer_id` | INTEGER | Customer identifier |
| `quote_date` | DATE | Quote issue date |
| `expiry_date` | DATE | Quote expiry date |
| `status` | STRING | Quote status: pending, accepted, denied, invoiced, expired |
| `currency` | STRING | Quote currency (ISO 4217) |
| `archived_at` | TIMESTAMP | Archive timestamp, null if not archived |
| `created_at` | TIMESTAMP | Creation timestamp |
| `updated_at` | TIMESTAMP | Last update timestamp |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `amount` | FLOAT | Total quote amount, tax included, in euros |
| `currency_amount` | FLOAT | Total quote amount, tax included, in the quote currency |
| `currency_amount_before_tax` | FLOAT | Quote amount before tax, in the quote currency |
| `tax` | FLOAT | Total tax amount |
| `currency_tax` | FLOAT | Total tax amount, in the quote currency |

</details>

### Suppliers

Vendor legal entities. Vendor legal entities. Fetched in full on every run - the suppliers endpoint has no documented date filter.

Table: `suppliers`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Supplier identifier |
| `name` | STRING | Supplier name |
| `ledger_account_id` | INTEGER | Linked ledger account identifier |
| `registration_number` | STRING | Supplier registration number |
| `vat_number` | STRING | Supplier VAT number |
| `postal_code` | STRING | Postal address postal code |
| `city` | STRING | Postal address city |
| `country_alpha2` | STRING | Postal address country (ISO alpha-2) |
| `external_reference` | STRING | External system reference |
| `created_at` | TIMESTAMP | Creation timestamp |
| `updated_at` | TIMESTAMP | Last update timestamp |
| `due_date_delay` | INTEGER | Default payment term granted by the supplier, in days (e.g. 30, 60). Applied according to due_date_rule. Null when not set on the supplier |
| `due_date_rule` | STRING | How the due date is computed from due_date_delay: days (invoice date + N days) or days_or_end_of_month (N days, end of month). Null when not set on the supplier |
| `payment_method` | STRING | Default method used to pay the supplier: automatic_transfer, manual_transfer, automatic_debiting, bill_of_exchange, check, cash, card or other. Null when not set on the supplier |

</details>

### Tags

Analytical tag assignments on ledger entry lines, exploded one row per (line, tag). Analytical tag assignments on ledger entry lines, exploded one row per (line, tag) - a line can carry several weighted tags. Modeled as a dimension (like the Redshift version) but fetched incrementally since ledger_entry_lines' date filter is documented, unlike this connector's other dimensions - re-scanning the full ledger every run would be wasteful.

Table: `tags`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `analytical_ledger_id` (key) | INTEGER | Ledger entry line this tag assignment belongs to |
| `tag_label` (key) | STRING | Analytical tag label |
| `tag_group` (key) | STRING | Analytical tag group label, resolved from the category_groups dictionary |
| `tag_weight` (key) | FLOAT | Share of the line amount allocated to this tag (0-1) |

</details>

## Fact tables

### Analytical ledger

All accounting entry lines with their primary analytical tag, at the most granular level. All accounting entry lines with their primary analytical tag. A line can carry several weighted analytical tags in Pennylane; this table exposes only the first/primary one to mirror the single-column Redshift shape - see the 'tags' prebuild for the fully exploded (line x tag) breakdown with weights.

Table: `analytical_ledger`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Ledger entry line identifier |
| `date` | DATE | Accounting date |
| `label` | STRING | Line label |
| `credit` | FLOAT | Credit amount |
| `plan_item_number` | STRING | Chart of accounts account number |
| `journal_code` | STRING | Journal code, resolved from the journals dictionary |
| `journal_label` | STRING | Journal label, resolved from the journals dictionary |
| `document_id` | INTEGER | Parent ledger entry identifier |
| `document_label` | STRING | Parent ledger entry label |
| `invoice_number` | STRING | Related invoice number, if any |
| `invoice_link` | STRING | Link to the attached document, if any |
| `fec_pieceref` | STRING | FEC piece reference (piece_number) |
| `document_created_at` | TIMESTAMP | Parent ledger entry creation timestamp |
| `document_updated_at` | TIMESTAMP | Parent ledger entry last update timestamp |
| `analytical_code` | STRING | Primary analytical tag code assigned to this line (see the 'tags' table for the full multi-tag breakdown with weights) |
| `fiscal_start_date` | DATE | Start date of the fiscal year containing this entry |
| `fiscal_end_date` | DATE | End date of the fiscal year containing this entry |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `debit` | FLOAT | Debit amount |

</details>

### Bank transactions

Bank transactions with execution dates and reconciliation status. Bank transactions with execution dates, matched customer/supplier and reconciliation status.

Table: `bank_transactions`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Transaction identifier |
| `execution_date` | DATE | Transaction date |
| `label` | STRING | Transaction label |
| `currency` | STRING | Transaction currency |
| `currency_amount` | FLOAT | Amount in the transaction currency |
| `outstanding_balance` | FLOAT | Bank account balance after this transaction |
| `bank_account_id` | INTEGER | Bank account identifier |
| `customer_id` | INTEGER | Matched customer identifier, if any |
| `supplier_id` | INTEGER | Matched supplier identifier, if any |
| `archived_at` | TIMESTAMP | Archival timestamp, if archived |
| `created_at` | TIMESTAMP | Creation timestamp |
| `updated_at` | TIMESTAMP | Last update timestamp |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `amount` | FLOAT | Transaction amount |

</details>

### Customer invoice lines

Line items of the invoices and credit notes issued to customers, with their imputation period. Invoice line items with their imputation period, to allocate invoiced amounts to the period they cover.

Table: `customer_invoice_lines`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Invoice line identifier |
| `invoice_id` | INTEGER | Identifier of the parent invoice or credit note (joins customer_invoices.id) |
| `invoice_number` | STRING | Number of the parent invoice or credit note |
| `issue_date` | DATE | Issue date of the parent invoice or credit note |
| `label` | STRING | Line label |
| `description` | STRING | Line description |
| `product_id` | INTEGER | Identifier of the product sold on the line, null if none |
| `unit` | STRING | Unit of the quantity |
| `currency` | STRING | Currency of the parent invoice, applies to currency_amount_before_tax |
| `vat_rate` | STRING | VAT rate code (e.g. FR_200, exempt) |
| `imputation_start_date` | DATE | Start date of the imputation period of the line, null if not set |
| `imputation_end_date` | DATE | End date of the imputation period of the line, null if not set |
| `created_at` | TIMESTAMP | Creation timestamp |
| `updated_at` | TIMESTAMP | Last update timestamp |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `quantity` | FLOAT | Number of units |
| `amount` | FLOAT | Line total in euros, tax included, after discount |
| `tax` | FLOAT | Line tax amount in euros |
| `currency_amount_before_tax` | FLOAT | Line total before tax, in the invoice currency |

</details>

### Customer invoices

Invoices issued to customers. Invoices issued to customers, with payment status and outstanding balance.

Table: `customer_invoices`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Invoice identifier |
| `issue_date` | DATE | Invoice issue date |
| `deadline` | DATE | Payment deadline |
| `customer_id` | INTEGER | Customer identifier |
| `invoice_number` | STRING | Invoice number |
| `label` | STRING | Invoice label |
| `currency` | STRING | Invoice currency |
| `status` | STRING | Invoice status (e.g. paid, partially_paid, late, cancelled, partially_cancelled, credit_note). A cancelled invoice still has is_paid = true and outstanding_balance = 0: rely on this field |
| `is_paid` | BOOLEAN | Whether the invoice is fully paid |
| `is_draft` | BOOLEAN | Whether the invoice is still a draft |
| `outstanding_balance` | FLOAT | Remaining amount to be paid, tax included |
| `external_reference` | STRING | External system reference |
| `quote_id` | INTEGER | Identifier of the quote at the origin of the invoice, null if none (joins quotes.id) |
| `credited_invoice_id` | INTEGER | On a credit note, identifier of the invoice it cancels (joins customer_invoices.id); null on a regular invoice |
| `created_at` | TIMESTAMP | Creation timestamp |
| `updated_at` | TIMESTAMP | Last update timestamp |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `amount` | FLOAT | Total invoice amount, tax included |
| `tax` | FLOAT | Total tax amount |

</details>

### General ledger

All journal entry lines at the most granular level for comprehensive accounting records. All journal entry lines at the most granular level for comprehensive accounting records. Built by joining ledger_entry_lines with their parent ledger_entries (for invoice/document header fields) and the journals dictionary (for journal code/label) client-side, since the API doesn't inline those on the line object. Fields with no API equivalent (thirdparty_*, created_by, lettering, plan_item_label) are intentionally omitted - see CONNECTOR_SPEC.md.

Table: `general_ledger`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Ledger entry line identifier |
| `date` | DATE | Accounting date |
| `label` | STRING | Line label |
| `plan_item_number` | STRING | Chart of accounts account number |
| `journal_code` | STRING | Journal code, resolved from the journals dictionary |
| `journal_label` | STRING | Journal label, resolved from the journals dictionary |
| `document_id` | INTEGER | Parent ledger entry identifier |
| `document_label` | STRING | Parent ledger entry label |
| `invoice_number` | STRING | Related invoice number, if any |
| `fec_pieceref` | STRING | FEC piece reference (piece_number) |
| `invoice_link` | STRING | Link to the attached document, if any |
| `document_created_at` | TIMESTAMP | Parent ledger entry creation timestamp |
| `document_updated_at` | TIMESTAMP | Parent ledger entry last update timestamp |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `debit` | FLOAT | Debit amount |
| `credit` | FLOAT | Credit amount |

</details>

### Supplier invoices

Supplier invoices received through various channels. Supplier invoices received through various channels, with payment status and outstanding balance.

Table: `supplier_invoices`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Invoice identifier |
| `issue_date` | DATE | Invoice issue date |
| `deadline` | DATE | Payment deadline |
| `supplier_id` | INTEGER | Supplier identifier |
| `invoice_number` | STRING | Invoice number |
| `currency` | STRING | Invoice currency |
| `payment_status` | STRING | Payment status (e.g. to_be_paid, paid) |
| `is_paid` | BOOLEAN | Whether the invoice is fully paid |
| `outstanding_balance` | FLOAT | Remaining amount to be paid, tax included |
| `source` | STRING | Import channel (e.g. dropbox, email, manual) |
| `external_reference` | STRING | External system reference |
| `created_at` | TIMESTAMP | Creation timestamp |
| `updated_at` | TIMESTAMP | Last update timestamp |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `amount` | FLOAT | Total invoice amount, tax included |
| `tax` | FLOAT | Total tax amount |

</details>

<!-- End of the pre-built reports -->

## Pennylane API vs Pennylane (Redshift)

Two Pennylane connectors are available in QUANTI:. Choose based on your setup:

| | **Pennylane API** (this connector) | **Pennylane** (Redshift) |
|---|---|---|
| Auth | OAuth2 | Redshift Data Sharing credentials |
| Tables | 13 | 13 |
| Missing tables | `company_users`, `tax_declarations` | — |
| `_quanti_date` on ledger/invoices | Accounting / issue date | Record creation date |
| Field count | Fewer (API surface is limited) | More (full Redshift schema) |

`company_users` and `tax_declarations` are not available on this connector — the Pennylane public API does not expose the corresponding endpoints.

***

## Scheduling

| Setting | Options |
|---|---|
| **Frequency** | Daily (recommended) or Weekly |
| **Lookback window** | 1, 3, 5, 7, 14, 30, or 90 days (default: **30 days**) |
| **Historical load** | Up to 3 years (3, 6, or 12 month quick options, or custom date range) |

{% hint style="info" %}
A 30-day lookback is recommended to capture invoices and ledger entries that are entered or modified after their accounting date (e.g. a January invoice entered in February).

Dimension tables (`companies`, `fiscal_years`, `customers`, `suppliers`, `bank_accounts`, `quotes`) are always fetched in full, regardless of the lookback window.
{% endhint %}

***

## Troubleshooting

<details>

<summary>Authentication fails after several weeks — "invalid_grant" or token error</summary>

The OAuth refresh token is valid for 90 days from its last use. If no sync ran for more than 90 days, the token has expired and cannot be renewed automatically. Go to the connector **Settings** tab, disconnect, and reconnect via **Continue with Pennylane** to obtain a new token.

</details>

<details>

<summary>Ledger or invoice data is missing for a specific date range</summary>

The connector fetches data by accounting/issue date using the lookback window. If an entry was created in Pennylane after its accounting date (e.g. a back-dated entry), it will only appear in a run that covers the accounting date. Extend the lookback window to 90 days and trigger a manual sync, or use the historical load to re-fetch the affected date range.

</details>

<details>

<summary>A modification to an existing ledger entry is not reflected in BigQuery</summary>

The accounting date (`date`) is fixed at entry creation and does not change when an entry is later modified in Pennylane. If the entry's accounting date falls outside the current lookback window, the update will not be picked up by the next incremental sync — even if the modification is recent.

To capture the modification, run a **historical data reload** covering the period where the entry is dated, from the connector's **Historical data** tab.

</details>

<details>

<summary>Some fields available in the Pennylane (Redshift) connector are missing here</summary>

The Pennylane public API does not expose all fields available via Redshift Data Sharing. Missing fields include `thirdparty_*`, `created_by`, `lettering` on ledger tables, and most company metadata. These will be added if Pennylane extends its public API. If you need these fields today, use the Pennylane (Redshift) connector instead.

</details>

<details>

<summary>Discrepancy between `general_ledger` totals and Pennylane reports</summary>

Verify that the date range in your query matches the `date` (accounting date) field, not `document_created_at`. Unlike the Redshift connector, `_quanti_date` here is the accounting date. Also check that the lookback window is large enough to capture any back-dated entries entered after your last sync.

</details>

<details>

<summary>Need help?</summary>

Contact QUANTI: support at support@quanti.io or consult our documentation at https://docs.quanti.io

</details>
