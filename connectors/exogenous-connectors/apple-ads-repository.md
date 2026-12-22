---
description: 'Follow our setup guide to connect Apple Ads Repository to QUANTI:'
---

# Apple Ads Repository

<a href="https://dbdiagram.io/d/[Apple-Ads]-6b17cb4d7fe2b5c71242d188" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Overview

The Apple Ads Repository connector gives you the ads Apple delivered on the App Store in the European Union, as published in Apple's public [Ad Repository](https://adrepository.apple.com/) under the Digital Services Act: advertised app and developer, placement, format, first and last impression dates, targeting flags and creatives. Use it to follow the App Store ads of your competitors: how long they run, where they appear and whether they target an audience.

{% hint style="info" %}
Apple Ads Repository is a **Market Insights** connector. You choose the apps and developers to follow, and QUANTI loads their ads into your warehouse every day.
{% endhint %}

No authentication is required: the Ad Repository is public.

***

## Setup instructions

{% stepper %}
{% step %}
#### Choose the countries

In the **Countries** field, select 1 to 5 European Union countries. Only the ads delivered in these countries are loaded.

{% hint style="info" %}
Apple accepts at most 5 countries per request. To cover more countries, create a second connector.
{% endhint %}
{% endstep %}

{% step %}
#### Search the apps and developers to follow

In the **Apps and developers** step, type at least 2 characters of a name. The list shows the matching developers first, then the matching apps. Add each one you want to follow.

* **Follow a developer** to get the ads of all its apps.
* **Follow an app** to get only the ads of that app.
{% endstep %}

{% step %}
#### Select prebuilt reports

Review the available prebuilt reports and select the ones you want to activate.
{% endstep %}

{% step %}
#### Connector information

* **Connector Name**: Name your connector. It must be unique.
* **Dataset ID**: Define the ID of the dataset. It must not exist yet, as it will be created and your tables will be placed there.
{% endstep %}
{% endstepper %}

To follow other apps or developers later, edit the list in the **Apps and developers** tab of the connector.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with one pre-built report: a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

### App Store Ads

App Store ads of the apps and developers you follow, in the EU countries where they ran, from Apple's public Ad Repository. One row per ad and country, holding its latest state over the last 12 months: advertised app and developer, placement, format, first and last impression dates, targeting flags and creatives. Apple publishes with a 7-day delay; each run replaces everything for the followed app or developer. Follow the App Store ads of your competitors: how long they run, where they appear and whether they target an audience.

Table: `ads`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_id` (key) | STRING | Apple identifier of the ad. The same creative gets a different ad_id in each country. |
| `country` (key) | STRING | Country where the ad was delivered (ISO 3166-1 alpha-2, e.g. FR). |
| `app_id` | INTEGER | App Store identifier of the advertised app. |
| `app_name` | STRING | Name of the advertised app on the App Store. |
| `developer_id` | INTEGER | App Store identifier of the developer that published the app. |
| `developer_name` | STRING | Developer name shown on the App Store. |
| `legal_name` | STRING | Legal name of the advertiser. |
| `placement` | STRING | Where the ad was shown: APPSTORE_SEARCH_RESULTS, APPSTORE_TODAY_TAB or APPSTORE_SEARCH_TAB. |
| `format` | STRING | Ad format, e.g. Icon + Asset Ad. |
| `sub_format` | STRING | Ad sub-format when Apple provides one. |
| `first_impression_date` | DATE | First day the ad was shown in this country, as reported by Apple. |
| `last_impression_date` | DATE | Last day the ad was shown in this country. Apple publishes with a 7-day delay, so recent days fill in later. Partition column of the table. |
| `age_target` | BOOLEAN | True if the advertiser restricted the audience by age. |
| `gender_target` | BOOLEAN | True if the advertiser restricted the audience by gender. |
| `location_target` | BOOLEAN | True if the advertiser restricted the audience by location within the country. |
| `customer_type_target` | BOOLEAN | True if the advertiser targeted a customer type (new users, returning users, users of its other apps). |
| `default_language_tag` | STRING | Default language of the ad (BCP 47 tag, e.g. fr-FR). |
| `default_language_display_name` | STRING | Default language of the ad, readable name (e.g. French (France)). |
| `default_preview_device` | STRING | Device used for the default preview of the ad (e.g. iphone_6_5). |
| `ad_banner` | JSON | Banner shown with the ad: app icon URL and colors, as returned by Apple. |
| `ad_assets` | JSON | Creatives of the ad (pictures and videos) with their URLs, sizes and orientation, as returned by Apple. |
| `app_icon_variations` | JSON | Alternative app icons used by the ad, as returned by Apple. |
| `ad_locale_variations` | JSON | Language variations of the ad, as returned by Apple. |

</details>

<!-- End of the pre-built reports -->

## Scheduling

| Setting | Default | Options |
|---|---|---|
| **Frequency** | Daily | Daily |
| **Sync time** | 5:00 AM | — |
| **Lookback window** | — | Not applicable: every run rereads the last 12 months |
| **Historical load** | — | Not applicable: every run rereads the last 12 months |

***

## Notes

* **Coverage**: App Store ads delivered in the European Union only, as Apple publishes them under the Digital Services Act. An app that does not advertise in the EU does not appear.
* **7-day delay**: Apple publishes ads with a 7-day delay. The last days fill in on later runs.
* **12 months**: each run covers the last 12 months, Apple's longest window. Ads whose last impression is older leave the table.
* **No impressions or spend**: the Ad Repository does not publish impression counts or budgets. Use the impression dates to measure how long an ad runs.
* **App and developer followed together**: if you follow an app and its developer, the ads of that app are loaded twice. Count with `COUNT(DISTINCT ad_id)` or follow only one of them.
* **No authentication required**: the Apple Ad Repository is public.
