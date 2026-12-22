---
description: 'Send audiences, conversions and events from your data warehouse back to Google Ads, Meta, Google Analytics 4 and Adobe Analytics with QUANTI: reverse connectors.'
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

# Activate: reverse ETL from your data warehouse to your ad platforms

<div align="left"><figure><img src="../.gitbook/assets/product-activate.svg" alt="Activate" width="48"><figcaption></figcaption></figure></div>

Activate sends data from your warehouse back to the platforms where you act on it: audiences and conversions to Google Ads and Meta, events to Google Analytics 4, classifications and offline data to Adobe Analytics.

<figure><picture><source srcset="../.gitbook/assets/activate-overview_dark.svg" media="(prefers-color-scheme: dark)"><img src="../.gitbook/assets/activate-overview.svg" alt="A reverse connector reads a table or a view of your data warehouse and sends it to Google Ads, Meta, Google Analytics 4 or Adobe Analytics, on a schedule or on demand."></picture><figcaption></figcaption></figure>

## How a push works

A reverse connector offers one or more pushes. Each push has three parts, and runs on the Auto-sync schedule or on demand with Sync now.

{% columns %}
{% column width="33%" %}
<i class="fa-table">:table:</i> **A source**

A table or a view of your data warehouse.
{% endcolumn %}

{% column width="33%" %}
<i class="fa-right-left">:right-left:</i> **A mapping**

Which column of the source fills which field of the destination: email, phone, conversion value.
{% endcolumn %}

{% column width="33%" %}
<i class="fa-rotate">:rotate:</i> **A sync mode**

Set by the push itself and shown on its card. It decides what each sync sends.
{% endcolumn %}
{% endcolumns %}

## Two families of pushes

{% columns %}
{% column width="50%" %}
### Keep a destination in sync

The push creates an object at the provider and keeps it in line with your source: a Customer Match list in Google Ads, a Custom Audience in Meta.

QUANTI: keeps a snapshot of what it sent, and each sync sends only the differences. Sync modes: Mirror, Add only, Remove only.
{% endcolumn %}

{% column width="50%" %}
### Send events

The push feeds an object you already own: a conversion action in Google Ads, a Meta Pixel, an Adobe data source.

Nothing is created and nothing is removed at the provider. Sync mode: Insert.
{% endcolumn %}
{% endcolumns %}

<a href="../connectors/reverse-connectors/README.md" class="button secondary">How reverse connectors work</a>

## What you can do with it

<table data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-cover data-type="image">Cover image</th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Send offline conversions to Google Ads</strong></td><td>Upload offline click conversions with revenue, or with margin to optimize on profitability, to feed Smart Bidding.</td><td><a href="../.gitbook/assets/guide_google_ads_conversions.svg">guide_google_ads_conversions.svg</a></td><td><a href="../connectors/reverse-connectors/google-ads-reverse-connector.md">Google Ads</a></td></tr><tr><td><strong>Build Meta audiences from your customers</strong></td><td>Create and update Custom Audiences for retargeting, exclusion, or as seeds for Lookalike Audiences.</td><td><a href="../.gitbook/assets/guide_meta_audiences.svg">guide_meta_audiences.svg</a></td><td><a href="../connectors/reverse-connectors/meta-custom-audiences.md">Meta Custom Audiences</a></td></tr><tr><td><strong>Send server-side events to Meta</strong></td><td>Push events to your Meta Pixels through the Conversions API, when browser Pixel events are blocked.</td><td><a href="../.gitbook/assets/guide_meta_capi.svg">guide_meta_capi.svg</a></td><td><a href="../connectors/reverse-connectors/meta-conversions-api-reverse.md">Meta Conversions API</a></td></tr></tbody></table>

## Go further

<table data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-cover data-type="image">Cover image</th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Rebuild a destination that is almost empty</strong></td><td>A Full resync sends every row of the source once, instead of only the changes since the last sync.</td><td><a href="../.gitbook/assets/feature_full_resync.svg">feature_full_resync.svg</a></td><td><a href="../connectors/reverse-connectors/README.md">Reverse connectors</a></td></tr><tr><td><strong>Choose the hour your sync runs</strong></td><td>Start a push after the tables it reads have finished loading: a source read mid-refresh returns no row, and the run still ends green.</td><td><a href="../.gitbook/assets/feature_sync_schedule.svg">feature_sync_schedule.svg</a></td><td><a href="../concepts/data-refresh.md">Data Refresh</a></td></tr></tbody></table>

## Documentation

<table data-view="cards"><thead><tr><th width="48"></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><i class="fa-arrows-rotate"></i></td><td><strong>Reverse connectors</strong></td><td>How reverse syncs work, and what each one sends.</td><td><a href="../connectors/reverse-connectors/README.md">Reverse connectors</a></td></tr><tr><td><img src="https://api-connectors-v2.app.quanti.io/v1/connectors/adobeanalytics/logo" alt="" data-size="line"></td><td><strong>Adobe Analytics</strong></td><td>Push classifications and offline data.</td><td><a href="../connectors/reverse-connectors/adobe-analytics-reverse.md">Adobe Analytics</a></td></tr><tr><td><img src="https://api-connectors-v2.app.quanti.io/v1/connectors/googleads/logo" alt="" data-size="line"></td><td><strong>Google Ads</strong></td><td>Push offline conversions and audiences.</td><td><a href="../connectors/reverse-connectors/google-ads-reverse-connector.md">Google Ads</a></td></tr><tr><td><img src="https://api-connectors-v2.app.quanti.io/v1/connectors/ga4/logo" alt="" data-size="line"></td><td><strong>Google Analytics 4</strong></td><td>Push the server-side events the Google tag cannot see.</td><td><a href="../connectors/reverse-connectors/google-analytics-4-reverse.md">Google Analytics 4</a></td></tr><tr><td><img src="https://api-connectors-v2.app.quanti.io/v1/connectors/meta/logo" alt="" data-size="line"></td><td><strong>Meta Conversions API</strong></td><td>Push server-side events to your Meta Pixels.</td><td><a href="../connectors/reverse-connectors/meta-conversions-api-reverse.md">Meta Conversions API</a></td></tr><tr><td><img src="https://api-connectors-v2.app.quanti.io/v1/connectors/meta/logo" alt="" data-size="line"></td><td><strong>Meta Custom Audiences</strong></td><td>Create and update audiences for retargeting and lookalikes.</td><td><a href="../connectors/reverse-connectors/meta-custom-audiences.md">Meta Custom Audiences</a></td></tr></tbody></table>

<a href="https://www.quanti.io/contact" class="button primary">Book a demo</a>
