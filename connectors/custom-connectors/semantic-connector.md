# Semantic View

The **Semantic View** is a custom connector that lets you expose external tables already present in your BigQuery project to QUANTI:'s Semantic Layer — without moving or syncing any data.

***

## How it fits in the architecture

QUANTI: connectors (File Connectors, App Connectors) feed into the Semantic Layer automatically. The Semantic View fills the gap for data that already lives in your BigQuery project but was not loaded by QUANTI: — for example an e-commerce order export, a CRM dataset, a custom analytics table, or any third-party feed loaded outside of QUANTI:.

Once exposed via the Semantic View, these external tables become part of the Semantic Layer alongside your QUANTI: data. The Semantic Layer is then made available to the **QUANTI: MCP**, which allows AI tools (Claude, ChatGPT, Copilot and others) to intelligently query and cross-reference your data.

```mermaid
flowchart LR
    subgraph ext["Other data sources"]
        extdata["External tables\nalready in BigQuery"]
    end

    subgraph qconn["QUANTI: connectors"]
        file["File Connector\nGoogle Sheets · CSV · SFTP · Webhooks"]
        app["App Connector\nGoogle Ads · GA4 · ..."]
    end

    subgraph semantic["Quanti Semantic View"]
        sc["Semantic View"]
        sl["Semantic Layer"]
        pq["Pre-built queries"]
    end

    mcp["Quanti MCP"]

    subgraph ai["AI tools"]
        claude["Claude"]
        chatgpt["ChatGPT"]
        copilot["Copilot"]
        etc["..."]
    end

    extdata --> sc
    file --> sl
    app --> sl
    sc --> sl
    sl --> pq
    sl --> mcp
    mcp --> claude
    mcp --> chatgpt
    mcp --> copilot
    mcp --> etc
```

***

## Prerequisites

* A QUANTI: project connected to a BigQuery dataset
* The external tables you want to expose must already exist in that BigQuery project
* You must have the necessary BigQuery permissions to read those tables

***

## Setup

In the QUANTI: app, go to **Custom Connectors**, click **Add custom connector** and select **Semantic View** from the list.

* **Connector Name**: Name your connector. It must be unique.
* **Dataset**: Select the BigQuery dataset that contains the external tables you want to expose.

Click **Create** to confirm. The connector is created in a single step — no authentication or scheduling is required.

***

## Adding tables

Once the connector is created, go to the **Reports** tab.

* Click **Add table**
* Select the table you want to expose from the dataset
* Choose the fields to include

You can add multiple tables to the same Semantic View, and expose as many fields as needed per table.

***

## Configuring field descriptions

Field descriptions are the most important part of the setup. They tell the MCP what each field means, how it relates to other data, and how it should be used in queries.

Open the **Semantic** panel for any added table and add a description for each field. Good descriptions should cover:

* What the field represents in business terms (e.g. "Net revenue after returns, excluding VAT")
* The unit or format when relevant (e.g. "Amount in euros", "Date in YYYY-MM-DD format")
* Any join keys that link this table to your QUANTI: connector data (e.g. "Can be joined with Meta Ads data on `date` and `country`")

The richer the descriptions, the more accurately the MCP can cross-reference your external data with your QUANTI: connector data.

### partition_column — Partition column: the date your assistant filters on

The date column your AI assistant uses to restrict a query to a period. It is an indication read through the MCP server: it does not partition or modify the table.

**Where to find it**

Semantic View, **Reports** tab, **Semantic** panel of the table, **Partition column**, below Business Domain. The list shows the date and timestamp columns of the table. Choose the one that dates each row. When the table is partitioned in BigQuery, choose its partitioning column. Keep **None** when the table has no date.

**Why it matters**

The classic mistake is to keep **None**, or to choose another date, on a table that BigQuery partitions with a required partition filter. A query that does not filter on that exact column is rejected with "Cannot query over table without a filter that can be used for partition elimination", and the assistant has to read the column name from the error and run the query again. We have seen an assistant's first query fail on a Semantic View because it filtered on a date column the table did not have.

### primary_key — Primary key: the columns that make a row unique

Tick the column or columns whose combined values identify one row of the table. Your AI assistant reads them through the MCP server as the unique key of the table. QUANTI: does not write this table, so ticking a box changes nothing in your data.

**Where to find it**

Semantic View, **Reports** tab, **Semantic** panel of the table, **Key** column. Tick every column of a composite key, for example `date` and `campaign_id`, then save.

**Why it matters**

The classic mistake is to leave every box empty on a table that can hold several rows for the same entity. The assistant then cannot tell a duplicate from a legitimate row. We have seen an assistant deduplicate such a table on a key it had guessed: rows were dropped and the totals came out wrong, with no error message.
