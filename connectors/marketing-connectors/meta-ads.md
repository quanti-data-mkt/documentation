---
description: 'Follow our setup guide to connect Meta to QUANTI:'
---

# Meta Ads

<a href="https://dbdiagram.io/e/65c0ca08ac844320ae7740d3/67a5e256263d6cf9a06049b8" class="button primary" data-icon="table-tree">Prebuilt reports and definition  </a>

***

## <mark style="background-color:blue;">Prerequisites</mark>

To connect Facebook Ads to QUANTI:, you need:

An active **Meta Ads Manager** account with the following permissions for the accounts you'd like to sync:

* An `ads_read` permission to sync Ads report information for any Ad accounts that you own or have been granted access to through this permission.
* An `ads_management` permission to sync Ads accounts' metadata. This permission also requests the `id` and `account_timezone` fields of Ad accounts. The `account_timezone` field is required to save the correct report date in the destination.
* A `business_management` permission is mandatory to ensure a successful setup. Without this permission, setup tests will fail

The [breakdowns](https://developers.facebook.com/docs/marketing-api/insights/breakdowns) and [fields](https://developers.facebook.com/docs/marketing-api/insights) you'd like to sync.

***

## <mark style="background-color:blue;">Setup instructions</mark>

1. Connect your Facebook account to permit Quanti: to access to your data
2. Connector information
   1. Connector Name : Name your connector. It must be unique.
   2. Dataset ID : Define the ID of the dataset. It must not exist yet, as it will be created and data will be sent there.
3. Select accounts to sync.
4. Create queries: You can either select pre-built queries or create your own custom queries.

{% hint style="warning" %}
### Token Expiration

Authentication tokens from third-party platforms may expire for various reasons. According to Meta's documentation, long-lived tokens are valid for 60 days. However, in practice, token behavior can be inconsistent: some tokens renew automatically while others expire as scheduled. Regular API usage generally reduces the chances of expiration, though this is not guaranteed.

If automatic renewal fails, project members will receive an email notification requesting re-authentication through the connector dashboard.
{% endhint %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 19 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

{% hint style="warning" %}
When performing a historical data load, the account\_history and campaign\_history tables ignore the selected start date — they retrieve all available data since the ad account was created.

In contrast, the creative\_history, ad\_history, and adset\_history tables only load items that have been modified after the specified start date.

This behavior is designed to optimize performance and reduce load times.

As a result, any item that hasn't changed during the selected period will not appear in these \_history tables.

We recommend running two separate historical loads:

* One for campaign performance statistics
* Another for dimension tables (the \_history tables)

Be sure to choose a start date far enough in the past to ensure that all relevant items are properly captured.
{% endhint %}

## Dimension tables

### Account History

Metadata and configuration history of connected ad accounts (status, currency, spending caps, etc.). Track configuration changes and account parameters over time.

Table: `account_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) |  | Unique identifier (ID) |
| `account_id` (key) | INTEGER | Unique ad account ID |
| `account_status` (key) |  | Ad account status (1=Active, 2=Disabled, 3=Unsettled, etc.) |
| `age` (key) | STRING | Account age (number of days since creation) |
| `amount_spent` (key) | FLOAT | Total amount spent by the account (can be reset to zero) |
| `balance` (key) | FLOAT | Account balance (outstanding amount owed) |
| `business` (key) |  | Business Manager ID associated with the account (if applicable) |
| `business_city` (key) | STRING | City of the account's business address |
| `business_country_code` (key) | STRING | Country code of the business address |
| `business_name` (key) | STRING | Name of the business associated with the account |
| `business_street` (key) | STRING | Address (line 1) of the associated business |
| `business_street2` (key) | STRING | Address (line 2) of the associated business |
| `business_zip` (key) | STRING | Postal code of the business address |
| `can_create_brand_lift_study` (key) | BOOLEAN | Indicates whether an automated brand lift study can be created for this account |
| `capabilities` (key) | STRING | List of features enabled for the ad account |
| `created_time` (key) | TIMESTAMP | Account creation date and time (ISO 8601) |
| `currency` (key) | STRING | Currency used by the account (based on account settings) |
| `default_dsa_beneficiary` (key) | STRING | Undocumented |
| `default_dsa_payor` (key) | STRING | Undocumented |
| `disable_reason` (key) |  | Reason for account deactivation (if the account is disabled) |
| `fb_entity` (key) |  | Undocumented |
| `funding_source` (key) |  | Undocumented |
| `has_migrated_permissions` (key) | BOOLEAN | Undocumented |
| `is_attribution_spec_system_default` (key) | BOOLEAN | Undocumented |
| `is_in_3ds_authorization_enabled_market` (key) | BOOLEAN | Undocumented |
| `is_notifications_enabled` (key) | BOOLEAN | Undocumented |
| `is_personal` (key) |  | Undocumented |
| `is_prepay_account` (key) | BOOLEAN | Undocumented |
| `is_tax_id_required` (key) | BOOLEAN | Undocumented |
| `min_campaign_group_spend_cap` (key) |  | Undocumented |
| `min_daily_budget` (key) |  | Undocumented |
| `name` (key) | STRING | Ad account name |
| `offsite_pixels_tos_accepted` (key) | BOOLEAN | Undocumented |
| `owner` (key) | STRING | Undocumented |
| `spend_cap` (key) |  | Campaign spending cap |
| `tax_id` (key) | STRING | Undocumented |
| `tax_id_status` (key) |  | VAT status code for the account: 0 unknown, 1 VAT not required (US/CA), 2 VAT information required, 3 VAT information submitted, 4 offline VAT validation failed, 5 personal account. |
| `tax_id_type` (key) | STRING | Type of Tax ID. |
| `timezone_id` (key) |  | Undocumented |
| `timezone_name` (key) | STRING | Undocumented |
| `timezone_offset_hours_utc` (key) | FLOAT | Undocumented |

</details>

### Ad History

Ad metadata (name, creative ID, status, bid type, etc.). Review ad details and configuration history.

Table: `ad_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) |  | Unique identifier (ID) |
| `account_id` (key) | INTEGER | Unique ad account ID |
| `campaign_id` (key) | INTEGER | Unique campaign ID |
| `creative` (key) |  | ID of the ad creative used by this ad. |
| `bid_amount` (key) |  | Deprecated at ad level: the ad-level bid can no longer be set; bid_amount is set on the ad set. |
| `bid_type` (key) | STRING | Undocumented |
| `configured_status` (key) | STRING | Configured status of the element (as defined by the user, e.g., PAUSED) |
| `conversion_domain` (key) | STRING | Undocumented |
| `created_time` (key) | TIMESTAMP |  |
| `effective_status` (key) | STRING | Current effective ad status |
| `last_updated_by_app_id` (key) |  | Undocumented |
| `name` (key) | STRING | Name of the element (campaign, ad set, or ad) |
| `preview_shareable_link` (key) | STRING | Undocumented |
| `status` (key) | STRING | Element status (active, paused, etc.) |
| `ad_set_id` (key) |  | ID of the ad set that contains the ad. |
| `ad_source_id` (key) |  | ID of the source ad, if applicable. |
| `global_pratiques_commerciales_inacceptables` (key) | STRING |  |

</details>

### Ad Image History

Metadata of ad images (URLs, dimensions, status) per ad account.

Table: `ad_image_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `hash` (key) | STRING | Unique hash identifier of the image |
| `id` | STRING | Composite ID (account_id:hash) |
| `account_id` | INTEGER | Unique ad account ID |
| `name` | STRING | Image file name |
| `status` | STRING | Image status (ACTIVE, etc.) |
| `width` | INTEGER | Current width in pixels |
| `height` | INTEGER | Current height in pixels |
| `original_width` | INTEGER | Original width in pixels |
| `original_height` | INTEGER | Original height in pixels |
| `url` | STRING | Full-size image URL |
| `url_128` | STRING | Thumbnail URL (128px) |
| `permalink_url` | STRING | Permanent link to the image |
| `created_time` | TIMESTAMP | Image creation timestamp |
| `updated_time` | TIMESTAMP | Image last update timestamp |

</details>

### Ad Set History

Ad set metadata and configuration (budget, targeting, optimization objectives, etc.). Monitor and diagnose ad set configuration and changes over time.

Table: `ad_set_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) |  | Unique identifier (ID) |
| `campaign_id` (key) | INTEGER | Unique campaign ID |
| `account_id` (key) | INTEGER | Unique ad account ID |
| `asset_feed_id` (key) |  | Undocumented |
| `bid_amount` (key) |  | Undocumented |
| `bid_strategy` (key) | STRING | Undocumented |
| `billing_event` (key) | STRING | Undocumented |
| `budget_remaining` (key) |  | Undocumented |
| `configured_status` (key) | STRING | Undocumented |
| `created_time` (key) | TIMESTAMP | Undocumented |
| `daily_budget` (key) |  | Undocumented |
| `daily_min_spend_target` (key) |  | Daily minimum spend target of the ad set, in the account currency. Best effort, not a guarantee. |
| `daily_spend_cap` (key) |  | Daily spend cap of the ad set, in the account currency. |
| `destination_type` (key) | STRING | Destination of ads in this ad set (e.g. WEBSITE, APP, MESSENGER, INSTAGRAM_DIRECT). |
| `effective_status` (key) | STRING | Undocumented |
| `end_time` (key) | TIMESTAMP | Undocumented |
| `instagram_user_id` (key) |  | ID of the Instagram account used for ads. |
| `is_dynamic_creative` (key) | BOOLEAN | Undocumented |
| `lifetime_budget` (key) |  | Undocumented |
| `lifetime_imps` (key) |  | Lifetime impressions. Available only for campaigns with buying_type FIXED_CPM. |
| `lifetime_min_spend_target` (key) |  | Lifetime minimum spend target of the ad set, in the account currency. Best effort, not a guarantee. |
| `lifetime_spend_cap` (key) |  | Lifetime spend cap of the ad set, in the account currency. |
| `multi_optimization_goal_weight` (key) | STRING |  |
| `name` (key) | STRING | Name of the element (campaign, ad set, or ad) |
| `optimization_goal` (key) | STRING | Undocumented |
| `optimization_sub_event` (key) | STRING | Optimization sub event for a specific optimization goal (e.g. Sound-On for the Video-View-2s goal). |
| `recurring_budget_semantics` (key) | BOOLEAN | Undocumented |
| `review_feedback` (key) | STRING | Undocumented |
| `rf_prediction_id` (key) |  | Reach and frequency prediction ID. |
| `status` (key) | STRING | Element status (active, paused, etc.) |
| `start_time` (key) | TIMESTAMP | Undocumented |
| `use_new_app_click` (key) | BOOLEAN | If set, allows Mobile App Engagement ads to optimize for LINK_CLICKS. |
| `promoted_object_application_id` (key) | STRING | ID of a Facebook app, usually for mobile or canvas game promotions aimed at installs or engagement. |
| `promoted_object_custom_conversion_id` (key) |  | ID of a Custom Conversion. |
| `promoted_object_custom_event_str` (key) | STRING | Custom app event name for a mobile app, not in the standard list. Requires custom_event_type OTHER. |
| `promoted_object_custom_event_type` (key) | STRING | Standard event type, such as an app event, an offline conversion event (Purchase, Lead, CompleteRegistration) or a conversion pixel tag. |
| `promoted_object_event_id` (key) |  | ID of a Facebook Event. |
| `promoted_object_object_store_url` (key) | STRING | Link to the app store where the app can be bought or downloaded. Platform-specific; with application_id it uniquely identifies the promoted app. |
| `promoted_object_offer_id` (key) |  | ID of an offer from a Facebook Page. |
| `promoted_object_offline_conversion_data_set_id` (key) |  | ID of the offline conversion dataset. |
| `promoted_object_page_id` (key) |  | ID of a Facebook Page. |
| `promoted_object_pixel_aggregation_rule` (key) | STRING | JSON rule deciding whether a pixel action matches the promoted object, based on aggregated results of earlier pixel fires. |
| `promoted_object_pixel_id` (key) |  | ID of a Facebook conversion pixel, used in offsite conversion campaigns. |
| `promoted_object_pixel_rule` (key) | STRING | JSON rule deciding whether a pixel action matches the promoted object. |
| `promoted_object_place_page_set_id` (key) |  | ID of a Place Page Set used in Dynamic Local Ads. |
| `promoted_object_product_catalog_id` (key) |  | ID of a Product Catalog, used in Dynamic Product Ads. |
| `promoted_object_product_set_id` (key) |  | ID of a Product Set within an ad set-level Product Catalog, used in Dynamic Product Ads. |
| `promoted_object_retention_days` (key) | STRING | Retention period used by an aggregation-based rule for the promoted object. |
| `learning_stage_info_attribution_windows` (key) | STRING | Number of days between when a person viewed or clicked the ad and subsequently took action (default 1-day view and 28-day click). |
| `learning_stage_info_conversions` (key) |  | Number of conversions the ad set generated since its last significant edit during the learning phase. Zero if it exited the learning phase successfully. |
| `learning_stage_info_last_sig_edit_ts` (key) |  | Timestamp of the last significant edit that caused the ad set to re-enter the learning phase. |
| `learning_stage_info_status` (key) | STRING | Learning phase progress for the ad set: LEARNING, SUCCESS (exited learning) or FAIL (not enough results to exit). |
| `targeting` (key) | JSON | Undocumented |

</details>

### Ad Video History

Metadata of ad videos (thumbnail, duration, status) per ad account.

Table: `ad_video_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Unique video ID |
| `title` | STRING | Video title |
| `description` | STRING | Video description |
| `picture` | STRING | Thumbnail URL of the video (poster image, typically ≥128px) |
| `permalink_url` | STRING | Permanent link to the video |
| `length` | FLOAT | Video duration in seconds |
| `created_time` | TIMESTAMP | Video creation timestamp |
| `updated_time` | TIMESTAMP | Video last update timestamp |

</details>

### Campaign History

Campaign metadata and configuration (objective, budget, bidding strategy, etc.). Audit campaign configuration and understand its evolution over time.

Table: `campaign_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) |  | Unique identifier (ID) |
| `account_id` (key) | INTEGER | Unique ad account ID |
| `source_campaign_id` (key) |  | Source campaign ID if this is a copy |
| `bid_strategy` (key) | STRING | Undocumented |
| `boosted_object_id` (key) |  | Boosted object ID (if post boost) |
| `budget_rebalance_flag` (key) | BOOLEAN | Automatic rebalancing of daily budget between ad sets (yes/no) |
| `budget_remaining` (key) |  | Campaign remaining budget amount |
| `buying_type` (key) | STRING | Campaign buying type |
| `can_create_brand_lift_study` (key) | BOOLEAN | Indicates whether an automated brand lift study can be created for this campaign |
| `can_use_spend_cap` (key) | BOOLEAN | Indicates whether a spending cap can be set for the campaign |
| `configured_status` (key) | STRING | Configured status of the element (as defined by the user, e.g., PAUSED) |
| `created_time` (key) | TIMESTAMP | Campaign creation date |
| `daily_budget` (key) |  | Campaign daily budget |
| `effective_status` (key) | STRING | Current effective campaign status |
| `is_skadnetwork_attribution` (key) | BOOLEAN | If true, the campaign includes SKAdNetwork attribution (iOS 14+). |
| `last_budget_toggling_time` (key) | TIMESTAMP | Date/time of last budget modification |
| `lifetime_budget` (key) |  | Total (lifetime) campaign budget |
| `name` (key) | STRING | Campaign name |
| `objective` (key) | STRING | Campaign marketing objective |
| `smart_promotion_type` (key) | STRING | Smart promotion type: guided_creation or smart_app_promotion (under the APP_INSTALLS objective). |
| `special_ad_category` (key) | STRING | The campaign's Special Ad Category: HOUSING, EMPLOYMENT, CREDIT or NONE. Deprecated since Marketing API 7.0 in favor of special_ad_categories. |
| `spend_cap` (key) |  | Campaign spending cap |
| `start_time` (key) | TIMESTAMP | Campaign start date/time |
| `status` (key) | STRING | Campaign status (Active, Paused, etc.) |
| `stop_time` (key) | TIMESTAMP | Campaign end date/time |
| `topline_id` (key) |  | Topline ID associated with the campaign |
| `pacing_type` (key) | STRING | Pacing type of the campaign, an array of options ("standard"). |
| `special_ad_categories` (key) | STRING | Special ad categories of the campaign. |
| `special_ad_category_country` (key) | STRING | Countries for the campaign's Special Ad Category. |
| `promoted_object_application_id` (key) | STRING | ID of a Facebook app, usually for mobile or canvas game promotions aimed at installs or engagement. |
| `promoted_object_custom_conversion_id` (key) |  | ID of a Custom Conversion. |
| `promoted_object_custom_event_str` (key) | STRING | Custom app event name for a mobile app, not in the standard list. Requires custom_event_type OTHER. |
| `promoted_object_custom_event_type` (key) | STRING | Standard event type, such as an app event, an offline conversion event (Purchase, Lead, CompleteRegistration) or a conversion pixel tag. |
| `promoted_object_event_id` (key) |  | ID of a Facebook Event. |
| `promoted_object_object_store_url` (key) | STRING | Link to the app store where the app can be bought or downloaded. Platform-specific; with application_id it uniquely identifies the promoted app. |
| `promoted_object_offer_id` (key) |  | ID of an offer from a Facebook Page. |
| `promoted_object_offline_conversion_data_set_id` (key) |  | ID of the offline conversion dataset. |
| `promoted_object_page_id` (key) |  | ID of a Facebook Page. |
| `promoted_object_pixel_aggregation_rule` (key) | STRING | JSON rule deciding whether a pixel action matches the promoted object, based on aggregated results of earlier pixel fires. |
| `promoted_object_pixel_id` (key) |  | ID of a Facebook conversion pixel, used in offsite conversion campaigns. |
| `promoted_object_pixel_rule` (key) | STRING | JSON rule deciding whether a pixel action matches the promoted object. |
| `promoted_object_place_page_set_id` (key) |  | ID of a Place Page Set used in Dynamic Local Ads. |
| `promoted_object_product_catalog_id` (key) |  | ID of a Product Catalog, used in Dynamic Product Ads. |
| `promoted_object_product_set_id` (key) |  | ID of a Product Set within an ad set-level Product Catalog, used in Dynamic Product Ads. |
| `promoted_object_retention_days` (key) | STRING | Retention period used by an aggregation-based rule for the promoted object. |

</details>

### Creative History

Metadata of ad creatives (titles, formats, URLs, visuals, etc.) per ad account. Analyze ad creatives and identify high-performing creative elements.

Table: `creative_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` (key) | INTEGER | Unique ad account ID |
| `id` (key) | STRING | Unique identifier (ID) |
| `actor_id` (key) | STRING | Undocumented |
| `applink_treatment` (key) | STRING | Undocumented |
| `body` (key) | STRING | Undocumented |
| `branded_content_sponsor_page_id` (key) | STRING | Undocumented |
| `bundle_folder_id` (key) | STRING | Undocumented |
| `call_to_action_type` (key) | STRING | Undocumented |
| `destination_set_id` (key) | STRING | Undocumented |
| `dynamic_ad_voice` (key) | STRING | Used for Store Traffic Objective inside Dynamic Ads: controls whose page name and profile picture appear in the ad post (DYNAMIC = nearest page location, STORY_OWNER = main page location). |
| `effective_instagram_media_id` (key) | STRING | Undocumented |
| `effective_object_story_id` (key) | STRING | Undocumented |
| `enable_direct_install` (key) | BOOLEAN | Undocumented |
| `image_hash` (key) | STRING | Undocumented |
| `image_url` (key) | STRING | Undocumented |
| `instagram_user_id` (key) | STRING | Undocumented |
| `instagram_permalink_url` (key) | STRING | Undocumented |
| `link_destination_display_url` (key) | STRING | Overwrites the display URL for link ads when object_url is set to a click tag. |
| `link_og_id` (key) | STRING | Undocumented |
| `link_url` (key) | STRING | Undocumented |
| `name` (key) | STRING | Name of the element (campaign, ad set, or ad) |
| `object_id` (key) | STRING | Undocumented |
| `object_store_url` (key) | STRING | iTunes or Google Play URL of the destination of an app ad. |
| `object_story_id` (key) | STRING | Undocumented |
| `object_type` (key) | STRING | Undocumented |
| `object_url` (key) | STRING | Undocumented |
| `place_page_set_id` (key) | STRING | Undocumented |
| `playable_asset_id` (key) | STRING | ID of the playable asset in this creative. |
| `product_set_id` (key) | STRING | Undocumented |
| `source_instagram_media_id` (key) | STRING | ID of an Instagram post used for creating ads. |
| `status` (key) | STRING | Element status (active, paused, etc.) |
| `template_url` (key) | STRING | Undocumented |
| `thumbnail_id` (key) | STRING |  |
| `thumbnail_url` (key) | STRING | Undocumented |
| `title` (key) | STRING | Undocumented |
| `use_page_actor_override` (key) | BOOLEAN | Used for App Ads. When true, the Facebook page associated with the app ads is displayed. |
| `video_id` (key) | STRING | Facebook object ID of the video in this ad creative. |
| `url_tags` (key) | STRING | Undocumented |
| `asset_feed_spec_image_hash` | STRING | Hash of the first DPA/catalog image (joinable with ad_image_history.hash) |
| `asset_feed_spec_image_url` | STRING | URL of the first DPA/catalog image |
| `asset_feed_spec_video_id` | STRING | Video ID of the first DPA/catalog video (joinable with ad_video_history.id) |
| `object_story_spec_link_picture` | STRING | Image URL from link ad story spec |
| `object_story_spec_link_image_hash` | STRING | Image hash from link ad story spec (joinable with ad_image_history.hash) |
| `object_story_spec_carousel_image_hash` | STRING | Image hash of the first carousel card (joinable with ad_image_history.hash) |
| `object_story_spec_video_image_url` | STRING | Thumbnail URL from video ad story spec |
| `object_story_spec_video_id` | STRING | Video ID from video ad story spec (joinable with ad_video_history.id) |

</details>

## Fact tables

### Ad Conversions

Ad-level conversion data (actions, purchases, leads, etc.) by day per connected ad accounts. Analyze conversion results and return on investment (ROI) by ad in platform attribution view (default 7 days post-click and 1 day post-view on Meta). For example, with this table, it is possible to analyze online conversion events reported by Meta Tags. But also all offline conversion events that would be reported via offline events.

Table: `ad_conv`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` | INTEGER | Unique ad account ID |
| `account_name` | STRING | Ad account name |
| `campaign_id` | INTEGER | Unique campaign ID |
| `campaign_name` | STRING | Campaign name |
| `adset_id` | INTEGER | Unique ad set ID |
| `adset_name` | STRING | Ad set name |
| `ad_id` (key) | INTEGER | Unique ad ID |
| `ad_name` | STRING | Ad name |
| `account_currency` | STRING | Account currency |
| `actions` | SUBRECORDS | Actions and conversions per action type. Not a column: stored in the child table ad_conv_actions |
| `action_values` | SUBRECORDS | Monetary value of conversions per action type. Not a column: stored in the child table ad_conv_action_values |

</details>

### Ad Conversions Age Gender

Conversions and values by age and gender per day per connected ad account. Evaluate conversion effectiveness according to age ranges and genders.

Table: `ad_conv_age_gender`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` | INTEGER | Unique ad account ID |
| `account_name` | STRING | Ad account name |
| `ad_id` (key) | INTEGER | Unique ad ID |
| `ad_name` | STRING | Ad name |
| `adset_id` | INTEGER | Unique ad set ID |
| `adset_name` | STRING | Ad set name |
| `campaign_id` | INTEGER | Unique campaign ID |
| `campaign_name` | STRING | Campaign name |
| `account_currency` | STRING | Account currency |
| `actions` | SUBRECORDS | Actions and conversions per action type. Not a column: stored in the child table ad_conv_age_gender_actions |
| `action_values` | SUBRECORDS | Monetary value of conversions per action type. Not a column: stored in the child table ad_conv_age_gender_action_values |
| `age` (key) | STRING | Audience age range |
| `gender` (key) | STRING | Audience gender (M/F) |

</details>

### Ad Conversions Country Region

Conversions and values by country and region per day per connected ad account. Measure campaign profitability and effectiveness by geographic area in platform attribution view (default 7-day post-click and 1-day post-view on Meta).

Table: `ad_conv_country_region`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` | INTEGER | Unique ad account ID |
| `account_name` | STRING | Ad account name |
| `ad_id` (key) | INTEGER | Unique ad ID |
| `ad_name` | STRING | Ad name |
| `adset_id` | INTEGER | Unique ad set ID |
| `adset_name` | STRING | Ad set name |
| `campaign_id` | INTEGER | Unique campaign ID |
| `campaign_name` | STRING | Campaign name |
| `account_currency` | STRING | Account currency |
| `actions` | SUBRECORDS | Actions and conversions per action type. Not a column: stored in the child table ad_conv_country_region_actions |
| `action_values` | SUBRECORDS | Monetary value of conversions per action type. Not a column: stored in the child table ad_conv_country_region_action_values |
| `country` (key) | STRING | Delivery country |
| `region` (key) | STRING | Delivery region |

</details>

### Ad Conversions Device Platform Placement

Conversions and values by device, platform (Instagram, Facebook, etc.) and ad placement per day per ad account. Identify the highest-performing channels and placements for conversions (default 7-day post-click and 1-day post-view on Meta).

Table: `ad_conv_device_platform_placement`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` | INTEGER | Unique ad account ID |
| `account_name` | STRING | Ad account name |
| `ad_id` (key) | INTEGER | Unique ad ID |
| `ad_name` | STRING | Ad name |
| `adset_id` | INTEGER | Unique ad set ID |
| `adset_name` | STRING | Ad set name |
| `campaign_id` | INTEGER | Unique campaign ID |
| `campaign_name` | STRING | Campaign name |
| `account_currency` | STRING | Account currency |
| `actions` | SUBRECORDS | Actions and conversions per action type. Not a column: stored in the child table ad_conv_device_platform_placement_actions |
| `action_values` | SUBRECORDS | Monetary value of conversions per action type. Not a column: stored in the child table ad_conv_device_platform_placement_action_values |
| `device_platform` (key) | STRING | Device platform used (e.g., mobile, desktop, or device OS) |
| `platform_position` (key) | STRING | Ad placement on the platform (e.g., news feed, story) |
| `publisher_platform` (key) | STRING | Ad delivery platform (e.g., Facebook, Instagram) |

</details>

### Ad Set Conversions

Conversion performance at ad set level.

Table: `adset_conv`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` | INTEGER | Unique ad account ID |
| `account_name` | STRING | Ad account name |
| `campaign_id` | INTEGER | Unique campaign ID |
| `campaign_name` | STRING | Campaign name |
| `adset_id` (key) | INTEGER | Unique ad set ID |
| `adset_name` | STRING | Ad set name |
| `account_currency` | STRING | Account currency |
| `actions` | SUBRECORDS | Actions and conversions per action type. Not a column: stored in the child table adset_conv_actions |
| `action_values` | SUBRECORDS | Monetary value of conversions per action type. Not a column: stored in the child table adset_conv_action_values |

</details>

### Ad Stats

Ad-level advertising performance statistics (impressions, clicks, spend, reach, etc.) by day per connected ad accounts. Measure and compare the performance of each ad. Useful for campaign analysis.

Table: `ad_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` | INTEGER | Unique ad account ID |
| `account_name` | STRING | Ad account name |
| `campaign_id` | INTEGER | Unique campaign ID |
| `campaign_name` | STRING | Campaign name |
| `adset_id` | INTEGER | Unique ad set ID |
| `adset_name` | STRING | Ad set name |
| `ad_id` (key) | INTEGER | Unique ad ID |
| `ad_name` | STRING | Ad name |
| `account_currency` | STRING | Account currency |
| `impressions` | INTEGER | Total number of impressions (number of times ads were displayed) |
| `clicks` | INTEGER | Total number of clicks on ads |
| `spend` | FLOAT | Total advertising spend |
| `reach` | INTEGER | Total number of people reached by ads |
| `buying_type` | STRING | Buying type |
| `conversion_rate_ranking` | STRING | Conversion rate ranking |
| `frequency` | FLOAT | Average exposure frequency |
| `full_view_impressions` | INTEGER | Number of full view impressions (ad displayed in full) |
| `full_view_reach` | INTEGER | Number of people reached with full view (ad displayed in full) |
| `inline_link_clicks` | INTEGER | Number of clicks on embedded links |
| `inline_post_engagement` | INTEGER | Embedded post interactions |
| `objective` | STRING | Campaign objective |
| `optimization_goal` | STRING | Optimization goal |
| `social_spend` | FLOAT | Social advertising spend |

</details>

### Ad Stats Age Gender

Performance statistics by age and gender at ad level per day per connected ad account. Understand performance differences according to demographic profiles.

Table: `ad_stats_age_gender`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` | INTEGER | Unique ad account ID |
| `account_name` | STRING | Ad account name |
| `ad_id` (key) | INTEGER | Unique ad ID |
| `ad_name` | STRING | Ad name |
| `adset_id` | INTEGER | Unique ad set ID |
| `adset_name` | STRING | Ad set name |
| `campaign_id` | INTEGER | Unique campaign ID |
| `campaign_name` | STRING | Campaign name |
| `clicks` | INTEGER | Total number of clicks on ads |
| `impressions` | INTEGER | Total number of impressions (number of times ads were displayed) |
| `spend` | FLOAT | Total advertising spend |
| `reach` | INTEGER | Total number of people reached by ads |
| `age` (key) | STRING | Audience age range |
| `gender` (key) | STRING | Audience gender (M/F) |

</details>

### Ad Stats Country Region

Performance statistics by country and region per day per connected ad account. Identify the highest-performing geographic areas at ad level.

Table: `ad_stats_country_region`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` | INTEGER | Unique ad account ID |
| `account_name` | STRING | Ad account name |
| `ad_id` (key) | INTEGER | Unique ad ID |
| `ad_name` | STRING | Ad name |
| `adset_id` | INTEGER | Unique ad set ID |
| `adset_name` | STRING | Ad set name |
| `campaign_id` | INTEGER | Unique campaign ID |
| `campaign_name` | STRING | Campaign name |
| `clicks` | INTEGER | Total number of clicks on ads |
| `impressions` | INTEGER | Total number of impressions (number of times ads were displayed) |
| `spend` | FLOAT | Total advertising spend |
| `reach` | INTEGER | Total number of people reached by ads |
| `country` (key) | STRING | Delivery country |
| `region` (key) | STRING | Delivery region |

</details>

### Ad Stats Device Platform Placement

Statistics by device, platform, and ad placement per day per connected ad account. Analyze performance by medium (mobile, desktop, Instagram, etc.).

Table: `ad_stats_device_platform_placement`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` | INTEGER | Unique ad account ID |
| `account_name` | STRING | Ad account name |
| `ad_id` (key) | INTEGER | Unique ad ID |
| `ad_name` | STRING | Ad name |
| `adset_id` | INTEGER | Unique ad set ID |
| `adset_name` | STRING | Ad set name |
| `campaign_id` | INTEGER | Unique campaign ID |
| `campaign_name` | STRING | Campaign name |
| `clicks` | INTEGER | Total number of clicks on ads |
| `impressions` | INTEGER | Total number of impressions (number of times ads were displayed) |
| `spend` | FLOAT | Total advertising spend |
| `reach` | INTEGER | Total number of people reached by ads |
| `device_platform` (key) | STRING | Device platform used (e.g., mobile, desktop, or device OS) |
| `platform_position` (key) | STRING | Ad placement on the platform (e.g., news feed, story) |
| `publisher_platform` (key) | STRING | Ad delivery platform (e.g., Facebook, Instagram) |

</details>

### Adset Stats

Ad set level performance statistics by day per connected ad accounts. Track performance based on audiences and ad set settings.

Table: `adset_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` | INTEGER | Unique ad account ID |
| `account_name` | STRING | Ad account name |
| `campaign_id` | INTEGER | Unique campaign ID |
| `campaign_name` | STRING | Campaign name |
| `adset_id` (key) | INTEGER | Unique ad set ID |
| `adset_name` | STRING | Ad set name |
| `account_currency` | STRING | Account currency |
| `impressions` | INTEGER | Total number of impressions (number of times ads were displayed) |
| `clicks` | INTEGER | Total number of clicks on ads |
| `spend` | FLOAT | Total advertising spend |
| `reach` | INTEGER | Total number of people reached by ads |
| `buying_type` | STRING | Buying type |
| `conversion_rate_ranking` | STRING | Conversion rate ranking |
| `frequency` | FLOAT | Average exposure frequency |
| `full_view_impressions` | INTEGER | Number of full view impressions |
| `full_view_reach` | INTEGER | Number of people reached with full view |
| `inline_link_clicks` | INTEGER | Number of clicks on embedded links |
| `inline_post_engagement` | INTEGER | Embedded post interactions |
| `objective` | STRING | Campaign objective |
| `optimization_goal` | STRING | Optimization goal |
| `social_spend` | FLOAT | Social advertising spend |

</details>

### Campaign Conversions

Conversion performance at campaign level.

Table: `campaign_conv`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` | INTEGER | Unique ad account ID |
| `account_name` | STRING | Ad account name |
| `campaign_id` (key) | INTEGER | Unique campaign ID |
| `campaign_name` | STRING | Campaign name |
| `account_currency` | STRING | Account currency |
| `actions` | SUBRECORDS | Actions and conversions per action type. Not a column: stored in the child table campaign_conv_actions |
| `action_values` | SUBRECORDS | Monetary value of conversions per action type. Not a column: stored in the child table campaign_conv_action_values |

</details>

### Campaign Stats

Campaign-level performance statistics by day. Evaluate overall performance and budget allocation across campaigns.

Table: `campaign_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account_id` | INTEGER | Unique ad account ID |
| `account_name` | STRING | Ad account name |
| `campaign_id` (key) | INTEGER | Unique campaign ID |
| `campaign_name` | STRING | Campaign name |
| `account_currency` | STRING | Account currency |
| `impressions` | INTEGER | Total number of impressions (number of times ads were displayed) |
| `clicks` | INTEGER | Total number of clicks on ads |
| `spend` | FLOAT | Total advertising spend |
| `reach` | INTEGER | Total number of people reached by ads |
| `buying_type` | STRING | Buying type |
| `conversion_rate_ranking` | STRING | Conversion rate ranking |
| `frequency` | FLOAT | Average exposure frequency |
| `full_view_impressions` | INTEGER | Number of full view impressions |
| `full_view_reach` | INTEGER | Number of people reached with full view |
| `inline_link_clicks` | INTEGER | Number of clicks on embedded links |
| `inline_post_engagement` | INTEGER | Embedded post interactions |
| `objective` | STRING | Campaign objective |
| `optimization_goal` | STRING | Optimization goal |
| `social_spend` | FLOAT | Social advertising spend |

</details>

<!-- End of the pre-built reports -->

## <mark style="background-color:blue;">Custom query</mark>

Custom reports let you build your own queries against the [Meta Ads Insights API](https://developers.facebook.com/docs/marketing-api/insights), with full control over the fields, breakdowns, and attribution windows collected. Each custom report produces a dedicated table in your dataset.

To validate field and breakdown combinations before configuring them in QUANTI, use the [Facebook Graph API Explorer](https://developers.facebook.com/docs/graph-api/guides/explorer/): it shows which fields are compatible with which breakdowns and surfaces errors before any data is collected.

<!-- Custom query format: written by scripts/build_custom_query_sections.py from the connector definitions. Edit the connector, then run the script. -->
### JSON format

A custom query is one JSON object, with the keys below.

| Key | Required | Type | Values | Description |
|---|---|---|---|---|
| `level` | Yes | string | `account`, `campaign`, `adset`, `ad` | Aggregation level of the insights report |
| `fields` | Yes | array of string |  | Insights fields to retrieve (e.g. impressions, spend, clicks, actions, ad_id, campaign_name) |
| `breakdowns` | No | array of string | default: `[]` | Breakdowns to split the data (e.g. age, gender, country, publisher_platform) |
| `action_breakdowns` | No | array of string | default: `[]` | Action breakdowns for action-based metrics (e.g. action_type, action_destination) |
| `action_attribution_windows` | No | array of string | default: `[]` | Attribution windows for actions (e.g. 1d_click, 7d_click, 1d_view) |

### Examples

Requests of QUANTI: pre-built reports, which run in production.

**Campaign Conversions** (pre-built report `campaign_conv`)

```json
{
  "level": "campaign",
  "breakdowns": [],
  "fields": ["account_id", "account_name", "campaign_id", "campaign_name", "account_currency", "actions", "action_values"],
  "action_attribution_windows": ["1d_view", "7d_click"]
}
```

**Ad Stats Age Gender** (pre-built report `ad_stats_age_gender`)

```json
{
  "level": "ad",
  "breakdowns": ["age", "gender"],
  "action_breakdowns": [],
  "fields": ["account_id", "account_name", "ad_id", "ad_name", "adset_id", "adset_name", "campaign_id", "campaign_name", "clicks", "impressions", "spend", "reach"],
  "action_attribution_windows": []
}
```

### Values known to work

Values used by the pre-built reports of this connector. Other values may exist in the provider's API: check its documentation before using one.

- `fields`: `account_currency`, `account_id`, `account_name`, `action_values`, `actions`, `ad_id`, `ad_name`, `adset_id`, `adset_name`, `buying_type`, `campaign_id`, `campaign_name`, `clicks`, `conversion_rate_ranking`, `frequency`, `full_view_impressions`, `full_view_reach`, `impressions`, `inline_link_clicks`, `inline_post_engagement`, `objective`, `optimization_goal`, `reach`, `social_spend`, `spend`
- `breakdowns`: `age`, `country`, `device_platform`, `gender`, `platform_position`, `publisher_platform`, `region`
- `action_attribution_windows`: `1d_view`, `7d_click`

<!-- End of the custom query format -->

### How QUANTI: runs your query

* **Dates are set by QUANTI:.** Each sync asks Meta for one day at a time. Do not add `time_range`, `date_preset` or `time_increment` to the JSON.
* **Only the five keys above are read.** Any other key is ignored without an error: the query runs, but without it.
* **Lists become JSON columns.** A field that Meta returns as a list, such as `actions` or `action_values`, is stored as one JSON column.
* **Testing a query** sends it to Meta for the last 7 days and one row. If Meta refuses it, its error message is shown as is: it names the invalid field or breakdown.

### Meta limits

* **History**: Meta returns at most 37 months of data. With a breakdown, `reach` and the `unique_*` fields are limited to the last 13 months.
* **`action_breakdowns` needs `actions`**: when you set `action_breakdowns`, add `actions` to `fields`.
* **Default action breakdown**: without `action_breakdowns`, Meta splits `actions` by `action_type`.

### Common mistakes

A date in the JSON is ignored: the table still holds one row per day, for every day synced.

```json
{ "level": "campaign", "fields": ["campaign_name", "spend"], "date_preset": "last_30d" }
```

Remove the key:

```json
{ "level": "campaign", "fields": ["campaign_name", "spend"] }
```

An action breakdown without `actions` in the fields:

```json
{ "level": "ad", "fields": ["ad_id", "spend"], "action_breakdowns": ["action_type"] }
```

Add `actions`:

```json
{ "level": "ad", "fields": ["ad_id", "spend", "actions"], "action_breakdowns": ["action_type"] }
```

Sources:

* [Meta — Ad Account Insights reference](https://developers.facebook.com/docs/marketing-api/reference/ad-account/insights)
* [Meta — Insights API Limits and Best Practices](https://developers.facebook.com/documentation/ads-commerce/marketing-api/insights/best-practices)
* [Meta — Ads Insights API Metric Availability Updates (October 2025)](https://developers.facebook.com/blog/post/2025/10/16/ads-insights-api-metric-availability-updates/)

### Building a custom report

In the connector setup, click **Add custom report** and configure:

* **Fields**: metrics and dimensions from the Meta Insights API (e.g. `impressions`, `spend`, `clicks`, `actions`, `conversions`, `reach`, `frequency`, `cpm`, `cpc`, `ctr`…). The full list is available in [Meta's documentation](https://developers.facebook.com/docs/marketing-api/reference/ad-account/insights).
* **Breakdowns**: optional additional dimensions to split results by (e.g. `age`, `gender`, `country`, `region`, `device_platform`, `publisher_platform`, `impression_device`, `placement`…). Breakdowns must be compatible with the fields selected — the Graph API Explorer will flag incompatible combinations.
* **Level**: granularity of the report — `ad`, `adset`, `campaign`, or `account`.
* **Action attribution windows**: defines the conversion window used to attribute actions to ads. See the section below.

### Action attribution windows

The `action_attribution_windows` parameter controls which click and view windows are used to count conversions (`actions`, `conversions`, `action_values`…). Since **January 12, 2026**, the Ads Insights API only returns data for the following windows, consistent with Meta Ads Manager:

| Window | Description |
|---|---|
| `1d_click` | Conversions within 1 day of a click |
| `7d_click` | Conversions within 7 days of a click |
| `28d_click` | Conversions within 28 days of a click |
| `1d_view` | Conversions within 1 day of an ad view |
| `1d_ev` | Conversions within 1 day of an engaged view (video) |

If no window is specified, Meta applies the attribution setting of each ad set.

{% hint style="warning" %}
**`7d_view` and `28d_view` no longer return data.** Meta removed these two view-through windows from the Ads Insights API on January 12, 2026, for all campaigns and all versions of the API. Custom reports that still request them will return empty values for these windows. Use `1d_view` or a click window instead.
{% endhint %}

{% hint style="info" %}
**iOS 14+ app campaigns**: these campaigns rely on Apple's SKAdNetwork. Their results follow the ad set's attribution setting rather than the windows requested through `action_attribution_windows`.
{% endhint %}

Sources:

* [Meta — Ads Insights API Metric Availability Updates (October 2025)](https://developers.facebook.com/blog/post/2025/10/16/ads-insights-api-metric-availability-updates/)
* [Meta — Marketing API 2025 Out-of-cycle changes](https://developers.facebook.com/docs/marketing-api/out-of-cycle-changes/occ-2025)
* [Meta — Graph API changelog, January 19, 2021 (iOS 14 changes)](https://developers.facebook.com/docs/graph-api/changelog/non-versioned-changes/jan-19-2021/)

### Deprecated parameters

Since **June 10, 2025**, Meta has deprecated the following two parameters. They are silently ignored by the API regardless of the value passed — Meta now applies its own defaults automatically:

* **`action_report_time`**: Meta now automatically uses `mixed` (impression-based for on-Meta actions, conversion-based for off-Meta actions). This parameter no longer has any effect.
* **`use_unified_attribution_setting`**: Meta now automatically aligns with the ad set's attribution settings. This parameter no longer has any effect.

These parameters have been removed from QUANTI's prebuilt reports and custom report configuration. If you have existing custom reports that included them, the reports will continue to function — the parameters are simply ignored by the API.
