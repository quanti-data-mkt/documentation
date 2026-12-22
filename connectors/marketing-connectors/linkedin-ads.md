---
description: 'Follow our setup guide to connect Linkedin Ads to QUANTI:'
---

# Linkedin Ads

<a href="https://dbdiagram.io/e/682b4daf1227bdcb4eff888a/682b4fa51227bdcb4effdd6c" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Prerequisites

Before connecting LinkedIn Ads to QUANTI, ensure you have:

* **LinkedIn Campaign Manager Access**: You need access to a [LinkedIn Campaign Manager](https://www.linkedin.com/campaignmanager/accounts) account with appropriate permissions
* **Account Manager or Campaign Manager Role**: Sufficient permissions to authorize third-party applications and access campaign data
* **Active Campaigns**: At least one LinkedIn Ads account with campaigns (historical or active)

***

## Setup Instructions

{% stepper %}
{% step %}
#### Authorize LinkedIn Connection

* Click on **Connect to LinkedIn Ads**
* You will be redirected to LinkedIn's authorization page
* Log in with your LinkedIn account credentials (the one with Campaign Manager access)
* Review and accept the requested permissions to allow QUANTI to access your LinkedIn Ads data
* Click **Allow** to grant access
{% endstep %}

{% step %}
#### Configure Connector

* **Connector Name**: Enter a unique name for this connector (e.g., "LinkedIn Ads - North America Campaigns")
* **Dataset ID**: Define the BigQuery dataset ID where data will be stored (will be created automatically if it doesn't exist)
{% endstep %}

{% step %}
#### Select Accounts

* Review the list of LinkedIn Ads accounts accessible with your credentials
* Select the account(s) you want to synchronize
* You can connect multiple accounts by creating separate connectors
* Click **Next**
{% endstep %}

{% step %}
#### Select Prebuilt reports

* Review the available Prebuilt reports (see section below for details)
* All tables are selected by default - you can deselect tables you don't need
* Recommended configurations:
  * **Basic setup**: Account, Campaign, Creative history + Core performance tables
  * **Advanced setup**: Add demographic breakdown tables for audience analysis
* Click **Next**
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

This connector comes with 19 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Account History

Stores account details and status. Tracks LinkedIn advertising account configuration, currency settings, notification preferences, and operational status for multi-account management and billing analysis.

Table: `account_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `currency` (key) | STRING | Three-character ISO currency code (e.g., USD, EUR, GBP) representing the account's billing currency. |
| `id` (key) | INTEGER | Unique numerical identifier for the record. System-generated and immutable. |
| `name` (key) | STRING | Human-readable label assigned for identification and organizational purposes. |
| `notifiedOnCampaignOptimization` (key) | BOOLEAN | Boolean flag indicating if campaign contacts receive optimization opportunity notifications. |
| `notifiedOnCreativeApproval` (key) | BOOLEAN | Boolean flag indicating if creative contacts receive approval notifications. |
| `notifiedOnCreativeRejection` (key) | BOOLEAN | Boolean flag indicating if creative contacts receive rejection notifications. |
| `notifiedOnEndOfCampaign` (key) | BOOLEAN | Boolean flag indicating if campaign contacts receive campaign completion notifications. |
| `reference` (key) | STRING | URN identifying the entity on whose behalf the account advertises (person or organization). |
| `servingStatuses` (key) | STRING | Array of system-controlled status values indicating serving capability or issues. |
| `status` (key) | STRING | User-managed operational status indicator. |
| `type` (key) | STRING | Classification or category indicator. |
| `version_version_tag` (key) | STRING | Version number incremented with each update for change tracking. |

</details>

### Campaign Group History

Stores campaign group info and status. Captures campaign group hierarchies, budget allocations, scheduling, and audit trails for portfolio-level campaign organization and performance analysis.

Table: `campaign_group_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `run_schedule_start` (key) | TIMESTAMP | Unix timestamp indicating the inclusive start date/time. |
| `change_audit_stamps_created_time` (key) | TIMESTAMP | Unix timestamp recording creation time. |
| `change_audit_stamps_last_modified_time` (key) | TIMESTAMP | Unix timestamp recording last modification time. |
| `name` (key) | STRING | Human-readable label assigned for identification and organizational purposes. |
| `test` (key) | BOOLEAN | Boolean flag indicating test account status. |
| `serving_statuses` (key) | STRING | Array of system status values indicating serving eligibility. |
| `allowed_campaign_types` (key) | STRING | Array of permitted campaign format types for ENTERPRISE accounts. |
| `backfilled` (key) | BOOLEAN | Boolean flag indicating system-generated vs user-created origin. |
| `id` (key) | INTEGER | Unique numerical identifier for the record. System-generated and immutable. |
| `account` (key) | STRING | URN identifying the parent advertising account. |
| `status` (key) | STRING | User-managed operational status indicator. |

</details>

### Campaign History

Stores campaign settings and audit data. Maintains comprehensive campaign configuration including targeting, budgets, bidding strategies, objectives, and scheduling for detailed campaign analysis and optimization tracking.

Table: `campaign_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `account` (key) | STRING | URN identifying the parent advertising account. |
| `associated_entity` (key) | STRING | URN identifying the campaign's beneficiary brand or person. |
| `audience_expansion_enabled` (key) | STRING | Boolean enabling audience expansion beyond defined targeting. |
| `campaign_group` (key) | STRING | URN identifying the parent campaign group. |
| `change_audit_stamps_created_actor` (key) | STRING | URN of the person who created the record. |
| `change_audit_stamps_created_time` (key) | INTEGER | Unix timestamp recording creation time. |
| `change_audit_stamps_last_modified_actor` (key) | STRING | URN of the person who last modified the record. |
| `change_audit_stamps_last_modified_time` (key) | INTEGER | Unix timestamp recording last modification time. |
| `connected_television_only` (key) | STRING | Boolean flag for Connected TV exclusive campaigns. |
| `cost_type` (key) | STRING | Pricing model: CPM, CPC, or CPV determining cost calculation. |
| `creative_selection` (key) | STRING | Creative rotation strategy: OPTIMIZED or ROUND_ROBIN. |
| `daily_budget_amount` (key) | FLOAT | Maximum daily spend amount in local currency. |
| `daily_budget_currency_code` (key) | STRING | ISO currency code for the daily budget. |
| `format` (key) | STRING | Ad creative format or layout specification. |
| `id` (key) | INTEGER | Unique numerical identifier for the record. System-generated and immutable. |
| `locale_country` (key) | STRING | Two-letter country code (ISO-3166) for primary geographic market. |
| `locale_language` (key) | STRING | Two-letter language code (ISO-639) for primary language. |
| `name` (key) | STRING | Human-readable label assigned for identification and organizational purposes. |
| `objective_type` (key) | STRING | Campaign business objective: BRAND_AWARENESS, ENGAGEMENT, WEBSITE_VISITS, etc. |
| `offsite_delivery_enabled` (key) | STRING | Boolean enabling serving on LinkedIn Audience Network beyond LinkedIn.com. |
| `offsite_preferences_iab_categories_exclude` (key) | STRING | Array of IAB content category URNs to exclude for brand safety. |
| `offsite_preferences_publisher_restriction_files_exclude` (key) | STRING | Array of publisher exclusion list URNs. |
| `offsite_preferences_publisher_restriction_files_include` (key) | STRING | Array of publisher allowlist URNs. |
| `optimization_target_type` (key) | STRING | Bidding strategy: NONE, MAX_IMPRESSION, MAX_CLICK, MAX_CONVERSION, etc. |
| `pacing_strategy` (key) | STRING | Budget delivery strategy: LIFETIME or ACCELERATED. |
| `run_schedule_start` (key) | INTEGER | Unix timestamp indicating the inclusive start date/time. |
| `serving_statuses` (key) | STRING | Array of system status values indicating serving eligibility. |
| `status` (key) | STRING | User-managed operational status indicator. |
| `story_delivery_enabled` (key) | STRING | Boolean enabling LinkedIn Stories placement. |
| `type` (key) | STRING | Classification or category indicator. |
| `unit_cost_amount` (key) | FLOAT | Bid amount used as manual bid, target cost, or cost cap. |
| `unit_cost_currency_code` (key) | STRING | ISO currency code for the bid amount. |
| `version_version_tag` (key) | STRING | Version number incremented with each update for change tracking. |

</details>

### Creative History

Stores creative asset details and status. Maintains creative asset metadata including serving status, audit trails, and content references for creative performance analysis and approval workflow tracking.

Table: `creative_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `created_at` (key) | TIMESTAMP | Unix timestamp recording creation time. |
| `serving_hold_reasons` (key) | STRING | Array of reasons preventing serving: STOPPED, UNDER_REVIEW, REJECTED, etc. |
| `last_modified_at` (key) | TIMESTAMP | Unix timestamp recording last modification time. |
| `created_by` (key) | STRING | URN of the person who created the record. |
| `is_serving` (key) | BOOLEAN | Boolean indicating current serving eligibility status. |
| `last_modified_by` (key) | STRING | URN of the person who last modified the record. |
| `campaign` (key) | STRING | URN identifying the parent campaign. |
| `id` (key) | STRING | Unique identifier for the record. System-generated and immutable. |
| `intended_status` (key) | STRING | User-managed status: ACTIVE, PAUSED, DRAFT, etc. |
| `account` (key) | STRING | URN identifying the parent advertising account. |
| `content_reference` (key) | STRING | URN referencing the sponsored content asset. |

</details>

### Geo Location

Geographic location reference data for demographic targeting and reporting. Lookup table for resolving geographic URNs from demographic analytics to human-readable location names. Enables location-based reporting, regional performance analysis, and geographic audience segmentation across countries, regions, and cities.

Table: `geo`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Unique numerical identifier for the geographic location. |
| `urn` | STRING | Standardized geographic URN in format urn:li:geo:{id}. |
| `name` | STRING | Human-readable localized name of the geographic location (e.g., 'San Francisco Bay Area', 'France'). |
| `locale_country` | STRING | Uppercase two-letter country code (ISO-3166) of the locale used for the name. |
| `locale_language` | STRING | Lowercase two-letter language code (ISO-639) of the locale used for the name. |

</details>

### Industries

Standardized industry reference data for demographic analysis. Lookup table for resolving industry URNs from demographic analytics to human-readable industry names across multiple locales. Enables vertical market reporting and sector-based audience insights.

Table: `industry`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Unique numerical identifier for the industry. System-generated and immutable. |
| `urn` | STRING | Standardized industry URN in format urn:li:industry:{id}. Universal resource identifier used across LinkedIn APIs. |
| `name_localized` | STRING | Localized industry name as JSON object mapping locale codes to translated names (e.g., {"en_US":"Technology","de_DE":"Technologie"}). Stored as serialized STRING. |

</details>

### Job Function

Standardized job function reference data for demographic analysis. Lookup table for resolving job function URNs from demographic analytics to human-readable function names across multiple locales. Enables function-based reporting and audience understanding.

Table: `job_function`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Unique numerical identifier for the job function. System-generated and immutable. |
| `urn` | STRING | Standardized function URN in format urn:li:function:{id}. Universal resource identifier used across LinkedIn APIs. |
| `name_localized` | STRING | Localized function name as JSON object mapping locale codes to translated names (e.g., {"en_US":"Engineering","fr_FR":"Ingénierie"}). Stored as serialized STRING. |

</details>

### Job Title

Standardized job title reference data for demographic analysis. Lookup table for resolving job title URNs from demographic analytics to human-readable titles with hierarchical relationships. Enables seniority-based reporting, decision-maker identification, and title-level audience segmentation.

Table: `job_title`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Unique numerical identifier for the job title. System-generated and immutable. |
| `urn` | STRING | Standardized title URN in format urn:li:title:{id}. Universal resource identifier used across LinkedIn APIs. |
| `name_localized` | STRING | Localized title name as JSON object mapping locale codes to translated titles (e.g., {"en_US":"Chief Executive Officer","es_ES":"Director Ejecutivo"}). Stored as serialized STRING. |
| `function` | STRING | Function URN (urn:li:function:{id}) indicating the job function category this title belongs to. Links titles to broader functional areas. |
| `super_title` | STRING | Parent title URN (urn:li:title:{id}) if this title is part of a hierarchical taxonomy. Null for top-level titles. |
| `name_preferred_locale_country` | STRING | Country code of the preferred locale for fallback display. |
| `name_preferred_locale_language` | STRING | Language code of the preferred locale for fallback display. |

</details>

### Organization

Organization profiles with company details and branding assets. Lookup table for resolving organization URNs from demographic analytics to core company profile information including localized names, websites, branding assets, locations, and organization type classification.

Table: `organization`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Unique numerical identifier for the organization. |
| `urn` | STRING | Standardized organization URN in format urn:li:organization:{id}. |
| `localized_name` | STRING | Locale-specific name of the organization. |
| `vanity_name` | STRING | Unique name used in the organization's LinkedIn URL (e.g., linkedin.com/company/{vanityName}). |
| `primary_organization_type` | STRING | Primary type of organization: SCHOOL, BRAND, or NONE. |
| `localized_website` | STRING | Locale-specific website URL of the organization. |

</details>

## Fact tables

### Ad Analytics by Campaign

Campaign analytics data with daily metrics. Delivers campaign-level daily performance metrics for budget tracking, objective achievement monitoring, and campaign effectiveness evaluation.

Table: `ad_analytics_by_campaign`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | STRING | Campaign URN identifier from pivot dimension. |
| `video_starts` | INTEGER | Count of video ads started by users. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `action_clicks` | INTEGER | Count of clicks on Sponsored Messaging action buttons. |
| `ad_unit_clicks` | INTEGER | Count of clicks on ad units alongside Sponsored Messaging. |
| `card_clicks` | INTEGER | Count of clicks per carousel card (non-demographic pivots only). |
| `card_impressions` | INTEGER | Count of impressions per carousel card (non-demographic pivots only). |
| `clicks` | INTEGER | Count of chargeable clicks based on campaign objective. |
| `comment_likes` | INTEGER | Count of likes on comments to Sponsored Content. |
| `comments` | INTEGER | Count of comments on Sponsored Content. |
| `company_page_clicks` | INTEGER | Count of clicks to view the company's LinkedIn page. |
| `conversion_value_in_local_currency` | FLOAT | Conversion value in account's local currency (non-demographic pivots). |
| `cost_in_local_currency` | FLOAT | Total advertising cost in account's local currency. |
| `cost_in_usd` | FLOAT | Total advertising cost converted to USD. |
| `external_website_conversions` | INTEGER | Total conversions after clicking or viewing an ad. |
| `external_website_post_click_conversions` | INTEGER | Conversions specifically after clicking an ad. |
| `external_website_post_view_conversions` | INTEGER | Conversions specifically after viewing an ad. |
| `follows` | INTEGER | Count of follows from ads. |
| `full_screen_plays` | INTEGER | Count of full-screen video plays. |
| `impressions` | INTEGER | Count of ad impressions (or 'sends' for Sponsored Messaging). |
| `landing_page_clicks` | INTEGER | Count of clicks directing users to the creative's landing page. |
| `lead_generation_mail_contact_info_shares` | INTEGER | Count of contact info shares through Lead Gen forms. |
| `lead_generation_mail_interested_clicks` | INTEGER | Count of interest clicks in Sponsored Messaging. |
| `likes` | INTEGER | Count of likes on Sponsored Content. |
| `one_click_lead_form_opens` | INTEGER | Count of One Click Lead Gen form opens. |
| `one_click_leads` | INTEGER | Count of leads generated through One Click Lead Gen. |
| `opens` | INTEGER | Count of opens for Sponsored Messaging ads. |
| `other_engagements` | INTEGER | Count of other user interactions with the ad unit. |
| `sends` | INTEGER | Count of sends for Sponsored Messaging ads. |
| `shares` | INTEGER | Count of shares of Sponsored Content. |
| `text_url_clicks` | INTEGER | Count of clicks on links in Sponsored Messaging body text. |
| `total_engagements` | INTEGER | Count of all user interactions with the ad unit. |
| `video_completions` | INTEGER | Count of videos played 97-100% through. |
| `video_first_quartile_completions` | INTEGER | Count of videos played through first 25%. |
| `video_midpoint_completions` | INTEGER | Count of videos played through 50%. |
| `video_third_quartile_completions` | INTEGER | Count of videos played through 75%. |
| `video_views` | INTEGER | Count of videos playing ≥2 seconds at 50% in-view, or CTA click. |
| `viral_card_clicks` | INTEGER | Clicks on carousel cards from viral impressions. |
| `viral_card_impressions` | INTEGER | Impressions of carousel cards from viral impressions. |
| `viral_clicks` | INTEGER | Clicks from user shares to their networks. |
| `viral_comment_likes` | INTEGER | Likes on comments from viral impressions. |
| `viral_comments` | INTEGER | Comments from viral impressions. |
| `viral_company_page_clicks` | INTEGER | Company page clicks from viral impressions. |
| `viral_external_website_conversions` | INTEGER | Total conversions from viral impressions. |
| `viral_external_website_post_click_conversions` | INTEGER | Click conversions from viral impressions. |
| `viral_external_website_post_view_conversions` | INTEGER | View conversions from viral impressions. |
| `viral_follows` | INTEGER | Follows from viral impressions. |
| `viral_full_screen_plays` | INTEGER | Full-screen video plays from viral impressions. |
| `viral_impressions` | INTEGER | Impressions from user shares to their networks. |
| `viral_landing_page_clicks` | INTEGER | Landing page clicks from viral impressions. |
| `viral_likes` | INTEGER | Likes from viral impressions. |
| `viral_one_click_lead_form_opens` | INTEGER | Lead form opens from viral impressions. |
| `viral_one_click_leads` | INTEGER | Leads generated from viral impressions. |
| `viral_other_engagements` | INTEGER | Other interactions from viral impressions. |
| `viral_shares` | INTEGER | Shares from viral impressions. |
| `viral_total_engagements` | INTEGER | All interactions from viral impressions. |
| `viral_video_completions` | INTEGER | Complete video views from viral impressions. |
| `viral_video_first_quartile_completions` | INTEGER | First 25% video views from viral impressions. |
| `viral_video_midpoint_completions` | INTEGER | 50% video views from viral impressions. |
| `viral_video_starts` | INTEGER | Video starts from viral impressions. |
| `viral_video_third_quartile_completions` | INTEGER | 75% video views from viral impressions. |
| `viral_video_views` | INTEGER | Standard video views from viral impressions. |
| `approximate_unique_impressions` | INTEGER | Estimated unique members with at least one impression (≤92 days). |

</details>

### Ad Analytics by Creative

Aggregates performance metrics by creative. Aggregates daily creative-level performance metrics including impressions, clicks, conversions, engagement, video views, and costs for granular creative optimization and ROI analysis.

Table: `ad_analytics_by_creative`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `creative_id` (key) | STRING | Creative URN identifier from pivot dimension. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `action_clicks` | INTEGER | Count of clicks on Sponsored Messaging action buttons. |
| `ad_unit_clicks` | INTEGER | Count of clicks on ad units alongside Sponsored Messaging. |
| `approximate_unique_impressions` | INTEGER | Estimated unique members with at least one impression (≤92 days). |
| `card_clicks` | INTEGER | Count of clicks per carousel card (non-demographic pivots only). |
| `card_impressions` | INTEGER | Count of impressions per carousel card (non-demographic pivots only). |
| `clicks` | INTEGER | Count of chargeable clicks based on campaign objective. |
| `comment_likes` | INTEGER | Count of likes on comments to Sponsored Content. |
| `comments` | INTEGER | Count of comments on Sponsored Content. |
| `company_page_clicks` | INTEGER | Count of clicks to view the company's LinkedIn page. |
| `conversion_value_in_local_currency` | FLOAT | Conversion value in account's local currency (non-demographic pivots). |
| `cost_in_local_currency` | FLOAT | Total advertising cost in account's local currency. |
| `cost_in_usd` | FLOAT | Total advertising cost converted to USD. |
| `external_website_conversions` | INTEGER | Total conversions after clicking or viewing an ad. |
| `external_website_post_click_conversions` | INTEGER | Conversions specifically after clicking an ad. |
| `external_website_post_view_conversions` | INTEGER | Conversions specifically after viewing an ad. |
| `follows` | INTEGER | Count of follows from ads. |
| `full_screen_plays` | INTEGER | Count of full-screen video plays. |
| `impressions` | INTEGER | Count of ad impressions (or 'sends' for Sponsored Messaging). |
| `landing_page_clicks` | INTEGER | Count of clicks directing users to the creative's landing page. |
| `lead_generation_mail_contact_info_shares` | INTEGER | Count of contact info shares through Lead Gen forms. |
| `lead_generation_mail_interested_clicks` | INTEGER | Count of interest clicks in Sponsored Messaging. |
| `likes` | INTEGER | Count of likes on Sponsored Content. |
| `one_click_lead_form_opens` | INTEGER | Count of One Click Lead Gen form opens. |
| `one_click_leads` | INTEGER | Count of leads generated through One Click Lead Gen. |
| `opens` | INTEGER | Count of opens for Sponsored Messaging ads. |
| `other_engagements` | INTEGER | Count of other user interactions with the ad unit. |
| `sends` | INTEGER | Count of sends for Sponsored Messaging ads. |
| `shares` | INTEGER | Count of shares of Sponsored Content. |
| `text_url_clicks` | INTEGER | Count of clicks on links in Sponsored Messaging body text. |
| `total_engagements` | INTEGER | Count of all user interactions with the ad unit. |
| `video_completions` | INTEGER | Count of videos played 97-100% through. |
| `video_first_quartile_completions` | INTEGER | Count of videos played through first 25%. |
| `video_midpoint_completions` | INTEGER | Count of videos played through 50%. |
| `video_starts` | INTEGER | Count of video ads started by users. |
| `video_third_quartile_completions` | INTEGER | Count of videos played through 75%. |
| `video_views` | INTEGER | Count of videos playing ≥2 seconds at 50% in-view, or CTA click. |
| `viral_card_clicks` | INTEGER | Clicks on carousel cards from viral impressions. |
| `viral_card_impressions` | INTEGER | Impressions of carousel cards from viral impressions. |
| `viral_clicks` | INTEGER | Clicks from user shares to their networks. |
| `viral_comment_likes` | INTEGER | Likes on comments from viral impressions. |
| `viral_comments` | INTEGER | Comments from viral impressions. |
| `viral_company_page_clicks` | INTEGER | Company page clicks from viral impressions. |
| `viral_external_website_conversions` | INTEGER | Total conversions from viral impressions. |
| `viral_external_website_post_click_conversions` | INTEGER | Click conversions from viral impressions. |
| `viral_external_website_post_view_conversions` | INTEGER | View conversions from viral impressions. |
| `viral_follows` | INTEGER | Follows from viral impressions. |
| `viral_full_screen_plays` | INTEGER | Full-screen video plays from viral impressions. |
| `viral_impressions` | INTEGER | Impressions from user shares to their networks. |
| `viral_landing_page_clicks` | INTEGER | Landing page clicks from viral impressions. |
| `viral_likes` | INTEGER | Likes from viral impressions. |
| `viral_one_click_lead_form_opens` | INTEGER | Lead form opens from viral impressions. |
| `viral_one_click_leads` | INTEGER | Leads generated from viral impressions. |
| `viral_other_engagements` | INTEGER | Other interactions from viral impressions. |
| `viral_shares` | INTEGER | Shares from viral impressions. |
| `viral_total_engagements` | INTEGER | All interactions from viral impressions. |
| `viral_video_completions` | INTEGER | Complete video views from viral impressions. |
| `viral_video_first_quartile_completions` | INTEGER | First 25% video views from viral impressions. |
| `viral_video_midpoint_completions` | INTEGER | 50% video views from viral impressions. |
| `viral_video_starts` | INTEGER | Video starts from viral impressions. |
| `viral_video_third_quartile_completions` | INTEGER | 75% video views from viral impressions. |
| `viral_video_views` | INTEGER | Standard video views from viral impressions. |
| `approximate_member_reach` | INTEGER | Estimated unique members reached (≤92 days, limited pivots). |

</details>

### Ad Analytics by Creative with Conversion Breakdown

Aggregates creative metrics with conversion breakdown. Provides creative performance metrics segmented by individual conversion actions, enabling attribution analysis and conversion-specific optimization strategies.

Table: `ad_analytics_by_creative_with_conversion_breakdown`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `conversion_id` (key) | STRING | Conversion action URN identifier from pivot dimension. |
| `creative_id` (key) | STRING | Creative URN identifier from pivot dimension. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `action_clicks` | INTEGER | Count of clicks on Sponsored Messaging action buttons. |
| `ad_unit_clicks` | INTEGER | Count of clicks on ad units alongside Sponsored Messaging. |
| `approximate_unique_impressions` | INTEGER | Estimated unique members with at least one impression (≤92 days). |
| `card_clicks` | INTEGER | Count of clicks per carousel card (non-demographic pivots only). |
| `card_impressions` | INTEGER | Count of impressions per carousel card (non-demographic pivots only). |
| `clicks` | INTEGER | Count of chargeable clicks based on campaign objective. |
| `comment_likes` | INTEGER | Count of likes on comments to Sponsored Content. |
| `comments` | INTEGER | Count of comments on Sponsored Content. |
| `company_page_clicks` | INTEGER | Count of clicks to view the company's LinkedIn page. |
| `conversion_value_in_local_currency` | FLOAT | Conversion value in account's local currency (non-demographic pivots). |
| `cost_in_local_currency` | FLOAT | Total advertising cost in account's local currency. |
| `cost_in_usd` | FLOAT | Total advertising cost converted to USD. |
| `external_website_conversions` | INTEGER | Total conversions after clicking or viewing an ad. |
| `external_website_post_click_conversions` | INTEGER | Conversions specifically after clicking an ad. |
| `external_website_post_view_conversions` | INTEGER | Conversions specifically after viewing an ad. |
| `follows` | INTEGER | Count of follows from ads. |
| `full_screen_plays` | INTEGER | Count of full-screen video plays. |
| `impressions` | INTEGER | Count of ad impressions (or 'sends' for Sponsored Messaging). |
| `landing_page_clicks` | INTEGER | Count of clicks directing users to the creative's landing page. |
| `lead_generation_mail_contact_info_shares` | INTEGER | Count of contact info shares through Lead Gen forms. |
| `lead_generation_mail_interested_clicks` | INTEGER | Count of interest clicks in Sponsored Messaging. |
| `likes` | INTEGER | Count of likes on Sponsored Content. |
| `one_click_lead_form_opens` | INTEGER | Count of One Click Lead Gen form opens. |
| `one_click_leads` | INTEGER | Count of leads generated through One Click Lead Gen. |
| `opens` | INTEGER | Count of opens for Sponsored Messaging ads. |
| `other_engagements` | INTEGER | Count of other user interactions with the ad unit. |
| `sends` | INTEGER | Count of sends for Sponsored Messaging ads. |
| `shares` | INTEGER | Count of shares of Sponsored Content. |
| `text_url_clicks` | INTEGER | Count of clicks on links in Sponsored Messaging body text. |
| `total_engagements` | INTEGER | Count of all user interactions with the ad unit. |
| `video_completions` | INTEGER | Count of videos played 97-100% through. |
| `video_first_quartile_completions` | INTEGER | Count of videos played through first 25%. |
| `video_midpoint_completions` | INTEGER | Count of videos played through 50%. |
| `video_starts` | INTEGER | Count of video ads started by users. |
| `video_third_quartile_completions` | INTEGER | Count of videos played through 75%. |
| `video_views` | INTEGER | Count of videos playing ≥2 seconds at 50% in-view, or CTA click. |
| `viral_card_clicks` | INTEGER | Clicks on carousel cards from viral impressions. |
| `viral_card_impressions` | INTEGER | Impressions of carousel cards from viral impressions. |
| `viral_clicks` | INTEGER | Clicks from user shares to their networks. |
| `viral_comment_likes` | INTEGER | Likes on comments from viral impressions. |
| `viral_comments` | INTEGER | Comments from viral impressions. |
| `viral_company_page_clicks` | INTEGER | Company page clicks from viral impressions. |
| `viral_external_website_conversions` | INTEGER | Total conversions from viral impressions. |
| `viral_external_website_post_click_conversions` | INTEGER | Click conversions from viral impressions. |
| `viral_external_website_post_view_conversions` | INTEGER | View conversions from viral impressions. |
| `viral_follows` | INTEGER | Follows from viral impressions. |
| `viral_full_screen_plays` | INTEGER | Full-screen video plays from viral impressions. |
| `viral_impressions` | INTEGER | Impressions from user shares to their networks. |
| `viral_landing_page_clicks` | INTEGER | Landing page clicks from viral impressions. |
| `viral_likes` | INTEGER | Likes from viral impressions. |
| `viral_one_click_lead_form_opens` | INTEGER | Lead form opens from viral impressions. |
| `viral_one_click_leads` | INTEGER | Leads generated from viral impressions. |
| `viral_other_engagements` | INTEGER | Other interactions from viral impressions. |
| `viral_shares` | INTEGER | Shares from viral impressions. |
| `viral_total_engagements` | INTEGER | All interactions from viral impressions. |
| `viral_video_completions` | INTEGER | Complete video views from viral impressions. |
| `viral_video_first_quartile_completions` | INTEGER | First 25% video views from viral impressions. |
| `viral_video_midpoint_completions` | INTEGER | 50% video views from viral impressions. |
| `viral_video_starts` | INTEGER | Video starts from viral impressions. |
| `viral_video_third_quartile_completions` | INTEGER | 75% video views from viral impressions. |
| `viral_video_views` | INTEGER | Standard video views from viral impressions. |
| `approximate_member_reach` | INTEGER | Estimated unique members reached (≤92 days, limited pivots). |

</details>

### Ad Analytics by Member Company

Aggregates performance metrics by member company demographic. Segments daily campaign performance by company to identify high-value B2B accounts, inform targeting strategies, and measure company-level penetration and engagement. Limited to top 100 values per creative per day with 12-24h reporting delay.

Table: `ad_analytics_by_member_company`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | STRING |  |
| `member_company` (key) | STRING | Organization URN identifier from demographic pivot (e.g., urn:li:organization:1234). Represents the company of LinkedIn members who engaged with ads. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `action_clicks` | INTEGER | Count of clicks on Sponsored Messaging action buttons. |
| `ad_unit_clicks` | INTEGER | Count of clicks on ad units alongside Sponsored Messaging. |
| `approximate_unique_impressions` | INTEGER | Estimated unique members with at least one impression (≤92 days). |
| `card_clicks` | INTEGER | Count of clicks per carousel card (non-demographic pivots only). |
| `card_impressions` | INTEGER | Count of impressions per carousel card (non-demographic pivots only). |
| `clicks` | INTEGER | Count of chargeable clicks based on campaign objective. |
| `comment_likes` | INTEGER | Count of likes on comments to Sponsored Content. |
| `comments` | INTEGER | Count of comments on Sponsored Content. |
| `company_page_clicks` | INTEGER | Count of clicks to view the company's LinkedIn page. |
| `conversion_value_in_local_currency` | FLOAT | Conversion value in account's local currency (non-demographic pivots). |
| `cost_in_local_currency` | FLOAT | Total advertising cost in account's local currency. |
| `cost_in_usd` | FLOAT | Total advertising cost converted to USD. |
| `external_website_conversions` | INTEGER | Total conversions after clicking or viewing an ad. |
| `external_website_post_click_conversions` | INTEGER | Conversions specifically after clicking an ad. |
| `external_website_post_view_conversions` | INTEGER | Conversions specifically after viewing an ad. |
| `follows` | INTEGER | Count of follows from ads. |
| `full_screen_plays` | INTEGER | Count of full-screen video plays. |
| `impressions` | INTEGER | Count of ad impressions (or 'sends' for Sponsored Messaging). |
| `landing_page_clicks` | INTEGER | Count of clicks directing users to the creative's landing page. |
| `lead_generation_mail_contact_info_shares` | INTEGER | Count of contact info shares through Lead Gen forms. |
| `lead_generation_mail_interested_clicks` | INTEGER | Count of interest clicks in Sponsored Messaging. |
| `likes` | INTEGER | Count of likes on Sponsored Content. |
| `one_click_lead_form_opens` | INTEGER | Count of One Click Lead Gen form opens. |
| `one_click_leads` | INTEGER | Count of leads generated through One Click Lead Gen. |
| `opens` | INTEGER | Count of opens for Sponsored Messaging ads. |
| `other_engagements` | INTEGER | Count of other user interactions with the ad unit. |
| `sends` | INTEGER | Count of sends for Sponsored Messaging ads. |
| `shares` | INTEGER | Count of shares of Sponsored Content. |
| `text_url_clicks` | INTEGER | Count of clicks on links in Sponsored Messaging body text. |
| `total_engagements` | INTEGER | Count of all user interactions with the ad unit. |
| `video_completions` | INTEGER | Count of videos played 97-100% through. |
| `video_first_quartile_completions` | INTEGER | Count of videos played through first 25%. |
| `video_midpoint_completions` | INTEGER | Count of videos played through 50%. |
| `video_starts` | INTEGER | Count of video ads started by users. |
| `video_third_quartile_completions` | INTEGER | Count of videos played through 75%. |
| `video_views` | INTEGER | Count of videos playing ≥2 seconds at 50% in-view, or CTA click. |
| `viral_card_clicks` | INTEGER | Clicks per carousel card from viral impressions. |
| `viral_card_impressions` | INTEGER | Impressions per carousel card from viral shares. |
| `viral_clicks` | INTEGER | Clicks from user shares to their networks. |
| `viral_comment_likes` | INTEGER | Likes on comments from viral impressions. |
| `viral_comments` | INTEGER | Comments from viral impressions. |
| `viral_company_page_clicks` | INTEGER | Company page clicks from viral impressions. |
| `viral_external_website_conversions` | INTEGER | Total conversions from viral impressions. |
| `viral_external_website_post_click_conversions` | INTEGER | Click conversions from viral impressions. |
| `viral_external_website_post_view_conversions` | INTEGER | View conversions from viral impressions. |
| `viral_follows` | INTEGER | Follows from viral impressions. |
| `viral_full_screen_plays` | INTEGER | Full-screen video plays from viral impressions. |
| `viral_impressions` | INTEGER | Impressions from user shares to their networks. |
| `viral_landing_page_clicks` | INTEGER | Landing page clicks from viral impressions. |
| `viral_likes` | INTEGER | Likes from viral impressions. |
| `viral_one_click_lead_form_opens` | INTEGER | Lead form opens from viral impressions. |
| `viral_one_click_leads` | INTEGER | Leads generated from viral impressions. |
| `viral_other_engagements` | INTEGER | Other interactions from viral impressions. |
| `viral_shares` | INTEGER | Shares from viral impressions. |
| `viral_total_engagements` | INTEGER | All interactions from viral impressions. |
| `viral_video_completions` | INTEGER | Complete video views from viral impressions. |
| `viral_video_first_quartile_completions` | INTEGER | First 25% video views from viral impressions. |
| `viral_video_midpoint_completions` | INTEGER | 50% video views from viral impressions. |
| `viral_video_starts` | INTEGER | Video starts from viral impressions. |
| `viral_video_third_quartile_completions` | INTEGER | 75% video views from viral impressions. |
| `viral_video_views` | INTEGER | Standard video views from viral impressions. |

</details>

### Ad Analytics by Member Company Size

Aggregates performance metrics by member company size demographic. Segments daily campaign performance by company size to identify optimal business segments, inform targeting strategies by organization scale, and measure penetration across SMB vs Enterprise audiences. Note: Data limited to top 100 values per creative per day with 12-24 hour reporting delay.

Table: `ad_analytics_by_member_company_size`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | STRING |  |
| `member_company_size` (key) | STRING | Company size category from demographic pivot. Standard values: SIZE_1_10, SIZE_11_50, SIZE_51_200, SIZE_201_500, SIZE_501_1000, SIZE_1001_5000, SIZE_5001_10000, SIZE_10001_OR_MORE. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `action_clicks` | INTEGER | Count of clicks on Sponsored Messaging action buttons. |
| `ad_unit_clicks` | INTEGER | Count of clicks on ad units alongside Sponsored Messaging. |
| `approximate_unique_impressions` | INTEGER | Estimated unique members with at least one impression (≤92 days). |
| `card_clicks` | INTEGER | Count of clicks per carousel card (non-demographic pivots only). |
| `card_impressions` | INTEGER | Count of impressions per carousel card (non-demographic pivots only). |
| `clicks` | INTEGER | Count of chargeable clicks based on campaign objective. |
| `comment_likes` | INTEGER | Count of likes on comments to Sponsored Content. |
| `comments` | INTEGER | Count of comments on Sponsored Content. |
| `company_page_clicks` | INTEGER | Count of clicks to view the company's LinkedIn page. |
| `conversion_value_in_local_currency` | FLOAT | Conversion value in account's local currency (non-demographic pivots). |
| `cost_in_local_currency` | FLOAT | Total advertising cost in account's local currency. |
| `cost_in_usd` | FLOAT | Total advertising cost converted to USD. |
| `external_website_conversions` | INTEGER | Total conversions after clicking or viewing an ad. |
| `external_website_post_click_conversions` | INTEGER | Conversions specifically after clicking an ad. |
| `external_website_post_view_conversions` | INTEGER | Conversions specifically after viewing an ad. |
| `follows` | INTEGER | Count of follows from ads. |
| `full_screen_plays` | INTEGER | Count of full-screen video plays. |
| `impressions` | INTEGER | Count of ad impressions (or 'sends' for Sponsored Messaging). |
| `landing_page_clicks` | INTEGER | Count of clicks directing users to the creative's landing page. |
| `lead_generation_mail_contact_info_shares` | INTEGER | Count of contact info shares through Lead Gen forms. |
| `lead_generation_mail_interested_clicks` | INTEGER | Count of interest clicks in Sponsored Messaging. |
| `likes` | INTEGER | Count of likes on Sponsored Content. |
| `one_click_lead_form_opens` | INTEGER | Count of One Click Lead Gen form opens. |
| `one_click_leads` | INTEGER | Count of leads generated through One Click Lead Gen. |
| `opens` | INTEGER | Count of opens for Sponsored Messaging ads. |
| `other_engagements` | INTEGER | Count of other user interactions with the ad unit. |
| `sends` | INTEGER | Count of sends for Sponsored Messaging ads. |
| `shares` | INTEGER | Count of shares of Sponsored Content. |
| `text_url_clicks` | INTEGER | Count of clicks on links in Sponsored Messaging body text. |
| `total_engagements` | INTEGER | Count of all user interactions with the ad unit. |
| `video_completions` | INTEGER | Count of videos played 97-100% through. |
| `video_first_quartile_completions` | INTEGER | Count of videos played through first 25%. |
| `video_midpoint_completions` | INTEGER | Count of videos played through 50%. |
| `video_starts` | INTEGER | Count of video ads started by users. |
| `video_third_quartile_completions` | INTEGER | Count of videos played through 75%. |
| `video_views` | INTEGER | Count of videos playing ≥2 seconds at 50% in-view, or CTA click. |
| `viral_card_clicks` | INTEGER | Clicks per carousel card from viral impressions. |
| `viral_card_impressions` | INTEGER | Impressions per carousel card from viral shares. |
| `viral_clicks` | INTEGER | Clicks from user shares to their networks. |
| `viral_comment_likes` | INTEGER | Likes on comments from viral impressions. |
| `viral_comments` | INTEGER | Comments from viral impressions. |
| `viral_company_page_clicks` | INTEGER | Company page clicks from viral impressions. |
| `viral_external_website_conversions` | INTEGER | Total conversions from viral impressions. |
| `viral_external_website_post_click_conversions` | INTEGER | Click conversions from viral impressions. |
| `viral_external_website_post_view_conversions` | INTEGER | View conversions from viral impressions. |
| `viral_follows` | INTEGER | Follows from viral impressions. |
| `viral_full_screen_plays` | INTEGER | Full-screen video plays from viral impressions. |
| `viral_impressions` | INTEGER | Impressions from user shares to their networks. |
| `viral_landing_page_clicks` | INTEGER | Landing page clicks from viral impressions. |
| `viral_likes` | INTEGER | Likes from viral impressions. |
| `viral_one_click_lead_form_opens` | INTEGER | Lead form opens from viral impressions. |
| `viral_one_click_leads` | INTEGER | Leads generated from viral impressions. |
| `viral_other_engagements` | INTEGER | Other interactions from viral impressions. |
| `viral_shares` | INTEGER | Shares from viral impressions. |
| `viral_total_engagements` | INTEGER | All interactions from viral impressions. |
| `viral_video_completions` | INTEGER | Complete video views from viral impressions. |
| `viral_video_first_quartile_completions` | INTEGER | First 25% video views from viral impressions. |
| `viral_video_midpoint_completions` | INTEGER | 50% video views from viral impressions. |
| `viral_video_starts` | INTEGER | Video starts from viral impressions. |
| `viral_video_third_quartile_completions` | INTEGER | 75% video views from viral impressions. |
| `viral_video_views` | INTEGER | Standard video views from viral impressions. |

</details>

### Ad Analytics by Member Country

Aggregates performance metrics by member country demographic. Segments daily campaign performance by country to identify geographic opportunities, optimize regional targeting, and measure international market penetration. Note: Data limited to top 100 values per creative per day with 12-24 hour reporting delay.

Table: `ad_analytics_by_member_country`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | STRING |  |
| `member_country` (key) | STRING | Country URN identifier from demographic pivot (e.g., urn:li:country:us). Represents the country of LinkedIn members who engaged with ads. Resolve via geo API. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `action_clicks` | INTEGER | Count of clicks on Sponsored Messaging action buttons. |
| `ad_unit_clicks` | INTEGER | Count of clicks on ad units alongside Sponsored Messaging. |
| `approximate_unique_impressions` | INTEGER | Estimated unique members with at least one impression (≤92 days). |
| `card_clicks` | INTEGER | Count of clicks per carousel card (non-demographic pivots only). |
| `card_impressions` | INTEGER | Count of impressions per carousel card (non-demographic pivots only). |
| `clicks` | INTEGER | Count of chargeable clicks based on campaign objective. |
| `comment_likes` | INTEGER | Count of likes on comments to Sponsored Content. |
| `comments` | INTEGER | Count of comments on Sponsored Content. |
| `company_page_clicks` | INTEGER | Count of clicks to view the company's LinkedIn page. |
| `conversion_value_in_local_currency` | FLOAT | Conversion value in account's local currency (non-demographic pivots). |
| `cost_in_local_currency` | FLOAT | Total advertising cost in account's local currency. |
| `cost_in_usd` | FLOAT | Total advertising cost converted to USD. |
| `external_website_conversions` | INTEGER | Total conversions after clicking or viewing an ad. |
| `external_website_post_click_conversions` | INTEGER | Conversions specifically after clicking an ad. |
| `external_website_post_view_conversions` | INTEGER | Conversions specifically after viewing an ad. |
| `follows` | INTEGER | Count of follows from ads. |
| `full_screen_plays` | INTEGER | Count of full-screen video plays. |
| `impressions` | INTEGER | Count of ad impressions (or 'sends' for Sponsored Messaging). |
| `landing_page_clicks` | INTEGER | Count of clicks directing users to the creative's landing page. |
| `lead_generation_mail_contact_info_shares` | INTEGER | Count of contact info shares through Lead Gen forms. |
| `lead_generation_mail_interested_clicks` | INTEGER | Count of interest clicks in Sponsored Messaging. |
| `likes` | INTEGER | Count of likes on Sponsored Content. |
| `one_click_lead_form_opens` | INTEGER | Count of One Click Lead Gen form opens. |
| `one_click_leads` | INTEGER | Count of leads generated through One Click Lead Gen. |
| `opens` | INTEGER | Count of opens for Sponsored Messaging ads. |
| `other_engagements` | INTEGER | Count of other user interactions with the ad unit. |
| `sends` | INTEGER | Count of sends for Sponsored Messaging ads. |
| `shares` | INTEGER | Count of shares of Sponsored Content. |
| `text_url_clicks` | INTEGER | Count of clicks on links in Sponsored Messaging body text. |
| `total_engagements` | INTEGER | Count of all user interactions with the ad unit. |
| `video_completions` | INTEGER | Count of videos played 97-100% through. |
| `video_first_quartile_completions` | INTEGER | Count of videos played through first 25%. |
| `video_midpoint_completions` | INTEGER | Count of videos played through 50%. |
| `video_starts` | INTEGER | Count of video ads started by users. |
| `video_third_quartile_completions` | INTEGER | Count of videos played through 75%. |
| `video_views` | INTEGER | Count of videos playing ≥2 seconds at 50% in-view, or CTA click. |
| `viral_card_clicks` | INTEGER | Clicks per carousel card from viral impressions. |
| `viral_card_impressions` | INTEGER | Impressions per carousel card from viral shares. |
| `viral_clicks` | INTEGER | Clicks from user shares to their networks. |
| `viral_comment_likes` | INTEGER | Likes on comments from viral impressions. |
| `viral_comments` | INTEGER | Comments from viral impressions. |
| `viral_company_page_clicks` | INTEGER | Company page clicks from viral impressions. |
| `viral_external_website_conversions` | INTEGER | Total conversions from viral impressions. |
| `viral_external_website_post_click_conversions` | INTEGER | Click conversions from viral impressions. |
| `viral_external_website_post_view_conversions` | INTEGER | View conversions from viral impressions. |
| `viral_follows` | INTEGER | Follows from viral impressions. |
| `viral_full_screen_plays` | INTEGER | Full-screen video plays from viral impressions. |
| `viral_impressions` | INTEGER | Impressions from user shares to their networks. |
| `viral_landing_page_clicks` | INTEGER | Landing page clicks from viral impressions. |
| `viral_likes` | INTEGER | Likes from viral impressions. |
| `viral_one_click_lead_form_opens` | INTEGER | Lead form opens from viral impressions. |
| `viral_one_click_leads` | INTEGER | Leads generated from viral impressions. |
| `viral_other_engagements` | INTEGER | Other interactions from viral impressions. |
| `viral_shares` | INTEGER | Shares from viral impressions. |
| `viral_total_engagements` | INTEGER | All interactions from viral impressions. |
| `viral_video_completions` | INTEGER | Complete video views from viral impressions. |
| `viral_video_first_quartile_completions` | INTEGER | First 25% video views from viral impressions. |
| `viral_video_midpoint_completions` | INTEGER | 50% video views from viral impressions. |
| `viral_video_starts` | INTEGER | Video starts from viral impressions. |
| `viral_video_third_quartile_completions` | INTEGER | 75% video views from viral impressions. |
| `viral_video_views` | INTEGER | Standard video views from viral impressions. |

</details>

### Ad Analytics by Member Industry

Aggregates performance metrics by member industry demographic. Segments daily campaign performance by industry to identify vertical opportunities, optimize sector-specific targeting, and measure industry penetration for tailored messaging. Note: Data limited to top 100 values per creative per day with 12-24 hour reporting delay.

Table: `ad_analytics_by_member_industry`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | STRING |  |
| `member_industry` (key) | STRING | Industry URN identifier from demographic pivot (e.g., urn:li:industry:4). Represents the industry of LinkedIn members who engaged with ads. Resolve via industries API. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `action_clicks` | INTEGER | Count of clicks on Sponsored Messaging action buttons. |
| `ad_unit_clicks` | INTEGER | Count of clicks on ad units alongside Sponsored Messaging. |
| `approximate_unique_impressions` | INTEGER | Estimated unique members with at least one impression (≤92 days). |
| `card_clicks` | INTEGER | Count of clicks per carousel card (non-demographic pivots only). |
| `card_impressions` | INTEGER | Count of impressions per carousel card (non-demographic pivots only). |
| `clicks` | INTEGER | Count of chargeable clicks based on campaign objective. |
| `comment_likes` | INTEGER | Count of likes on comments to Sponsored Content. |
| `comments` | INTEGER | Count of comments on Sponsored Content. |
| `company_page_clicks` | INTEGER | Count of clicks to view the company's LinkedIn page. |
| `conversion_value_in_local_currency` | FLOAT | Conversion value in account's local currency (non-demographic pivots). |
| `cost_in_local_currency` | FLOAT | Total advertising cost in account's local currency. |
| `cost_in_usd` | FLOAT | Total advertising cost converted to USD. |
| `external_website_conversions` | INTEGER | Total conversions after clicking or viewing an ad. |
| `external_website_post_click_conversions` | INTEGER | Conversions specifically after clicking an ad. |
| `external_website_post_view_conversions` | INTEGER | Conversions specifically after viewing an ad. |
| `follows` | INTEGER | Count of follows from ads. |
| `full_screen_plays` | INTEGER | Count of full-screen video plays. |
| `impressions` | INTEGER | Count of ad impressions (or 'sends' for Sponsored Messaging). |
| `landing_page_clicks` | INTEGER | Count of clicks directing users to the creative's landing page. |
| `lead_generation_mail_contact_info_shares` | INTEGER | Count of contact info shares through Lead Gen forms. |
| `lead_generation_mail_interested_clicks` | INTEGER | Count of interest clicks in Sponsored Messaging. |
| `likes` | INTEGER | Count of likes on Sponsored Content. |
| `one_click_lead_form_opens` | INTEGER | Count of One Click Lead Gen form opens. |
| `one_click_leads` | INTEGER | Count of leads generated through One Click Lead Gen. |
| `opens` | INTEGER | Count of opens for Sponsored Messaging ads. |
| `other_engagements` | INTEGER | Count of other user interactions with the ad unit. |
| `sends` | INTEGER | Count of sends for Sponsored Messaging ads. |
| `shares` | INTEGER | Count of shares of Sponsored Content. |
| `text_url_clicks` | INTEGER | Count of clicks on links in Sponsored Messaging body text. |
| `total_engagements` | INTEGER | Count of all user interactions with the ad unit. |
| `video_completions` | INTEGER | Count of videos played 97-100% through. |
| `video_first_quartile_completions` | INTEGER | Count of videos played through first 25%. |
| `video_midpoint_completions` | INTEGER | Count of videos played through 50%. |
| `video_starts` | INTEGER | Count of video ads started by users. |
| `video_third_quartile_completions` | INTEGER | Count of videos played through 75%. |
| `video_views` | INTEGER | Count of videos playing ≥2 seconds at 50% in-view, or CTA click. |
| `viral_card_clicks` | INTEGER | Clicks per carousel card from viral impressions. |
| `viral_card_impressions` | INTEGER | Impressions per carousel card from viral shares. |
| `viral_clicks` | INTEGER | Clicks from user shares to their networks. |
| `viral_comment_likes` | INTEGER | Likes on comments from viral impressions. |
| `viral_comments` | INTEGER | Comments from viral impressions. |
| `viral_company_page_clicks` | INTEGER | Company page clicks from viral impressions. |
| `viral_external_website_conversions` | INTEGER | Total conversions from viral impressions. |
| `viral_external_website_post_click_conversions` | INTEGER | Click conversions from viral impressions. |
| `viral_external_website_post_view_conversions` | INTEGER | View conversions from viral impressions. |
| `viral_follows` | INTEGER | Follows from viral impressions. |
| `viral_full_screen_plays` | INTEGER | Full-screen video plays from viral impressions. |
| `viral_impressions` | INTEGER | Impressions from user shares to their networks. |
| `viral_landing_page_clicks` | INTEGER | Landing page clicks from viral impressions. |
| `viral_likes` | INTEGER | Likes from viral impressions. |
| `viral_one_click_lead_form_opens` | INTEGER | Lead form opens from viral impressions. |
| `viral_one_click_leads` | INTEGER | Leads generated from viral impressions. |
| `viral_other_engagements` | INTEGER | Other interactions from viral impressions. |
| `viral_shares` | INTEGER | Shares from viral impressions. |
| `viral_total_engagements` | INTEGER | All interactions from viral impressions. |
| `viral_video_completions` | INTEGER | Complete video views from viral impressions. |
| `viral_video_first_quartile_completions` | INTEGER | First 25% video views from viral impressions. |
| `viral_video_midpoint_completions` | INTEGER | 50% video views from viral impressions. |
| `viral_video_starts` | INTEGER | Video starts from viral impressions. |
| `viral_video_third_quartile_completions` | INTEGER | 75% video views from viral impressions. |
| `viral_video_views` | INTEGER | Standard video views from viral impressions. |

</details>

### Ad Analytics by Member Job Function

Aggregates performance metrics by member job function demographic. Segments daily campaign performance by job function to identify engaged professional roles, optimize role-based targeting, and measure functional area penetration for persona-based marketing. Note: Data limited to top 100 values per creative per day with 12-24 hour reporting delay.

Table: `ad_analytics_by_member_job_function`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | STRING |  |
| `member_job_function` (key) | STRING | Job function URN identifier from demographic pivot (e.g., urn:li:function:8). Represents the job function category of LinkedIn members who engaged with ads. Resolve via functions API. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `action_clicks` | INTEGER | Count of clicks on Sponsored Messaging action buttons. |
| `ad_unit_clicks` | INTEGER | Count of clicks on ad units alongside Sponsored Messaging. |
| `approximate_unique_impressions` | INTEGER | Estimated unique members with at least one impression (≤92 days). |
| `card_clicks` | INTEGER | Count of clicks per carousel card (non-demographic pivots only). |
| `card_impressions` | INTEGER | Count of impressions per carousel card (non-demographic pivots only). |
| `clicks` | INTEGER | Count of chargeable clicks based on campaign objective. |
| `comment_likes` | INTEGER | Count of likes on comments to Sponsored Content. |
| `comments` | INTEGER | Count of comments on Sponsored Content. |
| `company_page_clicks` | INTEGER | Count of clicks to view the company's LinkedIn page. |
| `conversion_value_in_local_currency` | FLOAT | Conversion value in account's local currency (non-demographic pivots). |
| `cost_in_local_currency` | FLOAT | Total advertising cost in account's local currency. |
| `cost_in_usd` | FLOAT | Total advertising cost converted to USD. |
| `external_website_conversions` | INTEGER | Total conversions after clicking or viewing an ad. |
| `external_website_post_click_conversions` | INTEGER | Conversions specifically after clicking an ad. |
| `external_website_post_view_conversions` | INTEGER | Conversions specifically after viewing an ad. |
| `follows` | INTEGER | Count of follows from ads. |
| `full_screen_plays` | INTEGER | Count of full-screen video plays. |
| `impressions` | INTEGER | Count of ad impressions (or 'sends' for Sponsored Messaging). |
| `landing_page_clicks` | INTEGER | Count of clicks directing users to the creative's landing page. |
| `lead_generation_mail_contact_info_shares` | INTEGER | Count of contact info shares through Lead Gen forms. |
| `lead_generation_mail_interested_clicks` | INTEGER | Count of interest clicks in Sponsored Messaging. |
| `likes` | INTEGER | Count of likes on Sponsored Content. |
| `one_click_lead_form_opens` | INTEGER | Count of One Click Lead Gen form opens. |
| `one_click_leads` | INTEGER | Count of leads generated through One Click Lead Gen. |
| `opens` | INTEGER | Count of opens for Sponsored Messaging ads. |
| `other_engagements` | INTEGER | Count of other user interactions with the ad unit. |
| `sends` | INTEGER | Count of sends for Sponsored Messaging ads. |
| `shares` | INTEGER | Count of shares of Sponsored Content. |
| `text_url_clicks` | INTEGER | Count of clicks on links in Sponsored Messaging body text. |
| `total_engagements` | INTEGER | Count of all user interactions with the ad unit. |
| `video_completions` | INTEGER | Count of videos played 97-100% through. |
| `video_first_quartile_completions` | INTEGER | Count of videos played through first 25%. |
| `video_midpoint_completions` | INTEGER | Count of videos played through 50%. |
| `video_starts` | INTEGER | Count of video ads started by users. |
| `video_third_quartile_completions` | INTEGER | Count of videos played through 75%. |
| `video_views` | INTEGER | Count of videos playing ≥2 seconds at 50% in-view, or CTA click. |
| `viral_card_clicks` | INTEGER | Clicks per carousel card from viral impressions. |
| `viral_card_impressions` | INTEGER | Impressions per carousel card from viral shares. |
| `viral_clicks` | INTEGER | Clicks from user shares to their networks. |
| `viral_comment_likes` | INTEGER | Likes on comments from viral impressions. |
| `viral_comments` | INTEGER | Comments from viral impressions. |
| `viral_company_page_clicks` | INTEGER | Company page clicks from viral impressions. |
| `viral_external_website_conversions` | INTEGER | Total conversions from viral impressions. |
| `viral_external_website_post_click_conversions` | INTEGER | Click conversions from viral impressions. |
| `viral_external_website_post_view_conversions` | INTEGER | View conversions from viral impressions. |
| `viral_follows` | INTEGER | Follows from viral impressions. |
| `viral_full_screen_plays` | INTEGER | Full-screen video plays from viral impressions. |
| `viral_impressions` | INTEGER | Impressions from user shares to their networks. |
| `viral_landing_page_clicks` | INTEGER | Landing page clicks from viral impressions. |
| `viral_likes` | INTEGER | Likes from viral impressions. |
| `viral_one_click_lead_form_opens` | INTEGER | Lead form opens from viral impressions. |
| `viral_one_click_leads` | INTEGER | Leads generated from viral impressions. |
| `viral_other_engagements` | INTEGER | Other interactions from viral impressions. |
| `viral_shares` | INTEGER | Shares from viral impressions. |
| `viral_total_engagements` | INTEGER | All interactions from viral impressions. |
| `viral_video_completions` | INTEGER | Complete video views from viral impressions. |
| `viral_video_first_quartile_completions` | INTEGER | First 25% video views from viral impressions. |
| `viral_video_midpoint_completions` | INTEGER | 50% video views from viral impressions. |
| `viral_video_starts` | INTEGER | Video starts from viral impressions. |
| `viral_video_third_quartile_completions` | INTEGER | 75% video views from viral impressions. |
| `viral_video_views` | INTEGER | Standard video views from viral impressions. |

</details>

### Ad Analytics by Member Job Title

Aggregates performance metrics by member job title demographic. Segments daily campaign performance by job title to identify high-value decision-maker roles, optimize seniority-based targeting, and measure title-level penetration for precise audience targeting. Note: Data limited to top 100 values per creative per day with 12-24 hour reporting delay.

Table: `ad_analytics_by_member_job_title`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | STRING |  |
| `member_job_title` (key) | STRING | Job title URN identifier from demographic pivot (e.g., urn:li:title:9). Represents the job title of LinkedIn members who engaged with ads. Resolve via titles API. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `action_clicks` | INTEGER | Count of clicks on Sponsored Messaging action buttons. |
| `ad_unit_clicks` | INTEGER | Count of clicks on ad units alongside Sponsored Messaging. |
| `approximate_unique_impressions` | INTEGER | Estimated unique members with at least one impression (≤92 days). |
| `card_clicks` | INTEGER | Count of clicks per carousel card (non-demographic pivots only). |
| `card_impressions` | INTEGER | Count of impressions per carousel card (non-demographic pivots only). |
| `clicks` | INTEGER | Count of chargeable clicks based on campaign objective. |
| `comment_likes` | INTEGER | Count of likes on comments to Sponsored Content. |
| `comments` | INTEGER | Count of comments on Sponsored Content. |
| `company_page_clicks` | INTEGER | Count of clicks to view the company's LinkedIn page. |
| `conversion_value_in_local_currency` | FLOAT | Conversion value in account's local currency (non-demographic pivots). |
| `cost_in_local_currency` | FLOAT | Total advertising cost in account's local currency. |
| `cost_in_usd` | FLOAT | Total advertising cost converted to USD. |
| `external_website_conversions` | INTEGER | Total conversions after clicking or viewing an ad. |
| `external_website_post_click_conversions` | INTEGER | Conversions specifically after clicking an ad. |
| `external_website_post_view_conversions` | INTEGER | Conversions specifically after viewing an ad. |
| `follows` | INTEGER | Count of follows from ads. |
| `full_screen_plays` | INTEGER | Count of full-screen video plays. |
| `impressions` | INTEGER | Count of ad impressions (or 'sends' for Sponsored Messaging). |
| `landing_page_clicks` | INTEGER | Count of clicks directing users to the creative's landing page. |
| `lead_generation_mail_contact_info_shares` | INTEGER | Count of contact info shares through Lead Gen forms. |
| `lead_generation_mail_interested_clicks` | INTEGER | Count of interest clicks in Sponsored Messaging. |
| `likes` | INTEGER | Count of likes on Sponsored Content. |
| `one_click_lead_form_opens` | INTEGER | Count of One Click Lead Gen form opens. |
| `one_click_leads` | INTEGER | Count of leads generated through One Click Lead Gen. |
| `opens` | INTEGER | Count of opens for Sponsored Messaging ads. |
| `other_engagements` | INTEGER | Count of other user interactions with the ad unit. |
| `sends` | INTEGER | Count of sends for Sponsored Messaging ads. |
| `shares` | INTEGER | Count of shares of Sponsored Content. |
| `text_url_clicks` | INTEGER | Count of clicks on links in Sponsored Messaging body text. |
| `total_engagements` | INTEGER | Count of all user interactions with the ad unit. |
| `video_completions` | INTEGER | Count of videos played 97-100% through. |
| `video_first_quartile_completions` | INTEGER | Count of videos played through first 25%. |
| `video_midpoint_completions` | INTEGER | Count of videos played through 50%. |
| `video_starts` | INTEGER | Count of video ads started by users. |
| `video_third_quartile_completions` | INTEGER | Count of videos played through 75%. |
| `video_views` | INTEGER | Count of videos playing ≥2 seconds at 50% in-view, or CTA click. |
| `viral_card_clicks` | INTEGER | Clicks per carousel card from viral impressions. |
| `viral_card_impressions` | INTEGER | Impressions per carousel card from viral shares. |
| `viral_clicks` | INTEGER | Clicks from user shares to their networks. |
| `viral_comment_likes` | INTEGER | Likes on comments from viral impressions. |
| `viral_comments` | INTEGER | Comments from viral impressions. |
| `viral_company_page_clicks` | INTEGER | Company page clicks from viral impressions. |
| `viral_external_website_conversions` | INTEGER | Total conversions from viral impressions. |
| `viral_external_website_post_click_conversions` | INTEGER | Click conversions from viral impressions. |
| `viral_external_website_post_view_conversions` | INTEGER | View conversions from viral impressions. |
| `viral_follows` | INTEGER | Follows from viral impressions. |
| `viral_full_screen_plays` | INTEGER | Full-screen video plays from viral impressions. |
| `viral_impressions` | INTEGER | Impressions from user shares to their networks. |
| `viral_landing_page_clicks` | INTEGER | Landing page clicks from viral impressions. |
| `viral_likes` | INTEGER | Likes from viral impressions. |
| `viral_one_click_lead_form_opens` | INTEGER | Lead form opens from viral impressions. |
| `viral_one_click_leads` | INTEGER | Leads generated from viral impressions. |
| `viral_other_engagements` | INTEGER | Other interactions from viral impressions. |
| `viral_shares` | INTEGER | Shares from viral impressions. |
| `viral_total_engagements` | INTEGER | All interactions from viral impressions. |
| `viral_video_completions` | INTEGER | Complete video views from viral impressions. |
| `viral_video_first_quartile_completions` | INTEGER | First 25% video views from viral impressions. |
| `viral_video_midpoint_completions` | INTEGER | 50% video views from viral impressions. |
| `viral_video_starts` | INTEGER | Video starts from viral impressions. |
| `viral_video_third_quartile_completions` | INTEGER | 75% video views from viral impressions. |
| `viral_video_views` | INTEGER | Standard video views from viral impressions. |

</details>

### Ad Analytics by Member Region

Aggregates performance metrics by member region demographic. Segments daily campaign performance by geographic region to identify sub-national opportunities, optimize regional targeting within countries, and measure local market penetration. Note: Data limited to top 100 values per creative per day with 12-24 hour reporting delay.

Table: `ad_analytics_by_member_region`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | STRING |  |
| `member_region` (key) | STRING | Region URN identifier from demographic pivot (e.g., urn:li:region:104565322). Represents the geographic region of LinkedIn members who engaged with ads. Resolve via geo API. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `action_clicks` | INTEGER | Count of clicks on Sponsored Messaging action buttons. |
| `ad_unit_clicks` | INTEGER | Count of clicks on ad units alongside Sponsored Messaging. |
| `approximate_unique_impressions` | INTEGER | Estimated unique members with at least one impression (≤92 days). |
| `card_clicks` | INTEGER | Count of clicks per carousel card (non-demographic pivots only). |
| `card_impressions` | INTEGER | Count of impressions per carousel card (non-demographic pivots only). |
| `clicks` | INTEGER | Count of chargeable clicks based on campaign objective. |
| `comment_likes` | INTEGER | Count of likes on comments to Sponsored Content. |
| `comments` | INTEGER | Count of comments on Sponsored Content. |
| `company_page_clicks` | INTEGER | Count of clicks to view the company's LinkedIn page. |
| `conversion_value_in_local_currency` | FLOAT | Conversion value in account's local currency (non-demographic pivots). |
| `cost_in_local_currency` | FLOAT | Total advertising cost in account's local currency. |
| `cost_in_usd` | FLOAT | Total advertising cost converted to USD. |
| `external_website_conversions` | INTEGER | Total conversions after clicking or viewing an ad. |
| `external_website_post_click_conversions` | INTEGER | Conversions specifically after clicking an ad. |
| `external_website_post_view_conversions` | INTEGER | Conversions specifically after viewing an ad. |
| `follows` | INTEGER | Count of follows from ads. |
| `full_screen_plays` | INTEGER | Count of full-screen video plays. |
| `impressions` | INTEGER | Count of ad impressions (or 'sends' for Sponsored Messaging). |
| `landing_page_clicks` | INTEGER | Count of clicks directing users to the creative's landing page. |
| `lead_generation_mail_contact_info_shares` | INTEGER | Count of contact info shares through Lead Gen forms. |
| `lead_generation_mail_interested_clicks` | INTEGER | Count of interest clicks in Sponsored Messaging. |
| `likes` | INTEGER | Count of likes on Sponsored Content. |
| `one_click_lead_form_opens` | INTEGER | Count of One Click Lead Gen form opens. |
| `one_click_leads` | INTEGER | Count of leads generated through One Click Lead Gen. |
| `opens` | INTEGER | Count of opens for Sponsored Messaging ads. |
| `other_engagements` | INTEGER | Count of other user interactions with the ad unit. |
| `sends` | INTEGER | Count of sends for Sponsored Messaging ads. |
| `shares` | INTEGER | Count of shares of Sponsored Content. |
| `text_url_clicks` | INTEGER | Count of clicks on links in Sponsored Messaging body text. |
| `total_engagements` | INTEGER | Count of all user interactions with the ad unit. |
| `video_completions` | INTEGER | Count of videos played 97-100% through. |
| `video_first_quartile_completions` | INTEGER | Count of videos played through first 25%. |
| `video_midpoint_completions` | INTEGER | Count of videos played through 50%. |
| `video_starts` | INTEGER | Count of video ads started by users. |
| `video_third_quartile_completions` | INTEGER | Count of videos played through 75%. |
| `video_views` | INTEGER | Count of videos playing ≥2 seconds at 50% in-view, or CTA click. |
| `viral_card_clicks` | INTEGER | Clicks per carousel card from viral impressions. |
| `viral_card_impressions` | INTEGER | Impressions per carousel card from viral shares. |
| `viral_clicks` | INTEGER | Clicks from user shares to their networks. |
| `viral_comment_likes` | INTEGER | Likes on comments from viral impressions. |
| `viral_comments` | INTEGER | Comments from viral impressions. |
| `viral_company_page_clicks` | INTEGER | Company page clicks from viral impressions. |
| `viral_external_website_conversions` | INTEGER | Total conversions from viral impressions. |
| `viral_external_website_post_click_conversions` | INTEGER | Click conversions from viral impressions. |
| `viral_external_website_post_view_conversions` | INTEGER | View conversions from viral impressions. |
| `viral_follows` | INTEGER | Follows from viral impressions. |
| `viral_full_screen_plays` | INTEGER | Full-screen video plays from viral impressions. |
| `viral_impressions` | INTEGER | Impressions from user shares to their networks. |
| `viral_landing_page_clicks` | INTEGER | Landing page clicks from viral impressions. |
| `viral_likes` | INTEGER | Likes from viral impressions. |
| `viral_one_click_lead_form_opens` | INTEGER | Lead form opens from viral impressions. |
| `viral_one_click_leads` | INTEGER | Leads generated from viral impressions. |
| `viral_other_engagements` | INTEGER | Other interactions from viral impressions. |
| `viral_shares` | INTEGER | Shares from viral impressions. |
| `viral_total_engagements` | INTEGER | All interactions from viral impressions. |
| `viral_video_completions` | INTEGER | Complete video views from viral impressions. |
| `viral_video_first_quartile_completions` | INTEGER | First 25% video views from viral impressions. |
| `viral_video_midpoint_completions` | INTEGER | 50% video views from viral impressions. |
| `viral_video_starts` | INTEGER | Video starts from viral impressions. |
| `viral_video_third_quartile_completions` | INTEGER | 75% video views from viral impressions. |
| `viral_video_views` | INTEGER | Standard video views from viral impressions. |

</details>

<!-- End of the pre-built reports -->

## Troubleshooting

<details>

<summary>Connection Issues</summary>

* Verify that your LinkedIn account has Campaign Manager access
* Check that you have appropriate permissions (Account Manager or Campaign Manager role)
* Ensure your account is not suspended or restricted
* Try disconnecting and reconnecting the LinkedIn authorization
* Verify that you're using the correct LinkedIn account with access to the desired ad accounts

</details>

<details>

<summary>Missing Data</summary>

* Campaign and creative data requires campaigns to have been active and serving
* Demographic breakdowns may be limited for campaigns with small audience sizes (privacy protection)
* Conversion data requires proper LinkedIn Insight Tag implementation
* Historical data depends on when campaigns were created and started serving
* Reference data (job functions, industries, titles) is standardized by LinkedIn and may not include all variations

</details>

<details>

<summary>Metric Discrepancies</summary>

* Slight differences between LinkedIn Campaign Manager and QUANTI data can occur due to:
  * Time zone differences (LinkedIn uses Pacific Time)
  * Data aggregation timing
  * Currency conversions
  * Viral metrics being calculated differently
* Demographic breakdowns sum to campaign totals but individual members may be counted in multiple demographic segments

</details>

<details>

<summary>Need Help?</summary>

Contact QUANTI support at [support@quanti.io](mailto:support@quanti.io) or consult our comprehensive documentation at [www.quanti.io/learn](https://www.quanti.io/learn)

</details>
