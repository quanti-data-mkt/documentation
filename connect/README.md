---
description: 'Bring your marketing, sales and analytics data into your data warehouse with QUANTI: connectors, and receive events in real time with webhooks.'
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

# Connect: marketing data connectors for your data warehouse

<div align="left"><figure><img src="../.gitbook/assets/product-connect.svg" alt="Connect" width="48"><figcaption></figcaption></figure></div>

Connect brings your marketing data into your warehouse: ad platforms, analytics tools, sales and business tools, files and databases. Real-time webhooks take in events as they happen.

<figure><picture><source srcset="../.gitbook/assets/connect-overview_dark.svg" media="(prefers-color-scheme: dark)"><img src="../.gitbook/assets/connect-overview.svg" alt="Connectors sync the data of your platforms into your data warehouse on a schedule. Real-time webhooks receive events from any other tool on a dedicated HTTPS endpoint and write them into your data warehouse."></picture><figcaption></figcaption></figure>

## Two ways to bring data in

{% columns %}
{% column width="50%" %}
### Connectors

Connect an account, and each sync creates ready-to-use tables in your data warehouse: the Pre-built Reports of the connector, such as ad campaigns or daily performance metrics.

Syncs are triggered manually on the Free plan, run every day from the Pro plan, and can run every hour on the Enterprise plan.

<a href="connectors.md" class="button secondary">All connectors</a>
{% endcolumn %}

{% column width="50%" %}
### Real-time webhooks

A dedicated HTTPS endpoint for any tool that has no native connector. QUANTI: generates the URL, infers the schema from your first test payload, and routes the data into your data warehouse.

Each payload is inserted as it is received, without transformation.

<a href="../connectors/analytics-connectors/webhook-custom.md" class="button secondary">Real-time webhooks</a>
{% endcolumn %}
{% endcolumns %}

## What you can do with it

<table data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-cover data-type="image">Cover image</th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Receive Shopify events in real time</strong></td><td>Orders, refunds, customers, checkouts, products and inventory reach your data warehouse as they happen, one table per event.</td><td><a href="../.gitbook/assets/guide_webhook_shopify.svg">guide_webhook_shopify.svg</a></td><td><a href="../connectors/analytics-connectors/webhook-shopify.md">Shopify webhooks</a></td></tr><tr><td><strong>Plug in a tool that has no connector</strong></td><td>CRM events, application alerts, web forms, e-commerce notifications: send them to a dedicated HTTPS endpoint.</td><td><a href="../.gitbook/assets/guide_webhook_custom.svg">guide_webhook_custom.svg</a></td><td><a href="../connectors/analytics-connectors/webhook-custom.md">Real-time webhooks</a></td></tr><tr><td><strong>Add outside context to your analyses</strong></td><td>Calendar, weather, demographic and economic data, next to your own data.</td><td><a href="../.gitbook/assets/guide_market_insights.svg">guide_market_insights.svg</a></td><td><a href="../connectors/exogenous-connectors/README.md">Market Insights</a></td></tr></tbody></table>

## Browse connectors

<table data-view="cards"><thead><tr><th width="48"></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><i class="fa-table-cells"></i></td><td><strong>All connectors</strong></td><td>Every connector, from A to Z.</td><td><a href="connectors.md">All connectors</a></td></tr><tr><td><i class="fa-bullhorn"></i></td><td><strong>Marketing</strong></td><td>Ad platforms, social networks, affiliate networks and email tools.</td><td><a href="../connectors/marketing-connectors/README.md">Marketing</a></td></tr><tr><td><i class="fa-cart-shopping"></i></td><td><strong>Sales</strong></td><td>E-commerce, CRM, payment, accounting and other business tools.</td><td><a href="../connectors/sales-analytics-connectors/README.md">Sales</a></td></tr><tr><td><i class="fa-chart-line"></i></td><td><strong>Analytics</strong></td><td>Web, app and product analytics tools.</td><td><a href="../connectors/analytics-connectors/README.md">Analytics</a></td></tr><tr><td><i class="fa-puzzle-piece"></i></td><td><strong>Custom</strong></td><td>Files, spreadsheets, databases, scrapers and views built in your warehouse.</td><td><a href="../connectors/custom-connectors/README.md">Custom</a></td></tr><tr><td><i class="fa-cloud-sun"></i></td><td><strong>Market Insights</strong></td><td>Outside context for your analyses: calendar, weather, demographic and economic data.</td><td><a href="../connectors/exogenous-connectors/README.md">Market Insights</a></td></tr></tbody></table>

## Go further

<table data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-cover data-type="image">Cover image</th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Choose how new rows meet existing data</strong></td><td>Insert, replace or upsert: the insertion strategy decides whether data is added, replaced or updated in your tables.</td><td><a href="../.gitbook/assets/feature_insertion_strategies.svg">feature_insertion_strategies.svg</a></td><td><a href="../data-management/data-insertion-strategies/README.md">Data insertion strategies</a></td></tr><tr><td><strong>Understand dates, lookback and keys</strong></td><td>Dates and partitioning, lookback window, primary keys.</td><td><a href="../.gitbook/assets/feature_data_concepts.svg">feature_data_concepts.svg</a></td><td><a href="../data-management/fundamental-concepts/README.md">Data Concepts</a></td></tr></tbody></table>

<a href="https://www.quanti.io/contact" class="button primary">Book a demo</a>
