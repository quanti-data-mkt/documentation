---
title: CJ connector
lead: ''
date: 2020-11-16T12:59:39.000Z
lastmod: 2020-11-16T12:59:39.000Z
draft: false
images: []
menu:
  docs:
    parent: prologue
weight: 110
toc: true
description: 'Follow our setup guide to connect CJ to QUANTI:'
---

# CJ

<a href="https://dbdiagram.io/e/68270cd31227bdcb4e9e10aa/68270d411227bdcb4e9e225d" class="button primary" data-icon="table-tree">Prebuilt reports and definition  </a>

***

## <mark style="background-color:blue;">Prerequisites</mark>

To connect CJ to QUANTI, you need an [CJ](https://www.cj.com/?utm_source=quanti.io\&utm_medium=partnership) account.

***

## <mark style="background-color:blue;">Setup instructions</mark>

### Find Advertiser ID

1. Log in to your [CJ account](https://signin.cj.com/login).
2.  In the top-right corner, you can click on a multi-selection field which permit you to pick your different accounts. The advertiser IDs are the CID near each account name.\
    <br>

    <figure><img src="../../.gitbook/assets/cj1.png" alt="Access path to find advertiser ID" width="302"><figcaption><p>Access path to find advertiser ID</p></figcaption></figure>


3. Make a note of the advertiser ID. You will need it to configure QUANTI:.
4. N.B : With the CJ connector, you will can recover datas from only one advertiser. You have to create several connector if you have several advertiser accounts.

### Find Token

1. To recover the token needed, no other way that to request it to your account manager.
2. Make a note of the API token. You will need it to configure QUANTI:.

### Finish Quanti: configuration

1. In the connector setup form, enter the name of your choice.
2. Enter the advertiser ID you found in Step 1.
3. Enter the token you found in Step 2.
4. Click Save & Test. Quanti: will take it from here and sync your CJ data.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with one pre-built report: a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

### Advertiser Commissions

CJ Affiliate advertiser commissions: one row per commission/action with financial amounts (sale, commission, CJ fee), tracking metadata (click/event/posting dates, device, browser), validation status and vertical-specific attributes. Affiliate performance analysis per advertiser: revenue and commission tracking, publisher attribution, validation/correction monitoring, voucher and device analysis.

Table: `partnerships_kpi`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `action_status` | STRING | Status of the commission: new, extended, locked or closed. |
| `action_tracker_id` | STRING | Unique identifier of an advertiser's defined action associated with the commission. |
| `action_tracker_name` | STRING | Name of the action (as specified by the advertiser) for that commission. |
| `action_type` | STRING | Action type for the commission: bonus, click, imp, item_lead, item_sale, perf_inc, sim_lead or sim_sale. |
| `ad_owner` | STRING | CID of the advertiser the link was clicked through (only applies to cross correlated accounts). |
| `adv_commission_amount_adv_currency` | STRING | Advertiser commission amount in the advertiser's currency (advertiser-only attribute). |
| `adv_commission_amount_usd` | STRING | Advertiser commission amount in USD (advertiser-only attribute). |
| `advertiser_id` | STRING | CID of the advertiser for this commission. |
| `advertiser_name` | STRING | Name of the advertiser for this commission. |
| `aid` | STRING | Ad identification number. |
| `cj_fee_adv_currency` | STRING | CJ fee in the advertiser's currency (advertiser-only attribute). |
| `cj_fee_usd` | STRING | CJ fee in USD (advertiser-only attribute). |
| `click_date` | DATETIME | Click date for the commission. |
| `click_referring_url` | STRING | Click referring URL for the commission. |
| `commission_id` (key) | STRING | Commission identification number. |
| `concluding_browser` | STRING | Browser in which the transaction concluded. |
| `concluding_device_name` | STRING | Device name on which the transaction concluded. |
| `concluding_device_type` | STRING | Device type on which the transaction concluded. |
| `correction_reason` | STRING | If this is not an original transaction, the reason the transaction was corrected. |
| `country` | STRING | Country where the transaction occurred. |
| `coupon` | STRING | Coupon/voucher code used in the transaction. |
| `event_date` | DATETIME | Event date for the commission, in UTC. |
| `initiating_browser` | STRING | Browser in which the transaction was initiated. |
| `initiating_device_name` | STRING | Device name on which the transaction was initiated. |
| `initiating_device_type` | STRING | Device type on which the transaction was initiated. |
| `is_cross_device` | STRING | Whether the transaction was attributed using cross-device tracking. |
| `locking_date` | DATETIME | Date on which the commission is locked for extending or correcting. |
| `locking_method` | STRING | Locking method for the commission based on program terms: IMMEDIATE, FIXED_DATE, OPEN_ENDED or FIXED_DURATION. |
| `new_to_file` | STRING | Advertiser-defined flag indicating whether the customer is new or existing to the advertiser (advertiser-only attribute). |
| `order_discount_adv_currency` | STRING | Discount associated with the order in the advertiser's currency. |
| `order_discount_orig_currency` | STRING | Discount associated with the order in the original currency. |
| `order_discount_pub_currency` | STRING | Discount associated with the order in the publisher's currency. |
| `order_discount_usd` | STRING | Discount associated with the order in USD. |
| `order_id` | STRING | Advertiser-assigned identification number for the order. |
| `original` | STRING | True for an original transaction, false for a non-original or corrected transaction. Original and corrected records are deltas: combine them to get final amounts. |
| `original_action_id` | STRING | Identification number used to correlate the original transaction and its corrected transactions. |
| `posting_date` | DATETIME | Date on which the commission is posted. |
| `pub_commission_amount_usd` | STRING | Publisher commission amount in USD. |
| `publisher_id` | STRING | CID of the publisher for this commission. |
| `publisher_name` | STRING | Name of the publisher for this commission. |
| `reviewed_status` | STRING | Whether the advertiser has reviewed the transaction. |
| `sale_amount_adv_currency` | STRING | Sale amount in the advertiser's currency. |
| `sale_amount_pub_currency` | STRING | Sale amount in the publisher's currency. |
| `sale_amount_usd` | STRING | Sale amount in USD. |
| `site_to_store_offer` | STRING | Coupon code used; indicates a site-to-store offer transaction. |
| `source` | STRING | Source of the transaction. |
| `validation_status` | STRING | Order validation status: PENDING, ACCEPTED, DECLINED or AUTOMATED. |
| `website_id` | STRING | Publisher website identification number. |
| `website_name` | STRING | Publisher website name. |
| `vertical_attributes_ancillary_spend` | STRING | Ancillary spend amount for the transaction (advertiser-only attribute). |
| `vertical_attributes_annual_fee` | STRING | Annual fee associated with this product. |
| `vertical_attributes_application_status` | STRING | Status of the application at the time the transaction was sent to CJ. |
| `vertical_attributes_apr` | STRING | APR at time of application approval. |
| `vertical_attributes_apr_transfer` | STRING | APR for transfers. |
| `vertical_attributes_apr_transfer_time` | STRING | APR transfer period, in months. |
| `vertical_attributes_booking_date` | DATETIME | Date the booking was made (YYYY-MM-DD). |
| `vertical_attributes_booking_status` | STRING | Status of the booking (e.g. confirmed, pending). |
| `vertical_attributes_booking_value_post_tax` | STRING | Value of the booking after taxes. |
| `vertical_attributes_booking_value_pre_tax` | STRING | Value of the booking before taxes. |
| `vertical_attributes_brand` | STRING | Brand of the item(s) purchased. |
| `vertical_attributes_brand_id` | STRING | Identifier of the brand of the item booked. |
| `vertical_attributes_business_unit` | STRING | Business unit the customer purchased through. |
| `vertical_attributes_campaign_id` | STRING | Advertiser-specific marketing campaign ID. |
| `vertical_attributes_campaign_name` | STRING | Advertiser-specific marketing campaign name. |
| `vertical_attributes_card_category` | STRING | Name of the card category. |
| `vertical_attributes_car_options` | STRING | Whether other car options were chosen (e.g. insurance). |
| `vertical_attributes_cash_advance_fee` | STRING | Cash advance fee associated with this product. |
| `vertical_attributes_category` | STRING | Category of the item (e.g. cashback for a personal cash-back credit card). |
| `vertical_attributes_city` | STRING | Location city name (e.g. for a hotel or event). |
| `vertical_attributes_class` | STRING | Class rating of the item booked or purchased. |
| `vertical_attributes_confirmation_number` | STRING | Confirmation number from the provider (e.g. an airline flight confirmation number). |
| `vertical_attributes_contract_length` | STRING | Contract length, in months. |
| `vertical_attributes_contract_type` | STRING | Advertiser-specific contract description. |
| `vertical_attributes_country_code` | STRING | Country where the transaction occurred. |
| `vertical_attributes_coupon_discount` | STRING | Amount discounted by the coupon used. |
| `vertical_attributes_coupon_type` | STRING | Coupon type. |
| `vertical_attributes_credit_line` | STRING | Amount of credit extended. |
| `vertical_attributes_credit_quality` | STRING | Quality of the customer's credit: 300-579 Very Poor, 580-669 Fair, 670-739 Good, 740-799 Very Good, 800-850 Exceptional. |
| `vertical_attributes_credit_report` | STRING | Whether the customer received, purchased or got a free credit report, or started a trial for a reporting service. |
| `vertical_attributes_cruise_type` | STRING | Type of cruise (e.g. Alaskan, Caribbean). |
| `vertical_attributes_cust_country` | STRING | Country of the purchasing customer, ISO 3166-1 alpha-2 code (e.g. US, FR). |
| `vertical_attributes_customer_location` | STRING | Country of the purchasing customer, ISO 3166-1 alpha-3 code. |
| `vertical_attributes_cust_segment` | STRING | Advertiser-specific customer segment. |
| `vertical_attributes_cust_status` | STRING | Whether the customer is new or existing. |
| `vertical_attributes_cust_type` | STRING | Customer type (e.g. company, individual consumer, business, leisure). |
| `vertical_attributes_delivery` | STRING | Method of delivery. |
| `vertical_attributes_description` | STRING | Product or card description. |
| `vertical_attributes_dest_city` | STRING | Service destination city name (e.g. New York). |
| `vertical_attributes_dest_country` | STRING | Service destination country, ISO 3166-1 alpha-2 code. |
| `vertical_attributes_destination_id` | STRING | Service destination ID, typically an advertiser-defined code for a destination city or state/province. |
| `vertical_attributes_dest_state` | STRING | Service destination state/province code, per ISO 3166. |
| `vertical_attributes_domestic` | STRING | Whether the customer resides in the US (yes/no). |
| `vertical_attributes_dropoff_iata` | STRING | IATA code of the drop-off location when it is an airport. |
| `vertical_attributes_dropoff_id` | STRING | Unique car rental agency ID of the drop-off location. |
| `vertical_attributes_duration` | STRING | Duration in days (e.g. number of nights of a hotel stay, length of a trial). |
| `vertical_attributes_end_date_time` | STRING | Check-out or departure date/time. |
| `vertical_attributes_flight_fare_type` | STRING | Type of flight fare. |
| `vertical_attributes_flight_options` | STRING | Whether other flight options were chosen (e.g. wifi). |
| `vertical_attributes_flight_type` | STRING | Type of flight (e.g. direct, layover, overnight). |
| `vertical_attributes_flyer_miles` | STRING | Whether flyer miles were earned on this flight. |
| `vertical_attributes_funded_amount` | STRING | Amount of account funding. |
| `vertical_attributes_funded_currency` | STRING | Currency of the account's initial funding. |
| `vertical_attributes_genre` | STRING | Entertainment category or genre (books, movies, streaming, music…); transaction level only. |
| `vertical_attributes_guests` | STRING | Number of guests. |
| `vertical_attributes_iata` | STRING | IATA code of each city in a flight schedule (comma-separated list). |
| `vertical_attributes_introductory_apr` | STRING | Introductory APR for purchases. |
| `vertical_attributes_introductory_apr_time` | STRING | Introductory APR period, in months. |
| `vertical_attributes_item_id` | STRING | ID of the item(s) purchased; comma-separated list if several. |
| `vertical_attributes_item_name` | STRING | Name of the item purchased. |
| `vertical_attributes_item_type` | STRING | Type of item (e.g. personal for a personal cash-back credit card). |
| `vertical_attributes_itinerary_id` | STRING | Booking itinerary ID. |
| `vertical_attributes_lifestage` | STRING | General demographic (e.g. new mover, student, small business) indicating how and why a card will be used. |
| `vertical_attributes_location` | STRING | Advertiser-specific ID or name of the store or location the customer will visit or has visited. |
| `vertical_attributes_loyalty_earned` | STRING | Whether loyalty points were earned. |
| `vertical_attributes_loyalty_first_time_signup` | STRING | Whether this order resulted in the consumer joining the loyalty program. |
| `vertical_attributes_loyalty_level` | STRING | Level of the customer's loyalty status. |
| `vertical_attributes_loyalty_redeemed` | STRING | Whether loyalty points were used. |
| `vertical_attributes_loyalty_status` | STRING | Customer's membership status. |
| `vertical_attributes_margin` | STRING | Profit margin for the transaction (advertiser-only attribute). |
| `vertical_attributes_marketing_channel` | STRING |  |
| `vertical_attributes_min_balance` | STRING | Minimum cash balance required for the account. |
| `vertical_attributes_min_deposit` | STRING | Minimum deposit amount. |
| `vertical_attributes_min_stay_duration` | STRING | Minimum stay duration required, in days. |
| `vertical_attributes_no_cancellation` | STRING | Whether a no-cancellation policy applied to the transaction (yes/no). |
| `vertical_attributes_or_city` | STRING | Service origin city name (e.g. New York). |
| `vertical_attributes_or_country` | STRING | Service origin country, ISO 3166-1 alpha-2 code. |
| `vertical_attributes_or_state` | STRING | Service origin state/province code, per ISO 3166. |
| `vertical_attributes_paid_at_booking_post_tax` | STRING | Amount paid at booking after taxes. |
| `vertical_attributes_paid_at_booking_pre_tax` | STRING | Amount paid at booking before taxes. |
| `vertical_attributes_payment_method` | STRING | Payment method used (e.g. credit card, PayPal, wire transfer). |
| `vertical_attributes_payment_model` | STRING | Advertiser-specific payment model. |
| `vertical_attributes_pickup_iata` | STRING | IATA code of the pickup location when it is an airport. |
| `vertical_attributes_pickup_id` | STRING | Unique car rental agency ID of the pickup location. |
| `vertical_attributes_platform_id` | STRING | Device platform the customer used (e.g. mobile, tablet). |
| `vertical_attributes_point_of_sale` | STRING | Customer's point of sale. |
| `vertical_attributes_port` | STRING | Departure port city (e.g. for cruises). |
| `vertical_attributes_preorder` | STRING | Whether the purchase was made before the item was available for sale. |
| `vertical_attributes_prepaid` | STRING | Whether the customer prepaid the transaction (yes/no). |
| `vertical_attributes_prequalify` | STRING | Whether the applicant was pre-qualified for the card. |
| `vertical_attributes_promotion` | STRING | Promotion applied (e.g. summer sale). |
| `vertical_attributes_promotion_amount` | STRING | Numeric value associated with the promotion (e.g. 500 for a $500 cash-back promotion). |
| `vertical_attributes_promotion_condition_type` | STRING | Type of promotional condition. |
| `vertical_attributes_promotion_ends` | STRING | Promotion end time (ISO 8601). |
| `vertical_attributes_promotion_starts` | STRING | Promotion start time (ISO 8601). |
| `vertical_attributes_promotion_type` | STRING | Promotion type. |
| `vertical_attributes_quantity` | STRING | Quantity for a given SKU, simple actions only. |
| `vertical_attributes_rating` | STRING | Star rating of the item booked or purchased. |
| `vertical_attributes_rooms` | STRING | Number of rooms booked. |
| `vertical_attributes_room_type` | STRING | Room type booked (e.g. hotel or cruise). |
| `vertical_attributes_service_type` | STRING | Type of financial service the customer signed up for or purchased. |
| `vertical_attributes_ship_name` | STRING | Name of the cruise ship. |
| `vertical_attributes_start_date_time` | STRING | Check-in or arrival date/time. |
| `vertical_attributes_state` | STRING | State/province code of the store or location, per ISO 3166-2 (e.g. US-AK). |
| `vertical_attributes_subscription_fee` | STRING | Subscription fee charged when signing up for a free trial. |
| `vertical_attributes_subscription_length` | STRING | Product duration (e.g. indefinite, 1, 3 or 6 months). |
| `vertical_attributes_tax_amount` | STRING | Amount of the tax. |
| `vertical_attributes_tax_type` | STRING | Type of the tax. |
| `vertical_attributes_transfer_fee` | STRING | Transfer fee amount (e.g. for a credit card). |
| `vertical_attributes_travel_type` | STRING | Type of travel booked (air, car, activities, cruise, events, hotel, package, restaurants, travel guides, vacation rental, other). |
| `vertical_attributes_trip_type` | STRING | Type of trip booked (e.g. one-way, round-trip, multi-city, round-trip + hotel). |
| `vertical_attributes_upsell` | STRING | Whether the customer converted from a trial to a subscription. |

</details>

<!-- End of the pre-built reports -->
