---
description: 'Follow our setup guide to connect Tiktok to QUANTI:'
---

# Tiktok

<a href="https://dbdiagram.io/e/683722b0c07db17e778d3253/683722bdc07db17e778d3643" class="button primary" data-icon="table-tree">Prebuilt reports and definition  </a>

***

## <mark style="background-color:blue;">Prerequisites</mark>

To connect Tiktok to Quanti:, you need to access a [Tiktok](https://ads.tiktok.com/) account.

***

## <mark style="background-color:blue;">Setup instructions</mark>

1. Connect your Tiktok account to permit Quanti: to access to your data
2. Connector information
   1. Connector Name : Name your connector. It must be unique.
   2. Dataset ID : Define the ID of the dataset. It must not exist yet, as it will be created and data will be sent there.
3. Select accounts to sync.
4. Select queries: You can select pre-built queries you want to sync.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 7 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Ad Group History

Attributes information at adgroup level.

Table: `adgroup_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `adgroup_id` (key) | INTEGER | Ad group ID. |
| `adgroup_app_profile_page_state` | STRING | Whether the ad group uses the app profile page: INVALID, UNSET, ON or OFF. |
| `adgroup_name` | STRING | Ad group name. |
| `advertiser_id` | INTEGER | ID of the advertiser (ad account). |
| `age_groups` | STRING | Targeted age groups. |
| `app_download_url` | STRING | App download link. |
| `app_id` | INTEGER | ID of the promoted app. |
| `app_type` | STRING | Type of the promoted app: APP_ANDROID or APP_IOS. |
| `attribution_event_count` | STRING | How conversions are counted per person: UNSET, EVERY (each event) or ONCE. |
| `audience_type` | STRING | App retargeting audience type. |
| `bid_display_mode` | STRING | How Cost per View is calculated and measured. |
| `bid_price` | FLOAT | Bid price: target average cost per result (Cost Cap bidding). |
| `bid_type` | STRING | Bidding strategy of the ad group. |
| `billing_event` | STRING | Billing event of the ad group. |
| `brand_safety_partner` | STRING | Third-party brand safety partner, when brand_safety_type is THIRD_PARTY. |
| `brand_safety_type` | STRING | Brand safety type (e.g. NO_BRAND_SAFETY, EXPANDED_INVENTORY, THIRD_PARTY). |
| `budget` | FLOAT | Ad group budget (0 when Campaign Budget Optimization is on). |
| `budget_mode` | STRING | Budget mode of the ad group (BUDGET_MODE_INFINITE when Campaign Budget Optimization is on). |
| `campaign_id` | INTEGER | ID of the campaign the ad group belongs to. |
| `click_attribution_window` | STRING | Click-through attribution window: OFF, ONE_DAY, SEVEN_DAYS, FOURTEEN_DAYS, etc. |
| `comment_disabled` | BOOLEAN | Whether comments are disabled on the ad group's ads. |
| `conversion_bid_price` | FLOAT | Target cost per conversion for oCPM. |
| `cpm` | FLOAT | Estimated CPM after budget discount (TopView ads only). |
| `cpv_video_duration` | STRING | Optimized video playback duration: SIX_SECONDS or TWO_SECONDS. |
| `create_time` | TIMESTAMP | Time the ad group was created. |
| `creative_material_mode` | STRING | Creative delivery strategy: CUSTOM, DYNAMIC or SMART_CREATIVE. |
| `dayparting` | STRING | Delivery schedule as 48 x 7 characters, one per 30-minute slot from Monday to Sunday (1 = delivery). |
| `deep_bid_type` | STRING | Bidding strategy for in-app events. |
| `deep_cpa_bid` | FLOAT | Bid price for the in-app event bidding strategy. |
| `discount_amount` | FLOAT | Fixed amount by which the budget is discounted (TopView ads, BY_AMOUNT discount). |
| `discount_percentage` | FLOAT | Percentage by which the budget is discounted (TopView ads, BY_PERCENTAGE discount). |
| `discount_type` | STRING | Type of budget discount (TopView ads): NO_DISCOUNT, BY_PERCENTAGE or BY_AMOUNT. |
| `engaged_view_attribution_window` | STRING | Engaged view-through attribution window (after at least 6 seconds watched). |
| `feed_type` | STRING | Feed type: STANDARD_FEED or TOP_FEED. |
| `frequency` | INTEGER | Number of times an ad may be shown, used with frequency_schedule (Reach ads). |
| `frequency_schedule` | INTEGER | Number of days over which frequency applies (Reach ads). |
| `gender` | STRING | Targeted gender: GENDER_FEMALE, GENDER_MALE or GENDER_UNLIMITED. |
| `identity_authorized_bc_id` | STRING | ID of the Business Center the identity is associated with (when identity_type is BC_AUTH_TT). |
| `identity_id` | STRING | Identity ID (Shopping ads). |
| `identity_type` | STRING | Identity type (Shopping ads): AUTH_CODE, TT_USER or BC_AUTH_TT. |
| `inventory_filter_enabled` | BOOLEAN | Whether inventory filtering (hiding unsafe videos) is enabled, TikTok placement only. |
| `is_hfss` | BOOLEAN | Whether the promoted product or brand is HFSS (High Fat, Salt, Sugar). |
| `is_new_structure` | BOOLEAN | Whether the campaign uses the new structure. |
| `is_smart_performance_campaign` | BOOLEAN | Whether the campaign is a legacy Smart+ Campaign. |
| `keywords` | STRING |  |
| `languages` | STRING | Codes of the targeted languages. |
| `min_android_version` | STRING | Minimum targeted Android version. |
| `min_ios_version` | STRING | Minimum targeted iOS version. |
| `network_types` | STRING | Targeted network (connection) types. |
| `next_day_retention` | FLOAT | Target next-day (Day 2) retention ratio, between 0 and 1, computed from the bids as conversion_bid_price / deep_cpa_bid. Only set for the Pangle placement. |
| `operating_systems` | STRING | Targeted device operating system: ANDROID or IOS. |
| `operation_status` | STRING | Operation status: ENABLE (ON), DISABLE (OFF) or FROZEN (terminated, cannot be enabled). |
| `optimization_event` | STRING | Conversion event the ad group is optimized for. |
| `optimization_goal` | STRING | Optimization goal of the ad group. |
| `pacing` | STRING | Budget pacing: PACING_MODE_SMOOTH (evenly over the schedule) or PACING_MODE_FAST (as soon as possible). |
| `package` | STRING |  |
| `pixel_id` | INTEGER | Pixel ID (landing pages only). |
| `placement_type` | STRING | Placement strategy: PLACEMENT_TYPE_AUTOMATIC or PLACEMENT_TYPE_NORMAL (selected placements). |
| `placements` | STRING | Apps where the ads are delivered. |
| `pre_discount_budget` | FLOAT | Budget before discount (TopView ads only). |
| `pre_discount_cpm` | FLOAT | Estimated CPM before budget discount (TopView ads only). |
| `predict_impression` | INTEGER | Estimated number of impressions, in thousands (TopView ads only). |
| `product_source` | STRING | Product source of Shopping ads: UNSET, CATALOG, STORE or SHOWCASE. |
| `promotion_target_type` | STRING | Promotion type for the Lead Generation objective: INSTANT_PAGE or EXTERNAL_WEBSITE. |
| `promotion_type` | STRING | Promotion type (optimization location). |
| `purchased_impression` | INTEGER | Purchased impressions (Reach & Frequency ads only). |
| `purchased_reach` | INTEGER | Purchased user reach (Reach & Frequency ads only). |
| `rf_estimated_cpr` | FLOAT | Estimated cost per mille reach (Reach & Frequency ads only). |
| `rf_estimated_frequency` | FLOAT | Estimated show frequency (Reach & Frequency ads only). |
| `rf_purchased_type` | STRING | Billing method of Reach & Frequency ad groups. |
| `roas_bid` | FLOAT | ROAS goal for Value Optimization. |
| `saved_audience_id` | STRING | Saved audience ID. |
| `schedule_end_time` | TIMESTAMP | Ad delivery end time (UTC). |
| `schedule_start_time` | TIMESTAMP | Ad delivery start time (UTC). |
| `schedule_type` | STRING | Schedule type: SCHEDULE_START_END or SCHEDULE_FROM_NOW. |
| `scheduled_budget` | FLOAT | Budget scheduled for the next day (0 when not set). |
| `search_result_enabled` | BOOLEAN | Whether the ads are also shown in TikTok search results. |
| `secondary_optimization_event` | STRING | Secondary goal when optimization_goal is INSTALL or VALUE. |
| `secondary_status` | STRING | Ad group secondary status (delivery status). |
| `share_disabled` | BOOLEAN | Whether sharing of the ad group's ads to third-party platforms is disabled. |
| `shopping_ads_retargeting_custom_audience_relation` | STRING | Logical relation (OR/AND) between the VSA retargeting audience and the custom audience. |
| `shopping_ads_retargeting_type` | STRING | Retargeting type of shopping ads (e.g. LAB1: viewed or added to cart without purchase). |
| `shopping_ads_type` | STRING | Shopping ads type: VIDEO, LIVE, PRODUCT_SHOPPING_ADS or CATALOG_LISTING_ADS. |
| `skip_learning_phase` | BOOLEAN | Whether the learning phase is skipped. |
| `smart_audience_enabled` | BOOLEAN | Whether Smart audience is turned on. |
| `smart_interest_behavior_enabled` | BOOLEAN | Whether Smart interests & behaviors is turned on. |
| `spending_power` | STRING | Targeted spending power: ALL or HIGH. |
| `split_test_group_id` | STRING | Split test group ID, if the ad group is part of a split test. |
| `split_test_status` | STRING | Split test status, if the ad group is part of a split test. |
| `statistic_type` | STRING | Conversion bid statistic type: EVERYTIME (each purchase) or NONE (unique purchase). |
| `store_authorized_bc_id` | STRING | ID of the Business Center authorized to access the store. |
| `store_id` | STRING | ID of the TikTok Shop store. |
| `tiktok_subplacements` | STRING | Subplacements within TikTok where the ads appear (e.g. IN_FEED, SEARCH_FEED). |
| `vbo_window` | STRING | Time window of the value-based optimization bidding strategy (e.g. SEVEN_DAYS, ZERO_DAY). |
| `vertical_sensitivity_id` | STRING | Vertical sensitivity category ID. |
| `video_download_disabled` | BOOLEAN | Whether downloading videos from the ad group's ads is disabled. |
| `view_attribution_window` | STRING | View-through attribution window: OFF, ONE_DAY, SEVEN_DAYS, etc. |

</details>

### Ad History

Attributes information at ad level.

Table: `ad_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_id` (key) | INTEGER | Ad ID (for Upgraded Smart+ ads, the ID of a creative). |
| `ad_format` | STRING | Ad format: SINGLE_IMAGE, SINGLE_VIDEO, LIVE_CONTENT, CAROUSEL_ADS or CATALOG_CAROUSEL. |
| `ad_name` | STRING | Ad name. |
| `ad_text` | STRING | Ad text shown to the audience as part of the ad creative. |
| `adgroup_id` | INTEGER | ID of the ad group the ad belongs to. |
| `advertiser_id` | INTEGER | ID of the advertiser (ad account). |
| `aigc_disclosure_type` | STRING | Whether the ad is self-disclosed as containing AI-generated content (e.g. SELF_DISCLOSURE). |
| `app_name` | STRING | App name displayed in the ad. |
| `avatar_icon_web_uri` | STRING | ID of the avatar image. |
| `brand_safety_postbid_partner` | STRING | Post-bid third-party brand safety measurement partner: UNSET, DOUBLE_VERIFY, IAS or ZEFR. |
| `brand_safety_vast_url` | STRING | Wrapped VAST URL used by the post-bid partner to measure brand safety (null unless the partner is IAS). |
| `branded_content_disabled` | BOOLEAN | Whether branded content is disabled for the ad; when true, dark_post_status cannot be modified. |
| `call_to_action` | STRING | Call-to-action text of the ad. |
| `call_to_action_id` | STRING | ID of the CTA portfolio (group of auto-optimized CTAs) used in the ad. |
| `campaign_id` | INTEGER | ID of the campaign the ad belongs to. |
| `card_id` | STRING | Creative portfolio ID. |
| `carousel_image_index` | INTEGER | Position of the additional product image used in a VSA Carousel ad. |
| `click_tracking_url` | STRING | Click tracking URL. |
| `cpp_url` | STRING | Custom Product Page (CPP) URL of the promoted app. |
| `create_time` | TIMESTAMP | Time the ad was created (UTC). |
| `creative_authorized` | BOOLEAN | Whether the ad may be displayed in the TikTok For Business Creative Center (video ads, non-US advertisers). |
| `creative_type` | STRING | Creative type for Live Shopping, Product Shopping, App Pre-Registration or Automotive ads (e.g. SHOP_PDP, SHOP_PLP). |
| `dark_post_status` | STRING | Whether the ad is a Spark Ads dark post: ON or OFF. |
| `deeplink` | STRING | Deeplink location the audience is sent to if they have the app installed. |
| `deeplink_type` | STRING | Deeplink type: NORMAL (non-deferred) or DEFERRED_DEEPLINK. |
| `display_name` | STRING | Display name of the landing page or pure exposure ad. |
| `dynamic_destination` | STRING | Dynamic destination strategy (e.g. DLP, Dynamic Landing Page). |
| `dynamic_format` | STRING | Dynamic format: UNSET or DYNAMIC_CREATIVE (smart creative). |
| `fallback_type` | STRING | Fallback when the audience does not have the app installed (e.g. APP_INSTALL, website). |
| `identity_authorized_bc_id` | STRING | ID of the Business Center the identity is associated with (when identity_type is BC_AUTH_TT). |
| `identity_id` | STRING | Identity ID used to publish the ad. |
| `identity_type` | STRING | Identity type: CUSTOMIZED_USER, AUTH_CODE, TT_USER or BC_AUTH_TT. |
| `image_ids` | STRING | List of image IDs used in the ad. |
| `impression_tracking_url` | STRING | Default impression tracking URL. |
| `is_aco` | BOOLEAN | Whether the ad is an automated (Smart Creative) ad. |
| `is_new_structure` | BOOLEAN | Whether the campaign uses the new structure (same structure for campaign, ad groups and ads). |
| `item_duet_status` | STRING | Whether dueting is enabled for the Spark Ad post: ENABLE or DISABLE. |
| `item_stitch_status` | STRING | Whether stitching is enabled for the Spark Ad post: ENABLE or DISABLE. |
| `landing_page_url` | STRING | Landing page URL. |
| `music_id` | STRING | ID of the music used in the TikTok Carousel Ad. |
| `operation_status` | STRING | Operation status: ENABLE (ON), DISABLE (OFF) or FROZEN (terminated, cannot be enabled). |
| `optimization_event` | STRING | Conversion event the ad is optimized for. |
| `page_id` | STRING | Page ID. |
| `phone_number` | STRING | Phone number the audience can call from the ad (Lead Generation click-to-call ads only). |
| `phone_region_calling_code` | STRING | Region calling code of the click-to-call phone number (Lead Generation click-to-call ads only). |
| `phone_region_code` | STRING | Region code of the click-to-call phone number (Lead Generation click-to-call ads only). |
| `playable_url` | STRING | Playable material URL. |
| `product_set_id` | STRING | ID of the product set. |
| `product_specific_type` | STRING | How products are chosen: ALL, PRODUCT_SET or CUSTOMIZED_PRODUCTS. |
| `profile_image_url` | STRING | Avatar URL. |
| `promotional_music_disabled` | BOOLEAN | Whether promotional use of the music in the Spark Ad post is disabled. |
| `secondary_status` | STRING | Ad secondary status (delivery status). |
| `shopping_ads_deeplink_type` | STRING | Source of the deeplink used in Shopping Ads: NONE, CUSTOM or SHOPPING_ADS (product deeplink). |
| `shopping_ads_fallback_type` | STRING | Fallback website type when the Shopping Ads deeplink fails: DEFAULT, CUSTOM or SHOPPING_ADS (product link). |
| `shopping_ads_video_package_id` | STRING | Catalog video template ID (Product Sales campaigns). |
| `tiktok_item_id` | STRING | ID of the TikTok post used as Spark Ad. |
| `tiktok_page_category` | STRING | Category of the promoted TikTok page: PROFILE_PAGE or OTHER_TIKTOK_PAGE. |
| `tracking_app_id` | STRING | ID of the tracked application. |
| `tracking_pixel_id` | STRING | ID of the tracked pixel, for offsite events. |
| `vast_moat_enabled` | BOOLEAN | Whether Moat viewability verification is enabled for the ad. |
| `vertical_video_strategy` | STRING | Video type used for Product Sales: UNSET, SINGLE_VIDEO, CATALOG_VIDEOS, CATALOG_UPLOADED_VIDEOS or LIVE_STREAM. |
| `video_id` | STRING | Video ID (null for Spark Ads pulled from organic posts, see tiktok_item_id). |
| `viewability_postbid_partner` | STRING | Post-bid third-party viewability measurement partner: UNSET, MOAT, DOUBLE_VERIFY, IAS or ZEFR. |
| `viewability_vast_url` | STRING | Wrapped VAST URL used by the post-bid partner to measure viewability (null unless the partner is IAS). |

</details>

### Advertiser History

Attributes information at advertiser level.

Table: `advertiser`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `advertiser_id` (key) | INTEGER | Advertiser (ad account) ID. |
| `name` (key) | STRING | Ad account name. |
| `address` | STRING | Ad account address. |
| `balance` | FLOAT | Ad account total balance, in the account currency. |
| `cellphone_number` | STRING | Contact mobile number (masked). |
| `company` | STRING | Company name of the ad account. |
| `contacter` | STRING | Name of the contact person responsible for the account (masked). |
| `country` | STRING | Place of registration code of the ad account (e.g. US). |
| `create_time` | TIMESTAMP | Time the ad account was created. |
| `currency` | STRING | Currency of the ad account (ISO 4217 code). |
| `description` | STRING | Brand description. |
| `email` | STRING | Contact email of the ad account (masked). |
| `industry` | STRING | Industry category code of the ad account. |
| `language` | STRING | Language code of the ad account. |
| `license_no` | STRING | Business license number. |
| `license_url` | STRING | Business license preview URL (valid for one hour). |
| `promotion_area` | STRING | Geographical area where the ad account's promotions are focused (to be deprecated by TikTok). |
| `rejection_reason` | STRING | Reason for rejection of the ad account. |
| `role` | STRING | Ad account role (e.g. ROLE_ADVERTISER). |
| `status` | STRING | Ad account status (e.g. STATUS_ENABLE). |
| `telephone_number` | STRING | Fixed phone number (masked). |
| `timezone` | STRING | Time zone of the ad account (e.g. Europe/London). |

</details>

### Campaign History

Attributes information at campaign level.

Table: `campaign_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | INTEGER | Campaign ID. |
| `advertiser_id` | INTEGER | ID of the advertiser (ad account). |
| `app_id` | STRING | ID of the promoted app. |
| `app_promotion_type` | STRING | App promotion type: APP_INSTALL, APP_RETARGETING or APP_PREREGISTRATION. |
| `bid_type` | STRING | Bidding strategy at campaign level. |
| `budget` | FLOAT | Campaign budget. |
| `budget_mode` | STRING | Budget mode: BUDGET_MODE_INFINITE, BUDGET_MODE_TOTAL, BUDGET_MODE_DAY or BUDGET_MODE_DYNAMIC_DAILY_BUDGET. |
| `budget_optimize_on` | BOOLEAN | Whether Campaign Budget Optimization (CBO) is enabled. |
| `campaign_app_profile_page_state` | STRING | Status of the App Profile Page: INVALID, UNSET, ON or OFF. |
| `campaign_name` | STRING | Campaign name. |
| `campaign_product_source` | STRING | Product source of a Product Sales campaign: CATALOG or STORE. |
| `campaign_type` | STRING | Campaign type: REGULAR_CAMPAIGN or IOS14_CAMPAIGN. |
| `create_time` | TIMESTAMP | Time the campaign was created. |
| `deep_bid_type` | STRING | Bidding strategy for in-app events. |
| `is_advanced_dedicated_campaign` | BOOLEAN | Whether the campaign is an Advanced Dedicated Campaign. |
| `is_new_structure` | STRING | Whether the campaign uses the new structure (same structure for campaign, ad groups and ads). |
| `is_search_campaign` | BOOLEAN | Whether the campaign is a Search Ads Campaign. |
| `is_smart_performance_campaign` | BOOLEAN | Whether the campaign is a legacy Smart+ Campaign. |
| `objective` | STRING | Campaign type: APP or LANDING_PAGE. |
| `objective_type` | STRING | Advertising objective. |
| `operation_status` | STRING | Operation status: ENABLE (ON) or DISABLE (OFF). |
| `optimization_goal` | STRING | Optimization goal. |
| `postback_window_mode` | STRING | SKAN 4.0 postback to secure (e.g. POSTBACK_WINDOW_MODE1 for the 0-2 day window). |
| `rf_campaign_type` | STRING | Reservation campaign type when objective_type is RF_REACH: STANDARD, PULSE or TOPVIEW. |
| `roas_bid` | FLOAT | ROAS goal for Value Optimization. |
| `rta_id` | STRING | Realtime API (RTA) strategy ID. |
| `secondary_status` | STRING | Campaign secondary status (delivery status). |

</details>

### Image History

Image assets information.

Table: `image_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `image_id` (key) | STRING | Image ID. |
| `advertiser_id` | STRING |  |
| `displayable` | BOOLEAN | Whether the image can be displayed on the platform. |
| `file_name` | STRING | Image name. |
| `format` | STRING | Image format. |
| `height` | INTEGER | Image height. |
| `image_url` | STRING | Image preview URL (valid for one hour). |
| `is_carousel_usable` | BOOLEAN | Whether the image source is valid for Carousel Ads. |
| `material_id` | STRING | Material ID. |
| `signature` | STRING | MD5 of the image. |
| `size` | INTEGER | Image size. |
| `width` | INTEGER | Image width. |

</details>

### Video History

Video creative asset metadata (format, dimensions, thumbnail) for videos used in TikTok ads.

Table: `video_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `video_id` (key) | STRING | Video ID. |
| `advertiser_id` | STRING |  |
| `file_name` | STRING | Video name. |
| `format` | STRING | Video format. |
| `height` | INTEGER | Video height. |
| `poster_url` | STRING |  |
| `width` | INTEGER | Video width. |

</details>

## Fact tables

### Ad Daily Report

Advertising report at ad level.

Table: `ad_daily_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_id` (key) | INTEGER | Ad ID. |
| `stat_time_day` | DATETIME | Reporting day of the statistics. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `app_event_add_to_cart` | INTEGER | Number of unique app add-to-cart actions attributed to the ad. |
| `average_video_play` | FLOAT | Average time the video was played per video view, including replays. |
| `average_video_play_per_user` | FLOAT | Average time the video was played per user, including replays. |
| `clicks` | INTEGER | Number of clicks from the ad to a specified destination. |
| `comments` | INTEGER | Number of comments on the ad during the ad impression (paid). |
| `complete_payment` | INTEGER | Number of website purchase actions attributed to the ad. |
| `complete_payment_rate` | FLOAT | Percentage of website purchase actions out of all clicks attributed to the ad. |
| `conversion` | INTEGER | Number of times the ad resulted in the selected optimization event. |
| `conversion_rate` | FLOAT | Percentage of conversions out of all destination clicks (TikTok moved this metric to an impression-based calculation from late October 2023). |
| `cost_per_1000_reached` | FLOAT | Average cost to reach 1,000 unique users. |
| `cost_per_complete_payment` | FLOAT | Average cost per website purchase action attributed to the ad. |
| `cost_per_conversion` | FLOAT | Average amount spent per conversion. |
| `cost_per_landing_page_view` | FLOAT | Average cost per landing page view event on the website. |
| `cost_per_purchase` | FLOAT | Average cost per unique app purchase action attributed to the ad. |
| `cost_per_web_event_add_to_cart` | FLOAT | Average cost per website add-to-cart action attributed to the ad. |
| `ctr` | FLOAT | Percentage of impressions that resulted in a destination click. |
| `follows` | INTEGER | Number of follows of the associated profile during the ad impression (paid). |
| `frequency` | FLOAT | Average number of times each user saw the ad over the period. |
| `impressions` | INTEGER | Number of times the ad was shown. |
| `landing_page_view_rate` | FLOAT | Percentage of click events that are landing page view events. |
| `likes` | INTEGER | Number of likes on the ad during the ad impression (paid). |
| `profile_visits` | INTEGER | Number of visits to the associated profile during the ad impression (paid). |
| `purchase` | INTEGER | Number of unique app purchase actions attributed to the ad. |
| `purchase_rate` | FLOAT | Percentage of app purchase actions out of all app installs attributed to the ad. |
| `reach` | INTEGER | Number of unique users who saw the ad at least once. |
| `real_time_conversion` | INTEGER | Number of conversions for the selected optimization event, counted by conversion time. |
| `real_time_conversion_rate` | FLOAT | Percentage of conversions by conversion time out of all destination clicks (TikTok moved this metric to an impression-based calculation from late October 2023). |
| `real_time_cost_per_conversion` | FLOAT | Average amount spent per conversion, counted by conversion time. |
| `shares` | INTEGER | Number of shares of the ad during the ad impression (paid). |
| `spend` | FLOAT | Total ad spend, in the account currency. |
| `total_active_pay_roas` | FLOAT | Return on ad spend from app purchase actions. |
| `total_landing_page_view` | INTEGER | Number of landing page view events from the ad. |
| `total_purchase_value` | FLOAT | Total value of app purchase actions attributed to the ad. |
| `value_per_complete_payment` | FLOAT | Average value per website purchase action attributed to the ad. |
| `value_per_total_purchase` | FLOAT | Average value per app purchase action attributed to the ad. |
| `video_views_p_25` | INTEGER | Number of times the video was played at least 25% of its length (replays excluded). |
| `video_views_p_50` | INTEGER | Number of times the video was played at least 50% of its length (replays excluded). |
| `video_views_p_75` | INTEGER | Number of times the video was played at least 75% of its length (replays excluded). |
| `video_views_p_100` | INTEGER | Number of times the video was played 100% of its length (replays excluded). |
| `video_watched_2_s` | INTEGER | Number of times the video was played for at least 2 seconds (replays excluded). |
| `video_watched_6_s` | INTEGER | Number of times the video was played for at least 6 seconds (replays excluded). |
| `web_event_add_to_cart` | INTEGER | Number of website add-to-cart actions attributed to the ad. |
| `web_event_add_to_cart_rate` | FLOAT | Percentage of website add-to-cart actions out of all clicks attributed to the ad. |

</details>

<!-- End of the pre-built reports -->
