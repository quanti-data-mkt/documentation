---
description: Follow our setup guide to connect AppsFlyer to QUANTI.
---

# AppsFlyer

AppsFlyer is a mobile attribution and analytics platform. This connector collects your app performance data via the AppsFlyer Pull API: aggregate LTV reports by media source, campaign and geography, as well as raw event-level data for installs, in-app events, uninstalls and reinstalls.

<a href="https://dbdiagram.io/e/6a466e9b4ac62e474c17bc7a/6a466f2b36d348d120547e7f" class="button primary" data-icon="table-tree">Prebuilt reports and definitions</a>

***

## Prerequisites

* An active AppsFlyer account with at least one app configured
* **Account Admin** role (required to retrieve the API Token V2)
* For `installs`, `in_app_events`, and `uninstalls`: a plan that includes **raw data access**
* For `reinstalls`: raw data access **and** explicit activation by your AppsFlyer CSM (contact AppsFlyer support to enable this endpoint)

***

## Setup instructions

{% stepper %}
{% step %}
#### Enter your API Token V2

In AppsFlyer, go to **Security center** > **Manage API tokens** and copy your API Token V2 (a JWT string of 700+ characters). Only account admins can access this page.

Paste the token in QUANTI and click **Continue**.
{% endstep %}

{% step %}
#### Select your apps

QUANTI lists all apps accessible from your AppsFlyer account. Select the apps you want to sync. Each app is identified by its App ID (e.g. `com.example.android` for Android, `id123456789` for iOS).

Apps without real traffic (e.g. internal test apps) can be included — their tables will simply be empty.
{% endstep %}

{% step %}
#### Select prebuilt reports

Choose which tables to activate. Reports are organized into two groups:

* **Aggregate reports** (`daily`, `geo_daily`, `partners_daily`, `partners`, `geo`): summary LTV metrics, no raw data plan required.
* **Raw data reports** (`installs`, `in_app_events`, `uninstalls`, `reinstalls`): user-level data, requires raw data access on your AppsFlyer plan.
{% endstep %}

{% step %}
#### Connector information

* **Connector Name**: Give your connector a unique name
* **Sync frequency**: Daily (default) or weekly
* **Lookback window**: 7 days by default (up to 30)
* **Historical data**: Up to 24 months of history
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 9 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

{% hint style="warning" %}
**`installs`, `in_app_events`, and `uninstalls` require raw data access.** If your AppsFlyer subscription does not include raw data reports, AppsFlyer returns an HTTP 400 or 403 error and these tables remain empty. This is expected behavior — no action is needed on your end.
{% endhint %}

{% hint style="warning" %}
**`reinstalls` requires an additional activation step.** Beyond raw data access, the reinstalls endpoint must be explicitly enabled by your AppsFlyer CSM. If it has not been activated, AppsFlyer returns an HTTP 400 error (`"Your current subscription package doesn't include raw data reports"`) and the table remains empty. Contact your AppsFlyer Customer Success Manager to request activation.
{% endhint %}

## Dimension tables

### Geo

Cumulative lifetime performance metrics aggregated by country, media source and campaign.

Table: `geo`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `app_id` (key) | STRING | AppsFlyer app identifier |
| `view_type` (key) | STRING | Attribution perimeter: user_acquisition (reattr=false) or retargeting (reattr=true); union of both = AppsFlyer Unified view |
| `agency` (key) | STRING | Attribution agency / PMD (af_prt); "None" when attributed directly (no agency) |
| `country_code` (key) | STRING | ISO 3166-1 alpha-2 country code (e.g. FR, US, DE) |
| `media_source` (key) | STRING | Attribution media source (e.g. Facebook Ads, organic) |
| `campaign` (key) | STRING | Campaign name as reported by the media source |
| `conversion_type` (key) | STRING | Retargeting conversion type (re-engagement / re-attribution); null for user acquisition |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Total number of ad impressions in this country |
| `clicks` | INTEGER | Total number of clicks in this country |
| `ctr` | FLOAT | Click-through rate — clicks / impressions |
| `installs` | INTEGER | Total number of non-organic installs in this country |
| `conversions` | INTEGER | Retargeting conversions (re-engagements / re-attributions); null for user acquisition |
| `conversion_rate` | FLOAT | Install conversion rate — installs / clicks |
| `sessions` | INTEGER | Total lifetime sessions from users installed in this country |
| `loyal_users` | INTEGER | Total loyal users among users installed in this country |
| `loyal_users_rate` | FLOAT | Share of loyal users — loyal_users / installs |
| `total_cost` | FLOAT | Total advertising spend attributed to this country (in app currency) |
| `average_ecpi` | FLOAT | Average effective cost per install — total_cost / installs |
| `total_revenue` | FLOAT | Total lifetime revenue from users installed in this country (in app currency) |
| `roi` | FLOAT | Return on investment — (total_revenue - total_cost) / total_cost |
| `arpu_ltv` | FLOAT | Average lifetime revenue per user — total_revenue / installs |

</details>

### Partners

Cumulative lifetime performance metrics aggregated by media source and campaign.

Table: `partners`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `app_id` (key) | STRING | AppsFlyer app identifier |
| `view_type` (key) | STRING | Attribution perimeter: user_acquisition (reattr=false) or retargeting (reattr=true); union of both = AppsFlyer Unified view |
| `agency` (key) | STRING | Attribution agency / PMD (af_prt); "None" when attributed directly (no agency) |
| `media_source` (key) | STRING | Attribution media source (e.g. Facebook Ads, organic) |
| `campaign` (key) | STRING | Campaign name as reported by the media source |
| `conversion_type` (key) | STRING | Retargeting conversion type (re-engagement / re-attribution); null for user acquisition |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Total number of ad impressions |
| `clicks` | INTEGER | Total number of clicks |
| `ctr` | FLOAT | Click-through rate — clicks / impressions |
| `installs` | INTEGER | Total number of non-organic installs |
| `conversions` | INTEGER | Retargeting conversions (re-engagements / re-attributions); null for user acquisition |
| `conversion_rate` | FLOAT | Install conversion rate — installs / clicks |
| `sessions` | INTEGER | Total lifetime sessions from attributed users |
| `loyal_users` | INTEGER | Number of users with 3+ sessions |
| `loyal_users_rate` | FLOAT | Share of loyal users — loyal_users / installs |
| `total_cost` | FLOAT | Total advertising spend (in app currency) |
| `average_ecpi` | FLOAT | Average effective cost per install — total_cost / installs |
| `total_revenue` | FLOAT | Total lifetime revenue from attributed users (in app currency) |
| `roi` | FLOAT | Return on investment — (total_revenue - total_cost) / total_cost |
| `arpu_ltv` | FLOAT | Average lifetime revenue per user — total_revenue / installs |

</details>

## Fact tables

### Daily

Daily LTV performance metrics by media source and campaign, excluding in-app events.

Table: `daily`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Install date (YYYY-MM-DD) — LTV attribution date |
| `app_id` (key) | STRING | AppsFlyer app identifier |
| `view_type` (key) | STRING | Attribution perimeter: user_acquisition (reattr=false) or retargeting (reattr=true); union of both = AppsFlyer Unified view |
| `agency` (key) | STRING | Attribution agency / PMD (af_prt); "None" when attributed directly (no agency) |
| `media_source` (key) | STRING | Attribution media source (e.g. Facebook Ads, organic) |
| `campaign` (key) | STRING | Campaign name as reported by the media source |
| `conversion_type` (key) | STRING | Retargeting conversion type (re-engagement / re-attribution); null for user acquisition |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Total number of ad impressions across all media sources |
| `clicks` | INTEGER | Total number of clicks across all media sources |
| `ctr` | FLOAT | Click-through rate — clicks / impressions |
| `installs` | INTEGER | Total number of non-organic installs on this date |
| `conversions` | INTEGER | Retargeting conversions (re-engagements / re-attributions); null for user acquisition |
| `conversion_rate` | FLOAT | Install conversion rate — installs / clicks |
| `sessions` | INTEGER | Total lifetime sessions from users installed on this date |
| `loyal_users` | INTEGER | Total loyal users among users installed on this date |
| `loyal_users_rate` | FLOAT | Share of loyal users — loyal_users / installs |
| `total_cost` | FLOAT | Total advertising spend on this date across all media sources (in app currency) |
| `average_ecpi` | FLOAT | Average effective cost per install — total_cost / installs |
| `total_revenue` | FLOAT | Total lifetime revenue from users installed on this date (in app currency) |
| `roi` | FLOAT | Return on investment — (total_revenue - total_cost) / total_cost |
| `arpu_ltv` | FLOAT | Average lifetime revenue per user — total_revenue / installs |

</details>

### Geo Daily

Daily lifetime performance metrics by country, media source and campaign.

Table: `geo_daily`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Install date (YYYY-MM-DD) — LTV attribution date |
| `app_id` (key) | STRING | AppsFlyer app identifier |
| `view_type` (key) | STRING | Attribution perimeter: user_acquisition (reattr=false) or retargeting (reattr=true); union of both = AppsFlyer Unified view |
| `agency` (key) | STRING | Attribution agency / PMD (af_prt); "None" when attributed directly (no agency) |
| `country_code` (key) | STRING | ISO 3166-1 alpha-2 country code (e.g. FR, US, DE) |
| `media_source` (key) | STRING | Attribution media source (e.g. Facebook Ads, organic) |
| `campaign` (key) | STRING | Campaign name as reported by the media source |
| `conversion_type` (key) | STRING | Retargeting conversion type (re-engagement / re-attribution); null for user acquisition |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of ad impressions in this country on this install date |
| `clicks` | INTEGER | Number of clicks in this country on this install date |
| `ctr` | FLOAT | Click-through rate — clicks / impressions |
| `installs` | INTEGER | Number of non-organic installs in this country on this date |
| `conversions` | INTEGER | Retargeting conversions (re-engagements / re-attributions); null for user acquisition |
| `conversion_rate` | FLOAT | Install conversion rate — installs / clicks |
| `sessions` | INTEGER | Total lifetime sessions from users installed in this country on this date |
| `loyal_users` | INTEGER | Loyal users among users installed in this country on this date |
| `loyal_users_rate` | FLOAT | Share of loyal users — loyal_users / installs |
| `total_cost` | FLOAT | Advertising spend attributed to this country and date (in app currency) |
| `average_ecpi` | FLOAT | Average effective cost per install — total_cost / installs |
| `total_revenue` | FLOAT | Total lifetime revenue from users installed in this country on this date (in app currency) |
| `roi` | FLOAT | Return on investment — (total_revenue - total_cost) / total_cost |
| `arpu_ltv` | FLOAT | Average lifetime revenue per user — total_revenue / installs |

</details>

### In-app Events

Event-level raw data for in-app actions performed by non-organic users.

Table: `in_app_events`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `event_time` (key) | TIMESTAMP | Date and time the in-app event occurred (UTC) |
| `app_id` (key) | STRING | AppsFlyer app identifier |
| `traffic_type` (key) | STRING | Traffic type: non_organic (paid/attributed) or organic |
| `appsflyer_id` (key) | STRING | AppsFlyer unique device identifier |
| `event_name` (key) | STRING | Name of the in-app event (e.g. af_purchase, af_login, ftd) |
| `install_time` | TIMESTAMP | Date and time of the original install (UTC) |
| `media_source` | STRING | Attribution media source of the original install |
| `campaign` | STRING | Campaign name of the original install |
| `adset` | STRING | Ad set name of the original install |
| `ad` | STRING | Ad name of the original install |
| `country_code` | STRING | ISO 3166-1 alpha-2 country code of the user |
| `platform` | STRING | Device platform (ios or android) |
| `device_type` | STRING | Device model name |
| `os_version` | STRING | Operating system version |
| `app_version` | STRING | App version at the time of the event |
| `customer_user_id` | STRING | Advertiser's own user identifier (if set via SDK) |
| `event_value` | STRING | JSON-encoded event parameters (e.g. revenue, item name, quantity) — store as STRING |
| `event_revenue_currency` | STRING | Currency of the event revenue (ISO 4217 code) |
| `is_retargeting` | BOOLEAN | Whether the user was attributed via a retargeting campaign |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `event_revenue` | FLOAT | Revenue amount extracted from event_value (in event_revenue_currency) |
| `event_revenue_usd` | FLOAT | Revenue amount converted to USD |

</details>

### Installs

Install-level raw attribution data for non-organic users.

Table: `installs`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `install_time` (key) | TIMESTAMP | Date and time of the install event (UTC) |
| `app_id` (key) | STRING | AppsFlyer app identifier |
| `traffic_type` (key) | STRING | Traffic type: non_organic (paid/attributed) or organic |
| `appsflyer_id` (key) | STRING | AppsFlyer unique device identifier — generated at first app open |
| `media_source` | STRING | Attribution media source (e.g. Facebook Ads, organic) |
| `campaign` | STRING | Campaign name as reported by the media source |
| `adset` | STRING | Ad set / ad group name |
| `ad` | STRING | Ad name / creative name |
| `channel` | STRING | Distribution channel within the media source |
| `keywords` | STRING | Keywords used for search-based attribution |
| `country_code` | STRING | ISO 3166-1 alpha-2 country code (based on IP geolocation at click time) |
| `city` | STRING | City of the install (based on IP geolocation) |
| `platform` | STRING | Device platform (ios or android) |
| `device_type` | STRING | Device model name (e.g. iPhone14,3) |
| `os_version` | STRING | Operating system version at install time |
| `app_version` | STRING | App version installed |
| `sdk_version` | STRING | AppsFlyer SDK version embedded in the app |
| `customer_user_id` | STRING | Advertiser's own user identifier (if set via SDK) |
| `is_lat` | BOOLEAN | Whether Limit Ad Tracking was enabled on the device |
| `is_retargeting` | BOOLEAN | Whether attributed to a retargeting campaign |
| `retargeting_conversion_type` | STRING | Retargeting type (re-engagement or re-attribution) — null if is_retargeting = false |
| `contributor_1_media_source` | STRING | First touch media source in multi-touch attribution |
| `contributor_1_campaign` | STRING | First touch campaign in multi-touch attribution |

</details>

### Partners Daily

Daily lifetime performance metrics by media source and campaign.

Table: `partners_daily`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Install date (YYYY-MM-DD) — LTV attribution date |
| `app_id` (key) | STRING | AppsFlyer app identifier |
| `view_type` (key) | STRING | Attribution perimeter: user_acquisition (reattr=false) or retargeting (reattr=true); union of both = AppsFlyer Unified view |
| `agency` (key) | STRING | Attribution agency / PMD (af_prt); "None" when attributed directly (no agency) |
| `media_source` (key) | STRING | Attribution media source (e.g. Facebook Ads, organic) |
| `campaign` (key) | STRING | Campaign name as reported by the media source |
| `conversion_type` (key) | STRING | Retargeting conversion type (re-engagement / re-attribution); null for user acquisition |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of ad impressions on this install date |
| `clicks` | INTEGER | Number of clicks on this install date |
| `ctr` | FLOAT | Click-through rate — clicks / impressions |
| `installs` | INTEGER | Number of non-organic installs on this date |
| `conversions` | INTEGER | Retargeting conversions (re-engagements / re-attributions); null for user acquisition |
| `conversion_rate` | FLOAT | Install conversion rate — installs / clicks |
| `sessions` | INTEGER | Total lifetime sessions from users installed on this date |
| `loyal_users` | INTEGER | Number of loyal users among users installed on this date |
| `loyal_users_rate` | FLOAT | Share of loyal users — loyal_users / installs |
| `total_cost` | FLOAT | Advertising spend attributed to this install date (in app currency) |
| `average_ecpi` | FLOAT | Average effective cost per install — total_cost / installs |
| `total_revenue` | FLOAT | Total lifetime revenue from users installed on this date (in app currency) |
| `roi` | FLOAT | Return on investment — (total_revenue - total_cost) / total_cost |
| `arpu_ltv` | FLOAT | Average lifetime revenue per user — total_revenue / installs |

</details>

### Reinstalls

Reinstall-level raw attribution data for users re-acquired via UA campaigns.

Table: `reinstalls`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `install_time` (key) | TIMESTAMP | Date and time of the reinstall event (UTC) |
| `app_id` (key) | STRING | AppsFlyer app identifier |
| `traffic_type` (key) | STRING | Traffic type: non_organic (paid/attributed) or organic |
| `appsflyer_id` (key) | STRING | AppsFlyer unique device identifier |
| `media_source` | STRING | Attribution media source of the reinstall campaign |
| `campaign` | STRING | Campaign name that drove the reinstall |
| `adset` | STRING | Ad set name of the reinstall campaign |
| `ad` | STRING | Ad name of the reinstall campaign |
| `channel` | STRING | Distribution channel within the media source |
| `keywords` | STRING | Keywords used for search-based attribution |
| `country_code` | STRING | ISO 3166-1 alpha-2 country code of the user |
| `city` | STRING | City of the user (based on IP geolocation at click time) |
| `platform` | STRING | Device platform (ios or android) |
| `device_type` | STRING | Device model name |
| `os_version` | STRING | Operating system version at reinstall time |
| `app_version` | STRING | App version reinstalled |
| `sdk_version` | STRING | AppsFlyer SDK version embedded in the app |
| `customer_user_id` | STRING | Advertiser's own user identifier (if set via SDK) |
| `original_install_time` | TIMESTAMP | Date and time of the user's first ever install (UTC) |
| `is_lat` | BOOLEAN | Whether Limit Ad Tracking was enabled on the device |

</details>

### Uninstalls

Uninstall-level raw data for non-organic users.

Table: `uninstalls`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `event_time` (key) | TIMESTAMP | Date and time the uninstall was detected (UTC) |
| `app_id` (key) | STRING | AppsFlyer app identifier |
| `traffic_type` (key) | STRING | Traffic type: non_organic (paid/attributed) or organic |
| `appsflyer_id` (key) | STRING | AppsFlyer unique device identifier |
| `install_time` | TIMESTAMP | Date and time of the original install (UTC) |
| `media_source` | STRING | Attribution media source of the original install |
| `campaign` | STRING | Campaign name of the original install |
| `adset` | STRING | Ad set name of the original install |
| `ad` | STRING | Ad name of the original install |
| `country_code` | STRING | ISO 3166-1 alpha-2 country code of the user |
| `city` | STRING | City of the user (based on IP geolocation at install time) |
| `platform` | STRING | Device platform (ios or android) |
| `device_type` | STRING | Device model name |
| `os_version` | STRING | Operating system version |
| `app_version` | STRING | App version at the time of uninstall |
| `customer_user_id` | STRING | Advertiser's own user identifier (if set via SDK) |
| `is_retargeting` | BOOLEAN | Whether the user was attributed via a retargeting campaign |

</details>

<!-- End of the pre-built reports -->

## Notes

**`total_cost`, `roi`, `total_revenue` — Cost API required**

These columns are `NULL` for all accounts that have not activated the Cost API or ROI360 in AppsFlyer. This is expected for non-e-commerce apps (utilities, GPS, etc.) that do not track in-app revenue or sync ad spend.

**`view_type` — user\_acquisition vs retargeting**

The `view_type` field distinguishes two attribution perimeters:

* `user_acquisition`: classic acquisition traffic (new users, `reattr=false`).
* `retargeting`: re-engagement and re-attribution traffic (`reattr=true`).

The **Unified** view in the AppsFlyer dashboard corresponds to `user_acquisition` + `retargeting` combined. Rows with `view_type = retargeting` often have `NULL` metrics if no retargeting campaign is active.

**Impression and click gap vs AppsFlyer dashboard**

A structural gap of 3%–6% on impressions and clicks is expected on iOS campaigns (primarily Facebook Ads). This is due to the absence of SKAN/SSOT deduplication in the Pull API Aggregate standard used by this connector. The AppsFlyer Unified dashboard applies this deduplication internally. Install counts are unaffected and match exactly. This gap cannot be resolved without activating the SSOT Data Locker with AppsFlyer.

**`partners` and `geo` — snapshot tables**

These two tables accumulate one full snapshot per run. To avoid double-counting, always filter on the most recent snapshot before querying:

```sql
SELECT * FROM `your_dataset.partners`
WHERE _quanti_loaded_at = (SELECT MAX(_quanti_loaded_at) FROM `your_dataset.partners`)
```

**`event_value` in `in_app_events`**

The `event_value` column is a JSON-encoded string. Extract specific fields using `JSON_VALUE`:

```sql
SELECT
  event_name,
  CAST(JSON_VALUE(event_value, '$.af_revenue') AS FLOAT64) AS revenue,
  JSON_VALUE(event_value, '$.af_currency') AS currency
FROM `your_dataset.in_app_events`
WHERE event_name = 'af_purchase'
```
