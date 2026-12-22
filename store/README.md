---
description: 'Store your marketing data in a BigQuery data warehouse that QUANTI: runs for you, or in your own BigQuery, Snowflake or ClickHouse.'
layout:
  width: wide
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: true
  outline:
    visible: false
  pagination:
    visible: false
---

# Store: a managed data warehouse, or your own BigQuery, Snowflake or ClickHouse

<div align="left"><figure><img src="../.gitbook/assets/product-store.svg" alt="Store" width="48"><figcaption></figcaption></figure></div>

Store is where your data lives: in a BigQuery warehouse that QUANTI: runs for you, or in your own BigQuery, Snowflake or ClickHouse, where you keep your data, your warehouse and your bill.

<figure><picture><source srcset="../.gitbook/assets/store-overview_dark.svg" media="(prefers-color-scheme: dark)"><img src="../.gitbook/assets/store-overview.svg" alt="Connect and Track write into your data warehouse, which QUANTI: runs for you or which is your own BigQuery, Snowflake or ClickHouse. Activate and Ask AI read it."></picture><figcaption></figcaption></figure>

## Two ways to store

{% columns %}
{% column width="50%" %}
### A warehouse we run for you

QUANTI: provisions and manages a Google BigQuery data warehouse on your behalf. No GCP account and no infrastructure setup on your side.

Managed BigQuery is available on all plans. Storage and compute capacity vary by plan.

<a href="../primary-destination/managed-bigquery.md" class="button secondary">Managed BigQuery</a>
{% endcolumn %}

{% column width="50%" %}
### Your own warehouse

QUANTI: loads your data into your own BigQuery project, Snowflake account or ClickHouse database. You keep your data, your warehouse and your bill.

You provide the place where the data lands and give QUANTI: access to it. QUANTI: then creates one dataset (BigQuery) or one schema (Snowflake) per data source.

<a href="../primary-destination/byod-bigquery.md" class="button secondary">BigQuery</a> <a href="../primary-destination/byod-snowflake.md" class="button secondary">Snowflake</a> <a href="../primary-destination/byod-clickhouse.md" class="button secondary">ClickHouse</a>
{% endcolumn %}
{% endcolumns %}

{% hint style="info" %}
**ClickHouse is available on the Enterprise plan only.** Managed BigQuery and your own BigQuery are available on all plans.
{% endhint %}

## Go further

<table data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-cover data-type="image">Cover image</th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Know what QUANTI: can do in your Snowflake account</strong></td><td>What the setup script grants, how to share your own tables, how to cut access, and what it costs.</td><td><a href="../.gitbook/assets/feature_snowflake_security.svg">feature_snowflake_security.svg</a></td><td><a href="../primary-destination/byod-snowflake-security.md">Snowflake: security and costs</a></td></tr><tr><td><strong>Give QUANTI: access to your GCP project</strong></td><td>How to give rights to a service account in Google Cloud Platform.</td><td><a href="../.gitbook/assets/feature_configure_gcp.svg">feature_configure_gcp.svg</a></td><td><a href="../data-warehouses/bigquery.md">Configure GCP</a></td></tr></tbody></table>

## Documentation

<table data-view="cards"><thead><tr><th width="48"></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><img src="../.gitbook/assets/destination-managed-bigquery.svg" alt="" data-size="line"></td><td><strong>Managed BigQuery</strong></td><td>QUANTI: provisions and runs a BigQuery warehouse for you. No GCP setup on your side.</td><td><a href="../primary-destination/managed-bigquery.md">Managed BigQuery</a></td></tr><tr><td><img src="../.gitbook/assets/destination-bigquery.svg" alt="" data-size="line"></td><td><strong>BigQuery</strong></td><td>Load your data into your own Google BigQuery project.</td><td><a href="../primary-destination/byod-bigquery.md">BigQuery</a></td></tr><tr><td><img src="../.gitbook/assets/destination-snowflake.svg" alt="" data-size="line"></td><td><strong>Snowflake</strong></td><td>Load your data into your own Snowflake account.</td><td><a href="../primary-destination/byod-snowflake.md">Snowflake</a></td></tr><tr><td><img src="../.gitbook/assets/destination-clickhouse.svg" alt="" data-size="line"></td><td><strong>ClickHouse</strong></td><td>Load your data into your own ClickHouse database.</td><td><a href="../primary-destination/byod-clickhouse.md">ClickHouse</a></td></tr></tbody></table>

<a href="https://www.quanti.io/contact" class="button primary">Book a demo</a>
