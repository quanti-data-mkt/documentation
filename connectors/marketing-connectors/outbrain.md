---
description: 'Follow our setup guide to connect Outbrain to QUANTI:'
---

# Outbrain

<a href="https://dbdiagram.io/e/685aa0a9f413ba35089e41de/685aa60ff413ba35089f894a" class="button primary" data-icon="table-tree">Prebuilt reports and definition  </a>

***

## <mark style="background-color:blue;">Prerequisites</mark>

To connect Outbrain to QUANTI:, you need access to an [Outbrain](https://my.outbrain.com/login) account.

***

## <mark style="background-color:blue;">Setup instructions</mark>

* Use your Username & password to permit Quanti: to access to your data.
* Connector information
  1. Connector Name : Name your connector. It must be unique.
  2. Dataset ID : Define the ID of the dataset. It must not exist yet, as it will be created and data will be sent there.
* Select accounts to sync.
* Select queries: You can select pre-built queries that you want to sync.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 8 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Campaign History

Campaign dimension data for Outbrain.

Table: `campaign_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Outbrain campaign ID. |
| `last_modified` | TIMESTAMP | Time the campaign was last modified (changes to name, enabled, cpc or archived only). |
| `auto_archived` | BOOLEAN | Whether the campaign is archived. |
| `auto_expiration_of_ads` | INTEGER | Number of days after which the campaign's promoted links expire (after publication date if known, otherwise creation date). |
| `budget_id` | STRING | ID of the budget the campaign spends from. |
| `budget_last_modified` | TIMESTAMP | Time the campaign's budget was last modified. |
| `campaign_on_air` | BOOLEAN | Whether the campaign is currently on air (live status). |
| `content_type` | STRING | Content type of the campaign: ARTICLES or NATIVE_VIDEO. |
| `cpc` | FLOAT | Cost per click bid of the campaign. |
| `cpc_per_ad_enabled` | BOOLEAN | Whether the CPC Per Ad feature is enabled; if not, CPC changes on promoted links are ignored. |
| `creation_time` | TIMESTAMP | Time the campaign was created. |
| `enabled` | BOOLEAN | Whether the campaign is enabled. |
| `marketer_id` | STRING | ID of the marketer (ad account) that owns the campaign. |
| `marketer_last_modified` | TIMESTAMP |  |
| `minimum_cpc` | FLOAT | Minimum possible cost per click for the campaign. |
| `name` | STRING | Campaign name. |
| `on_air_reason` | STRING | Reason for the campaign's on-air status (e.g. CAMPAIGN_DISABLED, CAMPAIGN_FLY_DATES_PAST). |
| `prefix_tracking_code` | STRING | Marketer's prefix URL placed before the promoted link URL. |
| `prefix_tracking_code_encode` | BOOLEAN | Whether the promoted link URL is encoded after the prefix tracking code. |
| `readonly` | BOOLEAN |  |
| `start_hour` | INTEGER | Time of day when the campaign starts (requires a DAILY or AUTOMATIC budget). |
| `targets_android` | BOOLEAN | Whether the campaign targets the Android operating system. |
| `targets_chrome` | BOOLEAN | Whether the campaign targets the Chrome browser. |
| `targets_desktop` | BOOLEAN | Whether the campaign targets the desktop platform. |
| `targets_exclude_ad_block_users` | BOOLEAN | Whether the campaign only promotes content to users without ad-blocking software. |
| `targets_firefox` | BOOLEAN | Whether the campaign targets the Firefox browser. |
| `targets_in_app` | BOOLEAN | Whether the campaign targets in-app browsing. |
| `targets_include_cellular_network` | BOOLEAN | Whether the campaign targets cellular networks (false means Wi-Fi only). |
| `targets_internet_explorer` | BOOLEAN | Whether the campaign targets the Internet Explorer browser. |
| `targets_ios` | BOOLEAN | Whether the campaign targets the iOS operating system. |
| `targets_mac_os` | BOOLEAN | Whether the campaign targets the macOS operating system. |
| `targets_mobile` | BOOLEAN | Whether the campaign targets the mobile platform. |
| `targets_native_placements_enabled` | BOOLEAN | Whether the campaign runs exclusively in High Impact placements. |
| `targets_opera` | BOOLEAN | Whether the campaign targets the Opera browser. |
| `targets_other_browser` | BOOLEAN | Whether the campaign targets other browsers. |
| `targets_other_os` | BOOLEAN | Whether the campaign targets other operating systems. |
| `targets_safari` | BOOLEAN | Whether the campaign targets the Safari browser. |
| `targets_samsung` | BOOLEAN | Whether the campaign targets the Samsung browser. |
| `targets_tablet` | BOOLEAN | Whether the campaign targets the tablet platform. |
| `targets_uc_browser` | BOOLEAN | Whether the campaign targets the UC Browser. |
| `targets_windows` | BOOLEAN | Whether the campaign targets the Windows operating system. |

</details>

### Marketer History

Marketer dimension data for Outbrain.

Table: `marketer_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Outbrain marketer (ad account) ID. |
| `last_modified` | TIMESTAMP | Time the marketer was last modified. |
| `creation_time` | TIMESTAMP | Time the marketer was created. |
| `enabled` | BOOLEAN | Whether the marketer is enabled. |
| `name` | STRING | Marketer name. |

</details>

### Promoted Link History

Promoted link dimension data for Outbrain.

Table: `promoted_link_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | ID of the promoted link (ad). |
| `last_modified` | TIMESTAMP | Time the promoted link was last modified. |
| `approval_status` | STRING | Review status of the promoted link content: APPROVED, PENDING or REJECTED. |
| `approval_status_is_editable` | BOOLEAN | Whether the promoted link can be edited (true while its review is pending). |
| `archived` | BOOLEAN | Whether the promoted link is archived. |
| `base_url` | STRING | URL the promoted link was created with. |
| `cached_image_url` | STRING | URL of the promoted link image cached by Outbrain. |
| `call_to_action_type` | STRING | Call-to-action type of the promoted link (e.g. NONE, APPLY_NOW, BOOK_NOW). |
| `call_to_action_value` | STRING | Translated label of the call to action. |
| `campaign_id` | STRING | ID of the campaign the promoted link belongs to. |
| `campaign_last_modified` | TIMESTAMP |  |
| `cpc_adjustment` | FLOAT | CPC adjustment bid of the promoted link relative to the campaign CPC (between -1 and 10). |
| `creation_time` | TIMESTAMP | Time the promoted link was created. |
| `document_id` | STRING | ID of the document (the promoted link URL) the promoted link belongs to. |
| `document_language` | STRING | 2-letter language code of the promoted link, detected from its URL. |
| `enabled` | BOOLEAN | Whether the promoted link is served. |
| `image_meta_data_id` | STRING | Unique identifier of the promoted link image. |
| `section_name` | STRING | Section name of the site the promoted link URL points to. |
| `site_name` | STRING |  |
| `status_reason` | STRING | Reason given when the promoted link is not on air. |
| `text` | STRING | Text (title) of the promoted link. |
| `url` | STRING | URL visitors are sent to when clicking the promoted link. |

</details>

### Publisher History

Publisher dimension data for Outbrain.

Table: `publisher_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Publisher identifier. |
| `name` | STRING | Publisher name. |
| `url` | STRING | Publisher site URL. |

</details>

## Fact tables

### Campaign Conversion Report

Campaign conversion statistics for Outbrain.

Table: `campaign_conversion_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | STRING | Outbrain campaign ID. |
| `day` (key) | DATE | Reporting day of the statistics. |
| `name` (key) | STRING | Name of the conversion pixel (conversion event) the metrics refer to. |
| `platform` (key) | STRING | Device platform of the result: DESKTOP, TABLET or MOBILE. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `average_value` | FLOAT | Average conversion value of conversions from clicks (sumValue / conversions), for this conversion pixel. |
| `conversion_rate` | FLOAT | Rate of conversions from clicks per click, as a percentage (conversions / clicks), for this conversion pixel. |
| `conversions` | FLOAT | Number of conversions from clicks. Reported by conversion date by default, for this conversion pixel. |
| `cpa` | FLOAT | Average cost per acquisition for conversions from clicks (spend / conversions), for this conversion pixel. |
| `roas` | FLOAT | Return on ad spend for conversions attributed to clicks (sumValue / spend), for this conversion pixel. |
| `sum_value` | FLOAT | Total conversion value reported for conversions from clicks, for this conversion pixel. |
| `total_average_value` | FLOAT | Average conversion value of all conversions, from clicks and views (totalSumValue / totalConversions), for this conversion pixel. |
| `total_conversions` | FLOAT | Total number of conversions, from clicks and views. Reported by conversion date by default, for this conversion pixel. |
| `total_cpa` | FLOAT | Average cost per acquisition for all conversions (spend / totalConversions), for this conversion pixel. |
| `total_roas` | FLOAT | Return on ad spend for conversions attributed to clicks or views (totalSumValue / spend), for this conversion pixel. |
| `total_sum_value` | FLOAT | Total conversion value reported for all conversions, from clicks and views, for this conversion pixel. |
| `view_average_value` | FLOAT | Average conversion value of view-through conversions (viewSumValue / viewConversions), for this conversion pixel. |
| `view_conversion_rate` | FLOAT | Rate of view-through conversions per viewable impression, as a percentage, for this conversion pixel. |
| `view_conversions` | FLOAT | Number of view-through conversions of the campaign on this platform (campaign-level total, repeated on each conversion pixel row). |
| `view_sum_value` | FLOAT | Total conversion value reported for view-through conversions, for this conversion pixel. |

</details>

### Campaign Report

Campaign statistics for Outbrain.

Table: `campaign_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | STRING | Outbrain campaign ID. |
| `day` (key) | DATE | Reporting day of the statistics. |
| `platform` (key) | STRING | Device platform of the result: DESKTOP, TABLET or MOBILE. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `average_value` | FLOAT | Average conversion value of conversions from clicks (sumValue / conversions). |
| `clicks` | INTEGER | Number of promoted link clicks. |
| `conversion_rate` | FLOAT | Rate of conversions from clicks per click, as a percentage (conversions / clicks). |
| `conversions` | FLOAT | Number of conversions from clicks. Reported by conversion date by default. |
| `cpa` | FLOAT | Average cost per acquisition for conversions from clicks (spend / conversions). |
| `ctr` | FLOAT | Click-through rate, as a percentage (clicks / impressions). |
| `ecpc` | FLOAT | Effective average cost per click (spend / clicks). |
| `impressions` | INTEGER | Number of promoted link impressions. |
| `spend` | FLOAT | Amount of money spent. |
| `sum_value` | FLOAT | Total conversion value reported for conversions from clicks. |
| `total_average_value` | FLOAT | Average conversion value of all conversions, from clicks and views (totalSumValue / totalConversions). |
| `total_conversions` | FLOAT | Total number of conversions, from clicks and views. Reported by conversion date by default. |
| `total_cpa` | FLOAT | Average cost per acquisition for all conversions (spend / totalConversions). |
| `total_sum_value` | FLOAT | Total conversion value reported for all conversions, from clicks and views. |
| `view_average_value` | FLOAT | Average conversion value of view-through conversions (viewSumValue / viewConversions). |
| `view_conversion_rate` | FLOAT | Rate of view-through conversions per viewable impression, as a percentage. |
| `view_sum_value` | FLOAT | Total conversion value reported for view-through conversions. |
| `view_conversions` | FLOAT | Number of view-through conversions. Reported by conversion date by default. |

</details>

### Promoted Link Report

Promoted link statistics for Outbrain.

Table: `promoted_link_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `day` (key) | DATE | Reporting day of the statistics. |
| `promoted_link_id` (key) | STRING | ID of the promoted link (ad). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `average_value` | FLOAT | Average conversion value of conversions from clicks (sumValue / conversions). |
| `clicks` | INTEGER | Number of promoted link clicks. |
| `conversion_rate` | FLOAT | Rate of conversions from clicks per click, as a percentage (conversions / clicks). |
| `conversions` | FLOAT | Number of conversions from clicks. Reported by conversion date by default. |
| `cpa` | FLOAT | Average cost per acquisition for conversions from clicks (spend / conversions). |
| `ctr` | FLOAT | Click-through rate, as a percentage (clicks / impressions). |
| `ecpc` | FLOAT | Effective average cost per click (spend / clicks). |
| `impressions` | INTEGER | Number of promoted link impressions. |
| `spend` | FLOAT | Amount of money spent. |
| `sum_value` | FLOAT | Total conversion value reported for conversions from clicks. |
| `total_average_value` | FLOAT | Average conversion value of all conversions, from clicks and views (totalSumValue / totalConversions). |
| `total_conversions` | FLOAT | Total number of conversions, from clicks and views. Reported by conversion date by default. |
| `total_cpa` | FLOAT | Average cost per acquisition for all conversions (spend / totalConversions). |
| `total_sum_value` | FLOAT | Total conversion value reported for all conversions, from clicks and views. |
| `view_average_value` | FLOAT | Average conversion value of view-through conversions (viewSumValue / viewConversions). |
| `view_conversion_rate` | FLOAT | Rate of view-through conversions per viewable impression, as a percentage. |
| `view_sum_value` | FLOAT | Total conversion value reported for view-through conversions. |
| `view_conversions` | FLOAT | Number of view-through conversions. Reported by conversion date by default. |

</details>

### Publisher Report

Publisher statistics for Outbrain.

Table: `publisher_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `day` (key) | DATE | Reporting day of the statistics. |
| `publisher_id` (key) | STRING | ID of the publisher (content site) on which the promoted content appeared. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `average_value` | FLOAT | Average conversion value of conversions from clicks (sumValue / conversions). |
| `clicks` | INTEGER | Number of promoted link clicks. |
| `conversion_rate` | FLOAT | Rate of conversions from clicks per click, as a percentage (conversions / clicks). |
| `conversions` | FLOAT | Number of conversions from clicks. Reported by conversion date by default. |
| `cpa` | FLOAT | Average cost per acquisition for conversions from clicks (spend / conversions). |
| `ctr` | FLOAT | Click-through rate, as a percentage (clicks / impressions). |
| `ecpc` | FLOAT | Effective average cost per click (spend / clicks). |
| `impressions` | INTEGER | Number of promoted link impressions. |
| `spend` | FLOAT | Amount of money spent. |
| `sum_value` | FLOAT | Total conversion value reported for conversions from clicks. |
| `total_average_value` | FLOAT | Average conversion value of all conversions, from clicks and views (totalSumValue / totalConversions). |
| `total_conversions` | FLOAT | Total number of conversions, from clicks and views. Reported by conversion date by default. |
| `total_cpa` | FLOAT | Average cost per acquisition for all conversions (spend / totalConversions). |
| `total_sum_value` | FLOAT | Total conversion value reported for all conversions, from clicks and views. |
| `view_average_value` | FLOAT | Average conversion value of view-through conversions (viewSumValue / viewConversions). |
| `view_conversion_rate` | FLOAT | Rate of view-through conversions per viewable impression, as a percentage. |
| `view_sum_value` | FLOAT | Total conversion value reported for view-through conversions. |
| `view_conversions` | FLOAT | Number of view-through conversions. Reported by conversion date by default. |

</details>

<!-- End of the pre-built reports -->
