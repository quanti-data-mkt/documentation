---
description: 'Follow our setup guide to connect TikTok Organic to QUANTI:'
---

# TikTok Organic

<a href="https://dbdiagram.io/e/69bd5d7d78c6c4bc7a302be3/69bd5ddefb2db18e3bcabd49" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Prerequisites

Before connecting TikTok Organic to QUANTI, ensure you have:

* **TikTok Business account**: Your TikTok profile must be a Business account. Personal and Creator accounts are not supported.
  * To convert: open the TikTok app → Settings → Manage account → Switch to Professional account → Business
* **Single account per connector**: TikTok's API only allows one Business account per connector. To sync multiple accounts, create one connector per account.

***

## Setup Instructions

{% stepper %}
{% step %}
#### Authorize your TikTok Business account

* Click **Continue with TikTok Business**
* You will be redirected to TikTok's authorization page
* Log in with your TikTok Business account credentials
* Review and approve the requested permissions
* You will be redirected back to QUANTI automatically

{% hint style="warning" %}
Make sure you log in with a **TikTok Business** account. If your account is not a Business account, you will see an error. You can convert your account in the TikTok app under Settings → Manage account → Switch to Professional account → Business.
{% endhint %}
{% endstep %}

{% step %}
#### Confirm your account

* QUANTI displays the details of the authenticated account: display name, username, avatar, and account type
* Verify this is the correct account and click **Continue**

{% hint style="info" %}
Only one TikTok Business account can be connected per connector. To sync a different account, create a new connector.
{% endhint %}
{% endstep %}

{% step %}
#### Select pre-built reports

* Review the available pre-built reports (see section below for details)
* All reports are selected by default — deselect any you don't need
* At least one report must be selected to continue
* Click **Continue**
{% endstep %}

{% step %}
#### Connector Information

* **Connector Name**: A unique name for this connector (default: `TikTok Organic - {display_name}`)
* **Dataset ID**: The BigQuery dataset ID where tables will be created (default: `tiktokorganic_{username}`)
  * Must be lowercase, start with a letter, and use only letters, numbers, and underscores
  * The dataset will be created automatically if it doesn't exist
* Click **Save** to create the connector
{% endstep %}

{% step %}
#### Finish setup

* For the first sync, you have the following options:
  * Activate auto-sync for recurring syncs (daily or weekly) by clicking the switch button
  * Launch a historical data recovery — maximum **60 days** of history available
  * Launch a manual sync immediately by clicking the **Sync now** button
* Wait for the sync to complete. Then navigate to your data warehouse to verify that tables are populated
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 4 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Profile

Account profile attributes and information.

Table: `profile`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `username` (key) | STRING | TikTok account username (handle). |
| `display_name` | STRING | Display name of the account (nickname). |
| `bio_description` | STRING | Profile biography description. |
| `profile_image` | STRING | Temporary URL to the profile picture (with expiration parameter). |
| `profile_deep_link` | STRING | Deep link to the TikTok profile page. |
| `is_verified` | BOOLEAN | Verification status of the account (verified badge). |
| `is_business_account` | BOOLEAN | Indicates whether the account is a TikTok Business account. |

</details>

### Profile snapshot metric

Current cumulative account metrics.

Table: `profile_snapshot_metric`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `username` (key) | STRING | TikTok account username (composite primary key). |
| `_quanti_sync_date` (key) | TIMESTAMP | Date and time of data collection (composite primary key for historization). |
| `audience_countries` | STRING | Geographic distribution of followers by country (stored as JSON array). |
| `audience_cities` | STRING | Geographic distribution of followers by city (stored as JSON array). |
| `audience_ages` | STRING | Demographic distribution of followers by age range (stored as JSON array). |
| `audience_genders` | STRING | Demographic distribution of followers by gender (stored as JSON array). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `followers_count` | INTEGER | Total number of followers. |
| `following_count` | INTEGER | Total number of accounts followed. |
| `total_likes` | INTEGER | Total number of likes received across all published videos. |
| `videos_count` | INTEGER | Total number of public videos published. |

</details>

### Video snapshot metric

Video-level snapshot metrics captured at sync time.

Table: `video_snapshot_metric`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `item_id` (key) | STRING | Unique identifier of the TikTok post. |
| `_quanti_sync_date` (key) | TIMESTAMP | Date and time of data collection (composite primary key for historization). |
| `media_type` | STRING | Type of post: VIDEO or PHOTO. |
| `create_time` | TIMESTAMP | Date and time of post publication (converted from Unix timestamp). |
| `caption` | STRING | Post caption/description. |
| `thumbnail_url` | STRING | Temporary URL for post thumbnail. |
| `embed_url` | STRING | Embeddable URL for the post. |
| `share_url` | STRING | Public sharing URL of the post. |
| `video_duration` | FLOAT | Duration of the video in seconds. |
| `impression_sources` | STRING | Traffic source breakdown (JSON array: For You, Follow, Sound, Personal Profile, Search, Others, Direct Message). |
| `audience_genders` | STRING | Distribution of viewers by gender (JSON array: Female, Male, Other). |
| `audience_countries` | STRING | Top countries/regions of viewers (JSON array, max 10, ISO 3166-1 alpha-2). |
| `audience_cities` | STRING | Top cities of viewers (JSON array, max 10). |
| `audience_types` | STRING | Viewer types breakdown (JSON array: NEW_VIEWER, RETURN_VIEWER, FOLLOWER_PERCENT, NON_FOLLOWER_PERCENT). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `likes` | INTEGER | Total number of likes on the post (lifetime). |
| `comments` | INTEGER | Total number of comments on the post (lifetime). |
| `shares` | INTEGER | Total number of shares of the post (lifetime, includes external + internal). |
| `favorites` | INTEGER | Total number of times the post has been added to favorites. |
| `video_views` | INTEGER | Total number of video views (includes organic + paid). |
| `reach` | INTEGER | Number of unique users who watched the post at least once. |
| `total_time_watched` | FLOAT | Total play time in seconds across all views. Requires video.insights scope. |
| `average_time_watched` | FLOAT | Average watch time per view in seconds. Requires video.insights scope. |
| `full_video_watched_rate` | FLOAT | Percentage of viewers who watched the full video (0 to 1). Requires video.insights scope. |
| `new_followers` | INTEGER | Number of viewers who started following after viewing the post. Requires video.insights scope. |
| `profile_views` | INTEGER | Profile views from users who visited through this post. Business Accounts only. |
| `website_clicks` | INTEGER | Clicks on website link from users who visited profile through this post. Registered Business Accounts only. |
| `phone_number_clicks` | INTEGER | Clicks on phone number from users who visited profile through this post. Registered Business Accounts only. |
| `lead_submissions` | INTEGER | Total leads collected from users who visited profile through this post. Registered Business Accounts only. |
| `app_download_clicks` | INTEGER | Clicks on app download link from users who visited profile through this post. Registered Business Accounts only. |
| `email_clicks` | INTEGER | Clicks on Email button from users who viewed this post. Registered Business Accounts only. |
| `address_clicks` | INTEGER | Clicks on Address button from users who viewed this post. Registered Business Accounts only. |

</details>

## Fact tables

### Profile daily metric

Daily engagement metrics and activity.

Table: `profile_daily_metric`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `username` (key) | STRING | TikTok account username (composite primary key). |
| `date` (key) | DATE | Date of the daily metrics in YYYY-MM-DD format (composite primary key). |
| `followers_count` | INTEGER | Snapshot of total followers count at this date. |
| `audience_activity` | STRING | Hourly activity of followers (stored as JSON array with hour and count breakdown). |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `video_views` | INTEGER | Daily number of video views. |
| `unique_video_views` | INTEGER | Daily number of unique users who viewed at least one video. |
| `profile_views` | INTEGER | Daily number of profile views. |
| `likes` | INTEGER | Daily number of likes received on videos. |
| `comments` | INTEGER | Daily number of comments received on videos. |
| `shares` | INTEGER | Daily number of video shares. |
| `daily_new_followers` | INTEGER | Daily number of new followers gained. |
| `daily_lost_followers` | INTEGER | Daily number of followers lost. |
| `daily_total_followers` | INTEGER | Daily net follower growth (new followers minus lost followers). |
| `engaged_audience` | INTEGER | Daily number of users who interacted with at least one video. |
| `phone_number_clicks` | INTEGER | Daily number of clicks on the profile phone number (Registered Business Accounts only). |
| `lead_submissions` | INTEGER | Daily number of leads collected (Registered Business Accounts only). |
| `app_download_clicks` | INTEGER | Daily number of clicks on the app download link (Registered Business Accounts only). |
| `bio_link_clicks` | INTEGER | Daily number of clicks on the bio link. |
| `email_clicks` | INTEGER | Daily number of clicks on the profile email button (Registered Business Accounts only). |
| `address_clicks` | INTEGER | Daily number of clicks on the profile address button (Registered Business Accounts only). |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Data refresh**: Syncs run daily (default at 3:00 AM) or weekly. The default lookback window is 5 days to capture retroactive metric adjustments.
* **Historical data**: Historical recovery is limited to a maximum of **60 days**.
* **Metric delay**: Some metrics may have a delay of 24 to 48 hours before being available via TikTok's API.
* **Token management**: TikTok Business API issues long-lived tokens that do not expire automatically. Tokens can be revoked manually by the user in TikTok → Settings → Security → Third-party apps. If a token is revoked, you will need to reconnect the connector.
* **Business-only metrics**: Fields such as `phone_number_clicks`, `lead_submissions`, `app_download_clicks`, `email_clicks`, and `address_clicks` in `profile_daily_metric` are only populated for accounts registered as a TikTok Business account with a configured business profile.
* **Custom reports**: This connector does not support custom queries. Only the pre-built reports above are available.

***

## Troubleshooting

<details>

<summary>Connection Issues</summary>

* Verify that your TikTok account is a Business account (not a Creator or Personal account)
* To convert: TikTok app → Settings → Manage account → Switch to Professional account → Business
* If you see an "Unverified app" warning during authorization, this is expected — click **Continue** to proceed
* If the connection fails, check that you have not revoked the app's permissions in TikTok Settings → Security → Third-party apps

</details>

<details>

<summary>Missing Data</summary>

* Historical data is limited to the last 60 days — data older than that cannot be recovered
* Some metrics may not be available immediately after publication (24–48 hour delay)
* Business-only metrics (phone clicks, leads, etc.) will be empty if your account does not have a configured business profile
* The `video_snapshot_metric` table only contains videos that were public at the time of the sync

</details>

<details>

<summary>Need Help?</summary>

Contact QUANTI support at [support@quanti.io](mailto:support@quanti.io) or consult our comprehensive documentation at [www.quanti.io/learn](https://www.quanti.io/learn)

</details>
