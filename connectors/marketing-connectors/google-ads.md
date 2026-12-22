---
description: 'Follow our setup guide to connect Google Ads to QUANTI:'
---

# Google Ads

<a href="https://dbdiagram.io/e/67a6375d263d6cf9a069bf46/67a63980263d6cf9a069f135" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Prerequisites

Before connecting Google Ads to QUANTI, ensure you have:

* **Google Ads Account Access**: You need access to a [Google Ads](https://ads.google.com/) account with appropriate permissions
* **Customer ID**: Your Google Ads customer ID (found in the upper right corner of your Google Ads interface)
* **Admin or Standard Access**: Sufficient permissions to authorize third-party applications

### Find Your Customer ID

{% stepper %}
{% step %}
Log in to your [Google Ads account](https://ads.google.com/nav/login)
{% endstep %}

{% step %}
In the top right corner of your account, you'll see a 10-digit number (format: XXX-XXX-XXXX)
{% endstep %}

{% step %}
This is your Google Ads Customer ID - note it down for the setup process
{% endstep %}
{% endstepper %}

<figure><img src="../../.gitbook/assets/image (11).png" alt="Google Ads Customer ID location"><figcaption></figcaption></figure>

***

## Setup Instructions

{% stepper %}
{% step %}
#### Authorize Google Connection

* Click on **Connect to Google Ads**
* You will be redirected to Google's authorization page
* Log in with your Google account credentials
* Review and accept the requested permissions to allow QUANTI to access your Google Ads data
* Click **Allow** to grant access
{% endstep %}

{% step %}
#### Configure Connector

* **Connector Name**: Enter a unique name for this connector (e.g., "Google Ads - Brand Campaign")
* **Dataset ID**: Define the BigQuery dataset ID where data will be stored (will be created automatically if it doesn't exist)
* **Customer ID**: Enter your Google Ads Customer ID (10-digit number without hyphens)
{% endstep %}

{% step %}
#### Select Accounts

* Review the list of Google Ads accounts accessible with your credentials
* Select the account(s) you want to synchronize
* You can connect multiple accounts by creating separate connectors
* Click **Next**
{% endstep %}

{% step %}
#### Select Pre-built reports

* Review the available pre-built reports (see section below for details)
* All reports are selected by default - you can deselect any you don't need
* Recommended: Keep all reports enabled for comprehensive campaign analysis
* Click **Next**
{% endstep %}

{% step %}
#### Create reports

Select the pre-built reports you want to activate, and/or create your own custom reports. To help you configure custom reports, refer to the **Custom reports** chapter below.
{% endstep %}

{% step %}
#### Finish Setup

* Define a sync period and lookback window
* For the first sync, you have the following options:
  * Activate auto-sync for recurring syncs based on your sync settings by clicking the switch button
  * Launch a historical data recovery by choosing your desired dates in the historical data tab
  * Launch a manual sync immediately by clicking the **Sync now** button
* Wait for the sync to complete, then navigate to your data warehouse to verify that tables are populated
* Check the connector dashboard for sync status and any potential errors
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 24 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Account History

Account configuration and settings history with manager hierarchy. Track historical changes to Google Ads account configuration including currency, time zone, optimization score, and manager account relationships. Enables analysis of account setting evolution over time and audit trail for configuration changes.

Table: `account_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Google Ads customer account ID |
| `auto_tagging_enabled` | BOOLEAN | Whether auto-tagging is enabled for tracking URLs |
| `currency_code` | STRING | Currency code for the account in ISO 4217 format |
| `descriptive_name` | STRING | Descriptive name of the account |
| `final_url_suffix` | STRING | Final URL suffix applied to landing page URLs |
| `manager` | BOOLEAN | Whether this is a manager account |
| `optimization_score` | FLOAT | Optimization score of the account from 0 to 100 |
| `pay_per_conversion_eligibility_failure_reasons` | STRING | Reasons why the account is not eligible for pay-per-conversion bidding |
| `test_account` | BOOLEAN | Whether this is a test account |
| `time_zone` | STRING | Time zone of the account in IANA format |
| `tracking_url_template` | STRING | Tracking URL template for the account |

</details>

### Ad Change History

Ad-level change events from the Google Ads change history API. Records every modification made to ads including creative updates, status changes, policy review updates, and URL changes. Enables correlation between ad creative changes and performance metrics. Track all modifications applied to ads over time (creative content, status, URLs, policy status). Designed to be joined with ad_stats on ad_id and date to correlate ad-level changes with performance variations. The change_event API returns data for a rolling 30-day window only.

Table: `ad_change_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `change_date_time` (key) | STRING | Timestamp of the change event in ISO 8601 format (YYYY-MM-DD HH:MM:SS timezone). Use this field to correlate changes with performance data. |
| `customer_id` (key) | STRING | Google Ads customer account ID where the change occurred. |
| `campaign_id` (key) | STRING | Unique identifier of the parent campaign. |
| `campaign_name` | STRING | Name of the parent campaign |
| `ad_group_id` (key) | STRING | Unique identifier of the parent ad group. |
| `ad_group_name` | STRING | Name of the parent ad group |
| `ad_id` (key) | STRING | Unique identifier for the ad that was modified. Parsed from change_event.change_resource_name (segment after '~' in customers/{customer_id}/adGroupAds/{ad_group_id}~{ad_id}). Join with ad_stats.ad_id to correlate creative changes with performance. |
| `change_resource_type` | STRING | Type of resource that was changed (AD, AD_GROUP_AD, etc.) |
| `resource_change_operation` | STRING | Type of operation performed on the resource (CREATE, UPDATE, REMOVE) |
| `changed_fields` | STRING | Comma-separated list of fields that were modified (e.g. ad_group_ad.status, ad_group_ad.ad.responsive_search_ad.headlines, ad_group_ad.ad.final_urls) |
| `old_resource` | STRING | JSON snapshot of the ad state before the change. Parse to extract previous headlines, descriptions, URLs, or status. |
| `new_resource` | STRING | JSON snapshot of the ad state after the change. Parse to extract new headlines, descriptions, URLs, or status. |
| `client_type` | STRING | Interface or API used to make the change (GOOGLE_ADS_WEB_CLIENT, API, GOOGLE_ADS_AUTOMATED_RULE, GOOGLE_ADS_SCRIPTS, etc.) |
| `user_email` | STRING | Email address of the user who made the change. Empty for automated changes (scripts, rules). |

</details>

### Ad Group Change History

Ad group-level change events from the Google Ads change history API. Records every modification made to ad groups including bid changes, status updates, targeting modifications, and CPC bid adjustments. Enables correlation between ad group configuration changes and performance metrics. Track all modifications applied to ad groups over time (bids, status, targeting, CPC). Designed to be joined with ad_stats or keyword_stats on ad_group_id and date to correlate configuration changes with performance variations. The change_event API returns data for a rolling 30-day window only.

Table: `ad_group_change_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `change_date_time` (key) | STRING | Timestamp of the change event in ISO 8601 format (YYYY-MM-DD HH:MM:SS timezone). Use this field to correlate changes with performance data. |
| `customer_id` (key) | STRING | Google Ads customer account ID where the change occurred. |
| `campaign_id` (key) | STRING | Unique identifier of the parent campaign. Join with campaign_stats.campaign_id for campaign-level context. |
| `campaign_name` | STRING | Name of the parent campaign |
| `ad_group_id` (key) | STRING | Unique identifier for the ad group that was modified. Join with ad_stats.ad_group_id or keyword_stats.ad_group_id to correlate changes with performance. |
| `ad_group_name` | STRING | Name of the ad group that was modified |
| `change_resource_type` | STRING | Type of resource that was changed (AD_GROUP, AD_GROUP_BID_MODIFIER, AD_GROUP_CRITERION, etc.) |
| `resource_change_operation` | STRING | Type of operation performed on the resource (CREATE, UPDATE, REMOVE) |
| `changed_fields` | STRING | Comma-separated list of fields that were modified in this change event (e.g. ad_group.cpc_bid_micros, ad_group.status, ad_group.target_cpa_micros) |
| `old_resource` | STRING | JSON snapshot of the ad group state before the change. Parse to extract previous CPC bids, status, or targeting values. |
| `new_resource` | STRING | JSON snapshot of the ad group state after the change. Parse to extract new CPC bids, status, or targeting values. |
| `client_type` | STRING | Interface or API used to make the change (GOOGLE_ADS_WEB_CLIENT, API, GOOGLE_ADS_AUTOMATED_RULE, GOOGLE_ADS_SCRIPTS, etc.) |
| `user_email` | STRING | Email address of the user who made the change. Empty for automated changes (scripts, rules). |

</details>

### Ad Group History

Ad group configuration and settings history with targeting and optimization. Track historical changes to ad group configuration including status, rotation mode, targeting restrictions, and optimization settings. Enables analysis of ad group evolution over time and audit trail for configuration changes.

Table: `ad_group_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Unique identifier for the ad group |
| `campaign_id` | INTEGER | Unique identifier for the parent campaign |
| `campaign_name` | STRING | Name of the parent campaign |
| `name` | STRING | Name of the ad group |
| `status` | STRING | Status of the ad group (ENABLED, PAUSED, REMOVED) |
| `type` | STRING | Type of the ad group (SEARCH_STANDARD, DISPLAY_STANDARD, etc.) |
| `ad_rotation_mode` | STRING | Ad rotation mode for optimizing ad delivery |
| `base_ad_group_id` | STRING | ID of the base ad group for experiments |
| `display_custom_bid_dimension` | STRING | Custom bid dimension for display campaigns |
| `optimized_targeting_enabled` | BOOLEAN | Whether optimized targeting is enabled for the ad group |
| `targeting_setting_target_restrictions` | STRING | Targeting restrictions applied to the ad group |
| `final_url_suffix` | STRING | Final URL suffix applied to landing page URLs |
| `tracking_url_template` | STRING | Tracking URL template for the ad group |

</details>

### Ad History

Ad creative history with policy status and performance strength tracking. Track historical changes to ad creatives including status, policy approval, ad strength, URLs, and device preferences. Enables analysis of ad evolution, policy compliance monitoring, and creative performance optimization over time.

Table: `ad_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Unique identifier for the ad |
| `ad_group_id` | INTEGER | Unique identifier for the parent ad group |
| `name` | STRING | Name of the ad |
| `headline_1` | STRING | First headline of the responsive search ad, used as a readable label when name is empty |
| `type` | STRING | Type of the ad (TEXT_AD, RESPONSIVE_SEARCH_AD, etc.) |
| `status` | STRING | Status of the ad (ENABLED, PAUSED, REMOVED) |
| `policy_summary_approval_status` | STRING | Policy approval status (APPROVED, DISAPPROVED, etc.) |
| `policy_summary_review_status` | STRING | Policy review status (REVIEWED, UNDER_REVIEW, etc.) |
| `action_items` | STRING | Required actions to improve ad performance or compliance |
| `added_by_google_ads` | BOOLEAN | Whether the ad was automatically added by Google Ads |
| `system_managed_resource_source` | STRING | Source system for system-managed ads |
| `device_preference` | STRING | Device preference for ad serving (MOBILE, etc.) |
| `display_url` | STRING | Display URL shown in the ad |
| `final_urls` | STRING | Final landing page URLs |
| `final_mobile_urls` | STRING | Mobile-specific final landing page URLs |
| `final_app_urls` | STRING | App-specific final landing page URLs |
| `final_url_suffix` | STRING | Final URL suffix applied to landing page URLs |
| `tracking_url_template` | STRING | Tracking URL template for the ad |
| `url_collections` | STRING | Collections of URLs for dynamic ad features |

</details>

### Ad Label

Labels attached to ads, with their readable name. Expose the labels advertisers attach to their ads, with the label name resolved. Search ads have no name field in the Google Ads API, so labels are the supported way to identify them. Join on ad_id with ad_stats or ad_history to get a readable identifier per ad.

Table: `ad_label`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `customer_id` (key) | INTEGER | Unique identifier of the Google Ads account |
| `ad_group_id` (key) | INTEGER | Unique identifier of the parent ad group |
| `ad_id` (key) | INTEGER | Unique identifier of the ad the label is attached to |
| `label_id` (key) | INTEGER | Unique identifier of the label |
| `label_name` | STRING | Name of the label, used by advertisers to identify and group their ads |
| `label_status` | STRING | Status of the label (ENABLED, REMOVED, UNKNOWN) |
| `label_description` | STRING | Short description of the label |
| `label_background_color` | STRING | Background color of the label in HEX format |

</details>

### Campaign Change History

Campaign-level change events from the Google Ads change history API. Records every modification made to campaigns including budget changes, bidding strategy updates, target CPA/ROAS adjustments, status changes, and keyword modifications. Enables correlation between campaign configuration changes and performance metrics. Track all modifications applied to campaigns over time (budget, bidding strategy, target CPA/ROAS, status, keywords). Designed to be joined with campaign_stats on campaign_id and date to correlate configuration changes with performance variations. The change_event API returns data for a rolling 30-day window only.

Table: `campaign_change_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `change_date_time` (key) | STRING | Timestamp of the change event in ISO 8601 format (YYYY-MM-DD HH:MM:SS timezone). Use this field to correlate changes with performance data. |
| `customer_id` (key) | STRING | Google Ads customer account ID where the change occurred. |
| `campaign_id` (key) | STRING | Unique identifier for the campaign that was modified. Join with campaign_stats.campaign_id to correlate changes with performance. |
| `campaign_name` | STRING | Name of the campaign that was modified |
| `change_resource_type` | STRING | Type of resource that was changed (CAMPAIGN, AD_GROUP, AD, CRITERION, etc.) |
| `resource_change_operation` | STRING | Type of operation performed on the resource (CREATE, UPDATE, REMOVE) |
| `changed_fields` | STRING | Comma-separated list of fields that were modified in this change event (e.g. campaign.campaign_budget, campaign.target_cpa.target_cpa_micros) |
| `old_resource` | STRING | JSON snapshot of the resource state before the change. Parse this field to extract previous budget, bidding strategy or target values. |
| `new_resource` | STRING | JSON snapshot of the resource state after the change. Parse this field to extract new budget, bidding strategy or target values. |
| `client_type` | STRING | Interface or API used to make the change (GOOGLE_ADS_WEB_CLIENT, API, GOOGLE_ADS_AUTOMATED_RULE, GOOGLE_ADS_SCRIPTS, etc.) |
| `user_email` | STRING | Email address of the user who made the change. Empty for automated changes (scripts, rules). |

</details>

### Campaign History

Campaign configuration and settings history with optimization tracking. Track historical changes to campaign configuration including status, dates, budget settings, optimization scores, and channel types. Enables analysis of campaign evolution over time and audit trail for configuration changes.

Table: `campaign_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Unique identifier for the campaign |
| `customer_id` | INTEGER | Google Ads customer account ID |
| `name` | STRING | Name of the campaign |
| `status` | STRING | Status of the campaign (ENABLED, PAUSED, REMOVED) |
| `serving_status` | STRING | Serving status of the campaign |
| `ad_serving_optimization_status` | STRING | Ad serving optimization status for the campaign |
| `advertising_channel_type` | STRING | Primary advertising channel type (SEARCH, DISPLAY, VIDEO, etc.) |
| `advertising_channel_sub_type` | STRING | Subtype of the advertising channel (APP_CAMPAIGN, SMART_CAMPAIGN, etc.) |
| `start_date_time` | STRING | Start datetime of the campaign in YYYY-MM-DD HH:MM:SS format (renamed from start_date in API v23) |
| `end_date_time` | STRING | End datetime of the campaign in YYYY-MM-DD HH:MM:SS format (renamed from end_date in API v23) |
| `base_campaign_id` | STRING | ID of the base campaign for experiments |
| `experiment_type` | STRING | Type of experiment for this campaign |
| `optimization_score` | FLOAT | Optimization score of the campaign from 0 to 100 |
| `payment_mode` | STRING | Payment mode for the campaign |
| `final_url_suffix` | STRING | Final URL suffix applied to landing page URLs |
| `tracking_url_template` | STRING | Tracking URL template for the campaign |
| `frequency_caps` | STRING | Frequency cap settings for limiting ad impressions |
| `vanity_pharma_display_url_mode` | STRING | Display URL mode for pharmaceutical vanity URLs |
| `vanity_pharma_text` | STRING | Vanity pharma text for pharmaceutical campaigns |

</details>

### Criterion

Ad group targeting criteria. Ad group targeting criteria including keywords (with match types), audience segments (remarketing lists, custom audiences, user interests), demographic targeting (age, gender, income, parental status), placements (URLs, mobile apps, YouTube channels/videos). Includes bid modifiers, quality scores, policy approval status, and system serving status. Enables analysis of targeting strategy evolution, quality optimization, and policy compliance monitoring over time.

Table: `criterion`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | STRING | Unique identifier of the criterion within Google Ads |
| `ad_group_id` (key) | STRING | Foreign key to the ad group containing this criterion |
| `topic_constant_id` | STRING | Topic constant identifier for topic-based targeting |
| `user_interest_id` | STRING | User interest category identifier for interest-based targeting |
| `user_list_id` | STRING | User list identifier for remarketing list targeting |
| `age_range_type` | STRING | Age range targeting type (e.g., AGE_RANGE_18_24, AGE_RANGE_25_34) |
| `app_payment_model_type` | STRING | App payment model targeting type (e.g., PAID) |
| `approval_status` | STRING | Policy approval status of the criterion (e.g., APPROVED, DISAPPROVED, UNDER_REVIEW) |
| `bid_modifier` | FLOAT | Bid adjustment percentage for this criterion (e.g., 1.5 for +50% bid) |
| `cpc_bid_micros` | STRING | Cost-per-click bid amount in micros (1 million micros = 1 currency unit) |
| `cpm_bid_micros` | STRING | Cost-per-thousand-impressions bid amount in micros |
| `cpv_bid_micros` | STRING | Cost-per-view bid amount in micros for video campaigns |
| `custom_affinity_id` | STRING | Custom affinity audience identifier for targeting |
| `custom_audience_id` | STRING | Custom audience identifier for targeting |
| `custom_intent_id` | STRING | Custom intent audience identifier for targeting |
| `display_name` | STRING | Human-readable name of the criterion |
| `effective_cpc_bid_micros` | STRING | Effective CPC bid including bid modifiers and strategy adjustments |
| `effective_cpm_bid_micros` | STRING | Effective CPM bid including bid modifiers and strategy adjustments |
| `effective_cpv_bid_micros` | STRING | Effective CPV bid including bid modifiers and strategy adjustments |
| `final_mobile_urls` | STRING | Mobile-specific landing page URLs |
| `final_urls` | STRING | Landing page URLs for clicks on this criterion |
| `gender_type` | STRING | Gender targeting type (MALE, FEMALE, UNDETERMINED) |
| `income_range_type` | STRING | Income range targeting type (e.g., INCOME_RANGE_50_TO_60) |
| `keyword_match_type` | STRING | Keyword match type (EXACT, PHRASE, BROAD) |
| `keyword_text` | STRING | Keyword text for keyword targeting |
| `labels` | STRING | Labels attached to this criterion for organization |
| `mobile_app_category_id` | STRING | Mobile app category identifier for app targeting |
| `mobile_application_app_id` | STRING | Mobile app ID (bundle ID) for app placement targeting |
| `mobile_application_name` | STRING | Mobile app name for app placement targeting |
| `negative` | BOOLEAN | Whether this is a negative criterion (exclusion) |
| `parental_status_type` | STRING | Parental status targeting type (PARENT, NOT_A_PARENT) |
| `placement_url` | STRING | URL for managed placement targeting |
| `quality_info_creative_quality_score` | STRING | Creative quality component of Quality Score |
| `quality_info_post_click_quality_score` | STRING | Post-click experience component of Quality Score |
| `quality_info_quality_score` | INTEGER | Overall Quality Score (1-10 scale) |
| `quality_info_search_predicted_ctr` | STRING | Expected click-through rate component of Quality Score |
| `resource_name` | STRING | Resource name of the criterion |
| `status` | STRING | Criterion status (ENABLED, PAUSED, REMOVED) |
| `system_serving_status` | STRING | System-determined serving status indicating if criterion is eligible to serve |
| `top_of_page_cpc_micros` | STRING | Estimated CPC bid needed to reach top of page in micros |
| `tracking_url_template` | STRING | Tracking template for generating tracking URLs with ValueTrack parameters |
| `type` | STRING | Criterion type (KEYWORD, PLACEMENT, USER_LIST, AGE_RANGE, GENDER, etc.) |
| `url_custom_parameters` | STRING | Custom URL parameters for tracking in key-value format |
| `webpage_conditions` | STRING | Dynamic search ad webpage targeting conditions |
| `youtube_video_id` | STRING | YouTube video ID for video placement targeting |
| `youtube_channel_id` | STRING | YouTube channel ID for channel placement targeting |

</details>

### Shopping Product

Shopping product catalog with eligibility status and issues tracking. WARNING: Large dimension table - use date-filtered queries and avoid MERGE on full table. Track product catalog eligibility and status for Google Ads Shopping campaigns. Useful for identifying product issues and optimization opportunities.

Table: `shopping_product`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `customer_id` (key) | STRING | Google Ads customer account ID |
| `resource_name` (key) | STRING | Resource name of the shopping product |
| `item_id` | STRING | Product item ID from Merchant Center |
| `feed_label` | STRING | Feed label for multi-country feeds |
| `merchant_center_id` | STRING | Merchant Center account ID |
| `channel` | STRING | Product channel (ONLINE, LOCAL) |
| `language_code` | STRING | Language code of the product |
| `status` | STRING | Product status (ELIGIBLE, NOT_ELIGIBLE, etc.) |
| `title` | STRING | Product title |
| `brand` | STRING | Product brand |
| `category_level1` | STRING | Top-level product category (Google taxonomy) |
| `category_level2` | STRING | Second-level product category |
| `category_level3` | STRING | Third-level product category |
| `category_level4` | STRING | Fourth-level product category |
| `category_level5` | STRING | Fifth-level product category |
| `product_type_level1` | STRING | Product type level 1 (merchant-defined) |
| `product_type_level2` | STRING | Product type level 2 (merchant-defined) |
| `condition` | STRING | Product condition (NEW, REFURBISHED, USED) |
| `custom_attribute0` | STRING | Custom attribute 0 |
| `custom_attribute1` | STRING | Custom attribute 1 |
| `custom_attribute2` | STRING | Custom attribute 2 |
| `custom_attribute3` | STRING | Custom attribute 3 |
| `custom_attribute4` | STRING | Custom attribute 4 |

</details>

## Fact tables

### Ad Conversions

Ad-level conversion data (actions, purchases, leads, etc.) by day per connected advertising account. Analyze conversion results and return on investment (ROI) per ad using platform attribution (default 30-day post-click on Google Ads). For example, this table enables analysis of online conversion events reported by Google Ads Tags, as well as all offline conversion events uploaded via offline events.

Table: `ad_conv`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date for daily aggregated metrics |
| `customer_id` (key) | INTEGER | Google Ads customer account ID |
| `customer_descriptive_name` | STRING | Descriptive name of the customer account |
| `campaign_id` (key) | INTEGER | Unique identifier for the campaign |
| `campaign_name` | STRING | Name of the campaign |
| `ad_group_id` (key) | INTEGER | Unique identifier for the ad group |
| `ad_group_name` | STRING | Name of the ad group |
| `ad_id` (key) | INTEGER | Unique identifier for the ad |
| `ad_name` | STRING | Name of the ad |
| `conversion_action` (key) | STRING | Resource name of the conversion action |
| `conversion_action_category` | STRING | Category of the conversion action |
| `conversion_action_name` | STRING | Name of the conversion action |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `conversions` | FLOAT | Number of conversions attributed to the ad |
| `conversions_value` | FLOAT | Total value of conversions in the account currency |
| `all_conversions` | FLOAT | Total conversions including cross-device and other conversion types |
| `all_conversions_value` | FLOAT | Total value of all conversions |
| `view_through_conversions` | INTEGER | Conversions that occurred after viewing but not clicking the ad |

</details>

### Ad Stats

Ad-level advertising performance statistics (impressions, clicks, spend, reach, etc.). Analyze ad delivery results: impressions, clicks, reach, and campaign spend. Compare versus last year and over time.

Table: `ad_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date for daily aggregated metrics |
| `customer_id` (key) | INTEGER | Google Ads customer account ID |
| `customer_descriptive_name` | STRING | Descriptive name of the customer account |
| `campaign_id` (key) | INTEGER | Unique identifier for the campaign |
| `campaign_name` | STRING | Name of the campaign |
| `ad_group_id` (key) | INTEGER | Unique identifier for the ad group |
| `ad_group_name` | STRING | Name of the ad group |
| `ad_id` (key) | INTEGER | Unique identifier for the ad |
| `ad_name` | STRING | Name of the ad |
| `headline_1` | STRING | First headline of the responsive search ad, used as a readable label when ad name is empty |
| `device` (key) | STRING | Device type where the ad was shown |
| `ad_network_type` (key) | STRING | Network type where the ad was served |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of times the ad was shown |
| `clicks` | INTEGER | Number of clicks on the ad |
| `cost_micros` | INTEGER | Cost in micros (divide by 1,000,000 for currency) |
| `conversions` | FLOAT | Number of conversions attributed to the ad |
| `conversions_value` | FLOAT | Total value of conversions in the account currency |
| `interactions` | INTEGER | Number of interactions with the ad |
| `interaction_event_types` | STRING | Types of interactions that occurred |
| `view_through_conversions` | INTEGER | Conversions that occurred after viewing but not clicking the ad |
| `active_view_impressions` | INTEGER | Number of viewable impressions |
| `active_view_measurability` | FLOAT | Percentage of impressions that were measurable for viewability |
| `active_view_measurable_cost_micros` | INTEGER | Cost of measurable impressions in micros |
| `active_view_measurable_impressions` | INTEGER | Number of impressions that were measurable for viewability |
| `active_view_viewability` | FLOAT | Percentage of measurable impressions that were viewable |

</details>

### Age Range Stats

Demographic performance metrics by age range targeting. Analyze campaign performance by age demographics to optimize targeting and budget allocation across different age groups.

Table: `age_range_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date for daily aggregated metrics |
| `customer_id` (key) | STRING | Google Ads customer account ID |
| `campaign_id` (key) | STRING | Unique identifier for the campaign |
| `campaign_name` | STRING | Name of the campaign |
| `ad_group_id` (key) | STRING | Unique identifier for the ad group |
| `ad_group_name` | STRING | Name of the ad group |
| `age_range_type` (key) | STRING | Age range type (AGE_RANGE_18_24, AGE_RANGE_25_34, AGE_RANGE_35_44, AGE_RANGE_45_54, AGE_RANGE_55_64, AGE_RANGE_65_UP, AGE_RANGE_UNDETERMINED) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of times the ad was shown |
| `clicks` | INTEGER | Number of clicks on the ad |
| `cost_micros` | STRING | Cost in micros (divide by 1,000,000 for currency) |
| `conversions` | FLOAT | Number of conversions attributed to the ad |
| `conversions_value` | FLOAT | Total value of conversions in the account currency |

</details>

### Asset Group Product Group View

Performance Max asset group product targeting and performance. Analyze Performance Max campaign performance at the asset group product targeting level to optimize product listings and asset groups.

Table: `asset_group_product_group_view`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date for daily aggregated metrics |
| `customer_id` (key) | STRING | Google Ads customer account ID |
| `campaign_id` (key) | STRING | Unique identifier for the campaign |
| `campaign_name` | STRING | Name of the campaign |
| `asset_group_id` (key) | STRING | Unique identifier for the asset group |
| `asset_group_name` | STRING | Name of the asset group |
| `asset_group_listing_group_filter_id` (key) | STRING | Unique identifier for the listing group filter |
| `asset_group_listing_group_filter_type` | STRING | Listing group filter type (SUBDIVISION, UNIT_INCLUDED, UNIT_EXCLUDED) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of times the ad was shown |
| `clicks` | INTEGER | Number of clicks on the ad |
| `cost_micros` | STRING | Cost in micros (divide by 1,000,000 for currency) |
| `conversions` | FLOAT | Number of conversions attributed to the ad |
| `conversions_value` | FLOAT | Total value of conversions in the account currency |
| `all_conversions` | FLOAT | All conversions including cross-device |
| `all_conversions_value` | FLOAT | Value of all conversions including cross-device |

</details>

### Audience Stats

Audience performance metrics with demographic targeting and user list analysis. Track daily performance metrics for audience segments including remarketing lists, custom audiences, user interests, and combined audiences. Enables analysis of audience targeting effectiveness, user list performance, engagement rates, and video metrics for display and video campaigns.

Table: `audience_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date for daily aggregated metrics |
| `customer_id` (key) | STRING | Google Ads customer account ID |
| `campaign_id` (key) | STRING | Unique identifier for the campaign |
| `campaign_name` | STRING | Name of the campaign |
| `ad_group_id` (key) | STRING | Unique identifier for the ad group |
| `ad_group_name` | STRING | Name of the ad group |
| `criterion_id` (key) | STRING | Unique identifier for the audience criterion |
| `audience_display_name` | STRING | Display name of the audience |
| `audience_type` | STRING | Type of audience criterion (USER_LIST, USER_INTEREST, CUSTOM_AUDIENCE, COMBINED_AUDIENCE) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of impressions |
| `clicks` | INTEGER | Number of clicks |
| `cost_micros` | STRING | Cost in micros (divide by 1,000,000 to get currency amount) |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |
| `average_cpc_micros` | STRING | Average cost per click in micros |
| `average_cpm_micros` | STRING | Average cost per thousand impressions in micros |
| `conversions` | FLOAT | Number of conversions |
| `conversions_value` | FLOAT | Total value of conversions |
| `cost_per_conversion_micros` | STRING | Cost per conversion in micros |
| `conversions_from_interactions_rate` | FLOAT | Conversion rate from interactions (conversions / interactions) |
| `interactions` | INTEGER | Number of interactions |
| `interaction_rate` | FLOAT | Interaction rate |
| `engagements` | INTEGER | Number of engagements for video and display campaigns |
| `video_quartile_p25_rate` | FLOAT | Rate of viewers who watched 25% of the video |
| `video_quartile_p50_rate` | FLOAT | Rate of viewers who watched 50% of the video |
| `video_quartile_p75_rate` | FLOAT | Rate of viewers who watched 75% of the video |
| `video_quartile_p100_rate` | FLOAT | Rate of viewers who watched 100% of the video |

</details>

### Campaign Conversions

Campaign-level conversion data (actions, purchases, leads, etc.). Compare campaign results on specific conversion actions (purchases, lead generation, add to cart, etc.) using Google Ads platform attribution.

Table: `campaign_conv`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date for daily aggregated metrics |
| `customer_id` (key) | INTEGER | Google Ads customer account ID |
| `customer_descriptive_name` | STRING | Descriptive name of the customer account |
| `campaign_id` (key) | INTEGER | Unique identifier for the campaign |
| `campaign_name` | STRING | Name of the campaign |
| `conversion_action` (key) | STRING | Resource name of the conversion action |
| `conversion_action_category` | STRING | Category of the conversion action |
| `conversion_action_name` | STRING | Name of the conversion action |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `conversions` | FLOAT | Number of conversions attributed to the ad |
| `conversions_value` | FLOAT | Total value of conversions in the account currency |
| `all_conversions` | FLOAT | Total conversions including cross-device and other conversion types |
| `all_conversions_value` | FLOAT | Total value of all conversions |
| `view_through_conversions` | INTEGER | Conversions that occurred after viewing but not clicking the ad |

</details>

### Campaign Stats

Campaign-level performance statistics by day. Analyze campaign delivery results (impressions, clicks, reach, spend). Compare versus last year and over time.

Table: `campaign_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date for daily aggregated metrics |
| `customer_id` (key) | INTEGER | Google Ads customer account ID |
| `customer_descriptive_name` | STRING | Descriptive name of the customer account |
| `campaign_id` (key) | INTEGER | Unique identifier for the campaign |
| `campaign_name` | STRING | Name of the campaign |
| `device` (key) | STRING | Device type where the ad was shown |
| `ad_network_type` (key) | STRING | Network type where the ad was served |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of times the ad was shown |
| `clicks` | INTEGER | Number of clicks on the ad |
| `cost_micros` | INTEGER | Cost in micros (divide by 1,000,000 for currency) |
| `conversions` | FLOAT | Number of conversions attributed to the ad |
| `conversions_value` | FLOAT | Total value of conversions in the account currency |
| `interactions` | INTEGER | Number of interactions with the ad |
| `interaction_event_types` | STRING | Types of interactions that occurred |
| `view_through_conversions` | INTEGER | Conversions that occurred after viewing but not clicking the ad |
| `active_view_impressions` | INTEGER | Number of viewable impressions |
| `active_view_measurability` | FLOAT | Percentage of impressions that were measurable for viewability |
| `active_view_measurable_cost_micros` | INTEGER | Cost of measurable impressions in micros |
| `active_view_measurable_impressions` | INTEGER | Number of impressions that were measurable for viewability |
| `active_view_viewability` | FLOAT | Percentage of measurable impressions that were viewable |
| `search_impression_share` | FLOAT | Percentage of impressions received out of total eligible impressions on the Search Network |
| `search_budget_lost_impression_share` | FLOAT | Percentage of impressions lost due to insufficient budget on the Search Network |
| `search_rank_lost_impression_share` | FLOAT | Percentage of impressions lost due to low ad rank on the Search Network |

</details>

### Gender Stats

Demographic performance metrics by gender targeting. Analyze campaign performance by gender demographics to optimize targeting and budget allocation across different gender groups.

Table: `gender_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date for daily aggregated metrics |
| `customer_id` (key) | STRING | Google Ads customer account ID |
| `campaign_id` (key) | STRING | Unique identifier for the campaign |
| `campaign_name` | STRING | Name of the campaign |
| `ad_group_id` (key) | STRING | Unique identifier for the ad group |
| `ad_group_name` | STRING | Name of the ad group |
| `gender_type` (key) | STRING | Gender type (MALE, FEMALE, UNDETERMINED) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of times the ad was shown |
| `clicks` | INTEGER | Number of clicks on the ad |
| `cost_micros` | STRING | Cost in micros (divide by 1,000,000 for currency) |
| `conversions` | FLOAT | Number of conversions attributed to the ad |
| `conversions_value` | FLOAT | Total value of conversions in the account currency |

</details>

### Keyword Stats

Keyword performance metrics with Quality Score and search impression share analysis. Track daily performance metrics for search keywords including Quality Score components, bid amounts, position metrics, impression share, and conversion data. Enables optimization of keyword bidding strategy, quality improvement, and search visibility analysis.

Table: `keyword_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date for daily aggregated metrics |
| `customer_id` (key) | STRING | Google Ads customer account ID |
| `campaign_id` (key) | STRING | Unique identifier for the campaign |
| `campaign_name` | STRING | Name of the campaign |
| `ad_group_id` (key) | STRING | Unique identifier for the ad group |
| `ad_group_name` | STRING | Name of the ad group |
| `criterion_id` (key) | STRING | Unique identifier for the keyword criterion |
| `keyword_text` | STRING | Text of the keyword |
| `keyword_match_type` | STRING | Match type of the keyword (EXACT, PHRASE, BROAD) |
| `keyword_status` | STRING | Status of the keyword (ENABLED, PAUSED, REMOVED) |
| `quality_score` | INTEGER | Quality Score from 1 to 10 |
| `creative_quality_score` | STRING | Ad quality component (BELOW_AVERAGE, AVERAGE, ABOVE_AVERAGE) |
| `expected_ctr` | STRING | Expected click-through rate (BELOW_AVERAGE, AVERAGE, ABOVE_AVERAGE) |
| `post_click_quality_score` | STRING | Post-click quality component (BELOW_AVERAGE, AVERAGE, ABOVE_AVERAGE) |
| `cpc_bid_micros` | STRING | Maximum CPC bid amount in micros |
| `effective_cpc_bid_micros` | STRING | Effective CPC bid amount in micros after bid modifiers |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of impressions |
| `clicks` | INTEGER | Number of clicks |
| `cost_micros` | STRING | Cost in micros (divide by 1,000,000 to get currency amount) |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |
| `average_cpc_micros` | STRING | Average cost per click in micros |
| `average_cpm_micros` | STRING | Average cost per thousand impressions in micros |
| `conversions` | FLOAT | Number of conversions |
| `conversions_value` | FLOAT | Total value of conversions |
| `cost_per_conversion_micros` | STRING | Cost per conversion in micros |
| `conversions_from_interactions_rate` | FLOAT | Conversion rate from interactions (conversions / interactions) |
| `all_conversions` | FLOAT | All conversions including cross-device |
| `all_conversions_value` | FLOAT | Value of all conversions including cross-device |
| `search_impression_share` | FLOAT | Percentage of impressions received out of total eligible |
| `search_top_impression_share` | FLOAT | Percentage of impressions shown at top of search results |
| `search_absolute_top_impression_share` | FLOAT | Percentage of impressions shown in first position |
| `search_rank_lost_impression_share` | FLOAT | Percentage of impressions lost due to low ad rank |
| `top_impression_percentage` | FLOAT | Percentage of impressions at top of search results |
| `absolute_top_impression_percentage` | FLOAT | Percentage of impressions in first absolute position |
| `interactions` | INTEGER | Number of interactions |
| `interaction_rate` | FLOAT | Interaction rate |

</details>

### Landing Page View

Landing page performance metrics with page speed and mobile-friendliness analysis. Analyze landing page performance including speed scores and mobile-friendliness to optimize user experience and conversion rates.

Table: `landing_page_view`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date for daily aggregated metrics |
| `customer_id` (key) | STRING | Google Ads customer account ID |
| `campaign_id` (key) | STRING | Unique identifier for the campaign |
| `campaign_name` | STRING | Name of the campaign |
| `campaign_advertising_channel_type` | STRING | Campaign channel type (SEARCH, DISPLAY, SHOPPING, etc.) |
| `ad_group_id` (key) | STRING | Unique identifier for the ad group |
| `ad_group_name` | STRING | Name of the ad group |
| `unexpanded_final_url` (key) | STRING | Landing page URL without value track parameter expansion |
| `device` (key) | STRING | Device type where the ad was shown (MOBILE, DESKTOP, TABLET, UNKNOWN) |
| `ad_network_type` (key) | STRING | Network type where the ad was served (SEARCH, DISPLAY, etc.) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of times the ad was shown |
| `clicks` | INTEGER | Number of clicks on the ad |
| `cost_micros` | STRING | Cost in micros (divide by 1,000,000 for currency) |
| `conversions` | FLOAT | Number of conversions attributed to the ad |
| `conversions_value` | FLOAT | Total value of conversions in the account currency |
| `all_conversions` | FLOAT | All conversions including cross-device conversions |
| `all_conversions_value` | FLOAT | Value of all conversions including cross-device |
| `speed_score` | INTEGER | Mobile speed score from 1-100 based on page load time |
| `mobile_friendly_clicks_percentage` | FLOAT | Percentage of clicks on mobile-friendly landing pages |
| `valid_accelerated_mobile_pages_clicks_percentage` | FLOAT | Percentage of clicks on valid AMP (Accelerated Mobile Pages) |

</details>

### Product Group View

Product group targeting and performance for shopping campaigns. Analyze shopping campaign performance at the product group level to optimize product listing groups and bidding strategies.

Table: `product_group_view`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date for daily aggregated metrics |
| `customer_id` (key) | STRING | Google Ads customer account ID |
| `campaign_id` (key) | STRING | Unique identifier for the campaign |
| `campaign_name` | STRING | Name of the campaign |
| `ad_group_id` (key) | STRING | Unique identifier for the ad group |
| `ad_group_name` | STRING | Name of the ad group |
| `criterion_id` (key) | STRING | Product group criterion ID |
| `listing_group_type` | STRING | Listing group type (SUBDIVISION or UNIT) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of times the ad was shown |
| `clicks` | INTEGER | Number of clicks on the ad |
| `cost_micros` | STRING | Cost in micros (divide by 1,000,000 for currency) |
| `conversions` | FLOAT | Number of conversions attributed to the ad |
| `conversions_value` | FLOAT | Total value of conversions in the account currency |
| `all_conversions` | FLOAT | All conversions including cross-device |
| `all_conversions_value` | FLOAT | Value of all conversions including cross-device |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |
| `average_cpc` | STRING | Average cost per click in micros |

</details>

### Search Term Stats

Search term performance metrics. Track actual user search queries that triggered ads with match type and position metrics.

Table: `search_term_stats`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Date of the search term activity |
| `customer_id` (key) | STRING | Customer account ID |
| `campaign_id` (key) | STRING | Campaign ID |
| `ad_group_id` (key) | STRING | Ad group ID |
| `resource_name` (key) | STRING | Resource name of the search term view |
| `search_term` (key) | STRING | Actual user search query that triggered the ad |
| `search_term_match_type` | STRING | Match type of the keyword that was matched to the search term (BROAD, EXACT, PHRASE) |
| `status` | STRING | Status of the search term (ADDED, EXCLUDED, NONE) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of impressions |
| `clicks` | INTEGER | Number of clicks |
| `cost_micros` | STRING | Cost in micros (1 million micros = 1 currency unit) |
| `conversions` | FLOAT | Number of conversions |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |
| `average_cpc` | STRING | Average cost per click in micros |
| `conversions_from_interactions_rate` | FLOAT | Conversion rate from ad interactions (conversions / interactions) |
| `conversions_from_interactions_value_per_interaction` | FLOAT | Average conversion value per interaction |
| `absolute_top_impression_percentage` | FLOAT | Percentage of impressions shown in the absolute top location |
| `top_impression_percentage` | FLOAT | Percentage of impressions shown anywhere above organic search results |
| `view_through_conversions` | INTEGER | View-through conversions (impressions that later converted without click) |

</details>

### Shopping Performance View

Daily Google Ads performance by campaign, ad group, product (item_id) and device. Only campaigns serving Merchant Center products through ad groups are included (e.g. Shopping, Demand Gen). Performance Max campaigns are excluded by nature (no ad groups): use the campaign-level shopping performance prebuild for total product-level spend including PMax. Campaigns without Merchant Center products (Search, standard Display) never appear in this view. Analyze shopping campaign performance at product level to optimize product listings, bids, and inventory allocation.

Table: `shopping_performance_view`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date for daily aggregated metrics |
| `customer_id` (key) | STRING | Google Ads customer account ID |
| `campaign_id` (key) | STRING | Unique identifier for the campaign |
| `campaign_name` | STRING | Name of the campaign |
| `ad_group_id` (key) | STRING | Unique identifier for the ad group |
| `ad_group_name` | STRING | Name of the ad group |
| `product_item_id` (key) | STRING | Product item ID from Merchant Center |
| `product_title` (key) | STRING | Product title from Merchant Center |
| `product_brand` | STRING | Product brand from Merchant Center |
| `product_category_level1` | STRING | Product category level 1 (top-level) |
| `product_category_level2` | STRING | Product category level 2 |
| `product_category_level3` | STRING | Product category level 3 |
| `product_type_l1` | STRING | Product type level 1 (merchant-defined) |
| `product_type_l2` | STRING | Product type level 2 (merchant-defined) |
| `product_channel` (key) | STRING | Product channel (ONLINE, LOCAL) |
| `product_condition` (key) | STRING | Product condition (NEW, REFURBISHED, USED) |
| `device` (key) | STRING | Device type where the ad was shown |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of times the ad was shown |
| `clicks` | INTEGER | Number of clicks on the ad |
| `cost_micros` | STRING | Cost in micros (divide by 1,000,000 for currency) |
| `conversions` | FLOAT | Number of conversions attributed to the ad |
| `conversions_value` | FLOAT | Total value of conversions in the account currency |
| `all_conversions` | FLOAT | All conversions including cross-device |
| `all_conversions_value` | FLOAT | Value of all conversions including cross-device |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |
| `average_cpc` | STRING | Average cost per click in micros |

</details>

### Shopping Performance View by Campaign

Daily Google Ads performance by campaign and product (item_id), covering all campaign types including Performance Max (no ad group level). Use this table alone for product-level spend analysis. Do NOT sum it with shopping_performance_view: Shopping and Demand Gen rows exist in both tables and would be double counted. To get ad group detail plus PMax, UNION ALL shopping_performance_view with the rows of this table where campaign_advertising_channel_type = 'PERFORMANCE_MAX'. Analyze product-level spend, conversions and revenue across Shopping, Performance Max and Demand Gen campaigns, to join with e-commerce sales and margin by item_id.

Table: `shopping_performance_view_campaign`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date for daily aggregated metrics |
| `customer_id` (key) | STRING | Google Ads customer account ID |
| `campaign_id` (key) | STRING | Unique identifier for the campaign |
| `campaign_name` | STRING | Name of the campaign |
| `campaign_advertising_channel_type` | STRING | Campaign type (SHOPPING, PERFORMANCE_MAX, DEMAND_GEN...) |
| `product_item_id` (key) | STRING | Product item ID from Merchant Center |
| `product_title` (key) | STRING | Product title from Merchant Center |
| `product_brand` | STRING | Product brand from Merchant Center |
| `product_category_level1` | STRING | Product category level 1 (top-level) |
| `product_category_level2` | STRING | Product category level 2 |
| `product_category_level3` | STRING | Product category level 3 |
| `product_type_l1` (key) | STRING | Product type level 1 (merchant-defined) |
| `product_type_l2` (key) | STRING | Product type level 2 (merchant-defined) |
| `product_custom_attribute0` (key) | STRING | Custom attribute 0 of the product (Merchant Center custom_label_0) |
| `product_custom_attribute1` (key) | STRING | Custom attribute 1 of the product (Merchant Center custom_label_1) |
| `product_custom_attribute2` (key) | STRING | Custom attribute 2 of the product (Merchant Center custom_label_2) |
| `product_custom_attribute3` (key) | STRING | Custom attribute 3 of the product (Merchant Center custom_label_3) |
| `product_custom_attribute4` (key) | STRING | Custom attribute 4 of the product (Merchant Center custom_label_4) |
| `product_channel` (key) | STRING | Product channel (ONLINE, LOCAL) |
| `product_condition` (key) | STRING | Product condition (NEW, REFURBISHED, USED) |
| `device` (key) | STRING | Device type where the ad was shown |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Number of times the ad was shown |
| `clicks` | INTEGER | Number of clicks on the ad |
| `cost_micros` | INTEGER | Cost in micros (divide by 1,000,000 for currency) |
| `conversions` | FLOAT | Number of conversions attributed to the ad |
| `conversions_value` | FLOAT | Total value of conversions in the account currency |
| `all_conversions` | FLOAT | All conversions including cross-device |
| `all_conversions_value` | FLOAT | Value of all conversions including cross-device |
| `ctr` | FLOAT | Click-through rate (clicks / impressions) |
| `average_cpc` | FLOAT | Average cost per click in micros |

</details>

<!-- End of the pre-built reports -->

## Data Model

The diagram below shows the 24 prebuilt tables and how they join. Dimension tables (account, campaign, ad group, ad, label, criterion, product, change history) are linked to metric tables through `customer_id`, `campaign_id`, `ad_group_id`, `ad_id`, `criterion_id` and `product_item_id`. Technical columns (`_quanti_*`) are not shown.

```mermaid
erDiagram
    account_history {
        INTEGER id PK
        BOOLEAN auto_tagging_enabled
        STRING currency_code
        STRING descriptive_name
        STRING final_url_suffix
        BOOLEAN manager
        FLOAT optimization_score
        STRING pay_per_conversion_eligibility_failure_reasons
        BOOLEAN test_account
        STRING time_zone
        STRING tracking_url_template
    }
    campaign_history {
        INTEGER id PK
        INTEGER customer_id FK
        STRING name
        STRING status
        STRING serving_status
        STRING ad_serving_optimization_status
        STRING advertising_channel_type
        STRING advertising_channel_sub_type
        STRING start_date_time
        STRING end_date_time
        STRING base_campaign_id
        STRING experiment_type
        FLOAT optimization_score
        STRING payment_mode
        STRING final_url_suffix
        STRING tracking_url_template
        STRING frequency_caps
        STRING vanity_pharma_display_url_mode
        STRING vanity_pharma_text
    }
    ad_group_history {
        INTEGER id PK
        INTEGER campaign_id FK
        STRING campaign_name
        STRING name
        STRING status
        STRING type
        STRING ad_rotation_mode
        STRING base_ad_group_id
        STRING display_custom_bid_dimension
        BOOLEAN optimized_targeting_enabled
        STRING targeting_setting_target_restrictions
        STRING final_url_suffix
        STRING tracking_url_template
    }
    ad_history {
        INTEGER id PK
        INTEGER ad_group_id FK
        STRING name
        STRING headline_1
        STRING type
        STRING status
        STRING policy_summary_approval_status
        STRING policy_summary_review_status
        STRING action_items
        BOOLEAN added_by_google_ads
        STRING system_managed_resource_source
        STRING device_preference
        STRING display_url
        STRING final_urls
        STRING final_mobile_urls
        STRING final_app_urls
        STRING final_url_suffix
        STRING tracking_url_template
        STRING url_collections
    }
    ad_label {
        INTEGER customer_id PK, FK
        INTEGER ad_group_id PK, FK
        INTEGER ad_id PK, FK
        INTEGER label_id PK
        STRING label_name
        STRING label_status
        STRING label_description
        STRING label_background_color
    }
    criterion {
        STRING id PK
        STRING ad_group_id PK, FK
        STRING topic_constant_id
        STRING user_interest_id
        STRING user_list_id
        STRING age_range_type
        STRING app_payment_model_type
        STRING approval_status
        FLOAT bid_modifier
        STRING cpc_bid_micros
        STRING cpm_bid_micros
        STRING cpv_bid_micros
        STRING custom_affinity_id
        STRING custom_audience_id
        STRING custom_intent_id
        STRING display_name
        STRING effective_cpc_bid_micros
        STRING effective_cpm_bid_micros
        STRING effective_cpv_bid_micros
        STRING final_mobile_urls
        STRING final_urls
        STRING gender_type
        STRING income_range_type
        STRING keyword_match_type
        STRING keyword_text
        STRING labels
        STRING mobile_app_category_id
        STRING mobile_application_app_id
        STRING mobile_application_name
        BOOLEAN negative
        STRING parental_status_type
        STRING placement_url
        STRING quality_info_creative_quality_score
        STRING quality_info_post_click_quality_score
        INTEGER quality_info_quality_score
        STRING quality_info_search_predicted_ctr
        STRING resource_name
        STRING status
        STRING system_serving_status
        STRING top_of_page_cpc_micros
        STRING tracking_url_template
        STRING type
        STRING url_custom_parameters
        STRING webpage_conditions
        STRING youtube_video_id
        STRING youtube_channel_id
    }
    shopping_product {
        STRING customer_id PK, FK
        STRING resource_name PK
        STRING item_id
        STRING feed_label
        STRING merchant_center_id
        STRING channel
        STRING language_code
        STRING status
        STRING title
        STRING brand
        STRING category_level1
        STRING category_level2
        STRING category_level3
        STRING category_level4
        STRING category_level5
        STRING product_type_level1
        STRING product_type_level2
        STRING condition
        STRING custom_attribute0
        STRING custom_attribute1
        STRING custom_attribute2
        STRING custom_attribute3
        STRING custom_attribute4
    }
    campaign_change_history {
        STRING change_date_time PK
        STRING customer_id PK, FK
        STRING campaign_id PK, FK
        STRING campaign_name
        STRING change_resource_type
        STRING resource_change_operation
        STRING changed_fields
        STRING old_resource
        STRING new_resource
        STRING client_type
        STRING user_email
    }
    ad_group_change_history {
        STRING change_date_time PK
        STRING customer_id PK, FK
        STRING campaign_id PK, FK
        STRING campaign_name
        STRING ad_group_id PK, FK
        STRING ad_group_name
        STRING change_resource_type
        STRING resource_change_operation
        STRING changed_fields
        STRING old_resource
        STRING new_resource
        STRING client_type
        STRING user_email
    }
    ad_change_history {
        STRING change_date_time PK
        STRING customer_id PK, FK
        STRING campaign_id PK, FK
        STRING campaign_name
        STRING ad_group_id PK, FK
        STRING ad_group_name
        STRING ad_id PK, FK
        STRING change_resource_type
        STRING resource_change_operation
        STRING changed_fields
        STRING old_resource
        STRING new_resource
        STRING client_type
        STRING user_email
    }
    ad_stats {
        DATE date PK
        INTEGER customer_id PK, FK
        STRING customer_descriptive_name
        INTEGER campaign_id PK, FK
        STRING campaign_name
        INTEGER ad_group_id PK, FK
        STRING ad_group_name
        INTEGER ad_id PK, FK
        STRING ad_name
        STRING headline_1
        STRING device PK
        STRING ad_network_type PK
        INTEGER impressions
        INTEGER clicks
        INTEGER cost_micros
        FLOAT conversions
        FLOAT conversions_value
        INTEGER interactions
        STRING interaction_event_types
        INTEGER view_through_conversions
        INTEGER active_view_impressions
        FLOAT active_view_measurability
        INTEGER active_view_measurable_cost_micros
        INTEGER active_view_measurable_impressions
        FLOAT active_view_viewability
    }
    ad_conv {
        DATE date PK
        INTEGER customer_id PK, FK
        STRING customer_descriptive_name
        INTEGER campaign_id PK, FK
        STRING campaign_name
        INTEGER ad_group_id PK, FK
        STRING ad_group_name
        INTEGER ad_id PK, FK
        STRING ad_name
        STRING conversion_action PK
        STRING conversion_action_category
        STRING conversion_action_name
        FLOAT conversions
        FLOAT conversions_value
        FLOAT all_conversions
        FLOAT all_conversions_value
        INTEGER view_through_conversions
    }
    campaign_stats {
        DATE date PK
        INTEGER customer_id PK, FK
        STRING customer_descriptive_name
        INTEGER campaign_id PK, FK
        STRING campaign_name
        STRING device PK
        STRING ad_network_type PK
        INTEGER impressions
        INTEGER clicks
        INTEGER cost_micros
        FLOAT conversions
        FLOAT conversions_value
        INTEGER interactions
        STRING interaction_event_types
        INTEGER view_through_conversions
        INTEGER active_view_impressions
        FLOAT active_view_measurability
        INTEGER active_view_measurable_cost_micros
        INTEGER active_view_measurable_impressions
        FLOAT active_view_viewability
        FLOAT search_impression_share
        FLOAT search_budget_lost_impression_share
        FLOAT search_rank_lost_impression_share
    }
    campaign_conv {
        DATE date PK
        INTEGER customer_id PK, FK
        STRING customer_descriptive_name
        INTEGER campaign_id PK, FK
        STRING campaign_name
        STRING conversion_action PK
        STRING conversion_action_category
        STRING conversion_action_name
        FLOAT conversions
        FLOAT conversions_value
        FLOAT all_conversions
        FLOAT all_conversions_value
        INTEGER view_through_conversions
    }
    search_term_stats {
        DATE date PK
        STRING customer_id PK, FK
        STRING campaign_id PK, FK
        STRING ad_group_id PK, FK
        STRING resource_name PK
        STRING search_term PK
        STRING search_term_match_type
        STRING status
        INTEGER impressions
        INTEGER clicks
        STRING cost_micros
        FLOAT conversions
        FLOAT ctr
        STRING average_cpc
        FLOAT conversions_from_interactions_rate
        FLOAT conversions_from_interactions_value_per_interaction
        FLOAT absolute_top_impression_percentage
        FLOAT top_impression_percentage
        INTEGER view_through_conversions
    }
    audience_stats {
        DATE date PK
        STRING customer_id PK, FK
        STRING campaign_id PK, FK
        STRING campaign_name
        STRING ad_group_id PK, FK
        STRING ad_group_name
        STRING criterion_id PK, FK
        STRING audience_display_name
        STRING audience_type
        INTEGER impressions
        INTEGER clicks
        STRING cost_micros
        FLOAT ctr
        STRING average_cpc_micros
        STRING average_cpm_micros
        FLOAT conversions
        FLOAT conversions_value
        STRING cost_per_conversion_micros
        FLOAT conversions_from_interactions_rate
        INTEGER interactions
        FLOAT interaction_rate
        INTEGER engagements
        FLOAT video_quartile_p25_rate
        FLOAT video_quartile_p50_rate
        FLOAT video_quartile_p75_rate
        FLOAT video_quartile_p100_rate
    }
    keyword_stats {
        DATE date PK
        STRING customer_id PK, FK
        STRING campaign_id PK, FK
        STRING campaign_name
        STRING ad_group_id PK, FK
        STRING ad_group_name
        STRING criterion_id PK, FK
        STRING keyword_text
        STRING keyword_match_type
        STRING keyword_status
        INTEGER quality_score
        STRING creative_quality_score
        STRING expected_ctr
        STRING post_click_quality_score
        STRING cpc_bid_micros
        STRING effective_cpc_bid_micros
        INTEGER impressions
        INTEGER clicks
        STRING cost_micros
        FLOAT ctr
        STRING average_cpc_micros
        STRING average_cpm_micros
        FLOAT conversions
        FLOAT conversions_value
        STRING cost_per_conversion_micros
        FLOAT conversions_from_interactions_rate
        FLOAT all_conversions
        FLOAT all_conversions_value
        FLOAT search_impression_share
        FLOAT search_top_impression_share
        FLOAT search_absolute_top_impression_share
        FLOAT search_rank_lost_impression_share
        FLOAT top_impression_percentage
        FLOAT absolute_top_impression_percentage
        INTEGER interactions
        FLOAT interaction_rate
    }
    age_range_stats {
        DATE date PK
        STRING customer_id PK, FK
        STRING campaign_id PK, FK
        STRING campaign_name
        STRING ad_group_id PK, FK
        STRING ad_group_name
        STRING age_range_type PK
        INTEGER impressions
        INTEGER clicks
        STRING cost_micros
        FLOAT conversions
        FLOAT conversions_value
    }
    gender_stats {
        DATE date PK
        STRING customer_id PK, FK
        STRING campaign_id PK, FK
        STRING campaign_name
        STRING ad_group_id PK, FK
        STRING ad_group_name
        STRING gender_type PK
        INTEGER impressions
        INTEGER clicks
        STRING cost_micros
        FLOAT conversions
        FLOAT conversions_value
    }
    landing_page_view {
        DATE date PK
        STRING customer_id PK, FK
        STRING campaign_id PK, FK
        STRING campaign_name
        STRING campaign_advertising_channel_type
        STRING ad_group_id PK, FK
        STRING ad_group_name
        STRING unexpanded_final_url PK
        STRING device PK
        STRING ad_network_type PK
        INTEGER impressions
        INTEGER clicks
        STRING cost_micros
        FLOAT conversions
        FLOAT conversions_value
        FLOAT all_conversions
        FLOAT all_conversions_value
        INTEGER speed_score
        FLOAT mobile_friendly_clicks_percentage
        FLOAT valid_accelerated_mobile_pages_clicks_percentage
    }
    product_group_view {
        DATE date PK
        STRING customer_id PK, FK
        STRING campaign_id PK, FK
        STRING campaign_name
        STRING ad_group_id PK, FK
        STRING ad_group_name
        STRING criterion_id PK, FK
        STRING listing_group_type
        INTEGER impressions
        INTEGER clicks
        STRING cost_micros
        FLOAT conversions
        FLOAT conversions_value
        FLOAT all_conversions
        FLOAT all_conversions_value
        FLOAT ctr
        STRING average_cpc
    }
    asset_group_product_group_view {
        DATE date PK
        STRING customer_id PK, FK
        STRING campaign_id PK, FK
        STRING campaign_name
        STRING asset_group_id PK
        STRING asset_group_name
        STRING asset_group_listing_group_filter_id PK
        STRING asset_group_listing_group_filter_type
        INTEGER impressions
        INTEGER clicks
        STRING cost_micros
        FLOAT conversions
        FLOAT conversions_value
        FLOAT all_conversions
        FLOAT all_conversions_value
    }
    shopping_performance_view {
        DATE date PK
        STRING customer_id PK, FK
        STRING campaign_id PK, FK
        STRING campaign_name
        STRING ad_group_id PK, FK
        STRING ad_group_name
        STRING product_item_id PK, FK
        STRING product_title PK
        STRING product_brand
        STRING product_category_level1
        STRING product_category_level2
        STRING product_category_level3
        STRING product_type_l1
        STRING product_type_l2
        STRING product_channel PK
        STRING product_condition PK
        STRING device PK
        INTEGER impressions
        INTEGER clicks
        STRING cost_micros
        FLOAT conversions
        FLOAT conversions_value
        FLOAT all_conversions
        FLOAT all_conversions_value
        FLOAT ctr
        STRING average_cpc
    }
    shopping_performance_view_campaign {
        DATE date PK
        STRING customer_id PK, FK
        STRING campaign_id PK, FK
        STRING campaign_name
        STRING campaign_advertising_channel_type
        STRING product_item_id PK, FK
        STRING product_title PK
        STRING product_brand
        STRING product_category_level1
        STRING product_category_level2
        STRING product_category_level3
        STRING product_type_l1 PK
        STRING product_type_l2 PK
        STRING product_custom_attribute0 PK
        STRING product_custom_attribute1 PK
        STRING product_custom_attribute2 PK
        STRING product_custom_attribute3 PK
        STRING product_custom_attribute4 PK
        STRING product_channel PK
        STRING product_condition PK
        STRING device PK
        INTEGER impressions
        INTEGER clicks
        INTEGER cost_micros
        FLOAT conversions
        FLOAT conversions_value
        FLOAT all_conversions
        FLOAT all_conversions_value
        FLOAT ctr
        FLOAT average_cpc
    }
    account_history ||--o{ campaign_history : "customer_id"
    campaign_history ||--o{ ad_group_history : "campaign_id"
    ad_group_history ||--o{ ad_history : "ad_group_id"
    account_history ||--o{ ad_label : "customer_id"
    ad_group_history ||--o{ ad_label : "ad_group_id"
    ad_history ||--o{ ad_label : "ad_id"
    ad_group_history ||--o{ criterion : "ad_group_id"
    account_history ||--o{ shopping_product : "customer_id"
    account_history ||--o{ campaign_change_history : "customer_id"
    campaign_history ||--o{ campaign_change_history : "campaign_id"
    account_history ||--o{ ad_group_change_history : "customer_id"
    campaign_history ||--o{ ad_group_change_history : "campaign_id"
    ad_group_history ||--o{ ad_group_change_history : "ad_group_id"
    account_history ||--o{ ad_change_history : "customer_id"
    campaign_history ||--o{ ad_change_history : "campaign_id"
    ad_group_history ||--o{ ad_change_history : "ad_group_id"
    ad_history ||--o{ ad_change_history : "ad_id"
    account_history ||--o{ ad_stats : "customer_id"
    campaign_history ||--o{ ad_stats : "campaign_id"
    ad_group_history ||--o{ ad_stats : "ad_group_id"
    ad_history ||--o{ ad_stats : "ad_id"
    account_history ||--o{ ad_conv : "customer_id"
    campaign_history ||--o{ ad_conv : "campaign_id"
    ad_group_history ||--o{ ad_conv : "ad_group_id"
    ad_history ||--o{ ad_conv : "ad_id"
    account_history ||--o{ campaign_stats : "customer_id"
    campaign_history ||--o{ campaign_stats : "campaign_id"
    account_history ||--o{ campaign_conv : "customer_id"
    campaign_history ||--o{ campaign_conv : "campaign_id"
    account_history ||--o{ search_term_stats : "customer_id"
    campaign_history ||--o{ search_term_stats : "campaign_id"
    ad_group_history ||--o{ search_term_stats : "ad_group_id"
    account_history ||--o{ audience_stats : "customer_id"
    campaign_history ||--o{ audience_stats : "campaign_id"
    ad_group_history ||--o{ audience_stats : "ad_group_id"
    criterion ||--o{ audience_stats : "criterion_id"
    account_history ||--o{ keyword_stats : "customer_id"
    campaign_history ||--o{ keyword_stats : "campaign_id"
    ad_group_history ||--o{ keyword_stats : "ad_group_id"
    criterion ||--o{ keyword_stats : "criterion_id"
    account_history ||--o{ age_range_stats : "customer_id"
    campaign_history ||--o{ age_range_stats : "campaign_id"
    ad_group_history ||--o{ age_range_stats : "ad_group_id"
    account_history ||--o{ gender_stats : "customer_id"
    campaign_history ||--o{ gender_stats : "campaign_id"
    ad_group_history ||--o{ gender_stats : "ad_group_id"
    account_history ||--o{ landing_page_view : "customer_id"
    campaign_history ||--o{ landing_page_view : "campaign_id"
    ad_group_history ||--o{ landing_page_view : "ad_group_id"
    account_history ||--o{ product_group_view : "customer_id"
    campaign_history ||--o{ product_group_view : "campaign_id"
    ad_group_history ||--o{ product_group_view : "ad_group_id"
    criterion ||--o{ product_group_view : "criterion_id"
    account_history ||--o{ asset_group_product_group_view : "customer_id"
    campaign_history ||--o{ asset_group_product_group_view : "campaign_id"
    account_history ||--o{ shopping_performance_view : "customer_id"
    campaign_history ||--o{ shopping_performance_view : "campaign_id"
    ad_group_history ||--o{ shopping_performance_view : "ad_group_id"
    shopping_product ||--o{ shopping_performance_view : "product_item_id"
    account_history ||--o{ shopping_performance_view_campaign : "customer_id"
    campaign_history ||--o{ shopping_performance_view_campaign : "campaign_id"
    shopping_product ||--o{ shopping_performance_view_campaign : "product_item_id"
```

<a href="https://dbdiagram.io/e/67a6375d263d6cf9a069bf46/67a63980263d6cf9a069f135" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Custom reports

{% stepper %}
{% step %}
#### Retrieve your field names from the Google Ads Query Language Explorer

The easiest way to identify the field names and report types expected by the Google Ads API is to use the **[Google Ads Query Builder](https://developers.google.com/google-ads/api/docs/developer-toolkit/gaa-query-builder)**.

This tool is the official Google reference for building API queries. It lets you:

* Browse all available **report types** (called _resources_ in the Google Ads API), such as `campaign`, `ad_group`, `search_term_view`, `keyword_view`, `shopping_performance_view`, etc.
* Explore the **fields**, **metrics**, and **segments** available for each resource, along with their exact API names
* Check **field compatibility** — the explorer highlights which fields can be combined in the same query
* Generate a complete **GAQL query** that you can use as a reference to fill in your QUANTI JSON configuration

**How to use it:**

1. Go to [developers.google.com/google-ads/api/docs/developer-toolkit/gaa-query-builder](https://developers.google.com/google-ads/api/docs/developer-toolkit/gaa-query-builder)
2. Select a **resource** from the left panel (e.g., `campaign` for campaign-level data, `ad_group_ad` for ad-level data)
3. Browse the available fields and tick those you want to retrieve — the explorer will warn you if two fields are incompatible
4. Note down:
   * The **resource name** → this will populate the `report` field in your JSON
   * The **selected field names** (in `resource.field_name` format) → these will populate the `fields` value in your JSON
   * Any **filter or sort** conditions you wish to apply

{% hint style="info" %}
Field names follow the `resource.attribute` format. For example, for the `campaign` resource: `campaign.name`, `campaign.status`, `metrics.impressions`, `metrics.clicks`, `metrics.cost_micros`, `segments.date`.
{% endhint %}
{% endstep %}

{% step %}
#### Configure the custom report query

In QUANTI, at the **Create reports** step, click **Add custom report**. A pop-in opens with two steps: **Query** and **Schema**.

In the **Query** step:

* Give your report a name in the **Query name** field — this name will become the table name in your data warehouse

{% hint style="danger" %}
The name chosen for your custom report is the one that names your table in the data warehouse.
{% endhint %}

* Fill in the **Query configuration (JSON)** with the following structure:

```json
{
  "report": "",
  "fields": "",
  "filters": [],
  "sorts": []
}
```

* **`report`** _(required)_: The Google Ads API resource name as identified in the GAQL explorer (e.g., `"campaign"`, `"ad_group_ad"`, `"search_term_view"`).
* **`fields`** _(required)_: A comma-separated string of field names copied from the GAQL explorer.\
  Example: `"fields": "campaign.id, campaign.name, metrics.impressions, metrics.clicks, metrics.cost_micros, segments.date"`
* **`filters`** _(optional)_: An array of filter conditions to restrict the data returned. Each filter is an object with `field`, `operator`, and `value`.\
  Example: `"filters": [{"field": "campaign.status", "operator": "EQUALS", "value": "ENABLED"}]`\
  Can be left as an empty array `[]` if no filter is needed.
* **`sorts`** _(optional)_: An array of sort conditions. Each sort is an object with `field` and `order` (`ASC` or `DESC`).\
  Example: `"sorts": [{"field": "metrics.impressions", "order": "DESC"}]`\
  Can be left as an empty array `[]`.

Once your JSON is filled in, click **Next**.
{% endstep %}

{% step %}
#### Map your fields (Schema)

The second step of the pop-in is the **Schema** mapping. QUANTI infers the type of each field and displays them in a table.

For each field, you can:

* Adjust the **Type** (STRING, INTEGER, FLOAT, etc.)
* Check **Unique identifiers** to mark the field as part of the primary key — this should include all dimension fields of your report (e.g., `campaign.id`, `ad_group.id`, `segments.date`), as they collectively form the unique identifier of each row
* Check **Metric** to flag a field as a numeric metric

Once all fields are correctly mapped, click **Save** to create the custom report table.
{% endstep %}
{% endstepper %}

***

## Troubleshooting

<details>

<summary>Connection Issues</summary>

* Verify that your Google account has proper permissions for the Google Ads account
* Check that the Customer ID is entered correctly (10 digits, no hyphens)
* Ensure your account is not suspended or restricted
* Try disconnecting and reconnecting the Google authorization

</details>

<details>

<summary>Missing Data</summary>

* Some metrics may not be available for all campaign types (e.g., Quality Score only applies to Search campaigns)
* Historical data older than 2 years may not be available
* Removed campaigns, ad groups, or ads may not appear in history tables depending on sync settings
* Draft or experiment data may have limited availability

</details>

<details>

<summary>Need Help?</summary>

Contact QUANTI support at [support@quanti.io](mailto:support@quanti.io) or consult our comprehensive documentation at [www.quanti.io/learn](https://www.quanti.io/learn)

</details>
