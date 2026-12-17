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

## Pre-built reports

#### Dimension Tables

These tables track the historical evolution of your Google Ads account structure and configuration. They enable audit trails and analysis of how settings changes impact performance over time.

* **Account History**: Account-level configuration and settings including currency, time zone, auto-tagging status, optimization score, and manager account relationships. Tracks whether the account is a test account, payment eligibility status, and URL tracking templates. Essential for multi-account management and configuration audit trails.
* **Campaign History**: Campaign configuration history including status (enabled, paused, removed), serving status, campaign dates, advertising channel type (Search, Display, Video, Shopping, etc.), channel subtypes, optimization scores, experiment settings, payment modes, URL tracking templates, frequency caps, and video brand safety settings. Enables analysis of campaign evolution and A/B test tracking.
* **Ad Group History**: Ad group configuration including status, type (search standard, display standard, etc.), ad rotation mode, optimized targeting settings, display custom bid dimensions, targeting restrictions, URL tracking templates, and experiment base ad group relationships. Tracks how ad group settings change over time for optimization analysis.
* **Ad History**: Individual ad creative history including ad type (text ad, responsive search ad, etc.), status, policy approval and review status, action items for compliance, system-managed ad indicators, device preferences, display URLs, final URLs (desktop, mobile, app), URL suffixes, tracking templates, and URL collections. Critical for creative performance analysis and policy compliance monitoring.
* **Ad Label**: Labels attached to ads, with the label name, status, description and background color resolved. Search ads have no name field in the Google Ads API, so labels are the supported way to identify them. Join on `ad_id` with Ad Stats or Ad History to get a readable identifier per ad.
* **Campaign Change History**: Campaign-level change events from the Google Ads change history API. Records every modification made to campaigns — budget changes, bidding strategy updates, target CPA/ROAS adjustments, status changes. Each row includes the operation type (ADD, SET, REMOVE), the list of changed fields, the old and new resource states (as JSON), and the user or client type that made the change. Enables correlation between campaign configuration changes and performance metrics.
* **Ad Group Change History**: Ad group-level change events from the Google Ads change history API. Records every modification made to ad groups — bid changes, status updates, targeting modifications, CPC bid adjustments. Same structure as Campaign Change History with campaign and ad group identifiers. Enables correlation between ad group configuration changes and performance metrics.
* **Ad Change History**: Ad-level change events from the Google Ads change history API. Records every modification made to ads — creative updates, status changes, policy review updates, URL changes. Most granular of the three change history tables, adding `ad_id` to the composite key. Critical for tracking creative iteration and correlating creative changes with performance shifts.
* **Criterion**: Targeting criteria at ad group level including keywords, audiences, placements, topics, and other targeting methods. Contains detailed criterion configuration including type, text, match type (for keywords), bid adjustments, status, quality scores, final URLs, tracking templates, and user list information. Essential for understanding what triggers ad delivery and for optimizing targeting strategies.
* **Shopping Product**: Shopping product catalog with eligibility status and issues tracking. Includes item ID, Merchant Center account, channel (online/local), language, status (eligible, not eligible), title, brand, Google taxonomy categories (up to 5 levels), merchant-defined product types, condition, and custom attributes (0–4). Useful for identifying product issues and optimization opportunities. ⚠️ Large dimension table — use date-filtered queries and avoid MERGE on the full table.

#### Metric Tables

These are the essential performance tables providing daily metrics at different aggregation levels. They form the foundation for standard campaign performance analysis.

* **Ad Stats**: Daily ad-level advertising performance metrics including impressions, clicks, cost (in micros), conversions, conversion value, interactions, view-through conversions, and Active View metrics (viewable impressions, measurability, viewability percentages). Segmented by device type (desktop, mobile, tablet) and ad network type (Search, Display, YouTube). Essential for analyzing individual ad creative performance and device/network breakdowns. Includes interaction event types to understand engagement patterns.
* **Ad Conversions**: Daily ad-level conversion data broken down by conversion action type. Contains conversion action resource name, category (purchase, lead, signup, etc.), action name, conversion counts, conversion values, all conversions (including cross-device), and view-through conversions. Uses Google Ads platform attribution (default 30-day post-click). Critical for understanding which ads drive specific conversion types and calculating ROI by conversion action. Enables analysis of both online conversion events from Google Ads tags and offline conversions uploaded via offline events.
* **Campaign Stats**: Daily campaign-level performance metrics aggregated across all ad groups and ads. Includes impressions, clicks, cost, conversions, conversion value, interactions, view-through conversions, and Active View metrics. Segmented by device and ad network type. Provides high-level campaign performance overview for quick analysis of campaign delivery, spend tracking, and year-over-year comparisons. Ideal for executive dashboards and campaign-level budget management.
* **Campaign Conversions**: Daily campaign-level conversion metrics broken down by conversion action. Contains the same conversion action details as ad conversions (action name, category, counts, values) but aggregated at campaign level. Enables quick comparison of which campaigns drive the most valuable conversion actions and ROI analysis by campaign. Useful for budget allocation decisions based on conversion performance rather than just clicks or impressions.
* **Search Term Stats**: Actual user search queries that triggered your ads. Contains the exact search terms (not just matched keywords), match type that was used, search term status (added as keyword, excluded, or none), impressions, clicks, cost, conversions, CTR, average CPC, conversion rates, position metrics (absolute top and top impression percentages), and view-through conversions. Critical for search query mining, negative keyword discovery, and understanding user intent vs keyword targeting.
* **Audience Stats**: Performance metrics segmented by audience targeting. Includes audience resource names, user list details, criterion IDs, combined audience information, custom affinity/intent audiences, demographic segments (age, gender, income, parental status), and standard performance metrics. Enables analysis of which audience segments drive the best results and ROI by demographic or behavior-based targeting.
* **Keyword Stats**: Comprehensive keyword-level performance including the keyword text, match type (broad, phrase, exact), approval status, quality score components (quality score, ad relevance, landing page experience, expected CTR), first page CPC estimates, top of page CPC estimates, historical quality scores, search impression share metrics, budget lost impression shares, rank lost impression shares, absolute top impression percentage, top impression percentage, and all standard performance metrics. Essential for keyword optimization, bid management, and quality score improvement.
* **Age Range Stats**: Daily performance metrics broken down by age range targeting (18–24, 25–34, 35–44, 45–54, 55–64, 65+, undetermined) at ad group level. Includes impressions, clicks, cost (micros), conversions, and conversion value. Useful for optimizing bid adjustments and budget allocation across age demographics.
* **Gender Stats**: Daily performance metrics broken down by gender targeting (male, female, undetermined) at ad group level. Includes impressions, clicks, cost (micros), conversions, and conversion value. Enables analysis of gender-based performance differences to refine targeting strategies.
* **Landing Page View**: Daily landing page performance metrics segmented by URL, device, and ad network type. Includes standard traffic metrics (impressions, clicks, cost, conversions) alongside page quality indicators: mobile speed score (1–100), percentage of clicks on mobile-friendly pages, and percentage of clicks on valid AMP pages. Useful for identifying underperforming landing pages and prioritizing UX improvements.
* **Product Group View**: Daily performance metrics for product listing groups in Shopping campaigns. Segmented by campaign, ad group, criterion, and listing group type (subdivision or unit). Includes impressions, clicks, cost (micros), conversions, conversion value, all conversions, CTR, and average CPC. Useful for optimizing product group bids and Shopping campaign structure.
* **Asset Group Product Group View**: Daily performance metrics for product targeting within Performance Max campaigns, at the asset group and listing group filter level. Includes impressions, clicks, cost (micros), conversions, conversion value, and all conversions. Enables granular analysis of which product groups perform best within PMax asset groups.
* **Shopping Performance View**: Daily performance by campaign, ad group, product (item ID) and device. Includes product attributes (title, brand, Google categories, product types, channel, condition) alongside standard performance metrics (impressions, clicks, cost, conversions, conversion value, all conversions). Only campaigns serving Merchant Center products through ad groups are included (e.g. Shopping, Demand Gen). ⚠️ Performance Max campaigns are excluded by nature, as they have no ad groups: use **Shopping Performance View by Campaign** for total product-level spend including Performance Max. Campaigns without Merchant Center products (Search, standard Display) never appear in this view.
* **Shopping Performance View by Campaign**: Daily performance by campaign and product (item ID), without the ad group level, covering all campaign types that serve Merchant Center products, including Performance Max. Adds the campaign type (`campaign_advertising_channel_type`: SHOPPING, PERFORMANCE_MAX, DEMAND_GEN…) and the five Merchant Center custom labels (`product_custom_attribute0` to `4`), with cost in micros as an integer. Use this table alone for product-level spend analysis, for example to join Google Ads spend with e-commerce sales and margin by item ID. ⚠️ Do not add it to Shopping Performance View: Shopping and Demand Gen rows exist in both tables and would be counted twice. To get ad group detail plus Performance Max, combine all rows of Shopping Performance View with the rows of this table where `campaign_advertising_channel_type = 'PERFORMANCE_MAX'`.

***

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

Contact QUANTI support at [support@quanti.io](mailto:support@quanti.io) or consult our comprehensive documentation at [https://docs.quanti.io](https://docs.quanti.io/)

</details>

