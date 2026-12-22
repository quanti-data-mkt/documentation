---
description: 'Follow our setup guide to connect Amazon Ads to QUANTI:'
---

# Amazon Ads

{% hint style="info" %}
Amazon Ads allows advertisers to promote their products and brands across Amazon's ecosystem. QUANTI: connects to the **Amazon Advertising API v3** and retrieves daily performance data for four ad product types: **Sponsored Products (SP)**, **Sponsored Brands (SB)**, **Sponsored Display (SD)**, and **Sponsored Television (ST)**.
{% endhint %}

***

## Prerequisites

* An active Amazon Advertising account with at least one Ad Profile
* Advertising API access enabled on your account
* The user authorizing the connector must have **Administrator** or **Manager** access on the profiles to be connected

***

## Authentication

Amazon Ads uses **OAuth 2.0**. During connector setup, you will be redirected to Amazon's login page to grant QUANTI: access to your advertising data. Only the `advertising::campaign_management` scope is requested.

***

## Setup Instructions

{% stepper %}
{% step %}
**Connect your Amazon Ads account**

Click **Connect** and sign in to Amazon. Authorize QUANTI: to access your advertising data. You will be redirected back automatically after granting permissions.
{% endstep %}

{% step %}
**Select Ad Profiles**

Choose the Ad Profiles (advertising accounts) you want to sync. Each profile corresponds to a marketplace (e.g. amazon.fr, amazon.de). You can select multiple profiles.
{% endstep %}

{% step %}
**Select pre-built reports**

Choose the reports to activate. Reports are organized by ad product type: Sponsored Products, Sponsored Brands, Sponsored Display, and Sponsored Television. You can also activate dimension (history) tables to enrich your campaign metadata.
{% endstep %}

{% step %}
**Configure scheduling**

Set the sync frequency, time, and lookback window. See [Scheduling](#scheduling) for details.
{% endstep %}
{% endstepper %}

***

## Data Model

```mermaid
erDiagram
    account_history {
        STRING profile_id PK
        STRING country_code PK
        STRING account_info_id PK
        STRING account_info_name PK
        STRING account_info_type PK
        STRING currency_code
        STRING timezone
        FLOAT daily_budget
    }

    sp_campaign_history {
        STRING campaign_id PK
        STRING extended_data_last_update_date_time PK
        STRING name
        STRING state
        STRING targeting_type
        FLOAT budget_budget
        STRING dynamic_bidding_strategy
    }
    sp_ad_group_history {
        STRING ad_group_id PK
        STRING campaign_id FK
        STRING name
        STRING state
        FLOAT default_bid
    }
    sp_keyword_history {
        STRING keyword_id PK
        STRING ad_group_id FK
        STRING keyword_text
        STRING match_type
        FLOAT bid
    }
    sp_product_ad_history {
        STRING ad_id PK
        STRING ad_group_id FK
        STRING asin
        STRING sku
        STRING state
    }
    sp_targeting_clause_history {
        STRING targeting_clause_id PK
        STRING ad_group_id FK
        STRING expression_type
        FLOAT bid
        STRING state
    }

    sp_campaign_report {
        DATE date PK
        STRING campaign_id PK
        INTEGER impressions
        INTEGER clicks
        FLOAT cost
        INTEGER purchases7d
        FLOAT sales7d
        FLOAT top_of_search_impression_share
    }
    sp_adgroup_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_group_id PK
        INTEGER impressions
        INTEGER clicks
        FLOAT cost
        INTEGER purchases7d
        FLOAT sales7d
    }
    sp_advertised_product_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_group_id PK
        STRING advertised_asin PK
        INTEGER impressions
        INTEGER clicks
        FLOAT cost
        INTEGER purchases7d
        FLOAT sales7d
    }
    sp_campaign_placement_report {
        DATE date PK
        STRING campaign_id PK
        STRING placement PK
        INTEGER impressions
        INTEGER clicks
        FLOAT cost
        INTEGER purchases7d
    }
    sp_search_term_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_group_id PK
        STRING keyword_id PK
        STRING search_term PK
        STRING match_type
        INTEGER impressions
        FLOAT cost
        FLOAT acos_clicks7d
        FLOAT roas_clicks7d
    }
    sp_targeting_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_group_id PK
        STRING targeting_id PK
        STRING targeting_expression
        INTEGER impressions
        FLOAT cost
        INTEGER purchases7d
    }
    sp_purchased_product_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_group_id PK
        STRING advertised_asin PK
        STRING purchased_asin PK
        INTEGER purchases7d
        FLOAT sales7d
    }
    sp_gross_and_invalids_report {
        DATE date PK
        STRING campaign_id PK
        INTEGER gross_impressions
        INTEGER gross_clicks
        INTEGER invalid_impressions
        INTEGER invalid_clicks
    }

    sb_campaign_history {
        STRING campaign_id PK
        STRING extended_data_last_update_date PK
        STRING name
        STRING state
        FLOAT budget
        STRING cost_type
        STRING goal
    }
    sb_ad_group_history {
        STRING ad_group_id PK
        STRING campaign_id FK
        STRING name
        STRING state
    }
    sb_keyword_history {
        STRING keyword_id PK
        STRING ad_group_id FK
        STRING keyword_text
        STRING match_type
        FLOAT bid
    }
    sb_ad_history {
        STRING ad_id PK
        STRING campaign_id FK
        STRING ad_group_id
        STRING state
    }
    sb_creative_history {
        STRING creative_id PK
        STRING campaign_id FK
        STRING headline
        STRING landing_page
    }

    sb_campaign_report {
        DATE date PK
        STRING campaign_id PK
        INTEGER impressions
        INTEGER clicks
        FLOAT cost
        INTEGER purchases
        FLOAT sales
        INTEGER new_to_brand_purchases
        FLOAT new_to_brand_sales
        FLOAT top_of_search_impression_share
        INTEGER video_complete_views
    }
    sb_adgroup_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_group_id PK
        INTEGER impressions
        INTEGER clicks
        FLOAT cost
        INTEGER purchases
        FLOAT sales
    }
    sb_ad_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_id PK
        INTEGER impressions
        INTEGER clicks
        FLOAT cost
        INTEGER purchases
        FLOAT sales
    }
    sb_campaign_placement_report {
        DATE date PK
        STRING campaign_id PK
        STRING placement PK
        INTEGER impressions
        INTEGER clicks
        FLOAT cost
        INTEGER purchases
    }
    sb_search_term_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_group_id PK
        STRING keyword_id PK
        STRING search_term PK
        INTEGER impressions
        FLOAT cost
        INTEGER purchases
        FLOAT sales
    }
    sb_targeting_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_group_id PK
        STRING targeting_id PK
        INTEGER impressions
        FLOAT cost
        INTEGER purchases
    }
    sb_purchased_product_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_group_id PK
        STRING advertised_asin PK
        STRING purchased_asin PK
        INTEGER purchases
        FLOAT sales
    }
    sb_gross_and_invalids_report {
        DATE date PK
        STRING campaign_id PK
        INTEGER gross_impressions
        INTEGER gross_clicks
        INTEGER invalid_impressions
        INTEGER invalid_clicks
    }

    sd_campaign_history {
        STRING campaign_id PK
        STRING name
        STRING state
        FLOAT budget
        STRING tactic
        STRING cost_type
    }
    sd_ad_group_history {
        STRING ad_group_id PK
        STRING campaign_id FK
        STRING name
        STRING state
        FLOAT default_bid
    }
    sd_product_ad_history {
        STRING ad_id PK
        STRING campaign_id FK
        STRING ad_group_id
        STRING asin
        STRING state
    }
    sd_targeting_history {
        STRING targeting_id PK
        STRING campaign_id FK
        STRING ad_group_id
        STRING expression
        FLOAT bid
    }

    sd_campaign_report {
        DATE date PK
        STRING campaign_id PK
        INTEGER impressions
        INTEGER clicks
        FLOAT cost
        FLOAT sales
        INTEGER purchases
        FLOAT sales_clicks
        INTEGER purchases_clicks
        INTEGER add_to_cart
        INTEGER new_to_brand_purchases
    }
    sd_advertised_product_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_group_id PK
        STRING advertised_asin PK
        INTEGER impressions
        INTEGER clicks
        FLOAT cost
        FLOAT sales
    }
    sd_campaign_target_report {
        DATE date PK
        STRING campaign_id PK
        STRING targeting_expression PK
        INTEGER impressions
        INTEGER clicks
        FLOAT cost
        FLOAT sales
    }
    sd_targeting_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_group_id PK
        STRING targeting_id PK
        INTEGER impressions
        FLOAT cost
        FLOAT sales
    }
    sd_purchased_product_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_group_id PK
        STRING advertised_asin PK
        STRING purchased_asin PK
        INTEGER purchases
        FLOAT sales
    }
    sd_gross_and_invalids_report {
        DATE date PK
        STRING campaign_id PK
        INTEGER gross_impressions
        INTEGER gross_clicks
        INTEGER invalid_impressions
        INTEGER invalid_clicks
    }

    st_campaign_history {
        STRING campaign_id PK
        STRING extended_data_last_update_date PK
        STRING name
        STRING state
        STRING cost_type
        STRING targeting_type
        FLOAT budget_settings_budget_budget_value_amount
    }
    st_ad_group_history {
        STRING ad_group_id PK
        STRING campaign_id FK
        STRING name
        STRING state
    }
    st_ad_history {
        STRING ad_id PK
        STRING campaign_id FK
        STRING ad_group_id
        STRING state
    }
    st_targeting_history {
        STRING targeting_id PK
        STRING campaign_id FK
        STRING ad_group_id
        STRING expression
    }

    st_campaign_report {
        DATE date PK
        STRING campaign_id PK
        INTEGER impressions
        INTEGER clicks
        FLOAT cost
        FLOAT cost_per_thousand_impressions
        INTEGER reach
        INTEGER household_reach
        FLOAT frequency_average
        INTEGER purchases
        FLOAT sales
        INTEGER new_to_brand_purchases
        FLOAT roas
    }
    st_adgroup_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_group_id PK
        INTEGER impressions
        INTEGER clicks
        FLOAT cost
        INTEGER reach
        INTEGER purchases
        FLOAT sales
    }
    st_targeting_report {
        DATE date PK
        STRING campaign_id PK
        STRING ad_group_id PK
        STRING targeting_id PK
        INTEGER impressions
        FLOAT cost
        INTEGER reach
        INTEGER purchases
    }

    sp_campaign_history ||--o{ sp_ad_group_history : "campaign_id"
    sp_campaign_history ||--o{ sp_campaign_report : "campaign_id"
    sp_campaign_history ||--o{ sp_campaign_placement_report : "campaign_id"
    sp_campaign_history ||--o{ sp_gross_and_invalids_report : "campaign_id"
    sp_ad_group_history ||--o{ sp_keyword_history : "ad_group_id"
    sp_ad_group_history ||--o{ sp_product_ad_history : "ad_group_id"
    sp_ad_group_history ||--o{ sp_targeting_clause_history : "ad_group_id"
    sp_ad_group_history ||--o{ sp_adgroup_report : "ad_group_id"
    sp_ad_group_history ||--o{ sp_advertised_product_report : "ad_group_id"
    sp_ad_group_history ||--o{ sp_search_term_report : "ad_group_id"
    sp_ad_group_history ||--o{ sp_targeting_report : "ad_group_id"
    sp_ad_group_history ||--o{ sp_purchased_product_report : "ad_group_id"

    sb_campaign_history ||--o{ sb_ad_group_history : "campaign_id"
    sb_campaign_history ||--o{ sb_ad_history : "campaign_id"
    sb_campaign_history ||--o{ sb_creative_history : "campaign_id"
    sb_campaign_history ||--o{ sb_campaign_report : "campaign_id"
    sb_campaign_history ||--o{ sb_campaign_placement_report : "campaign_id"
    sb_campaign_history ||--o{ sb_gross_and_invalids_report : "campaign_id"
    sb_ad_group_history ||--o{ sb_keyword_history : "ad_group_id"
    sb_ad_group_history ||--o{ sb_adgroup_report : "ad_group_id"
    sb_ad_group_history ||--o{ sb_search_term_report : "ad_group_id"
    sb_ad_group_history ||--o{ sb_targeting_report : "ad_group_id"
    sb_ad_group_history ||--o{ sb_purchased_product_report : "ad_group_id"
    sb_ad_history ||--o{ sb_ad_report : "ad_id"

    sd_campaign_history ||--o{ sd_ad_group_history : "campaign_id"
    sd_campaign_history ||--o{ sd_campaign_report : "campaign_id"
    sd_campaign_history ||--o{ sd_campaign_target_report : "campaign_id"
    sd_campaign_history ||--o{ sd_gross_and_invalids_report : "campaign_id"
    sd_ad_group_history ||--o{ sd_product_ad_history : "ad_group_id"
    sd_ad_group_history ||--o{ sd_targeting_history : "ad_group_id"
    sd_ad_group_history ||--o{ sd_advertised_product_report : "ad_group_id"
    sd_ad_group_history ||--o{ sd_targeting_report : "ad_group_id"
    sd_ad_group_history ||--o{ sd_purchased_product_report : "ad_group_id"

    st_campaign_history ||--o{ st_ad_group_history : "campaign_id"
    st_campaign_history ||--o{ st_campaign_report : "campaign_id"
    st_ad_group_history ||--o{ st_ad_history : "ad_group_id"
    st_ad_group_history ||--o{ st_targeting_history : "ad_group_id"
    st_ad_group_history ||--o{ st_adgroup_report : "ad_group_id"
    st_ad_group_history ||--o{ st_targeting_report : "ad_group_id"
```

<a href="https://dbdiagram.io/e/6acdf7d110dbb6efb5e263d6/6acdfa80e308025ea5dc51c3" class="button primary" data-icon="table-tree">Open in dbdiagram</a>

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 44 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Account History

Amazon Advertising profiles (accounts) selected during connector setup. Amazon Advertising profiles (accounts) selected during connector setup.

Table: `account_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `profile_id` (key) | STRING |  |
| `country_code` (key) | STRING |  |
| `currency_code` (key) | STRING | The currency used for all monetary values for entities under this profile. |
| `timezone` (key) | STRING | The time zone used for all date-based campaign management and reporting for this profile. |
| `account_info_marketplace_string_id` (key) | STRING | The identifier of the marketplace to which the account is associated. |
| `account_info_id` (key) | STRING | Identifier for sellers and vendors. Not unique: may be the same across marketplaces. |
| `account_info_type` (key) | STRING |  |
| `account_info_name` (key) | STRING | Account name. Not currently populated for sellers. |
| `account_info_sub_type` (key) | STRING | The account subtype. |
| `account_info_valid_payment_method` (key) | STRING | Only present for vendors: whether the advertiser has set up a valid payment method. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `daily_budget` | FLOAT | Daily budget of the profile. Applies to Sponsored Products campaigns for seller type accounts only; not supported for vendor type accounts. |

</details>

### SB Ad Group History

Historical record of Sponsored Brands ad groups with configuration, serving status, metadata. Historical record of Sponsored Brands ad groups with configuration, serving status, metadata.

Table: `sb_ad_group_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_group_id` (key) | STRING | Unique numerical ID of the ad group. |
| `extended_data_last_update_date` (key) | STRING |  |
| `campaign_id` | STRING | The ID associated with a campaign. |
| `name` | STRING | The name of the ad group. |
| `state` | STRING |  |
| `extended_data_serving_status` | STRING |  |
| `extended_data_serving_status_details` | STRING | The serving status reasons of the entity. |
| `extended_data_creation_date` | STRING |  |

</details>

### SB Ad History

Historical record of Sponsored Brands ads with configuration, creative properties, landing pages, metadata. Historical record of Sponsored Brands ads with configuration, creative properties, landing pages, metadata.

Table: `sb_ad_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_id` (key) | STRING | Unique numerical ID of the ad. |
| `extended_data_last_update_date` (key) | STRING |  |
| `campaign_id` | STRING | The ID associated with a campaign. |
| `ad_group_id` | STRING | Unique numerical ID of the ad group. |
| `name` | STRING | The name of the ad. |
| `state` | STRING |  |
| `landing_page_page_type` | STRING | The type of landing page: PRODUCT_LIST, STORE, CUSTOM_URL or DETAIL_PAGE. |
| `landing_page_url` | STRING | The URL of the landing page. |
| `landing_page_asins` | STRING | The list of ASINs on the landing page when the landing page type is PRODUCT_LIST. |
| `extended_data_serving_status` | STRING |  |
| `extended_data_serving_status_details` | STRING | The serving status reasons of the entity. |
| `extended_data_creation_date` | STRING |  |

</details>

### SB Campaign History

Historical record of Sponsored Brands campaigns with budget, bidding strategy, goals, metadata. Historical record of Sponsored Brands campaigns with budget, bidding strategy, goals, metadata.

Table: `sb_campaign_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | STRING | The ID associated with a campaign. |
| `extended_data_last_update_date` (key) | STRING |  |
| `name` | STRING | The name of the campaign. |
| `state` | STRING |  |
| `budget_type` | STRING |  |
| `start_date` | DATE | Date the campaign starts, in the format YYYY-MM-DD. |
| `end_date` | DATE | Date the campaign ends, in the format YYYY-MM-DD. |
| `portfolio_id` | STRING | The portfolio the campaign is associated with. |
| `brand_entity_id` | STRING | Brand entity identifier. Only required for sellers; retrievable with GET /brands. |
| `is_multi_ad_groups_enabled` | STRING |  |
| `goal` | STRING | Goal type that helps drive campaign performance. Defaults to PAGE_VISIT when none is selected. |
| `product_location` | STRING |  |
| `cost_type` | STRING | Determines how the campaign will bid and charge. One of `vCPM` (cost per thousand viewable impressions) or `CPC` (cost per click). |
| `targeted_pg_deal_id` | STRING |  |
| `smart_default` | STRING | List of smart default options for the campaign. |
| `site_restrictions` | STRING | Restricts the ad to a particular site. When not set, ads from the campaign appear on Amazon. |
| `tags` | STRING |  |
| `bidding_bid_optimization` | STRING | Whether automatic placement level bid optimization is enabled. If true, Amazon automatically sets the placement adjustments. |
| `bidding_shopper_cohort_bid_adjustments` | STRING | Shopper cohort based bid adjustments. |
| `bidding_bid_adjustments_by_placement` | STRING | Placement level bid adjustments. Can only be set when bidOptimization is false. |
| `rule_based_budget_is_processing` | STRING |  |
| `rule_based_budget_applicable_rule_name` | STRING |  |
| `rule_based_budget_applicable_rule_id` | STRING |  |
| `extended_data_serving_status` | STRING |  |
| `extended_data_serving_status_details` | STRING | The serving status reasons of the entity. |
| `extended_data_creation_date` | STRING |  |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `budget` | FLOAT |  |
| `rule_based_budget_value` | FLOAT |  |

</details>

### SB Creative History

Historical record of Sponsored Brands creatives (asset, headline, brand logo, ASINs) keyed by adId. Sourced from /sb/v4/ads/list to avoid per-ad iteration. Historical record of Sponsored Brands creatives (asset, headline, brand logo, ASINs) keyed by adId. Sourced from /sb/v4/ads/list to avoid per-ad iteration.

Table: `sb_creative_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_id` (key) | STRING | Unique numerical ID of the ad. |
| `creative_type` | STRING | The type of creative (for example static image, third party, or video). |
| `creative_version` | STRING |  |
| `creative_status` | STRING |  |
| `creative_brand_name` | STRING | The displayed brand name in the ad headline. |
| `creative_headline` | STRING | The headline text of the creative. |
| `creative_original_headline` | STRING | The original headline submitted by the advertiser. |
| `creative_brand_logo_asset_id` | STRING | The identifier of the brand logo image from the brand store's asset library. |
| `creative_brand_logo_url` | STRING |  |
| `creative_brand_logo_crop` | STRING |  |
| `creative_custom_image_asset_id` | STRING | The identifier of the custom image from the Store assets library. |
| `creative_custom_image_url` | STRING |  |
| `creative_custom_image_crop` | STRING |  |
| `creative_custom_images` | STRING | Custom images associated with the creative; an optional collection can be displayed as a slideshow. |
| `creative_video_asset_ids` | STRING | The asset IDs of the videos of the creative. |
| `creative_original_video_asset_ids` | STRING | The asset IDs of the original videos submitted by the advertiser. |
| `creative_asins` | STRING | An array of ASINs associated with the creative. |
| `creative_landing_page` | STRING |  |
| `creative_subpages` | STRING | An array of subpages. |
| `creative_consent_to_translate` | STRING | If true, Amazon attempts to translate the headline and/or video to the marketplace's default language when they are not in it. |
| `creative_creative_properties_to_optimize` | STRING | If enabled, Sponsored Brands dynamically optimizes creative properties based on shopper search intent. |

</details>

### SB Keyword History

Historical record of Sponsored Brands keywords with text, match types, bids, metadata. Historical record of Sponsored Brands keywords with text, match types, bids, metadata.

Table: `sb_keyword_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `keyword_id` (key) | STRING | ID associated with a keyword or targeting expression. |
| `ad_group_id` | STRING | Unique numerical ID of the ad group. |
| `campaign_id` | STRING | The ID associated with a campaign. |
| `keyword_text` | STRING | Text of the keyword. |
| `native_language_keyword` | STRING | The unlocalized keyword text in the preferred locale of the advertiser. |
| `match_type` | STRING | Type of matching for the keyword used in bid. For keywords, one of: BROAD, PHRASE, or EXACT. For Sponsored Products reports, `keywordType` can also contain the type of targeting expressions, one of: TARGETING_EXPRESSION or TARGETING_EXPRESSION_PREDEFINED. The Amazon Ads Console uses "-" in place of `TARGETING_EXPRESSION` or `TARGETING_EXPRESSION_PREDEFINED` in generated reports. |
| `state` | STRING |  |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `bid` | FLOAT |  |

</details>

### SD Ad Group History

Historical record of Sponsored Display ad groups with configuration, default bids, metadata. Historical record of Sponsored Display ad groups with configuration, default bids, metadata.

Table: `sd_ad_group_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_group_id` (key) | STRING | Unique numerical ID of the ad group. |
| `name` | STRING | The name of the ad group. |
| `campaign_id` | STRING | The ID associated with a campaign. |
| `bid_optimization` | STRING | Bid optimization for Sponsored Display ad groups. For `vCPM` campaigns, the value is always reach. For `CPC` campaigns, value is either clicks or conversions. |
| `state` | STRING |  |
| `tactic` | STRING |  |
| `creative_type` | STRING | The type of creative (for example static image, third party, or video). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `default_bid` | FLOAT | The default bid of the ad group, used when no bid is specified. |

</details>

### SD Campaign History

Historical record of Sponsored Display campaigns with configuration, budget, tactic, metadata. Historical record of Sponsored Display campaigns with configuration, budget, tactic, metadata.

Table: `sd_campaign_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | STRING | The ID associated with a campaign. |
| `name` | STRING | The name of the campaign. |
| `state` | STRING |  |
| `budget_type` | STRING |  |
| `start_date` | DATE | Date the campaign starts, in the format YYYY-MM-DD. |
| `end_date` | DATE | Date the campaign ends, in the format YYYY-MM-DD. |
| `cost_type` | STRING | Determines how the campaign will bid and charge. One of `vCPM` (cost per thousand viewable impressions) or `CPC` (cost per click). |
| `portfolio_id` | STRING | The portfolio the campaign is associated with. |
| `tactic` | STRING |  |
| `delivery_profile` | STRING |  |
| `rule_based_budget_is_processing` | STRING |  |
| `rule_based_budget_applicable_rule_name` | STRING |  |
| `rule_based_budget_applicable_rule_id` | STRING |  |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `budget` | FLOAT |  |
| `rule_based_budget_value` | FLOAT |  |

</details>

### SD Product Ad History

Historical record of Sponsored Display product ads with ASIN/SKU, landing pages, metadata. Historical record of Sponsored Display product ads with ASIN/SKU, landing pages, metadata.

Table: `sd_product_ad_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_id` (key) | STRING | Unique numerical ID of the ad. |
| `state` | STRING |  |
| `ad_group_id` | STRING | Unique numerical ID of the ad group. |
| `campaign_id` | STRING | The ID associated with a campaign. |
| `landing_page_url` | STRING | The URL of the landing page. |
| `landing_page_type` | STRING | The type of landing page. Supported types are PRODUCT_LIST, STORE, DETAIL_PAGE and CUSTOM_URL. |
| `ad_name` | STRING | The name of the ad as entered by the advertiser. |
| `asin` | STRING | A unique block of letters and/or numbers that identify all products sold on Amazon. |
| `sku` | STRING | The SKU associated with the product. Defined for seller accounts only. |

</details>

### SD Targeting History

Historical record of Sponsored Display targeting clauses with expressions, bids, metadata. Historical record of Sponsored Display targeting clauses with expressions, bids, metadata.

Table: `sd_targeting_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `target_id` (key) | STRING | The targeting clause identifier. |
| `ad_group_id` | STRING | Unique numerical ID of the ad group. |
| `campaign_id` | STRING | The ID associated with a campaign. |
| `state` | STRING |  |
| `expression_type` | STRING | The expression type of the target (for example PRODUCT_EXACT or PRODUCT_SIMILAR for product targets). |
| `expression` | STRING | The targeting expression. |
| `resolved_expression` | STRING | The resolved (human-readable) targeting expression. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `bid` | FLOAT |  |

</details>

### SP Ad Group History

Historical record of Sponsored Products ad groups with configuration, default bids, metadata. Historical record of Sponsored Products ad groups with configuration, default bids, metadata.

Table: `sp_ad_group_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_group_id` (key) | STRING | Unique numerical ID of the ad group. |
| `extended_data_last_update_date_time` (key) | STRING | Date and time of the last update, in ISO 8601 format. |
| `campaign_id` | STRING | The ID associated with a campaign. |
| `name` | STRING | The name of the ad group. |
| `state` | STRING |  |
| `global_ad_group_id` | STRING | The global ad group identifier that manages this marketplace ad group. |
| `extended_data_creation_date_time` | STRING | Creation date and time, in ISO 8601 format. |
| `extended_data_serving_status` | STRING |  |
| `extended_data_serving_status_details` | STRING | The serving status reasons of the entity. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `default_bid` | FLOAT | The default bid of the ad group, used when no bid is specified. |

</details>

### SP Campaign History

Historical record of Sponsored Products campaigns with configuration, budget, bidding strategy, metadata. Historical record of Sponsored Products campaigns with configuration, budget, bidding strategy, metadata.

Table: `sp_campaign_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | STRING | The ID associated with a campaign. |
| `extended_data_last_update_date_time` (key) | STRING | Date and time of the last update, in ISO 8601 format. |
| `name` | STRING | The name of the campaign. |
| `portfolio_id` | STRING | The portfolio the campaign is associated with. |
| `state` | STRING |  |
| `targeting_type` | STRING | The type of targeting used in the expression. |
| `start_date` | DATE | Date the campaign starts, in the format YYYY-MM-DD. |
| `end_date` | DATE | Date the campaign ends, in the format YYYY-MM-DD. |
| `marketplace_budget_allocation` | STRING |  |
| `global_campaign_id` | STRING | The global campaign identifier that manages this marketplace campaign. |
| `auto_manage_campaign` | STRING |  |
| `budget_budget_type` | STRING | The budget type of the campaign (DAILY). |
| `dynamic_bidding_strategy` | STRING | The bidding strategy of the campaign: LEGACY_FOR_SALES, AUTO_FOR_SALES, MANUAL or RULE_BASED. |
| `dynamic_bidding_placement_bidding` | STRING |  |
| `dynamic_bidding_shopper_cohort_bidding` | STRING | Shopper cohort based bid adjustment controls. |
| `off_amazon_settings_off_amazon_budget_control_strategy` | STRING |  |
| `extended_data_creation_date_time` | STRING | Creation date and time, in ISO 8601 format. |
| `extended_data_serving_status` | STRING |  |
| `extended_data_serving_status_details` | STRING | The serving status reasons of the entity. |
| `site_restrictions` | STRING | Restricts the ad to a particular site. When not set, ads from the campaign appear on Amazon. |
| `tags` | STRING |  |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `budget_budget` | FLOAT |  |
| `budget_effective_budget` | FLOAT |  |

</details>

### SP Keyword History

Historical record of Sponsored Products keywords with text, match types, bids, metadata. Historical record of Sponsored Products keywords with text, match types, bids, metadata.

Table: `sp_keyword_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `keyword_id` (key) | STRING | ID associated with a keyword or targeting expression. |
| `extended_data_last_update_date_time` (key) | STRING | Date and time of the last update, in ISO 8601 format. |
| `ad_group_id` | STRING | Unique numerical ID of the ad group. |
| `campaign_id` | STRING | The ID associated with a campaign. |
| `keyword_text` | STRING | Text of the keyword. |
| `match_type` | STRING | Type of matching for the keyword used in bid. For keywords, one of: BROAD, PHRASE, or EXACT. For Sponsored Products reports, `keywordType` can also contain the type of targeting expressions, one of: TARGETING_EXPRESSION or TARGETING_EXPRESSION_PREDEFINED. The Amazon Ads Console uses "-" in place of `TARGETING_EXPRESSION` or `TARGETING_EXPRESSION_PREDEFINED` in generated reports. |
| `state` | STRING |  |
| `native_language_keyword` | STRING | The unlocalized keyword text in the preferred locale of the advertiser. |
| `native_language_locale` | STRING | The locale preference of the advertiser, for example zh_CN for Simplified Chinese. |
| `global_keyword_id` | STRING | The global keyword identifier that manages this marketplace keyword. |
| `extended_data_creation_date_time` | STRING | Creation date and time, in ISO 8601 format. |
| `extended_data_serving_status` | STRING |  |
| `extended_data_serving_status_details` | STRING | The serving status reasons of the entity. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `bid` | FLOAT |  |

</details>

### SP Product Ad History

Historical record of Sponsored Products product ads with ASIN/SKU associations, custom text, metadata. Historical record of Sponsored Products product ads with ASIN/SKU associations, custom text, metadata.

Table: `sp_product_ad_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_id` (key) | STRING | Unique numerical ID of the ad. |
| `extended_data_last_update_date_time` (key) | STRING | Date and time of the last update, in ISO 8601 format. |
| `ad_group_id` | STRING | Unique numerical ID of the ad group. |
| `campaign_id` | STRING | The ID associated with a campaign. |
| `asin` | STRING | A unique block of letters and/or numbers that identify all products sold on Amazon. |
| `sku` | STRING | The SKU associated with the product. Defined for seller accounts only. |
| `custom_text` | STRING | The custom text associated with the ad. Defined for custom text ads only. |
| `state` | STRING |  |
| `global_ad_id` | STRING | The global ad identifier that manages this marketplace ad. |
| `global_store_setting_catalog_source_country_code` | STRING | Country code of the source marketplace where the seller has listed the product. |
| `extended_data_creation_date_time` | STRING | Creation date and time, in ISO 8601 format. |
| `extended_data_serving_status` | STRING |  |
| `extended_data_serving_status_details` | STRING | The serving status reasons of the entity. |

</details>

### SP Targeting Clause History

Historical record of Sponsored Products targeting clauses with expressions, bids, metadata. Historical record of Sponsored Products targeting clauses with expressions, bids, metadata.

Table: `sp_targeting_clause_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `target_id` (key) | STRING | The targeting clause identifier. |
| `extended_data_last_update_date_time` (key) | STRING | Date and time of the last update, in ISO 8601 format. |
| `ad_group_id` | STRING | Unique numerical ID of the ad group. |
| `campaign_id` | STRING | The ID associated with a campaign. |
| `expression_type` | STRING | The expression type of the target (for example PRODUCT_EXACT or PRODUCT_SIMILAR for product targets). |
| `state` | STRING |  |
| `expression` | STRING | The targeting expression. |
| `resolved_expression` | STRING | The resolved (human-readable) targeting expression. |
| `global_target_id` | STRING | The global target identifier that manages this marketplace target. |
| `extended_data_creation_date_time` | STRING | Creation date and time, in ISO 8601 format. |
| `extended_data_serving_status` | STRING |  |
| `extended_data_serving_status_details` | STRING | The serving status reasons of the entity. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `bid` | FLOAT |  |

</details>

### ST Ad Group History

Historical record of Sponsored Television ad groups with configuration, default bids, metadata. Historical record of Sponsored Television ad groups with configuration, default bids, metadata.

Table: `st_ad_group_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_group_id` (key) | STRING | Unique numerical ID of the ad group. |
| `extended_data_last_update_date` (key) | STRING |  |
| `campaign_id` | STRING | The ID associated with a campaign. |
| `full_funnel_campaign_id` | STRING |  |
| `name` | STRING | The name of the ad group. |
| `state` | STRING |  |
| `extended_data_creation_date` | STRING |  |
| `extended_data_serving_status` | STRING |  |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `default_bid_bid` | FLOAT | The amount of the default bid associated with the ad group. Used if no bid is specified. |

</details>

### ST Ad History

Historical record of Sponsored Television ads with configuration, landing pages, metadata. Historical record of Sponsored Television ads with configuration, landing pages, metadata.

Table: `st_ad_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_id` (key) | STRING | Unique numerical ID of the ad. |
| `extended_data_last_update_date` (key) | STRING |  |
| `campaign_id` | STRING | The ID associated with a campaign. |
| `ad_group_id` | STRING | Unique numerical ID of the ad group. |
| `full_funnel_campaign_id` | STRING |  |
| `ad_name` | STRING | The name of the ad as entered by the advertiser. |
| `asin` | STRING | A unique block of letters and/or numbers that identify all products sold on Amazon. |
| `landing_page_type` | STRING | The type of landing page. Supported types are PRODUCT_LIST, STORE, DETAIL_PAGE and CUSTOM_URL. |
| `landing_page_value` | STRING | The URL of the landing page. |
| `state` | STRING |  |
| `extended_data_creation_date` | STRING |  |
| `extended_data_serving_status` | STRING |  |

</details>

### ST Campaign History

Historical record of Sponsored Television campaigns with budget, targeting strategy, metadata. Historical record of Sponsored Television campaigns with budget, targeting strategy, metadata.

Table: `st_campaign_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | STRING | The ID associated with a campaign. |
| `extended_data_last_update_date` (key) | STRING |  |
| `name` | STRING | The name of the campaign. |
| `state` | STRING |  |
| `budget_settings_budget_budget_value_amount` | FLOAT |  |
| `budget_settings_budget_budget_value_budget_currency_code` | STRING |  |
| `budget_settings_budget_recurrence_type` | STRING |  |
| `cost_type` | STRING | Determines how the campaign will bid and charge. One of `vCPM` (cost per thousand viewable impressions) or `CPC` (cost per click). |
| `start_date` | DATE | Date the campaign starts, in the format YYYY-MM-DD. |
| `end_date` | DATE | Date the campaign ends, in the format YYYY-MM-DD. |
| `targeting_type` | STRING | The type of targeting used in the expression. |
| `full_funnel_campaign_id` | STRING |  |
| `tags` | STRING |  |
| `extended_data_creation_date` | STRING |  |
| `extended_data_serving_status` | STRING |  |

</details>

### ST Targeting History

Historical record of Sponsored Television targeting clauses with expressions, bids, metadata. Historical record of Sponsored Television targeting clauses with expressions, bids, metadata.

Table: `st_targeting_history`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `target_id` (key) | STRING | The targeting clause identifier. |
| `extended_data_last_update_date` (key) | STRING |  |
| `campaign_id` | STRING | The ID associated with a campaign. |
| `ad_group_id` | STRING | Unique numerical ID of the ad group. |
| `full_funnel_campaign_id` | STRING |  |
| `state` | STRING |  |
| `expression` | STRING | The targeting expression. |
| `resolved_expression` | STRING | The resolved (human-readable) targeting expression. |
| `extended_data_creation_date` | STRING |  |
| `extended_data_serving_status` | STRING |  |

</details>

## Fact tables

### SB Ad Group Report

Sponsored Brands ad group-level performance metrics (API v3). Analyze Sponsored Brands ad group performance with full v3 metrics.

Table: `sb_adgroup_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_group_id` (key) | STRING | Unique numerical ID of the ad group. |
| `campaign_id` (key) | STRING | The ID associated with a campaign. |
| `ad_group_name` | STRING | The name of the ad group as entered by the advertiser. |
| `ad_status` | STRING | Status of the ad group. |
| `campaign_budget_amount` | FLOAT | Total budget allocated to the campaign. |
| `campaign_budget_currency_code` | STRING | The currency code associated with the campaign. |
| `campaign_budget_type` | STRING | Budget type: daily or lifetime. |
| `campaign_name` | STRING | The name associated with a campaign. |
| `campaign_status` | STRING | The status of a campaign. |
| `cost_type` | STRING | Determines how the campaign will bid and charge. One of `vCPM` (cost per thousand viewable impressions) or `CPC` (cost per click). |
| `date` (key) | DATE | Date when the ad activity occurred in the format YYYY-MM-DD. |
| `end_date` | DATE | Day of the row, same value as date: each report row covers a single day (YYYY-MM-DD). |
| `start_date` | DATE | Day of the row, same value as date: each report row covers a single day (YYYY-MM-DD). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `add_to_cart` | INTEGER | Number of times shoppers added products from a brand to their cart, attributed to an ad view or click. |
| `add_to_cart_clicks` | INTEGER | Number of times shoppers added products from a brand to their cart, attributed to an ad click. |
| `add_to_cart_rate` | FLOAT | Calculated by dividing addToCart by impressions. |
| `add_to_list` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad view or click. Use Total ATL to see all conversions for products from the brand. |
| `add_to_list_from_clicks` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad click. |
| `branded_searches` | INTEGER | The number of searches that included the name of your brand occurring within 14 days of an ad click or view. |
| `branded_searches_clicks` | INTEGER | The number of searches that included the name of your brand occurring within 14 days of an ad click. |
| `clicks` | INTEGER | Total number of clicks on an ad. |
| `cost` | FLOAT | Total cost of ad clicks. |
| `detail_page_views` | INTEGER | Number of detail page views occurring within 14 days of an ad click or view. |
| `detail_page_views_clicks` | INTEGER | Number of detail page views occurring within 14 days of an ad click. |
| `e_cp_add_to_cart` | FLOAT | Effect cost per add to cart, calculated by cost divided by add-to-cart. |
| `impressions` | INTEGER | Total number of ad impressions. |
| `kindle_edition_normalized_pages_read14d` | INTEGER | Number of attributed Kindle edition normalized pages read within 14 days of ad click. |
| `kindle_edition_normalized_pages_royalties14d` | FLOAT | The estimated royalties of attributed estimated Kindle edition normalized pages within 14 days of ad click. |
| `new_to_brand_detail_page_view_rate` | FLOAT | Calculated by dividing newToBrandDetailPageViews by impressions. |
| `new_to_brand_detail_page_views` | INTEGER | The number of new detail page views from shoppers who have not previously viewed a detail page with an `ASIN` of the same brand in past 365 days and who either clicked or viewed an ad. |
| `new_to_brand_detail_page_views_clicks` | INTEGER | The number of new detail page views from shoppers who have not previously viewed a detail page with an `ASIN` of the same brand in past 365 days and who clicked an ad. |
| `new_to_brand_ecp_detail_page_view` | FLOAT | Effective cost per new-to-brand detail page view, calculated by cost divided by new-to-brand detail page view. |
| `new_to_brand_purchases` | INTEGER | The number of first-time orders for brand products over a one-year lookback window resulting from an ad click or view. Not available for book vendors. |
| `new_to_brand_purchases_clicks` | INTEGER | The number of first-time orders for brand products over a one-year lookback window resulting from an ad click. Not available for book vendors. |
| `new_to_brand_purchases_percentage` | FLOAT | The percentage of total orders that are new-to-brand orders within 14 days of an ad click. Not available for book vendors. |
| `new_to_brand_purchases_rate` | FLOAT | The percentage of total orders that are new-to-brand orders. Not available for book vendors. |
| `new_to_brand_sales` | FLOAT | Total value of new-to-brand sales occurring within 14 days of an ad click or view. Not available for book vendors. |
| `new_to_brand_sales_clicks` | FLOAT | Total value of new-to-brand sales occurring within 14 days of an ad click. Not available for book vendors. |
| `new_to_brand_sales_percentage` | FLOAT | Percentage of total sales made up of new-to-brand purchases within 14 days of an ad click. Not available for book vendors. Same as newToBrandSalesPercentage14d. |
| `new_to_brand_units_sold` | INTEGER | Total number of attributed units ordered as part of new-to-brand sales occurring within 14 days of an ad click or view. Not available for book vendors. |
| `new_to_brand_units_sold_clicks` | INTEGER | Total number of attributed units ordered as part of new-to-brand sales occurring within 14 days of an ad click. Not available for book vendors. |
| `new_to_brand_units_sold_percentage` | FLOAT | Percentage of total attributed units ordered within 14 days of an ad click that are part of a new-to-brand purchase. Not available for book vendors. Same as newToBrandUnitsSoldPercentage14d. |
| `purchases` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad click or view. |
| `purchases_clicks` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad click. |
| `purchases_promoted` | INTEGER | Number of attributed conversion events occurring within 14 days of ad click or view where the purchased `SKU` was the same as the `SKU` advertised. Same as purchasesSameSku14d. |
| `qualified_borrows` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `qualified_borrows_from_clicks` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users downloading the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows_from_clicks` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users who clicked on the ad, downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `sales` | FLOAT | Total value of sales occurring within 14 days of an ad click or view. |
| `sales_clicks` | FLOAT | Total value of sales occurring within 14 days of an ad click. |
| `sales_promoted` | FLOAT | Total value of sales occurring within 14 days of ad click or view where the purchased `SKU` was the same as the `SKU` advertised. Same as attributedSales14dSameSKU. |
| `units_sold` | INTEGER | Number of attributed units sold within 14 days of an ad click or view. |
| `units_sold_clicks` | INTEGER | Number of attributed units sold within 14 days of an ad click. |
| `video5_second_view_rate` | FLOAT | The percentage of impressions where the customer watched the complete video or 5 seconds of the video (whichever is shorter). Sponsored Brands and Sponsored Products video-only metric. |
| `video5_second_views` | INTEGER | The number of impressions where the customer watched the complete video or 5 seconds (whichever is shorter). Sponsored Brands and Sponsored Products video-only metric. |
| `video_complete_views` | INTEGER | The number of impressions where the video was viewed to 100%. |
| `video_first_quartile_views` | INTEGER | The number of impressions where the video was viewed to 25%. |
| `video_midpoint_views` | INTEGER | The number of impressions where the video was viewed to 50%. |
| `video_third_quartile_views` | INTEGER | The number of impressions where the video was viewed to 75%. |
| `video_unmutes` | INTEGER | The number of impressions where a customer unmuted the video. |
| `view_click_through_rate` | FLOAT | Click-through rate for views (clicks divided by views). |
| `viewability_rate` | FLOAT | View-through rate (vtr). Views divided by impressions. |
| `viewable_impressions` | INTEGER | Number of impressions that met the Media Ratings Council (MRC) viewability standard. See viewability details at https://advertising.amazon.com/library/guides/viewability. |

</details>

### SB Ad Report

Sponsored Brands ad-level performance metrics (API v3). Analyze Sponsored Brands ad performance with full v3 metrics.

Table: `sb_ad_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_group_id` (key) | STRING | Unique numerical ID of the ad group. |
| `ad_id` (key) | STRING | Unique numerical ID of the ad. |
| `campaign_id` (key) | STRING | The ID associated with a campaign. |
| `ad_group_name` | STRING | The name of the ad group as entered by the advertiser. |
| `campaign_budget_amount` | FLOAT | Total budget allocated to the campaign. |
| `campaign_budget_currency_code` | STRING | The currency code associated with the campaign. |
| `campaign_budget_type` | STRING | Budget type: daily or lifetime. |
| `campaign_name` | STRING | The name associated with a campaign. |
| `campaign_status` | STRING | The status of a campaign. |
| `cost_type` | STRING | Determines how the campaign will bid and charge. One of `vCPM` (cost per thousand viewable impressions) or `CPC` (cost per click). |
| `date` (key) | DATE | Date when the ad activity occurred in the format YYYY-MM-DD. |
| `end_date` | DATE | Day of the row, same value as date: each report row covers a single day (YYYY-MM-DD). |
| `start_date` | DATE | Day of the row, same value as date: each report row covers a single day (YYYY-MM-DD). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `add_to_cart` | INTEGER | Number of times shoppers added products from a brand to their cart, attributed to an ad view or click. |
| `add_to_cart_clicks` | INTEGER | Number of times shoppers added products from a brand to their cart, attributed to an ad click. |
| `add_to_cart_rate` | FLOAT | Calculated by dividing addToCart by impressions. |
| `add_to_list` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad view or click. Use Total ATL to see all conversions for products from the brand. |
| `add_to_list_from_clicks` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad click. |
| `branded_searches` | INTEGER | The number of searches that included the name of your brand occurring within 14 days of an ad click or view. |
| `branded_searches_clicks` | INTEGER | The number of searches that included the name of your brand occurring within 14 days of an ad click. |
| `clicks` | INTEGER | Total number of clicks on an ad. |
| `cost` | FLOAT | Total cost of ad clicks. |
| `detail_page_views` | INTEGER | Number of detail page views occurring within 14 days of an ad click or view. |
| `detail_page_views_clicks` | INTEGER | Number of detail page views occurring within 14 days of an ad click. |
| `e_cp_add_to_cart` | FLOAT | Effect cost per add to cart, calculated by cost divided by add-to-cart. |
| `impressions` | INTEGER | Total number of ad impressions. |
| `kindle_edition_normalized_pages_read14d` | INTEGER | Number of attributed Kindle edition normalized pages read within 14 days of ad click. |
| `kindle_edition_normalized_pages_royalties14d` | FLOAT | The estimated royalties of attributed estimated Kindle edition normalized pages within 14 days of ad click. |
| `new_to_brand_detail_page_view_rate` | FLOAT | Calculated by dividing newToBrandDetailPageViews by impressions. |
| `new_to_brand_detail_page_views` | INTEGER | The number of new detail page views from shoppers who have not previously viewed a detail page with an `ASIN` of the same brand in past 365 days and who either clicked or viewed an ad. |
| `new_to_brand_detail_page_views_clicks` | INTEGER | The number of new detail page views from shoppers who have not previously viewed a detail page with an `ASIN` of the same brand in past 365 days and who clicked an ad. |
| `new_to_brand_ecp_detail_page_view` | FLOAT | Effective cost per new-to-brand detail page view, calculated by cost divided by new-to-brand detail page view. |
| `new_to_brand_purchases` | INTEGER | The number of first-time orders for brand products over a one-year lookback window resulting from an ad click or view. Not available for book vendors. |
| `new_to_brand_purchases_clicks` | INTEGER | The number of first-time orders for brand products over a one-year lookback window resulting from an ad click. Not available for book vendors. |
| `new_to_brand_purchases_percentage` | FLOAT | The percentage of total orders that are new-to-brand orders within 14 days of an ad click. Not available for book vendors. |
| `new_to_brand_purchases_rate` | FLOAT | The percentage of total orders that are new-to-brand orders. Not available for book vendors. |
| `new_to_brand_sales` | FLOAT | Total value of new-to-brand sales occurring within 14 days of an ad click or view. Not available for book vendors. |
| `new_to_brand_sales_clicks` | FLOAT | Total value of new-to-brand sales occurring within 14 days of an ad click. Not available for book vendors. |
| `new_to_brand_sales_percentage` | FLOAT | Percentage of total sales made up of new-to-brand purchases within 14 days of an ad click. Not available for book vendors. Same as newToBrandSalesPercentage14d. |
| `new_to_brand_units_sold` | INTEGER | Total number of attributed units ordered as part of new-to-brand sales occurring within 14 days of an ad click or view. Not available for book vendors. |
| `new_to_brand_units_sold_clicks` | INTEGER | Total number of attributed units ordered as part of new-to-brand sales occurring within 14 days of an ad click. Not available for book vendors. |
| `new_to_brand_units_sold_percentage` | FLOAT | Percentage of total attributed units ordered within 14 days of an ad click that are part of a new-to-brand purchase. Not available for book vendors. Same as newToBrandUnitsSoldPercentage14d. |
| `purchases` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad click or view. |
| `purchases_clicks` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad click. |
| `purchases_promoted` | INTEGER | Number of attributed conversion events occurring within 14 days of ad click or view where the purchased `SKU` was the same as the `SKU` advertised. Same as purchasesSameSku14d. |
| `qualified_borrows` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `qualified_borrows_from_clicks` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users downloading the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows_from_clicks` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users who clicked on the ad, downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `sales` | FLOAT | Total value of sales occurring within 14 days of an ad click or view. |
| `sales_clicks` | FLOAT | Total value of sales occurring within 14 days of an ad click. |
| `sales_promoted` | FLOAT | Total value of sales occurring within 14 days of ad click or view where the purchased `SKU` was the same as the `SKU` advertised. Same as attributedSales14dSameSKU. |
| `units_sold` | INTEGER | Number of attributed units sold within 14 days of an ad click or view. |
| `units_sold_clicks` | INTEGER | Number of attributed units sold within 14 days of an ad click. |
| `video5_second_view_rate` | FLOAT | The percentage of impressions where the customer watched the complete video or 5 seconds of the video (whichever is shorter). Sponsored Brands and Sponsored Products video-only metric. |
| `video5_second_views` | INTEGER | The number of impressions where the customer watched the complete video or 5 seconds (whichever is shorter). Sponsored Brands and Sponsored Products video-only metric. |
| `video_complete_views` | INTEGER | The number of impressions where the video was viewed to 100%. |
| `video_first_quartile_views` | INTEGER | The number of impressions where the video was viewed to 25%. |
| `video_midpoint_views` | INTEGER | The number of impressions where the video was viewed to 50%. |
| `video_third_quartile_views` | INTEGER | The number of impressions where the video was viewed to 75%. |
| `video_unmutes` | INTEGER | The number of impressions where a customer unmuted the video. |
| `view_click_through_rate` | FLOAT | Click-through rate for views (clicks divided by views). |
| `viewability_rate` | FLOAT | View-through rate (vtr). Views divided by impressions. |
| `viewable_impressions` | INTEGER | Number of impressions that met the Media Ratings Council (MRC) viewability standard. See viewability details at https://advertising.amazon.com/library/guides/viewability. |

</details>

### SB Campaign Placement Report

Sponsored Brands campaign performance broken down by ad placement type. Sponsored Brands campaign performance broken down by ad placement type.

Table: `sb_campaign_placement_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_budget_currency_code` | STRING | The currency code associated with the campaign. |
| `campaign_budget_type` | STRING | Budget type: daily or lifetime. |
| `campaign_id` (key) | STRING | The ID associated with a campaign. |
| `campaign_name` | STRING | The name associated with a campaign. |
| `campaign_status` | STRING | The status of a campaign. |
| `cost_type` | STRING | Determines how the campaign will bid and charge. One of `vCPM` (cost per thousand viewable impressions) or `CPC` (cost per click). |
| `date` (key) | DATE | Date when the ad activity occurred in the format YYYY-MM-DD. |
| `placement_classification` (key) | STRING | The page location where an ad appeared. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `add_to_cart` | INTEGER | Number of times shoppers added products from a brand to their cart, attributed to an ad view or click. |
| `add_to_cart_clicks` | INTEGER | Number of times shoppers added products from a brand to their cart, attributed to an ad click. |
| `add_to_cart_rate` | FLOAT | Calculated by dividing addToCart by impressions. |
| `add_to_list` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad view or click. Use Total ATL to see all conversions for products from the brand. |
| `add_to_list_from_clicks` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad click. |
| `qualified_borrows` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `qualified_borrows_from_clicks` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users downloading the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows_from_clicks` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users who clicked on the ad, downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `branded_searches` | INTEGER | The number of searches that included the name of your brand occurring within 14 days of an ad click or view. |
| `branded_searches_clicks` | INTEGER | The number of searches that included the name of your brand occurring within 14 days of an ad click. |
| `campaign_budget_amount` | FLOAT | Total budget allocated to the campaign. |
| `clicks` | INTEGER | Total number of clicks on an ad. |
| `cost` | FLOAT | Total cost of ad clicks. |
| `detail_page_views` | INTEGER | Number of detail page views occurring within 14 days of an ad click or view. |
| `detail_page_views_clicks` | INTEGER | Number of detail page views occurring within 14 days of an ad click. |
| `e_cp_add_to_cart` | FLOAT | Effect cost per add to cart, calculated by cost divided by add-to-cart. |
| `impressions` | INTEGER | Total number of ad impressions. |
| `kindle_edition_normalized_pages_read14d` | INTEGER | Number of attributed Kindle edition normalized pages read within 14 days of ad click. |
| `kindle_edition_normalized_pages_royalties14d` | FLOAT | The estimated royalties of attributed estimated Kindle edition normalized pages within 14 days of ad click. |
| `new_to_brand_detail_page_view_rate` | FLOAT | Calculated by dividing newToBrandDetailPageViews by impressions. |
| `new_to_brand_detail_page_views` | INTEGER | The number of new detail page views from shoppers who have not previously viewed a detail page with an `ASIN` of the same brand in past 365 days and who either clicked or viewed an ad. |
| `new_to_brand_detail_page_views_clicks` | INTEGER | The number of new detail page views from shoppers who have not previously viewed a detail page with an `ASIN` of the same brand in past 365 days and who clicked an ad. |
| `new_to_brand_ecp_detail_page_view` | FLOAT | Effective cost per new-to-brand detail page view, calculated by cost divided by new-to-brand detail page view. |
| `new_to_brand_purchases` | INTEGER | The number of first-time orders for brand products over a one-year lookback window resulting from an ad click or view. Not available for book vendors. |
| `new_to_brand_purchases_clicks` | INTEGER | The number of first-time orders for brand products over a one-year lookback window resulting from an ad click. Not available for book vendors. |
| `new_to_brand_purchases_percentage` | FLOAT | The percentage of total orders that are new-to-brand orders within 14 days of an ad click. Not available for book vendors. |
| `new_to_brand_purchases_rate` | FLOAT | The percentage of total orders that are new-to-brand orders. Not available for book vendors. |
| `new_to_brand_sales` | FLOAT | Total value of new-to-brand sales occurring within 14 days of an ad click or view. Not available for book vendors. |
| `new_to_brand_sales_clicks` | FLOAT | Total value of new-to-brand sales occurring within 14 days of an ad click. Not available for book vendors. |
| `new_to_brand_sales_percentage` | FLOAT | Percentage of total sales made up of new-to-brand purchases within 14 days of an ad click. Not available for book vendors. Same as newToBrandSalesPercentage14d. |
| `new_to_brand_units_sold` | INTEGER | Total number of attributed units ordered as part of new-to-brand sales occurring within 14 days of an ad click or view. Not available for book vendors. |
| `new_to_brand_units_sold_clicks` | INTEGER | Total number of attributed units ordered as part of new-to-brand sales occurring within 14 days of an ad click. Not available for book vendors. |
| `new_to_brand_units_sold_percentage` | FLOAT | Percentage of total attributed units ordered within 14 days of an ad click that are part of a new-to-brand purchase. Not available for book vendors. Same as newToBrandUnitsSoldPercentage14d. |
| `purchases` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad click or view. |
| `purchases_clicks` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad click. |
| `purchases_promoted` | FLOAT | Number of attributed conversion events occurring within 14 days of ad click or view where the purchased `SKU` was the same as the `SKU` advertised. Same as purchasesSameSku14d. |
| `sales` | FLOAT | Total value of sales occurring within 14 days of an ad click or view. |
| `sales_clicks` | FLOAT | Total value of sales occurring within 14 days of an ad click. |
| `sales_promoted` | FLOAT | Total value of sales occurring within 14 days of ad click or view where the purchased `SKU` was the same as the `SKU` advertised. Same as attributedSales14dSameSKU. |
| `units_sold` | INTEGER | Number of attributed units sold within 14 days of an ad click or view. |
| `units_sold_clicks` | INTEGER | Number of attributed units sold within 14 days of an ad click. |
| `video5_second_view_rate` | FLOAT | The percentage of impressions where the customer watched the complete video or 5 seconds of the video (whichever is shorter). Sponsored Brands and Sponsored Products video-only metric. |
| `video5_second_views` | INTEGER | The number of impressions where the customer watched the complete video or 5 seconds (whichever is shorter). Sponsored Brands and Sponsored Products video-only metric. |
| `video_complete_views` | INTEGER | The number of impressions where the video was viewed to 100%. |
| `video_first_quartile_views` | INTEGER | The number of impressions where the video was viewed to 25%. |
| `video_midpoint_views` | INTEGER | The number of impressions where the video was viewed to 50%. |
| `video_third_quartile_views` | INTEGER | The number of impressions where the video was viewed to 75%. |
| `video_unmutes` | INTEGER | The number of impressions where a customer unmuted the video. |
| `viewability_rate` | FLOAT | View-through rate (vtr). Views divided by impressions. |
| `viewable_impressions` | INTEGER | Number of impressions that met the Media Ratings Council (MRC) viewability standard. See viewability details at https://advertising.amazon.com/library/guides/viewability. |
| `view_click_through_rate` | FLOAT | Click-through rate for views (clicks divided by views). |

</details>

### SB Campaign Report

Sponsored Brands campaign-level performance metrics (API v3). Analyze Sponsored Brands campaign performance: impressions, clicks, cost, and full v3 metrics.

Table: `sb_campaign_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | STRING | The ID associated with a campaign. |
| `campaign_budget_amount` | FLOAT | Total budget allocated to the campaign. |
| `campaign_budget_currency_code` | STRING | The currency code associated with the campaign. |
| `campaign_budget_type` | STRING | Budget type: daily or lifetime. |
| `campaign_name` | STRING | The name associated with a campaign. |
| `campaign_rule_based_budget_amount` | FLOAT | The value of the rule-based budget for a campaign. |
| `campaign_status` | STRING | The status of a campaign. |
| `cost_type` | STRING | Determines how the campaign will bid and charge. One of `vCPM` (cost per thousand viewable impressions) or `CPC` (cost per click). |
| `date` (key) | DATE | Date when the ad activity occurred in the format YYYY-MM-DD. |
| `end_date` | DATE | Day of the row, same value as date: each report row covers a single day (YYYY-MM-DD). |
| `start_date` | DATE | Day of the row, same value as date: each report row covers a single day (YYYY-MM-DD). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `add_to_cart` | INTEGER | Number of times shoppers added products from a brand to their cart, attributed to an ad view or click. |
| `add_to_cart_clicks` | INTEGER | Number of times shoppers added products from a brand to their cart, attributed to an ad click. |
| `add_to_cart_rate` | FLOAT | Calculated by dividing addToCart by impressions. |
| `add_to_list` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad view or click. Use Total ATL to see all conversions for products from the brand. |
| `add_to_list_from_clicks` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad click. |
| `brand_store_page_view` | INTEGER | The number of Brand Store pages that were viewed and attributed to your ads. |
| `branded_searches` | INTEGER | The number of searches that included the name of your brand occurring within 14 days of an ad click or view. |
| `branded_searches_clicks` | INTEGER | The number of searches that included the name of your brand occurring within 14 days of an ad click. |
| `clicks` | INTEGER | Total number of clicks on an ad. |
| `cost` | FLOAT | Total cost of ad clicks. |
| `detail_page_views` | INTEGER | Number of detail page views occurring within 14 days of an ad click or view. |
| `detail_page_views_clicks` | INTEGER | Number of detail page views occurring within 14 days of an ad click. |
| `e_cp_add_to_cart` | FLOAT | Effect cost per add to cart, calculated by cost divided by add-to-cart. |
| `impressions` | INTEGER | Total number of ad impressions. |
| `kindle_edition_normalized_pages_read14d` | INTEGER | Number of attributed Kindle edition normalized pages read within 14 days of ad click. |
| `kindle_edition_normalized_pages_royalties14d` | FLOAT | The estimated royalties of attributed estimated Kindle edition normalized pages within 14 days of ad click. |
| `long_term_roas` | FLOAT |  |
| `long_term_sales` | FLOAT |  |
| `new_to_brand_detail_page_view_rate` | FLOAT | Calculated by dividing newToBrandDetailPageViews by impressions. |
| `new_to_brand_detail_page_views` | INTEGER | The number of new detail page views from shoppers who have not previously viewed a detail page with an `ASIN` of the same brand in past 365 days and who either clicked or viewed an ad. |
| `new_to_brand_detail_page_views_clicks` | INTEGER | The number of new detail page views from shoppers who have not previously viewed a detail page with an `ASIN` of the same brand in past 365 days and who clicked an ad. |
| `new_to_brand_ecp_detail_page_view` | FLOAT | Effective cost per new-to-brand detail page view, calculated by cost divided by new-to-brand detail page view. |
| `new_to_brand_purchases` | INTEGER | The number of first-time orders for brand products over a one-year lookback window resulting from an ad click or view. Not available for book vendors. |
| `new_to_brand_purchases_clicks` | INTEGER | The number of first-time orders for brand products over a one-year lookback window resulting from an ad click. Not available for book vendors. |
| `new_to_brand_purchases_percentage` | FLOAT | The percentage of total orders that are new-to-brand orders within 14 days of an ad click. Not available for book vendors. |
| `new_to_brand_purchases_rate` | FLOAT | The percentage of total orders that are new-to-brand orders. Not available for book vendors. |
| `new_to_brand_sales` | FLOAT | Total value of new-to-brand sales occurring within 14 days of an ad click or view. Not available for book vendors. |
| `new_to_brand_sales_clicks` | FLOAT | Total value of new-to-brand sales occurring within 14 days of an ad click. Not available for book vendors. |
| `new_to_brand_sales_percentage` | FLOAT | Percentage of total sales made up of new-to-brand purchases within 14 days of an ad click. Not available for book vendors. Same as newToBrandSalesPercentage14d. |
| `new_to_brand_units_sold` | INTEGER | Total number of attributed units ordered as part of new-to-brand sales occurring within 14 days of an ad click or view. Not available for book vendors. |
| `new_to_brand_units_sold_clicks` | INTEGER | Total number of attributed units ordered as part of new-to-brand sales occurring within 14 days of an ad click. Not available for book vendors. |
| `new_to_brand_units_sold_percentage` | FLOAT | Percentage of total attributed units ordered within 14 days of an ad click that are part of a new-to-brand purchase. Not available for book vendors. Same as newToBrandUnitsSoldPercentage14d. |
| `purchases` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad click or view. |
| `purchases_clicks` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad click. |
| `purchases_promoted` | INTEGER | Number of attributed conversion events occurring within 14 days of ad click or view where the purchased `SKU` was the same as the `SKU` advertised. Same as purchasesSameSku14d. |
| `qualified_borrows` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `qualified_borrows_from_clicks` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users downloading the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows_from_clicks` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users who clicked on the ad, downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `sales` | FLOAT | Total value of sales occurring within 14 days of an ad click or view. |
| `sales_clicks` | FLOAT | Total value of sales occurring within 14 days of an ad click. |
| `sales_promoted` | FLOAT | Total value of sales occurring within 14 days of ad click or view where the purchased `SKU` was the same as the `SKU` advertised. Same as attributedSales14dSameSKU. |
| `top_of_search_impression_share` | FLOAT | The percentage of top-of-search impressions earned out of all the top-of-search impressions that were eligible for a given date range. Various factors determine the eligibility for an impression including campaign status and targeting status. |
| `units_sold` | INTEGER | Number of attributed units sold within 14 days of an ad click or view. |
| `units_sold_clicks` | INTEGER | Number of attributed units sold within 14 days of an ad click. |
| `video5_second_view_rate` | FLOAT | The percentage of impressions where the customer watched the complete video or 5 seconds of the video (whichever is shorter). Sponsored Brands and Sponsored Products video-only metric. |
| `video5_second_views` | INTEGER | The number of impressions where the customer watched the complete video or 5 seconds (whichever is shorter). Sponsored Brands and Sponsored Products video-only metric. |
| `video_complete_views` | INTEGER | The number of impressions where the video was viewed to 100%. |
| `video_first_quartile_views` | INTEGER | The number of impressions where the video was viewed to 25%. |
| `video_midpoint_views` | INTEGER | The number of impressions where the video was viewed to 50%. |
| `video_third_quartile_views` | INTEGER | The number of impressions where the video was viewed to 75%. |
| `video_unmutes` | INTEGER | The number of impressions where a customer unmuted the video. |
| `view_click_through_rate` | FLOAT | Click-through rate for views (clicks divided by views). |
| `viewability_rate` | FLOAT | View-through rate (vtr). Views divided by impressions. |
| `viewable_impressions` | INTEGER | Number of impressions that met the Media Ratings Council (MRC) viewability standard. See viewability details at https://advertising.amazon.com/library/guides/viewability. |

</details>

### SB Gross and Invalids Report

Sponsored Brands gross and invalid traffic metrics (API v3). Analyze Sponsored Brands gross and invalid traffic metrics by campaign.

Table: `sb_gross_and_invalids_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_id` (key) | STRING | The ID associated with a campaign. |
| `campaign_name` | STRING | The name associated with a campaign. |
| `campaign_status` | STRING | The status of a campaign. |
| `date` (key) | DATE | Date when the ad activity occurred in the format YYYY-MM-DD. |
| `start_date` | DATE | Day of the row, same value as date: each report row covers a single day (YYYY-MM-DD). |
| `end_date` | DATE | Day of the row, same value as date: each report row covers a single day (YYYY-MM-DD). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `gross_impressions` | INTEGER | The total number of times the ad was displayed. This includes valid and invalid impressions such as potentially fraudulent, non-human, and other illegitimate impressions. |
| `impressions` | INTEGER | Total number of ad impressions. |
| `invalid_impressions` | INTEGER | The number of impressions removed by a traffic quality filter. This includes potentially fraudulent, non-human, and other illegitimate traffic. |
| `invalid_impression_rate` | FLOAT | The percentage of gross impressions that were removed by the traffic quality filter. (Invalid impression rate = invalid impressions / gross impressions) |
| `gross_click_throughs` | INTEGER | The total number of times the ad was clicked. This includes valid, potentially fraudulent, non-human, and other illegitimate clicks. |
| `clicks` | INTEGER | Total number of clicks on an ad. |
| `invalid_click_throughs` | INTEGER | Clicks that were removed by the traffic quality filter. This includes potentially fraudulent, non-human, and other illegitimate traffic. |
| `invalid_click_through_rate` | FLOAT | The percentage of gross click-throughs that were removed by the traffic quality filter. (Invalid click-throughs rate = invalid click-throughs / gross click-throughs) |

</details>

### SB Purchased Product Report

Sponsored Brands purchased product performance (API v3). Analyze Sponsored Brands purchased product performance by ASIN.

Table: `sb_purchased_product_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_group_id` (key) | STRING | Unique numerical ID of the ad group. |
| `campaign_id` (key) | STRING | The ID associated with a campaign. |
| `purchased_asin` (key) | STRING | The `ASIN` or retailer offer ID of the product that was purchased. This value may differ in format and length from a standard 10-character `ASIN`. |
| `ad_group_name` | STRING | The name of the ad group as entered by the advertiser. |
| `attribution_type` | STRING | Describes whether a purchase is attributed to a promoted product or brand-halo effect. |
| `budget_currency` | STRING |  |
| `campaign_budget_currency_code` | STRING | The currency code associated with the campaign. |
| `campaign_name` | STRING | The name associated with a campaign. |
| `campaign_price_type_code` | STRING | The code of the campaign cost type. |
| `date` (key) | DATE | Date when the ad activity occurred in the format YYYY-MM-DD. |
| `end_date` | DATE | Day of the row, same value as date: each report row covers a single day (YYYY-MM-DD). |
| `product_category` | STRING | The category the product is associated with on Amazon. |
| `product_name` | STRING | The name of the product. |
| `start_date` | DATE | Day of the row, same value as date: each report row covers a single day (YYYY-MM-DD). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `kindle_edition_normalized_pages_read14d` | INTEGER | Number of attributed Kindle edition normalized pages read within 14 days of ad click. |
| `kindle_edition_normalized_pages_royalties14d` | FLOAT | The estimated royalties of attributed estimated Kindle edition normalized pages within 14 days of ad click. |
| `new_to_brand_orders14d` | INTEGER |  |
| `new_to_brand_orders_percentage14d` | FLOAT |  |
| `new_to_brand_purchases14d` | INTEGER | The number of first-time orders for brand products over a one-year lookback window. Not available for book vendors. |
| `new_to_brand_purchases_percentage14d` | FLOAT | The percentage of total orders that are new-to-brand orders within 14 days of an ad click. Not available for book vendors. |
| `new_to_brand_sales14d` | FLOAT | Total value of new-to-brand sales occurring within 14 days of an ad click. Not available for book vendors. |
| `new_to_brand_sales_percentage14d` | FLOAT | Percentage of total sales made up of new-to-brand purchases within 14 days of an ad click. Not available for book vendors. Same as newToBrandSalesPercentage. |
| `new_to_brand_units_sold14d` | INTEGER | Total number of attributed units ordered as part of new-to-brand sales occurring within 14 days of an ad click or view. Not available for book vendors. |
| `new_to_brand_units_sold_percentage14d` | FLOAT | Percentage of total attributed units ordered within 14 days of an ad click that are part of a new-to-brand purchase. Not available for book vendors. Same as newToBrandUnitsSoldPercentage. |
| `orders14d` | INTEGER | Number of orders within the last 14 days. Includes orders attributed to both clicks and views for `vCPM` campaigns, but only sales attributed to clicks for `CPC` campaigns. |
| `orders_clicks14d` | INTEGER | Number of orders within the last 14 days attributed to ad clicks. |
| `sales14d` | FLOAT | Total value of sales occurring within 14 days of an ad click. Includes sales attributed to both clicks and views for `vCPM` campaigns, but only sales attributed to clicks for `CPC` campaigns. |
| `sales_clicks14d` | FLOAT | Total value of sales occurring within 14 days of an ad click. |
| `units_sold14d` | INTEGER | Number of attributed units sold within 14 days of a click or view. Only valid for Sponsored Brands version 3 campaigns, not Sponsored Brands video or multi-ad group (version 4) campaigns. Includes sales attributed to both clicks and views for `vCPM` campaigns, but only sales attributed to clicks for `CPC` campaigns. |
| `units_sold_clicks14d` | INTEGER | Total number of units sold within 14 days of an ad click. |

</details>

### SB Search Term Report

Sponsored Brands search term-level performance metrics (API v3). Analyze Sponsored Brands search term performance with full v3 metrics.

Table: `sb_search_term_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_group_id` (key) | STRING | Unique numerical ID of the ad group. |
| `campaign_id` (key) | STRING | The ID associated with a campaign. |
| `keyword_id` (key) | STRING | ID associated with a keyword or targeting expression. |
| `search_term` (key) | STRING | The search term used by the customer. Same as query. |
| `ad_group_name` | STRING | The name of the ad group as entered by the advertiser. |
| `ad_keyword_status` | STRING | Current status of a keyword. |
| `campaign_budget_amount` | FLOAT | Total budget allocated to the campaign. |
| `campaign_budget_currency_code` | STRING | The currency code associated with the campaign. |
| `campaign_budget_type` | STRING | Budget type: daily or lifetime. |
| `campaign_name` | STRING | The name associated with a campaign. |
| `campaign_status` | STRING | The status of a campaign. |
| `cost_type` | STRING | Determines how the campaign will bid and charge. One of `vCPM` (cost per thousand viewable impressions) or `CPC` (cost per click). |
| `date` (key) | DATE | Date when the ad activity occurred in the format YYYY-MM-DD. |
| `end_date` | DATE | Day of the row, same value as date: each report row covers a single day (YYYY-MM-DD). |
| `keyword_bid` | FLOAT | Bid associated with a keyword or targeting expression. |
| `keyword_text` | STRING | Text of the keyword. |
| `keyword_type` | STRING | Type of matching for the keyword used in bid. For keywords, one of: BROAD, PHRASE, or EXACT. For Sponsored Products reports, keywordType can also contain the type of targeting expressions, one of: TARGETING_EXPRESSION or TARGETING_EXPRESSION_PREDEFINED. |
| `match_type` | STRING | Type of matching for the keyword used in bid. For keywords, one of: BROAD, PHRASE, or EXACT. For Sponsored Products reports, `keywordType` can also contain the type of targeting expressions, one of: TARGETING_EXPRESSION or TARGETING_EXPRESSION_PREDEFINED. The Amazon Ads Console uses "-" in place of `TARGETING_EXPRESSION` or `TARGETING_EXPRESSION_PREDEFINED` in generated reports. |
| `start_date` | DATE | Day of the row, same value as date: each report row covers a single day (YYYY-MM-DD). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `add_to_list` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad view or click. Use Total ATL to see all conversions for products from the brand. |
| `add_to_list_from_clicks` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad click. |
| `clicks` | INTEGER | Total number of clicks on an ad. |
| `cost` | FLOAT | Total cost of ad clicks. |
| `impressions` | INTEGER | Total number of ad impressions. |
| `kindle_edition_normalized_pages_read14d` | INTEGER | Number of attributed Kindle edition normalized pages read within 14 days of ad click. |
| `kindle_edition_normalized_pages_royalties14d` | FLOAT | The estimated royalties of attributed estimated Kindle edition normalized pages within 14 days of ad click. |
| `purchases` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad click or view. |
| `purchases_clicks` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad click. |
| `qualified_borrows` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `qualified_borrows_from_clicks` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users downloading the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows_from_clicks` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users who clicked on the ad, downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `sales` | FLOAT | Total value of sales occurring within 14 days of an ad click or view. |
| `sales_clicks` | FLOAT | Total value of sales occurring within 14 days of an ad click. |
| `units_sold` | INTEGER | Number of attributed units sold within 14 days of an ad click or view. |
| `video5_second_view_rate` | FLOAT | The percentage of impressions where the customer watched the complete video or 5 seconds of the video (whichever is shorter). Sponsored Brands and Sponsored Products video-only metric. |
| `video5_second_views` | INTEGER | The number of impressions where the customer watched the complete video or 5 seconds (whichever is shorter). Sponsored Brands and Sponsored Products video-only metric. |
| `video_complete_views` | INTEGER | The number of impressions where the video was viewed to 100%. |
| `video_first_quartile_views` | INTEGER | The number of impressions where the video was viewed to 25%. |
| `video_midpoint_views` | INTEGER | The number of impressions where the video was viewed to 50%. |
| `video_third_quartile_views` | INTEGER | The number of impressions where the video was viewed to 75%. |
| `video_unmutes` | INTEGER | The number of impressions where a customer unmuted the video. |
| `view_click_through_rate` | FLOAT | Click-through rate for views (clicks divided by views). |
| `viewability_rate` | FLOAT | View-through rate (vtr). Views divided by impressions. |
| `viewable_impressions` | INTEGER | Number of impressions that met the Media Ratings Council (MRC) viewability standard. See viewability details at https://advertising.amazon.com/library/guides/viewability. |

</details>

### SB Targeting Report

Sponsored Brands targeting-level performance metrics (API v3). Analyze Sponsored Brands keyword and product targeting performance with full v3 metrics.

Table: `sb_targeting_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `ad_group_id` (key) | STRING | Unique numerical ID of the ad group. |
| `campaign_id` (key) | STRING | The ID associated with a campaign. |
| `keyword_id` (key) | STRING | ID associated with a keyword or targeting expression. |
| `targeting_id` (key) | STRING | The identifier of the targeting expression. |
| `ad_group_name` | STRING | The name of the ad group as entered by the advertiser. |
| `ad_keyword_status` | STRING | Current status of a keyword. |
| `campaign_budget_amount` | FLOAT | Total budget allocated to the campaign. |
| `campaign_budget_currency_code` | STRING | The currency code associated with the campaign. |
| `campaign_budget_type` | STRING | Budget type: daily or lifetime. |
| `campaign_name` | STRING | The name associated with a campaign. |
| `campaign_status` | STRING | The status of a campaign. |
| `cost_type` | STRING | Determines how the campaign will bid and charge. One of `vCPM` (cost per thousand viewable impressions) or `CPC` (cost per click). |
| `date` (key) | DATE | Date when the ad activity occurred in the format YYYY-MM-DD. |
| `end_date` | DATE | Day of the row, same value as date: each report row covers a single day (YYYY-MM-DD). |
| `keyword_bid` | FLOAT | Bid associated with a keyword or targeting expression. |
| `keyword_text` | STRING | Text of the keyword. |
| `keyword_type` | STRING | Type of matching for the keyword used in bid. For keywords, one of: BROAD, PHRASE, or EXACT. For Sponsored Products reports, keywordType can also contain the type of targeting expressions, one of: TARGETING_EXPRESSION or TARGETING_EXPRESSION_PREDEFINED. |
| `match_type` | STRING | Type of matching for the keyword used in bid. For keywords, one of: BROAD, PHRASE, or EXACT. For Sponsored Products reports, `keywordType` can also contain the type of targeting expressions, one of: TARGETING_EXPRESSION or TARGETING_EXPRESSION_PREDEFINED. The Amazon Ads Console uses "-" in place of `TARGETING_EXPRESSION` or `TARGETING_EXPRESSION_PREDEFINED` in generated reports. |
| `start_date` | DATE | Day of the row, same value as date: each report row covers a single day (YYYY-MM-DD). |
| `targeting_expression` | STRING | A string representation of the expression object used in the targeting clause. |
| `targeting_text` | STRING | The text used in the targeting expression. |
| `targeting_type` | STRING | The type of targeting used in the expression. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `add_to_cart` | INTEGER | Number of times shoppers added products from a brand to their cart, attributed to an ad view or click. |
| `add_to_cart_clicks` | INTEGER | Number of times shoppers added products from a brand to their cart, attributed to an ad click. |
| `add_to_cart_rate` | FLOAT | Calculated by dividing addToCart by impressions. |
| `add_to_list` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad view or click. Use Total ATL to see all conversions for products from the brand. |
| `add_to_list_from_clicks` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad click. |
| `branded_searches` | INTEGER | The number of searches that included the name of your brand occurring within 14 days of an ad click or view. |
| `branded_searches_clicks` | INTEGER | The number of searches that included the name of your brand occurring within 14 days of an ad click. |
| `clicks` | INTEGER | Total number of clicks on an ad. |
| `cost` | FLOAT | Total cost of ad clicks. |
| `detail_page_views` | INTEGER | Number of detail page views occurring within 14 days of an ad click or view. |
| `detail_page_views_clicks` | INTEGER | Number of detail page views occurring within 14 days of an ad click. |
| `e_cp_add_to_cart` | FLOAT | Effect cost per add to cart, calculated by cost divided by add-to-cart. |
| `impressions` | INTEGER | Total number of ad impressions. |
| `new_to_brand_detail_page_view_rate` | FLOAT | Calculated by dividing newToBrandDetailPageViews by impressions. |
| `new_to_brand_detail_page_views` | INTEGER | The number of new detail page views from shoppers who have not previously viewed a detail page with an `ASIN` of the same brand in past 365 days and who either clicked or viewed an ad. |
| `new_to_brand_detail_page_views_clicks` | INTEGER | The number of new detail page views from shoppers who have not previously viewed a detail page with an `ASIN` of the same brand in past 365 days and who clicked an ad. |
| `new_to_brand_ecp_detail_page_view` | FLOAT | Effective cost per new-to-brand detail page view, calculated by cost divided by new-to-brand detail page view. |
| `new_to_brand_purchases` | INTEGER | The number of first-time orders for brand products over a one-year lookback window resulting from an ad click or view. Not available for book vendors. |
| `new_to_brand_purchases_clicks` | INTEGER | The number of first-time orders for brand products over a one-year lookback window resulting from an ad click. Not available for book vendors. |
| `new_to_brand_purchases_percentage` | FLOAT | The percentage of total orders that are new-to-brand orders within 14 days of an ad click. Not available for book vendors. |
| `new_to_brand_purchases_rate` | FLOAT | The percentage of total orders that are new-to-brand orders. Not available for book vendors. |
| `new_to_brand_sales` | FLOAT | Total value of new-to-brand sales occurring within 14 days of an ad click or view. Not available for book vendors. |
| `new_to_brand_sales_clicks` | FLOAT | Total value of new-to-brand sales occurring within 14 days of an ad click. Not available for book vendors. |
| `new_to_brand_sales_percentage` | FLOAT | Percentage of total sales made up of new-to-brand purchases within 14 days of an ad click. Not available for book vendors. Same as newToBrandSalesPercentage14d. |
| `new_to_brand_units_sold` | INTEGER | Total number of attributed units ordered as part of new-to-brand sales occurring within 14 days of an ad click or view. Not available for book vendors. |
| `new_to_brand_units_sold_clicks` | INTEGER | Total number of attributed units ordered as part of new-to-brand sales occurring within 14 days of an ad click. Not available for book vendors. |
| `new_to_brand_units_sold_percentage` | FLOAT | Percentage of total attributed units ordered within 14 days of an ad click that are part of a new-to-brand purchase. Not available for book vendors. Same as newToBrandUnitsSoldPercentage14d. |
| `purchases` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad click or view. |
| `purchases_clicks` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad click. |
| `purchases_promoted` | INTEGER | Number of attributed conversion events occurring within 14 days of ad click or view where the purchased `SKU` was the same as the `SKU` advertised. Same as purchasesSameSku14d. |
| `qualified_borrows` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `qualified_borrows_from_clicks` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users downloading the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows_from_clicks` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users who clicked on the ad, downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `sales` | FLOAT | Total value of sales occurring within 14 days of an ad click or view. |
| `sales_clicks` | FLOAT | Total value of sales occurring within 14 days of an ad click. |
| `sales_promoted` | FLOAT | Total value of sales occurring within 14 days of ad click or view where the purchased `SKU` was the same as the `SKU` advertised. Same as attributedSales14dSameSKU. |
| `top_of_search_impression_share` | FLOAT | The percentage of top-of-search impressions earned out of all the top-of-search impressions that were eligible for a given date range. Various factors determine the eligibility for an impression including campaign status and targeting status. |
| `units_sold` | INTEGER | Number of attributed units sold within 14 days of an ad click or view. |
| `units_sold_clicks` | INTEGER | Number of attributed units sold within 14 days of an ad click. |
| `video5_second_view_rate` | FLOAT | The percentage of impressions where the customer watched the complete video or 5 seconds of the video (whichever is shorter). Sponsored Brands and Sponsored Products video-only metric. |
| `video5_second_views` | INTEGER | The number of impressions where the customer watched the complete video or 5 seconds (whichever is shorter). Sponsored Brands and Sponsored Products video-only metric. |
| `video_complete_views` | INTEGER | The number of impressions where the video was viewed to 100%. |
| `video_first_quartile_views` | INTEGER | The number of impressions where the video was viewed to 25%. |
| `video_midpoint_views` | INTEGER | The number of impressions where the video was viewed to 50%. |
| `video_third_quartile_views` | INTEGER | The number of impressions where the video was viewed to 75%. |
| `video_unmutes` | INTEGER | The number of impressions where a customer unmuted the video. |
| `view_click_through_rate` | FLOAT | Click-through rate for views (clicks divided by views). |
| `viewability_rate` | FLOAT | View-through rate (vtr). Views divided by impressions. |
| `viewable_impressions` | INTEGER | Number of impressions that met the Media Ratings Council (MRC) viewability standard. See viewability details at https://advertising.amazon.com/library/guides/viewability. |

</details>

### SD Advertised Product Report

Sponsored Display advertised product performance (API v3). Analyze Sponsored Display advertised product performance by ASIN.

Table: `sd_advertised_product_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date |
| `campaign_id` (key) | STRING | Campaign ID |
| `ad_group_id` (key) | STRING | Ad group ID |
| `ad_id` (key) | STRING | Ad ID |
| `advertised_asin` (key) | STRING | Advertised ASIN |
| `ad_group_name` | STRING | The name of the ad group as entered by the advertiser. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Total impressions |
| `clicks` | INTEGER | Total clicks |
| `cost` | FLOAT | Total cost |
| `sales` | FLOAT | Total attributed sales (view-through included) |
| `purchases` | INTEGER | Total attributed purchases (view-through included) |
| `add_to_cart` | INTEGER | Number of times shoppers added products from a brand to their cart, attributed to an ad view or click. |
| `add_to_cart_clicks` | INTEGER | Number of times shoppers added products from a brand to their cart, attributed to an ad click. |
| `add_to_cart_rate` | FLOAT | Calculated by dividing addToCart by impressions. |
| `add_to_cart_views` | INTEGER | Number of times shoppers added products from the brand to their cart, attributed to an ad view. |
| `add_to_list` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad view or click. Use Total ATL to see all conversions for products from the brand. |
| `add_to_list_from_clicks` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad click. |
| `add_to_list_from_views` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad view. |
| `qualified_borrows` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `qualified_borrows_from_clicks` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `qualified_borrows_from_views` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users downloading the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows_from_clicks` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users who clicked on the ad, downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows_from_views` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users who viewed the ad, downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `branded_searches` | INTEGER | The number of searches that included the name of your brand occurring within 14 days of an ad click or view. |
| `branded_searches_clicks` | INTEGER | The number of searches that included the name of your brand occurring within 14 days of an ad click. |
| `branded_searches_views` | INTEGER | The number of times shoppers searched for a brand promoted in the campaign, attributed to an ad view. |
| `branded_search_rate` | FLOAT | Rate of Branded Searches relative to the number of impressions. (BS/Impressions) |
| `detail_page_views` | INTEGER | Number of detail page views occurring within 14 days of an ad click or view. |
| `detail_page_views_clicks` | INTEGER | Number of detail page views occurring within 14 days of an ad click. |
| `e_cp_add_to_cart` | FLOAT | Effect cost per add to cart, calculated by cost divided by add-to-cart. |
| `impressions_views` | INTEGER | Number of impressions that met the Media Ratings Council (MRC) viewability standard. See viewability details at https://advertising.amazon.com/library/guides/viewability. |
| `kindle_edition_normalized_pages_read` | INTEGER | Number of attributed Kindle edition normalized pages read within 14 days of ad click or ad view. |
| `kindle_edition_normalized_pages_read_from_clicks` | INTEGER | Number of attributed Kindle edition normalized pages read within 14 days of ad click. |
| `kindle_edition_normalized_pages_read_from_views` | INTEGER |  |
| `kindle_edition_normalized_pages_royalties` | FLOAT | The estimated royalties of attributed estimated Kindle edition normalized pages within 14 days of ad click or ad view. |
| `kindle_edition_normalized_pages_royalties_from_clicks` | FLOAT | The estimated royalties of attributed estimated Kindle edition normalized pages within 14 days of ad click. |
| `kindle_edition_normalized_pages_royalties_from_views` | FLOAT | The estimated royalties of attributed estimated Kindle edition normalized pages within 14 days of ad view. |
| `new_to_brand_purchases` | INTEGER | The number of first-time orders for brand products over a one-year lookback window resulting from an ad click or view. Not available for book vendors. |
| `new_to_brand_purchases_clicks` | INTEGER | The number of first-time orders for brand products over a one-year lookback window resulting from an ad click. Not available for book vendors. |
| `new_to_brand_sales_clicks` | FLOAT | Total value of new-to-brand sales occurring within 14 days of an ad click. Not available for book vendors. |
| `new_to_brand_units_sold` | INTEGER | Total number of attributed units ordered as part of new-to-brand sales occurring within 14 days of an ad click or view. Not available for book vendors. |
| `new_to_brand_units_sold_clicks` | INTEGER | Total number of attributed units ordered as part of new-to-brand sales occurring within 14 days of an ad click. Not available for book vendors. |
| `purchases_clicks` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad click. |
| `purchases_promoted_clicks` | INTEGER | Number of attributed conversion events occurring within 14 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `sales_clicks` | FLOAT | Total value of sales occurring within 14 days of an ad click. |
| `sales_promoted_clicks` | FLOAT | Total value of sales occurring within 14 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold` | INTEGER | Number of attributed units sold within 14 days of an ad click or view. |
| `units_sold_clicks` | INTEGER | Number of attributed units sold within 14 days of an ad click. |
| `video_complete_views` | INTEGER | The number of impressions where the video was viewed to 100%. |
| `video_first_quartile_views` | INTEGER | The number of impressions where the video was viewed to 25%. |
| `video_midpoint_views` | INTEGER | The number of impressions where the video was viewed to 50%. |
| `video_third_quartile_views` | INTEGER | The number of impressions where the video was viewed to 75%. |
| `video_unmutes` | INTEGER | The number of impressions where a customer unmuted the video. |
| `viewability_rate` | FLOAT | View-through rate (vtr). Views divided by impressions. |
| `view_click_through_rate` | FLOAT | Click-through rate for views (clicks divided by views). |

</details>

### SD Campaign Report

Sponsored Display campaign-level performance metrics (API v3). Analyze Sponsored Display campaign performance: impressions, clicks, cost, and attributed sales.

Table: `sd_campaign_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date |
| `campaign_id` (key) | STRING | Campaign ID |
| `campaign_name` | STRING | Campaign name |
| `campaign_budget_currency_code` | STRING | The currency code associated with the campaign. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Total impressions |
| `clicks` | INTEGER | Total clicks |
| `cost` | FLOAT | Total cost |
| `sales` | FLOAT | Total attributed sales (view-through included) |
| `purchases` | INTEGER | Total attributed purchases (view-through included) |
| `sales_promoted_clicks` | FLOAT | Sales of promoted products attributed to clicks |
| `purchases_promoted_clicks` | INTEGER | Purchases of promoted products attributed to clicks |
| `add_to_cart` | INTEGER | Number of times shoppers added products from a brand to their cart, attributed to an ad view or click. |
| `add_to_cart_clicks` | INTEGER | Number of times shoppers added products from a brand to their cart, attributed to an ad click. |
| `add_to_cart_rate` | FLOAT | Calculated by dividing addToCart by impressions. |
| `add_to_cart_views` | INTEGER | Number of times shoppers added products from the brand to their cart, attributed to an ad view. |
| `add_to_list` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad view or click. Use Total ATL to see all conversions for products from the brand. |
| `add_to_list_from_clicks` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad click. |
| `add_to_list_from_views` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad view. |
| `qualified_borrows` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `qualified_borrows_from_clicks` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `qualified_borrows_from_views` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users downloading the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows_from_clicks` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users who clicked on the ad, downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows_from_views` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users who viewed the ad, downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `branded_searches` | INTEGER | The number of searches that included the name of your brand occurring within 14 days of an ad click or view. |
| `branded_searches_clicks` | INTEGER | The number of searches that included the name of your brand occurring within 14 days of an ad click. |
| `branded_searches_views` | INTEGER | The number of times shoppers searched for a brand promoted in the campaign, attributed to an ad view. |
| `branded_search_rate` | FLOAT | Rate of Branded Searches relative to the number of impressions. (BS/Impressions) |
| `detail_page_views` | INTEGER | Number of detail page views occurring within 14 days of an ad click or view. |
| `detail_page_views_clicks` | INTEGER | Number of detail page views occurring within 14 days of an ad click. |
| `e_cp_add_to_cart` | FLOAT | Effect cost per add to cart, calculated by cost divided by add-to-cart. |
| `e_cp_brand_search` | FLOAT | Effective (average) cost to acquire a Branded Search. |
| `impressions_views` | INTEGER | Number of impressions that met the Media Ratings Council (MRC) viewability standard. See viewability details at https://advertising.amazon.com/library/guides/viewability. |
| `kindle_edition_normalized_pages_read` | INTEGER | Number of attributed Kindle edition normalized pages read within 14 days of ad click or ad view. |
| `kindle_edition_normalized_pages_read_from_clicks` | INTEGER | Number of attributed Kindle edition normalized pages read within 14 days of ad click. |
| `kindle_edition_normalized_pages_read_from_views` | INTEGER |  |
| `kindle_edition_normalized_pages_royalties` | FLOAT | The estimated royalties of attributed estimated Kindle edition normalized pages within 14 days of ad click or ad view. |
| `kindle_edition_normalized_pages_royalties_from_clicks` | FLOAT | The estimated royalties of attributed estimated Kindle edition normalized pages within 14 days of ad click. |
| `kindle_edition_normalized_pages_royalties_from_views` | FLOAT | The estimated royalties of attributed estimated Kindle edition normalized pages within 14 days of ad view. |
| `new_to_brand_purchases` | INTEGER | The number of first-time orders for brand products over a one-year lookback window resulting from an ad click or view. Not available for book vendors. |
| `new_to_brand_purchases_clicks` | INTEGER | The number of first-time orders for brand products over a one-year lookback window resulting from an ad click. Not available for book vendors. |
| `new_to_brand_sales_clicks` | FLOAT | Total value of new-to-brand sales occurring within 14 days of an ad click. Not available for book vendors. |
| `new_to_brand_units_sold` | INTEGER | Total number of attributed units ordered as part of new-to-brand sales occurring within 14 days of an ad click or view. Not available for book vendors. |
| `new_to_brand_units_sold_clicks` | INTEGER | Total number of attributed units ordered as part of new-to-brand sales occurring within 14 days of an ad click. Not available for book vendors. |
| `purchases_clicks` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad click. |
| `sales_clicks` | FLOAT | Total value of sales occurring within 14 days of an ad click. |
| `units_sold` | INTEGER | Number of attributed units sold within 14 days of an ad click or view. |
| `units_sold_clicks` | INTEGER | Number of attributed units sold within 14 days of an ad click. |
| `video_complete_views` | INTEGER | The number of impressions where the video was viewed to 100%. |
| `video_first_quartile_views` | INTEGER | The number of impressions where the video was viewed to 25%. |
| `video_midpoint_views` | INTEGER | The number of impressions where the video was viewed to 50%. |
| `video_third_quartile_views` | INTEGER | The number of impressions where the video was viewed to 75%. |
| `video_unmutes` | INTEGER | The number of impressions where a customer unmuted the video. |
| `viewability_rate` | FLOAT | View-through rate (vtr). Views divided by impressions. |
| `view_click_through_rate` | FLOAT | Click-through rate for views (clicks divided by views). |

</details>

### SD Campaign Target Report

Sponsored Display campaign performance broken down by matched target ASIN. Sponsored Display campaign performance broken down by matched target ASIN.

Table: `sd_campaign_target_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `campaign_budget_currency_code` | STRING | The currency code associated with the campaign. |
| `campaign_id` (key) | STRING | The ID associated with a campaign. |
| `campaign_name` | STRING | The name associated with a campaign. |
| `date` (key) | DATE | Date when the ad activity occurred in the format YYYY-MM-DD. |
| `matched_target_asin` (key) | STRING | The `ASIN` associated with the product page where a Sponsored Display ad appeared. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `add_to_cart` | INTEGER | Number of times shoppers added products from a brand to their cart, attributed to an ad view or click. |
| `add_to_cart_clicks` | INTEGER | Number of times shoppers added products from a brand to their cart, attributed to an ad click. |
| `add_to_cart_rate` | FLOAT | Calculated by dividing addToCart by impressions. |
| `add_to_cart_views` | INTEGER | Number of times shoppers added products from the brand to their cart, attributed to an ad view. |
| `add_to_list` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad view or click. Use Total ATL to see all conversions for products from the brand. |
| `add_to_list_from_clicks` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad click. |
| `add_to_list_from_views` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad view. |
| `qualified_borrows` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `qualified_borrows_from_clicks` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `qualified_borrows_from_views` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users downloading the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows_from_clicks` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users who clicked on the ad, downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows_from_views` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users who viewed the ad, downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `branded_searches` | INTEGER | The number of searches that included the name of your brand occurring within 14 days of an ad click or view. |
| `branded_searches_clicks` | INTEGER | The number of searches that included the name of your brand occurring within 14 days of an ad click. |
| `branded_searches_views` | INTEGER | The number of times shoppers searched for a brand promoted in the campaign, attributed to an ad view. |
| `branded_search_rate` | FLOAT | Rate of Branded Searches relative to the number of impressions. (BS/Impressions) |
| `clicks` | INTEGER | Total number of clicks on an ad. |
| `cost` | FLOAT | Total cost of ad clicks. |
| `detail_page_views` | INTEGER | Number of detail page views occurring within 14 days of an ad click or view. |
| `detail_page_views_clicks` | INTEGER | Number of detail page views occurring within 14 days of an ad click. |
| `e_cp_add_to_cart` | FLOAT | Effect cost per add to cart, calculated by cost divided by add-to-cart. |
| `e_cp_brand_search` | FLOAT | Effective (average) cost to acquire a Branded Search. |
| `impressions` | INTEGER | Total number of ad impressions. |
| `impressions_views` | INTEGER | Number of impressions that met the Media Ratings Council (MRC) viewability standard. See viewability details at https://advertising.amazon.com/library/guides/viewability. |
| `kindle_edition_normalized_pages_read` | INTEGER | Number of attributed Kindle edition normalized pages read within 14 days of ad click or ad view. |
| `kindle_edition_normalized_pages_read_from_clicks` | INTEGER | Number of attributed Kindle edition normalized pages read within 14 days of ad click. |
| `kindle_edition_normalized_pages_read_from_views` | INTEGER |  |
| `kindle_edition_normalized_pages_royalties` | FLOAT | The estimated royalties of attributed estimated Kindle edition normalized pages within 14 days of ad click or ad view. |
| `kindle_edition_normalized_pages_royalties_from_clicks` | FLOAT | The estimated royalties of attributed estimated Kindle edition normalized pages within 14 days of ad click. |
| `kindle_edition_normalized_pages_royalties_from_views` | FLOAT | The estimated royalties of attributed estimated Kindle edition normalized pages within 14 days of ad view. |
| `new_to_brand_purchases` | INTEGER | The number of first-time orders for brand products over a one-year lookback window resulting from an ad click or view. Not available for book vendors. |
| `new_to_brand_purchases_clicks` | INTEGER | The number of first-time orders for brand products over a one-year lookback window resulting from an ad click. Not available for book vendors. |
| `new_to_brand_sales_clicks` | FLOAT | Total value of new-to-brand sales occurring within 14 days of an ad click. Not available for book vendors. |
| `new_to_brand_units_sold` | INTEGER | Total number of attributed units ordered as part of new-to-brand sales occurring within 14 days of an ad click or view. Not available for book vendors. |
| `new_to_brand_units_sold_clicks` | INTEGER | Total number of attributed units ordered as part of new-to-brand sales occurring within 14 days of an ad click. Not available for book vendors. |
| `purchases` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad click or view. |
| `purchases_clicks` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad click. |
| `purchases_promoted_clicks` | FLOAT | Number of attributed conversion events occurring within 14 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `sales` | FLOAT | Total value of sales occurring within 14 days of an ad click or view. |
| `sales_clicks` | FLOAT | Total value of sales occurring within 14 days of an ad click. |
| `sales_promoted_clicks` | FLOAT | Total value of sales occurring within 14 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold` | INTEGER | Number of attributed units sold within 14 days of an ad click or view. |
| `units_sold_clicks` | INTEGER | Number of attributed units sold within 14 days of an ad click. |
| `video_complete_views` | INTEGER | The number of impressions where the video was viewed to 100%. |
| `video_first_quartile_views` | INTEGER | The number of impressions where the video was viewed to 25%. |
| `video_midpoint_views` | INTEGER | The number of impressions where the video was viewed to 50%. |
| `video_third_quartile_views` | INTEGER | The number of impressions where the video was viewed to 75%. |
| `video_unmutes` | INTEGER | The number of impressions where a customer unmuted the video. |
| `viewability_rate` | FLOAT | View-through rate (vtr). Views divided by impressions. |
| `view_click_through_rate` | FLOAT | Click-through rate for views (clicks divided by views). |

</details>

### SD Gross and Invalids Report

Sponsored Display gross and invalid traffic metrics (API v3). Analyze Sponsored Display gross traffic metrics.

Table: `sd_gross_and_invalids_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date |
| `campaign_id` (key) | STRING | Campaign ID |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Total impressions |
| `clicks` | INTEGER | Total clicks |
| `gross_impressions` | INTEGER | Gross impressions before invalid filtering |
| `gross_clicks` | INTEGER | Gross clicks before invalid filtering |
| `invalid_impressions` | INTEGER | Invalid impressions filtered out |
| `invalid_clicks` | INTEGER | Invalid clicks filtered out |

</details>

### SD Purchased Product Report

Sponsored Display purchased product performance (API v3). Analyze Sponsored Display purchased product performance.

Table: `sd_purchased_product_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date |
| `campaign_id` (key) | STRING | Campaign ID |
| `ad_group_id` (key) | STRING | Ad group ID |
| `promoted_asin` (key) | STRING | Advertised ASIN that was promoted |
| `purchased_asin` (key) | STRING | Purchased ASIN (brand halo) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `sales_brand_halo` | FLOAT | Brand halo sales (non-promoted ASINs) |
| `conversions_brand_halo` | INTEGER | Brand halo conversions (non-promoted ASINs) |

</details>

### SD Targeting Report

Sponsored Display targeting performance metrics (API v3). Analyze Sponsored Display targeting performance.

Table: `sd_targeting_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date |
| `campaign_id` (key) | STRING | Campaign ID |
| `ad_group_id` (key) | STRING | Ad group ID |
| `targeting_id` (key) | STRING | Target ID |
| `targeting_expression` | STRING | Targeting expression |
| `ad_group_name` | STRING | The name of the ad group as entered by the advertiser. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Total impressions |
| `clicks` | INTEGER | Total clicks |
| `cost` | FLOAT | Total cost |
| `sales` | FLOAT | Total attributed sales (view-through included) |
| `purchases` | INTEGER | Total attributed purchases (view-through included) |
| `add_to_cart` | INTEGER | Number of times shoppers added products from a brand to their cart, attributed to an ad view or click. |
| `add_to_cart_clicks` | INTEGER | Number of times shoppers added products from a brand to their cart, attributed to an ad click. |
| `add_to_cart_rate` | FLOAT | Calculated by dividing addToCart by impressions. |
| `add_to_cart_views` | INTEGER | Number of times shoppers added products from the brand to their cart, attributed to an ad view. |
| `add_to_list` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad view or click. Use Total ATL to see all conversions for products from the brand. |
| `add_to_list_from_clicks` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad click. |
| `add_to_list_from_views` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad view. |
| `qualified_borrows` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `qualified_borrows_from_clicks` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `qualified_borrows_from_views` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users downloading the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows_from_clicks` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users who clicked on the ad, downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows_from_views` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users who viewed the ad, downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `branded_searches` | INTEGER | The number of searches that included the name of your brand occurring within 14 days of an ad click or view. |
| `branded_searches_clicks` | INTEGER | The number of searches that included the name of your brand occurring within 14 days of an ad click. |
| `branded_searches_views` | INTEGER | The number of times shoppers searched for a brand promoted in the campaign, attributed to an ad view. |
| `branded_search_rate` | FLOAT | Rate of Branded Searches relative to the number of impressions. (BS/Impressions) |
| `detail_page_views` | INTEGER | Number of detail page views occurring within 14 days of an ad click or view. |
| `detail_page_views_clicks` | INTEGER | Number of detail page views occurring within 14 days of an ad click. |
| `e_cp_add_to_cart` | FLOAT | Effect cost per add to cart, calculated by cost divided by add-to-cart. |
| `e_cp_brand_search` | FLOAT | Effective (average) cost to acquire a Branded Search. |
| `impressions_views` | INTEGER | Number of impressions that met the Media Ratings Council (MRC) viewability standard. See viewability details at https://advertising.amazon.com/library/guides/viewability. |
| `kindle_edition_normalized_pages_read` | INTEGER | Number of attributed Kindle edition normalized pages read within 14 days of ad click or ad view. |
| `kindle_edition_normalized_pages_read_from_clicks` | INTEGER | Number of attributed Kindle edition normalized pages read within 14 days of ad click. |
| `kindle_edition_normalized_pages_read_from_views` | INTEGER |  |
| `kindle_edition_normalized_pages_royalties` | FLOAT | The estimated royalties of attributed estimated Kindle edition normalized pages within 14 days of ad click or ad view. |
| `kindle_edition_normalized_pages_royalties_from_clicks` | FLOAT | The estimated royalties of attributed estimated Kindle edition normalized pages within 14 days of ad click. |
| `kindle_edition_normalized_pages_royalties_from_views` | FLOAT | The estimated royalties of attributed estimated Kindle edition normalized pages within 14 days of ad view. |
| `new_to_brand_purchases` | INTEGER | The number of first-time orders for brand products over a one-year lookback window resulting from an ad click or view. Not available for book vendors. |
| `new_to_brand_purchases_clicks` | INTEGER | The number of first-time orders for brand products over a one-year lookback window resulting from an ad click. Not available for book vendors. |
| `new_to_brand_sales_clicks` | FLOAT | Total value of new-to-brand sales occurring within 14 days of an ad click. Not available for book vendors. |
| `new_to_brand_units_sold` | INTEGER | Total number of attributed units ordered as part of new-to-brand sales occurring within 14 days of an ad click or view. Not available for book vendors. |
| `new_to_brand_units_sold_clicks` | INTEGER | Total number of attributed units ordered as part of new-to-brand sales occurring within 14 days of an ad click. Not available for book vendors. |
| `purchases_clicks` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad click. |
| `purchases_promoted_clicks` | INTEGER | Number of attributed conversion events occurring within 14 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `sales_clicks` | FLOAT | Total value of sales occurring within 14 days of an ad click. |
| `sales_promoted_clicks` | FLOAT | Total value of sales occurring within 14 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold` | INTEGER | Number of attributed units sold within 14 days of an ad click or view. |
| `units_sold_clicks` | INTEGER | Number of attributed units sold within 14 days of an ad click. |
| `video_complete_views` | INTEGER | The number of impressions where the video was viewed to 100%. |
| `video_first_quartile_views` | INTEGER | The number of impressions where the video was viewed to 25%. |
| `video_midpoint_views` | INTEGER | The number of impressions where the video was viewed to 50%. |
| `video_third_quartile_views` | INTEGER | The number of impressions where the video was viewed to 75%. |
| `video_unmutes` | INTEGER | The number of impressions where a customer unmuted the video. |
| `viewability_rate` | FLOAT | View-through rate (vtr). Views divided by impressions. |
| `view_click_through_rate` | FLOAT | Click-through rate for views (clicks divided by views). |

</details>

### SP Ad Group Report

Sponsored Products ad group-level performance metrics (API v3). Analyze Sponsored Products ad group performance: impressions, clicks, cost, and attributed sales.

Table: `sp_adgroup_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date |
| `campaign_id` (key) | STRING | Campaign ID |
| `ad_group_id` (key) | STRING | Ad group ID |
| `ad_group_name` | STRING | Ad group name |
| `campaign_bidding_strategy` | STRING | The bidding strategy associated with a campaign. |
| `campaign_name` | STRING | The name associated with a campaign. |
| `campaign_status` | STRING | The status of a campaign. |
| `campaign_budget_amount` | FLOAT | Total budget allocated to the campaign. |
| `campaign_budget_type` | STRING | Budget type: daily or lifetime. |
| `campaign_rule_based_budget_amount` | FLOAT | The value of the rule-based budget for a campaign. |
| `campaign_applicable_budget_rule_id` | STRING | The ID associated to the active budget rule for a campaign. |
| `campaign_applicable_budget_rule_name` | STRING | The name associated to the active budget rule for a campaign. |
| `campaign_budget_currency_code` | STRING | The currency code associated with the campaign. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Total impressions |
| `clicks` | INTEGER | Total clicks |
| `cost` | FLOAT | Total cost |
| `purchases7d` | INTEGER | Purchases within 7 days |
| `sales7d` | FLOAT | Sales within 7 days |
| `add_to_list` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad view or click. Use Total ATL to see all conversions for products from the brand. |
| `qualified_borrows` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users downloading the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `purchases1d` | INTEGER | Number of attributed conversion events occurring within 1 day of an ad click. |
| `purchases14d` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad click. |
| `purchases30d` | INTEGER | Number of attributed conversion events occurring within 30 days of an ad click. |
| `purchases_same_sku1d` | INTEGER | Number of attributed conversion events occurring within 1 day of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `purchases_same_sku7d` | INTEGER | Number of attributed conversion events occurring within 7 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `purchases_same_sku14d` | INTEGER | Number of attributed conversion events occurring within 14 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. Same as purchasesPromoted. |
| `purchases_same_sku30d` | INTEGER | Number of attributed conversion events occurring within 30 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_clicks1d` | INTEGER | Total number of units ordered within 1 day of an ad click. |
| `units_sold_clicks7d` | INTEGER | Total number of units ordered within 7 days of an ad click. |
| `units_sold_clicks14d` | INTEGER | Total number of units sold within 14 days of an ad click. |
| `units_sold_clicks30d` | INTEGER | Total number of units ordered within 30 days of an ad click. |
| `sales1d` | FLOAT | Total value of sales occurring within 1 day of an ad click. |
| `sales14d` | FLOAT | Total value of sales occurring within 14 days of an ad click. Includes sales attributed to both clicks and views for `vCPM` campaigns, but only sales attributed to clicks for `CPC` campaigns. |
| `sales30d` | FLOAT | Total value of sales occurring within 30 days of an ad click. |
| `attributed_sales_same_sku1d` | FLOAT | Total value of sales occurring within 1 day of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `attributed_sales_same_sku7d` | FLOAT | Total value of sales occurring within 7 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `attributed_sales_same_sku14d` | FLOAT | Total value of sales occurring within 14 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `attributed_sales_same_sku30d` | FLOAT | Total value of sales occurring within 30 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_same_sku1d` | INTEGER | Total number of units ordered within 1 day of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_same_sku7d` | INTEGER | Total number of units ordered within 7 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_same_sku14d` | INTEGER | Total number of units ordered within 14 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_same_sku30d` | INTEGER | Total number of units ordered within 30 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `kindle_edition_normalized_pages_read14d` | INTEGER | Number of attributed Kindle edition normalized pages read within 14 days of ad click. |
| `kindle_edition_normalized_pages_royalties14d` | FLOAT | The estimated royalties of attributed estimated Kindle edition normalized pages within 14 days of ad click. |
| `cost_per_click` | FLOAT | Total cost divided by total number of clicks. |
| `click_through_rate` | FLOAT | Clicks divided by impressions. |

</details>

### SP Advertised Product Report

Sponsored Products advertised product performance metrics by ASIN. Sponsored Products advertised product performance metrics by ASIN.

Table: `sp_advertised_product_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Date when the ad activity occurred in the format YYYY-MM-DD. |
| `campaign_name` | STRING | The name associated with a campaign. |
| `campaign_id` (key) | STRING | The ID associated with a campaign. |
| `ad_group_name` | STRING | The name of the ad group as entered by the advertiser. |
| `ad_group_id` (key) | STRING | Unique numerical ID of the ad group. |
| `ad_id` | STRING | Unique numerical ID of the ad. |
| `portfolio_id` | STRING | The portfolio the campaign is associated with. |
| `campaign_budget_currency_code` | STRING | The currency code associated with the campaign. |
| `campaign_budget_type` | STRING | Budget type: daily or lifetime. |
| `campaign_status` | STRING | The status of a campaign. |
| `advertised_asin` (key) | STRING | The `ASIN` or retailer offer ID associated to an advertised product. This value may differ in format and length from a standard 10-character `ASIN`. |
| `advertised_sku` | STRING | The `SKU` being advertised. Not available for vendors. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `add_to_list` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad view or click. Use Total ATL to see all conversions for products from the brand. |
| `qualified_borrows` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users downloading the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `impressions` | INTEGER | Total number of ad impressions. |
| `clicks` | INTEGER | Total number of clicks on an ad. |
| `cost_per_click` | FLOAT | Total cost divided by total number of clicks. |
| `click_through_rate` | FLOAT | Clicks divided by impressions. |
| `cost` | FLOAT | Total cost of ad clicks. |
| `campaign_budget_amount` | FLOAT | Total budget allocated to the campaign. |
| `purchases1d` | INTEGER | Number of attributed conversion events occurring within 1 day of an ad click. |
| `purchases7d` | INTEGER | Number of attributed conversion events occurring within 7 days of an ad click. |
| `purchases14d` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad click. |
| `purchases30d` | INTEGER | Number of attributed conversion events occurring within 30 days of an ad click. |
| `purchases_same_sku1d` | INTEGER | Number of attributed conversion events occurring within 1 day of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `purchases_same_sku7d` | INTEGER | Number of attributed conversion events occurring within 7 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `purchases_same_sku14d` | INTEGER | Number of attributed conversion events occurring within 14 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. Same as purchasesPromoted. |
| `purchases_same_sku30d` | INTEGER | Number of attributed conversion events occurring within 30 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_clicks1d` | INTEGER | Total number of units ordered within 1 day of an ad click. |
| `units_sold_clicks7d` | INTEGER | Total number of units ordered within 7 days of an ad click. |
| `units_sold_clicks14d` | INTEGER | Total number of units sold within 14 days of an ad click. |
| `units_sold_clicks30d` | INTEGER | Total number of units ordered within 30 days of an ad click. |
| `sales1d` | FLOAT | Total value of sales occurring within 1 day of an ad click. |
| `sales7d` | FLOAT | Total value of sales occurring within 7 days of an ad click. |
| `sales14d` | FLOAT | Total value of sales occurring within 14 days of an ad click. Includes sales attributed to both clicks and views for `vCPM` campaigns, but only sales attributed to clicks for `CPC` campaigns. |
| `sales30d` | FLOAT | Total value of sales occurring within 30 days of an ad click. |
| `attributed_sales_same_sku1d` | FLOAT | Total value of sales occurring within 1 day of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `attributed_sales_same_sku7d` | FLOAT | Total value of sales occurring within 7 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `attributed_sales_same_sku14d` | FLOAT | Total value of sales occurring within 14 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `attributed_sales_same_sku30d` | FLOAT | Total value of sales occurring within 30 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `sales_other_sku7d` | FLOAT | Total value of sales occurring within 7 days of an ad click where the purchased `SKU` was different from the `SKU` advertised. |
| `units_sold_same_sku1d` | INTEGER | Total number of units ordered within 1 day of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_same_sku7d` | INTEGER | Total number of units ordered within 7 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_same_sku14d` | INTEGER | Total number of units ordered within 14 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_same_sku30d` | INTEGER | Total number of units ordered within 30 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_other_sku7d` | INTEGER | Total number of units ordered within 7 days of an ad click where the purchased `SKU` was different from the `SKU` advertised. |
| `kindle_edition_normalized_pages_read14d` | INTEGER | Number of attributed Kindle edition normalized pages read within 14 days of ad click. |
| `kindle_edition_normalized_pages_royalties14d` | FLOAT | The estimated royalties of attributed estimated Kindle edition normalized pages within 14 days of ad click. |
| `acos_clicks7d` | FLOAT | Advertising cost of sales based on purchases made within 7 days of an ad click. |
| `acos_clicks14d` | FLOAT | Advertising cost of sales based on purchases made within 14 days of an ad click. |
| `roas_clicks7d` | FLOAT | Return on ad spend based on purchases made within 7 days of an ad click. |
| `roas_clicks14d` | FLOAT | Return on ad spend based on purchases made within 14 days of an ad click. |

</details>

### SP Campaign Placement Report

Sponsored Products campaign performance broken down by ad placement (Top of Search, Product Pages, Rest of Search). Sponsored Products campaign performance broken down by ad placement (Top of Search, Product Pages, Rest of Search).

Table: `sp_campaign_placement_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Date when the ad activity occurred in the format YYYY-MM-DD. |
| `campaign_bidding_strategy` | STRING | The bidding strategy associated with a campaign. |
| `placement_classification` (key) | STRING | The page location where an ad appeared. |
| `campaign_name` | STRING | The name associated with a campaign. |
| `campaign_id` (key) | STRING | The ID associated with a campaign. |
| `campaign_status` | STRING | The status of a campaign. |
| `campaign_budget_type` | STRING | Budget type: daily or lifetime. |
| `campaign_applicable_budget_rule_id` | STRING | The ID associated to the active budget rule for a campaign. |
| `campaign_applicable_budget_rule_name` | STRING | The name associated to the active budget rule for a campaign. |
| `campaign_budget_currency_code` | STRING | The currency code associated with the campaign. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Total number of ad impressions. |
| `add_to_list` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad view or click. Use Total ATL to see all conversions for products from the brand. |
| `qualified_borrows` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users downloading the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `clicks` | INTEGER | Total number of clicks on an ad. |
| `cost` | FLOAT | Total cost of ad clicks. |
| `purchases1d` | INTEGER | Number of attributed conversion events occurring within 1 day of an ad click. |
| `purchases7d` | INTEGER | Number of attributed conversion events occurring within 7 days of an ad click. |
| `purchases14d` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad click. |
| `purchases30d` | INTEGER | Number of attributed conversion events occurring within 30 days of an ad click. |
| `purchases_same_sku1d` | INTEGER | Number of attributed conversion events occurring within 1 day of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `purchases_same_sku7d` | INTEGER | Number of attributed conversion events occurring within 7 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `purchases_same_sku14d` | INTEGER | Number of attributed conversion events occurring within 14 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. Same as purchasesPromoted. |
| `purchases_same_sku30d` | INTEGER | Number of attributed conversion events occurring within 30 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_clicks1d` | INTEGER | Total number of units ordered within 1 day of an ad click. |
| `units_sold_clicks7d` | INTEGER | Total number of units ordered within 7 days of an ad click. |
| `units_sold_clicks14d` | INTEGER | Total number of units sold within 14 days of an ad click. |
| `units_sold_clicks30d` | INTEGER | Total number of units ordered within 30 days of an ad click. |
| `sales1d` | FLOAT | Total value of sales occurring within 1 day of an ad click. |
| `sales7d` | FLOAT | Total value of sales occurring within 7 days of an ad click. |
| `sales14d` | FLOAT | Total value of sales occurring within 14 days of an ad click. Includes sales attributed to both clicks and views for `vCPM` campaigns, but only sales attributed to clicks for `CPC` campaigns. |
| `sales30d` | FLOAT | Total value of sales occurring within 30 days of an ad click. |
| `attributed_sales_same_sku1d` | FLOAT | Total value of sales occurring within 1 day of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `attributed_sales_same_sku7d` | FLOAT | Total value of sales occurring within 7 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `attributed_sales_same_sku14d` | FLOAT | Total value of sales occurring within 14 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `attributed_sales_same_sku30d` | FLOAT | Total value of sales occurring within 30 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_same_sku1d` | INTEGER | Total number of units ordered within 1 day of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_same_sku7d` | INTEGER | Total number of units ordered within 7 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_same_sku14d` | INTEGER | Total number of units ordered within 14 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_same_sku30d` | INTEGER | Total number of units ordered within 30 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `kindle_edition_normalized_pages_read14d` | INTEGER | Number of attributed Kindle edition normalized pages read within 14 days of ad click. |
| `kindle_edition_normalized_pages_royalties14d` | FLOAT | The estimated royalties of attributed estimated Kindle edition normalized pages within 14 days of ad click. |
| `cost_per_click` | FLOAT | Total cost divided by total number of clicks. |
| `click_through_rate` | FLOAT | Clicks divided by impressions. |
| `campaign_budget_amount` | FLOAT | Total budget allocated to the campaign. |
| `campaign_rule_based_budget_amount` | FLOAT | The value of the rule-based budget for a campaign. |
| `top_of_search_impression_share` | FLOAT | The percentage of top-of-search impressions earned out of all the top-of-search impressions that were eligible for a given date range. Various factors determine the eligibility for an impression including campaign status and targeting status. |

</details>

### SP Campaign Report

Sponsored Products campaign-level performance metrics (API v3). Analyze Sponsored Products campaign performance: impressions, clicks, cost, and attributed sales.

Table: `sp_campaign_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date |
| `campaign_id` (key) | STRING | Campaign ID |
| `campaign_name` | STRING | Campaign name |
| `campaign_status` | STRING | Campaign status |
| `campaign_budget_amount` | FLOAT | Campaign budget |
| `campaign_budget_type` | STRING | Budget type |
| `campaign_budget_currency_code` | STRING | Currency code |
| `campaign_bidding_strategy` | STRING | The bidding strategy associated with a campaign. |
| `campaign_applicable_budget_rule_id` | STRING | The ID associated to the active budget rule for a campaign. |
| `campaign_applicable_budget_rule_name` | STRING | The name associated to the active budget rule for a campaign. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Total impressions |
| `clicks` | INTEGER | Total clicks |
| `cost` | FLOAT | Total cost |
| `cost_per_click` | FLOAT | Cost per click |
| `click_through_rate` | FLOAT | Click through rate |
| `purchases7d` | INTEGER | Purchases within 7 days |
| `purchases14d` | INTEGER | Purchases within 14 days |
| `sales7d` | FLOAT | Sales within 7 days |
| `sales14d` | FLOAT | Sales within 14 days |
| `units_sold_clicks7d` | INTEGER | Units sold from clicks within 7 days |
| `top_of_search_impression_share` | FLOAT | Top of search impression share |
| `add_to_list` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad view or click. Use Total ATL to see all conversions for products from the brand. |
| `qualified_borrows` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users downloading the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `purchases1d` | INTEGER | Number of attributed conversion events occurring within 1 day of an ad click. |
| `purchases30d` | INTEGER | Number of attributed conversion events occurring within 30 days of an ad click. |
| `purchases_same_sku1d` | INTEGER | Number of attributed conversion events occurring within 1 day of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `purchases_same_sku7d` | INTEGER | Number of attributed conversion events occurring within 7 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `purchases_same_sku14d` | INTEGER | Number of attributed conversion events occurring within 14 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. Same as purchasesPromoted. |
| `purchases_same_sku30d` | INTEGER | Number of attributed conversion events occurring within 30 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_clicks1d` | INTEGER | Total number of units ordered within 1 day of an ad click. |
| `units_sold_clicks14d` | INTEGER | Total number of units sold within 14 days of an ad click. |
| `units_sold_clicks30d` | INTEGER | Total number of units ordered within 30 days of an ad click. |
| `sales1d` | FLOAT | Total value of sales occurring within 1 day of an ad click. |
| `sales30d` | FLOAT | Total value of sales occurring within 30 days of an ad click. |
| `attributed_sales_same_sku1d` | FLOAT | Total value of sales occurring within 1 day of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `attributed_sales_same_sku7d` | FLOAT | Total value of sales occurring within 7 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `attributed_sales_same_sku14d` | FLOAT | Total value of sales occurring within 14 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `attributed_sales_same_sku30d` | FLOAT | Total value of sales occurring within 30 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_same_sku1d` | INTEGER | Total number of units ordered within 1 day of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_same_sku7d` | INTEGER | Total number of units ordered within 7 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_same_sku14d` | INTEGER | Total number of units ordered within 14 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_same_sku30d` | INTEGER | Total number of units ordered within 30 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `kindle_edition_normalized_pages_read14d` | INTEGER | Number of attributed Kindle edition normalized pages read within 14 days of ad click. |
| `kindle_edition_normalized_pages_royalties14d` | FLOAT | The estimated royalties of attributed estimated Kindle edition normalized pages within 14 days of ad click. |
| `campaign_rule_based_budget_amount` | FLOAT | The value of the rule-based budget for a campaign. |

</details>

### SP Gross and Invalids Report

Sponsored Products gross and invalid traffic metrics (API v3). Analyze Sponsored Products gross traffic and invalid traffic metrics.

Table: `sp_gross_and_invalids_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date |
| `campaign_id` (key) | STRING | Campaign ID |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `gross_impressions` | INTEGER | Gross impressions before invalid filtering |
| `gross_clicks` | INTEGER | Gross clicks before invalid filtering |
| `invalid_impressions` | INTEGER | Invalid impressions filtered out |
| `invalid_clicks` | INTEGER | Invalid clicks filtered out |

</details>

### SP Purchased Product Report

Sponsored Products purchased product performance (API v3). Analyze Sponsored Products purchased product performance by ASIN.

Table: `sp_purchased_product_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date |
| `campaign_id` (key) | STRING | Campaign ID |
| `ad_group_id` (key) | STRING | Ad group ID |
| `keyword_id` (key) | STRING | Keyword ID |
| `advertised_asin` (key) | STRING | Advertised ASIN |
| `purchased_asin` (key) | STRING | Purchased ASIN |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `purchases7d` | INTEGER | Purchases within 7 days |
| `sales7d` | FLOAT | Sales within 7 days |
| `units_sold_clicks7d` | INTEGER | Units sold from clicks within 7 days |

</details>

### SP Search Term Report

Sponsored Products performance by customer search terms (API v3). Analyze Sponsored Products performance by customer search terms.

Table: `sp_search_term_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date |
| `campaign_id` (key) | STRING | Campaign ID |
| `ad_group_id` (key) | STRING | Ad group ID |
| `keyword_id` (key) | STRING | Keyword ID |
| `search_term` (key) | STRING | Customer search term |
| `campaign_name` | STRING | The name associated with a campaign. |
| `campaign_status` | STRING | The status of a campaign. |
| `campaign_budget_amount` | FLOAT | Total budget allocated to the campaign. |
| `campaign_budget_type` | STRING | Budget type: daily or lifetime. |
| `campaign_budget_currency_code` | STRING | The currency code associated with the campaign. |
| `ad_group_name` | STRING | The name of the ad group as entered by the advertiser. |
| `match_type` | STRING | Type of matching for the keyword used in bid. For keywords, one of: BROAD, PHRASE, or EXACT. For Sponsored Products reports, `keywordType` can also contain the type of targeting expressions, one of: TARGETING_EXPRESSION or TARGETING_EXPRESSION_PREDEFINED. The Amazon Ads Console uses "-" in place of `TARGETING_EXPRESSION` or `TARGETING_EXPRESSION_PREDEFINED` in generated reports. |
| `keyword` | STRING | Text of the keyword or a representation of the targeting expression (for Sponsored Products). For Sponsored Products targeting reports, the same value is returned in the targeting metric. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Total impressions |
| `clicks` | INTEGER | Total clicks |
| `cost` | FLOAT | Total cost |
| `purchases7d` | INTEGER | Purchases within 7 days |
| `sales7d` | FLOAT | Sales within 7 days |
| `cost_per_click` | FLOAT | Total cost divided by total number of clicks. |
| `click_through_rate` | FLOAT | Clicks divided by impressions. |
| `purchases1d` | INTEGER | Number of attributed conversion events occurring within 1 day of an ad click. |
| `purchases14d` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad click. |
| `purchases30d` | INTEGER | Number of attributed conversion events occurring within 30 days of an ad click. |
| `purchases_same_sku1d` | INTEGER | Number of attributed conversion events occurring within 1 day of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `purchases_same_sku7d` | INTEGER | Number of attributed conversion events occurring within 7 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `purchases_same_sku14d` | INTEGER | Number of attributed conversion events occurring within 14 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. Same as purchasesPromoted. |
| `purchases_same_sku30d` | INTEGER | Number of attributed conversion events occurring within 30 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_clicks1d` | INTEGER | Total number of units ordered within 1 day of an ad click. |
| `units_sold_clicks14d` | INTEGER | Total number of units sold within 14 days of an ad click. |
| `units_sold_clicks30d` | INTEGER | Total number of units ordered within 30 days of an ad click. |
| `sales1d` | FLOAT | Total value of sales occurring within 1 day of an ad click. |
| `sales14d` | FLOAT | Total value of sales occurring within 14 days of an ad click. Includes sales attributed to both clicks and views for `vCPM` campaigns, but only sales attributed to clicks for `CPC` campaigns. |
| `sales30d` | FLOAT | Total value of sales occurring within 30 days of an ad click. |
| `attributed_sales_same_sku1d` | FLOAT | Total value of sales occurring within 1 day of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `attributed_sales_same_sku7d` | FLOAT | Total value of sales occurring within 7 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `attributed_sales_same_sku14d` | FLOAT | Total value of sales occurring within 14 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `attributed_sales_same_sku30d` | FLOAT | Total value of sales occurring within 30 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `sales_other_sku7d` | FLOAT | Total value of sales occurring within 7 days of an ad click where the purchased `SKU` was different from the `SKU` advertised. |
| `units_sold_same_sku1d` | INTEGER | Total number of units ordered within 1 day of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_same_sku7d` | INTEGER | Total number of units ordered within 7 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_same_sku14d` | INTEGER | Total number of units ordered within 14 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_same_sku30d` | INTEGER | Total number of units ordered within 30 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_other_sku7d` | INTEGER | Total number of units ordered within 7 days of an ad click where the purchased `SKU` was different from the `SKU` advertised. |
| `kindle_edition_normalized_pages_read14d` | INTEGER | Number of attributed Kindle edition normalized pages read within 14 days of ad click. |
| `kindle_edition_normalized_pages_royalties14d` | FLOAT | The estimated royalties of attributed estimated Kindle edition normalized pages within 14 days of ad click. |
| `add_to_list` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad view or click. Use Total ATL to see all conversions for products from the brand. |
| `qualified_borrows` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users downloading the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `acos_clicks7d` | FLOAT | Advertising cost of sales based on purchases made within 7 days of an ad click. |
| `acos_clicks14d` | FLOAT | Advertising cost of sales based on purchases made within 14 days of an ad click. |
| `roas_clicks7d` | FLOAT | Return on ad spend based on purchases made within 7 days of an ad click. |
| `roas_clicks14d` | FLOAT | Return on ad spend based on purchases made within 14 days of an ad click. |

</details>

### SP Targeting Report

Sponsored Products performance by targeting expressions (API v3). Analyze Sponsored Products performance by targeting expressions.

Table: `sp_targeting_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Report date |
| `campaign_id` (key) | STRING | Campaign ID |
| `ad_group_id` (key) | STRING | Ad group ID |
| `keyword_id` (key) | STRING | Keyword ID |
| `keyword` | STRING | Keyword text |
| `match_type` (key) | STRING | Match type |
| `targeting` (key) | STRING | Targeting expression |
| `campaign_name` | STRING | The name associated with a campaign. |
| `campaign_status` | STRING | The status of a campaign. |
| `campaign_budget_amount` | FLOAT | Total budget allocated to the campaign. |
| `campaign_budget_type` | STRING | Budget type: daily or lifetime. |
| `campaign_budget_currency_code` | STRING | The currency code associated with the campaign. |
| `ad_group_name` | STRING | The name of the ad group as entered by the advertiser. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Total impressions |
| `clicks` | INTEGER | Total clicks |
| `cost` | FLOAT | Total cost |
| `purchases7d` | INTEGER | Purchases within 7 days |
| `sales7d` | FLOAT | Sales within 7 days |
| `cost_per_click` | FLOAT | Total cost divided by total number of clicks. |
| `click_through_rate` | FLOAT | Clicks divided by impressions. |
| `purchases1d` | INTEGER | Number of attributed conversion events occurring within 1 day of an ad click. |
| `purchases14d` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad click. |
| `purchases30d` | INTEGER | Number of attributed conversion events occurring within 30 days of an ad click. |
| `purchases_same_sku1d` | INTEGER | Number of attributed conversion events occurring within 1 day of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `purchases_same_sku7d` | INTEGER | Number of attributed conversion events occurring within 7 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `purchases_same_sku14d` | INTEGER | Number of attributed conversion events occurring within 14 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. Same as purchasesPromoted. |
| `purchases_same_sku30d` | INTEGER | Number of attributed conversion events occurring within 30 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_clicks1d` | INTEGER | Total number of units ordered within 1 day of an ad click. |
| `units_sold_clicks14d` | INTEGER | Total number of units sold within 14 days of an ad click. |
| `units_sold_clicks30d` | INTEGER | Total number of units ordered within 30 days of an ad click. |
| `sales1d` | FLOAT | Total value of sales occurring within 1 day of an ad click. |
| `sales14d` | FLOAT | Total value of sales occurring within 14 days of an ad click. Includes sales attributed to both clicks and views for `vCPM` campaigns, but only sales attributed to clicks for `CPC` campaigns. |
| `sales30d` | FLOAT | Total value of sales occurring within 30 days of an ad click. |
| `attributed_sales_same_sku1d` | FLOAT | Total value of sales occurring within 1 day of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `attributed_sales_same_sku7d` | FLOAT | Total value of sales occurring within 7 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `attributed_sales_same_sku14d` | FLOAT | Total value of sales occurring within 14 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `attributed_sales_same_sku30d` | FLOAT | Total value of sales occurring within 30 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `sales_other_sku7d` | FLOAT | Total value of sales occurring within 7 days of an ad click where the purchased `SKU` was different from the `SKU` advertised. |
| `units_sold_same_sku1d` | INTEGER | Total number of units ordered within 1 day of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_same_sku7d` | INTEGER | Total number of units ordered within 7 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_same_sku14d` | INTEGER | Total number of units ordered within 14 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_same_sku30d` | INTEGER | Total number of units ordered within 30 days of ad click where the purchased `SKU` was the same as the `SKU` advertised. |
| `units_sold_other_sku7d` | INTEGER | Total number of units ordered within 7 days of an ad click where the purchased `SKU` was different from the `SKU` advertised. |
| `kindle_edition_normalized_pages_read14d` | INTEGER | Number of attributed Kindle edition normalized pages read within 14 days of ad click. |
| `kindle_edition_normalized_pages_royalties14d` | FLOAT | The estimated royalties of attributed estimated Kindle edition normalized pages within 14 days of ad click. |
| `add_to_list` | INTEGER | Number of times shoppers added a promoted product to a wish list, gift list, or registry, attributed to an ad view or click. Use Total ATL to see all conversions for products from the brand. |
| `qualified_borrows` | INTEGER | Number of Kindle Unlimited users who have downloaded the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `royalty_qualified_borrows` | INTEGER | Estimated royalty payment attributed to Kindle Unlimited users downloading the book due to ad exposure, during the attribution window, and have read a percent of the book within the window, triggering a royalty payment. Relevant to book advertisers only. |
| `acos_clicks7d` | FLOAT | Advertising cost of sales based on purchases made within 7 days of an ad click. |
| `acos_clicks14d` | FLOAT | Advertising cost of sales based on purchases made within 14 days of an ad click. |
| `roas_clicks7d` | FLOAT | Return on ad spend based on purchases made within 7 days of an ad click. |
| `roas_clicks14d` | FLOAT | Return on ad spend based on purchases made within 14 days of an ad click. |

</details>

### ST Ad Group Report

Sponsored Television ad group-level performance metrics. Sponsored Television ad group-level performance metrics.

Table: `st_adgroup_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Date when the ad activity occurred in the format YYYY-MM-DD. |
| `portfolio_id` | STRING | The portfolio the campaign is associated with. |
| `ad_group_name` | STRING | The name of the ad group as entered by the advertiser. |
| `ad_group_id` (key) | STRING | Unique numerical ID of the ad group. |
| `ad_status` | STRING | Status of the ad group. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `add_to_cart` | INTEGER | Number of times shoppers added products from a brand to their cart, attributed to an ad view or click. |
| `add_to_cart_clicks` | INTEGER | Number of times shoppers added products from a brand to their cart, attributed to an ad click. |
| `add_to_cart_views` | INTEGER | Number of times shoppers added products from the brand to their cart, attributed to an ad view. |
| `branded_searches` | INTEGER | The number of searches that included the name of your brand occurring within 14 days of an ad click or view. |
| `branded_searches_clicks` | INTEGER | The number of searches that included the name of your brand occurring within 14 days of an ad click. |
| `branded_searches_views` | INTEGER | The number of times shoppers searched for a brand promoted in the campaign, attributed to an ad view. |
| `clicks` | INTEGER | Total number of clicks on an ad. |
| `click_through_rate` | FLOAT | Clicks divided by impressions. |
| `cost` | FLOAT | Total cost of ad clicks. |
| `cost_per_thousand_impressions` | FLOAT | The cost per thousand impressions. |
| `detail_page_views` | INTEGER | Number of detail page views occurring within 14 days of an ad click or view. |
| `detail_page_views_clicks` | INTEGER | Number of detail page views occurring within 14 days of an ad click. |
| `detail_page_views_views` | INTEGER |  |
| `frequency_average` | FLOAT | The average number of times an ad is served to a unique individual/device/account, calculated either daily or over the last 6 months, depending on the selected time unit (Daily vs. Summary). |
| `household_frequency_average` | FLOAT | The average number of times an ad is served to a household, calculated either daily or over the last 6 months, depending on the selected time unit (Daily vs. Summary). |
| `household_reach` | INTEGER | The number of unique households an ad impression is served to, counted either daily or over the last 6 months, depending on the selected time unit (Daily vs. Summary). |
| `impressions` | INTEGER | Total number of ad impressions. |
| `new_to_brand_detail_page_view_clicks` | INTEGER | Number of new-to-brand detail page views for all products from the brand, attributed to an ad click. |
| `new_to_brand_detail_page_views` | INTEGER | The number of new detail page views from shoppers who have not previously viewed a detail page with an `ASIN` of the same brand in past 365 days and who either clicked or viewed an ad. |
| `new_to_brand_detail_page_view_views` | INTEGER | Number of new-to-brand detail page views for all products from the brand, attributed to an ad view |
| `new_to_brand_purchases` | INTEGER | The number of first-time orders for brand products over a one-year lookback window resulting from an ad click or view. Not available for book vendors. |
| `new_to_brand_purchases_clicks` | INTEGER | The number of first-time orders for brand products over a one-year lookback window resulting from an ad click. Not available for book vendors. |
| `new_to_brand_purchases_views` | INTEGER | The number of new-to-brand purchases attributed to an ad view. |
| `new_to_brand_sales` | FLOAT | Total value of new-to-brand sales occurring within 14 days of an ad click or view. Not available for book vendors. |
| `new_to_brand_sales_clicks` | FLOAT | Total value of new-to-brand sales occurring within 14 days of an ad click. Not available for book vendors. |
| `new_to_brand_sales_views` | FLOAT | Total value of sales by new to brand customers occurring within 14 days of an ad view. |
| `purchases` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad click or view. |
| `purchases_clicks` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad click. |
| `purchases_views` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad view. |
| `reach` | INTEGER | The number of unique users exposed to ads, counted either daily or over the last 6 months, depending on the selected time unit (Daily vs. Summary) |
| `roas` | FLOAT | Return on ad spend. |
| `sales` | FLOAT | Total value of sales occurring within 14 days of an ad click or view. |
| `sales_clicks` | FLOAT | Total value of sales occurring within 14 days of an ad click. |
| `sales_views` | FLOAT | Total value of sales occurring within 14 days of an ad view. |
| `units_sold` | INTEGER | Number of attributed units sold within 14 days of an ad click or view. |
| `units_sold_clicks` | INTEGER | Number of attributed units sold within 14 days of an ad click. |
| `units_sold_views` | INTEGER | Number of attributed units sold within 14 days of an ad view. |
| `video_complete_views` | INTEGER | The number of impressions where the video was viewed to 100%. |
| `video_first_quartile_views` | INTEGER | The number of impressions where the video was viewed to 25%. |
| `video_midpoint_views` | INTEGER | The number of impressions where the video was viewed to 50%. |
| `video_third_quartile_views` | INTEGER | The number of impressions where the video was viewed to 75%. |

</details>

### ST Campaign Report

Sponsored Television campaign-level performance metrics. Sponsored Television campaign-level performance metrics.

Table: `st_campaign_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Date when the ad activity occurred in the format YYYY-MM-DD. |
| `portfolio_id` | STRING | The portfolio the campaign is associated with. |
| `campaign_name` | STRING | The name associated with a campaign. |
| `campaign_id` (key) | STRING | The ID associated with a campaign. |
| `campaign_status` | STRING | The status of a campaign. |
| `campaign_budget_amount` | FLOAT | Total budget allocated to the campaign. |
| `campaign_budget_type` | STRING | Budget type: daily or lifetime. |
| `campaign_budget_currency_code` | STRING | The currency code associated with the campaign. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `add_to_cart` | INTEGER | Number of times shoppers added products from a brand to their cart, attributed to an ad view or click. |
| `add_to_cart_clicks` | INTEGER | Number of times shoppers added products from a brand to their cart, attributed to an ad click. |
| `add_to_cart_views` | INTEGER | Number of times shoppers added products from the brand to their cart, attributed to an ad view. |
| `branded_searches` | INTEGER | The number of searches that included the name of your brand occurring within 14 days of an ad click or view. |
| `branded_searches_clicks` | INTEGER | The number of searches that included the name of your brand occurring within 14 days of an ad click. |
| `branded_searches_views` | INTEGER | The number of times shoppers searched for a brand promoted in the campaign, attributed to an ad view. |
| `clicks` | INTEGER | Total number of clicks on an ad. |
| `click_through_rate` | FLOAT | Clicks divided by impressions. |
| `cost` | FLOAT | Total cost of ad clicks. |
| `cost_per_thousand_impressions` | FLOAT | The cost per thousand impressions. |
| `detail_page_views` | INTEGER | Number of detail page views occurring within 14 days of an ad click or view. |
| `detail_page_views_clicks` | INTEGER | Number of detail page views occurring within 14 days of an ad click. |
| `detail_page_views_views` | INTEGER |  |
| `frequency_average` | FLOAT | The average number of times an ad is served to a unique individual/device/account, calculated either daily or over the last 6 months, depending on the selected time unit (Daily vs. Summary). |
| `household_frequency_average` | FLOAT | The average number of times an ad is served to a household, calculated either daily or over the last 6 months, depending on the selected time unit (Daily vs. Summary). |
| `household_reach` | INTEGER | The number of unique households an ad impression is served to, counted either daily or over the last 6 months, depending on the selected time unit (Daily vs. Summary). |
| `impressions` | INTEGER | Total number of ad impressions. |
| `new_to_brand_detail_page_view_clicks` | INTEGER | Number of new-to-brand detail page views for all products from the brand, attributed to an ad click. |
| `new_to_brand_detail_page_views` | INTEGER | The number of new detail page views from shoppers who have not previously viewed a detail page with an `ASIN` of the same brand in past 365 days and who either clicked or viewed an ad. |
| `new_to_brand_detail_page_view_views` | INTEGER | Number of new-to-brand detail page views for all products from the brand, attributed to an ad view |
| `new_to_brand_purchases` | INTEGER | The number of first-time orders for brand products over a one-year lookback window resulting from an ad click or view. Not available for book vendors. |
| `new_to_brand_purchases_clicks` | INTEGER | The number of first-time orders for brand products over a one-year lookback window resulting from an ad click. Not available for book vendors. |
| `new_to_brand_purchases_views` | INTEGER | The number of new-to-brand purchases attributed to an ad view. |
| `new_to_brand_sales` | FLOAT | Total value of new-to-brand sales occurring within 14 days of an ad click or view. Not available for book vendors. |
| `new_to_brand_sales_clicks` | FLOAT | Total value of new-to-brand sales occurring within 14 days of an ad click. Not available for book vendors. |
| `new_to_brand_sales_views` | FLOAT | Total value of sales by new to brand customers occurring within 14 days of an ad view. |
| `purchases` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad click or view. |
| `purchases_clicks` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad click. |
| `purchases_views` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad view. |
| `reach` | INTEGER | The number of unique users exposed to ads, counted either daily or over the last 6 months, depending on the selected time unit (Daily vs. Summary) |
| `roas` | FLOAT | Return on ad spend. |
| `sales` | FLOAT | Total value of sales occurring within 14 days of an ad click or view. |
| `sales_clicks` | FLOAT | Total value of sales occurring within 14 days of an ad click. |
| `sales_views` | FLOAT | Total value of sales occurring within 14 days of an ad view. |
| `units_sold` | INTEGER | Number of attributed units sold within 14 days of an ad click or view. |
| `units_sold_clicks` | INTEGER | Number of attributed units sold within 14 days of an ad click. |
| `units_sold_views` | INTEGER | Number of attributed units sold within 14 days of an ad view. |
| `video_complete_views` | INTEGER | The number of impressions where the video was viewed to 100%. |
| `video_first_quartile_views` | INTEGER | The number of impressions where the video was viewed to 25%. |
| `video_midpoint_views` | INTEGER | The number of impressions where the video was viewed to 50%. |
| `video_third_quartile_views` | INTEGER | The number of impressions where the video was viewed to 75%. |
| `long_term_sales` | FLOAT |  |
| `long_term_roas` | FLOAT |  |

</details>

### ST Targeting Report

Sponsored Television performance metrics by targeting expressions including keywords. Sponsored Television performance metrics by targeting expressions including keywords.

Table: `st_targeting_report`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `date` (key) | DATE | Date when the ad activity occurred in the format YYYY-MM-DD. |
| `keyword` | STRING | Text of the keyword or a representation of the targeting expression (for Sponsored Products). For Sponsored Products targeting reports, the same value is returned in the targeting metric. |
| `keyword_id` (key) | STRING | ID associated with a keyword or targeting expression. |
| `keyword_type` | STRING | Type of matching for the keyword used in bid. For keywords, one of: BROAD, PHRASE, or EXACT. For Sponsored Products reports, keywordType can also contain the type of targeting expressions, one of: TARGETING_EXPRESSION or TARGETING_EXPRESSION_PREDEFINED. |
| `match_type` | STRING | Type of matching for the keyword used in bid. For keywords, one of: BROAD, PHRASE, or EXACT. For Sponsored Products reports, `keywordType` can also contain the type of targeting expressions, one of: TARGETING_EXPRESSION or TARGETING_EXPRESSION_PREDEFINED. The Amazon Ads Console uses "-" in place of `TARGETING_EXPRESSION` or `TARGETING_EXPRESSION_PREDEFINED` in generated reports. |
| `portfolio_id` | STRING | The portfolio the campaign is associated with. |
| `targeting_text` (key) | STRING | The text used in the targeting expression. |
| `ad_keyword_status` | STRING | Current status of a keyword. |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `add_to_cart` | INTEGER | Number of times shoppers added products from a brand to their cart, attributed to an ad view or click. |
| `add_to_cart_clicks` | INTEGER | Number of times shoppers added products from a brand to their cart, attributed to an ad click. |
| `add_to_cart_views` | INTEGER | Number of times shoppers added products from the brand to their cart, attributed to an ad view. |
| `branded_searches` | INTEGER | The number of searches that included the name of your brand occurring within 14 days of an ad click or view. |
| `branded_searches_clicks` | INTEGER | The number of searches that included the name of your brand occurring within 14 days of an ad click. |
| `branded_searches_views` | INTEGER | The number of times shoppers searched for a brand promoted in the campaign, attributed to an ad view. |
| `clicks` | INTEGER | Total number of clicks on an ad. |
| `click_through_rate` | FLOAT | Clicks divided by impressions. |
| `cost` | FLOAT | Total cost of ad clicks. |
| `cost_per_thousand_impressions` | FLOAT | The cost per thousand impressions. |
| `detail_page_views` | INTEGER | Number of detail page views occurring within 14 days of an ad click or view. |
| `detail_page_views_clicks` | INTEGER | Number of detail page views occurring within 14 days of an ad click. |
| `detail_page_views_views` | INTEGER |  |
| `impressions` | INTEGER | Total number of ad impressions. |
| `keyword_bid` | FLOAT | Bid associated with a keyword or targeting expression. |
| `new_to_brand_detail_page_view_clicks` | INTEGER | Number of new-to-brand detail page views for all products from the brand, attributed to an ad click. |
| `new_to_brand_detail_page_views` | INTEGER | The number of new detail page views from shoppers who have not previously viewed a detail page with an `ASIN` of the same brand in past 365 days and who either clicked or viewed an ad. |
| `new_to_brand_detail_page_view_views` | INTEGER | Number of new-to-brand detail page views for all products from the brand, attributed to an ad view |
| `new_to_brand_purchases` | INTEGER | The number of first-time orders for brand products over a one-year lookback window resulting from an ad click or view. Not available for book vendors. |
| `new_to_brand_purchases_clicks` | INTEGER | The number of first-time orders for brand products over a one-year lookback window resulting from an ad click. Not available for book vendors. |
| `new_to_brand_purchases_views` | INTEGER | The number of new-to-brand purchases attributed to an ad view. |
| `new_to_brand_sales` | FLOAT | Total value of new-to-brand sales occurring within 14 days of an ad click or view. Not available for book vendors. |
| `new_to_brand_sales_clicks` | FLOAT | Total value of new-to-brand sales occurring within 14 days of an ad click. Not available for book vendors. |
| `new_to_brand_sales_views` | FLOAT | Total value of sales by new to brand customers occurring within 14 days of an ad view. |
| `purchases` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad click or view. |
| `purchases_clicks` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad click. |
| `purchases_views` | INTEGER | Number of attributed conversion events occurring within 14 days of an ad view. |
| `roas` | FLOAT | Return on ad spend. |
| `sales` | FLOAT | Total value of sales occurring within 14 days of an ad click or view. |
| `sales_clicks` | FLOAT | Total value of sales occurring within 14 days of an ad click. |
| `sales_views` | FLOAT | Total value of sales occurring within 14 days of an ad view. |
| `units_sold` | INTEGER | Number of attributed units sold within 14 days of an ad click or view. |
| `units_sold_clicks` | INTEGER | Number of attributed units sold within 14 days of an ad click. |
| `units_sold_views` | INTEGER | Number of attributed units sold within 14 days of an ad view. |
| `video_complete_views` | INTEGER | The number of impressions where the video was viewed to 100%. |
| `video_first_quartile_views` | INTEGER | The number of impressions where the video was viewed to 25%. |
| `video_midpoint_views` | INTEGER | The number of impressions where the video was viewed to 50%. |
| `video_third_quartile_views` | INTEGER | The number of impressions where the video was viewed to 75%. |

</details>

<!-- End of the pre-built reports -->

## Scheduling

| Setting | Default | Options |
|---|---|---|
| **Frequency** | Daily | Daily |
| **Sync time** | 3:00 AM | Any hour |
| **Lookback window** | 5 days | 1, 3, 5, 7, 14, 30 days |
| **Historical load** | Up to 60 days | Up to 60 days |

{% hint style="info" %}
Amazon Ads reports have a **2-day data delay** at minimum. Attribution windows (especially 14d and 30d) may continue to be updated after the initial sync. The lookback window ensures late conversions are captured on subsequent runs.
{% endhint %}

***

## Notes

* **Ad Profile = Ad Account:** Each Amazon Advertising Profile corresponds to one marketplace. Cross-marketplace consolidation requires joining on `profile_id` from `account_history`.
* **Attribution windows:** SP reports offer 1d/7d/14d/30d windows. Use `purchases7d` and `sales7d` as standard conversion metrics for most analyses.
* **New-to-Brand (NTB):** Available for SB, SD and ST. NTB metrics count conversions from customers who have not purchased from your brand in the past 12 months.
* **View-through attribution:** SD and ST include `_views` metric variants for impressions that led to conversions without a click.
* **Gross and Invalids reports:** Available for SP, SB and SD. Use these to audit traffic quality and confirm that reported metrics exclude invalid activity.
