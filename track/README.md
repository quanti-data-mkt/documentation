---
description: 'Collect events from your sites and apps with a server-side Google Tag Manager server on your own domain, or with tracking tags that write straight into your data warehouse.'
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

# Track: server-side tagging and tracking tags

<div align="left"><figure><img src="../.gitbook/assets/product-track.svg" alt="Track" width="48"><figcaption></figcaption></figure></div>

Track collects the events of your websites and apps. It gives you two ways to do it, which you can use together: a server-side tagging server of your own, and tracking tags that send events straight into your data warehouse.

<figure><img src="../.gitbook/assets/track-overview.svg" alt="Your site sends events to your own tagging server, which forwards them to GA4 and your other destinations. Tracking tags write events straight into your data warehouse. Enrichment lets the tagging server read your data warehouse."><figcaption></figcaption></figure>

## Two ways to collect

{% columns %}
{% column width="50%" %}
### Server-side tagging

A tagging server on your own domain, for example `tag.yoursite.com`. It runs the official Google Tag Manager **server** container and forwards the data to GA4 and to your other destinations.

We host and operate the server. The Tag Manager account, the tags and the decisions stay yours.

<a href="../server-side-tagging/README.md" class="button secondary">Server-side tagging</a>
{% endcolumn %}

{% column width="50%" %}
### Tracking tags

A JavaScript tag that captures web and app events and streams them straight into your data warehouse.

You get three tables: every hit, every session, and every conversion attributed to the sessions that led to it.

<a href="../tag-tracker/README.md" class="button secondary">Tracking tags</a>
{% endcolumn %}
{% endcolumns %}

## What you can do with it

<table data-view="cards"><thead><tr><th width="48"></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><i class="fa-scale-balanced"></i></td><td><strong>Bid on profit margin in Google Ads</strong></td><td>Send the margin of each order as the conversion value, without publishing your margins in the page.</td><td><a href="use-cases/bid-on-margin-google-ads.md">Bid on profit margin in Google Ads</a></td></tr><tr><td><i class="fa-lightbulb"></i></td><td><strong>All use cases</strong></td><td>Concrete problems, solved step by step.</td><td><a href="use-cases/README.md">Use cases</a></td></tr></tbody></table>

## What server-side tagging changes

{% columns %}
{% column width="50%" %}
<i class="fa-house-signal">:house-signal:</i> **Measurement travels first-party.**

Requests go to a subdomain of your own domain, through DNS records you control.

<i class="fa-filter-circle-xmark">:filter-circle-xmark:</i> **Fewer requests are dropped.**

The paths and the container identifier are specific to your server, so the published filter lists do not recognise them.
{% endcolumn %}

{% column width="50%" %}
<i class="fa-feather">:feather:</i> **Your pages get lighter.**

Vendor scripts you route through the server are served from your domain.

<i class="fa-eye">:eye:</i> **You see what leaves.**

Everything passes through your container, so you decide what each destination receives.
{% endcolumn %}
{% endcolumns %}

{% hint style="info" %}
**Not immunity to blockers.** A share of requests remains blockable on their parameters alone, which we deliberately do not alter. We check our paths against the real filter lists instead of assuming.
{% endhint %}

## Go further

{% columns %}
{% column width="50%" %}
### Add your warehouse data to your events

With Enrichment, your tags read data from your data warehouse while a hit is being processed: the margin and stock of a product, the segment of a customer, any field your site does not know or should not expose.

<a href="../server-side-tagging/enrichment.md" class="button secondary">Enrichment</a>
{% endcolumn %}

{% column width="50%" %}
### Tie each visit to the ad that drove it

Tracking Templates add a click identifier to your ad URLs, so each visit can be matched with its ad.

<a href="../concepts/tracking-templates.md" class="button secondary">Tracking Templates</a>
{% endcolumn %}
{% endcolumns %}

## Documentation

<table data-view="cards"><thead><tr><th width="48"></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><i class="fa-server"></i></td><td><strong>Server-side tagging</strong></td><td>A tagging server of your own, on your own domain.</td><td><a href="../server-side-tagging/README.md">Server-side tagging</a></td></tr><tr><td><i class="fa-code"></i></td><td><strong>Tracking tags</strong></td><td>Track web and app events straight into your data warehouse.</td><td><a href="../tag-tracker/README.md">Tracking tags</a></td></tr><tr><td><i class="fa-link"></i></td><td><strong>Tracking Templates</strong></td><td>Add a click identifier to your ad URLs to tie each visit to the ad that drove it.</td><td><a href="../concepts/tracking-templates.md">Tracking Templates</a></td></tr></tbody></table>

<a href="https://www.quanti.io/contact" class="button primary">Book a demo</a>
