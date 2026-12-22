---
description: 'Follow our setup guide to connect Aircall to QUANTI:'
---

# Aircall

{% hint style="info" %}
This connector uses the [Aircall API v1](https://developer.aircall.io/api-references/) with API ID + API Token authentication (HTTP Basic Auth). It pulls call center data from your Aircall account.
{% endhint %}

***

## Overview

The Aircall connector centralizes your telephony data into your data warehouse, covering individual call records, phone line configurations, and agent profiles.

Data is split into two types:

* **Dimension tables** (`numbers`, `users`) — list of phone lines and agents, refreshed on each run using append-only insertion.
* **Call records** (`calls`) — individual call events refreshed with a configurable lookback window using delete-insert.

***

## Prerequisites

* An active **Aircall account** with admin access
* An **API ID** and **API Token** — generate them in your Aircall Dashboard under **Integrations > API Keys**

{% hint style="warning" %}
The API Token is only displayed once at creation time. Store it securely before closing the dialog.
{% endhint %}

***

## Setup Instructions

{% stepper %}
{% step %}
**Enter your API credentials**

Provide your **API ID** and **API Token**. Both are available in your Aircall Dashboard under **Integrations > API Keys**.
{% endstep %}

{% step %}
**Select your Prebuilt reports**

Choose which prebuilt reports to activate. You can enable all reports or select only those relevant to your use case. See the [Prebuilt Reports](#pre-built-reports) section for a description of each table.
{% endstep %}

{% step %}
**Name your connector**

Give the connector a unique name within your QUANTI: project, then click **Create**.
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with 3 pre-built reports. Each report is a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

## Dimension tables

### Numbers

List of all Aircall phone numbers (lines) configured in the account.

Table: `numbers`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Unique identifier of the phone number |
| `name` | STRING | Display name of the phone number |
| `digits` | STRING | E.164 formatted phone number string |
| `country` | STRING | ISO 3166-1 alpha-2 country code of the phone number |
| `time_zone` | STRING | IANA time zone used for opening hours of this number |
| `open` | BOOLEAN | Whether the phone line is currently open for calls |
| `availability_status` | STRING | Current availability status of the number (open, closed, custom) |
| `is_ivr` | BOOLEAN | Whether this number uses an IVR (Interactive Voice Response) menu |
| `live_recording_activated` | BOOLEAN | Whether live call recording is enabled for this number |
| `created_at` | TIMESTAMP | Timestamp when the phone number was created (ISO 8601 UTC) |

</details>

### Users

List of all Aircall users (agents) with their profile and availability status.

Table: `users`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Unique user identifier |
| `name` | STRING | Full display name of the user |
| `email` | STRING | Email address of the user |
| `available` | BOOLEAN | Whether the user is currently available to take calls |
| `availability_status` | STRING | Current availability status of the user (available, unavailable, custom) |
| `created_at` | TIMESTAMP | Timestamp when the user account was created (ISO 8601 UTC) |
| `time_zone` | STRING | IANA time zone identifier for the user (e.g. Europe/Paris) |
| `language` | STRING | UI language preference of the user (e.g. en, fr) |
| `substatus` | STRING | Sub-status of the user when unavailable (e.g. Away, Lunch) |
| `wrap_up_time` | INTEGER | Wrap-up time configured for the user in seconds |
| `extension` | STRING | Internal extension number of the user |

</details>

## Fact tables

### Calls

Individual call records filtered by start date. One row per call.

Table: `calls`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `id` (key) | INTEGER | Unique call identifier |
| `started_at` | TIMESTAMP | Timestamp when the call started (ISO 8601 UTC) |
| `answered_at` | TIMESTAMP | Timestamp when the call was answered (ISO 8601 UTC) |
| `ended_at` | TIMESTAMP | Timestamp when the call ended (ISO 8601 UTC) |
| `status` | STRING | Call status (answered, missed, done, voicemail, blocked) |
| `direction` | STRING | Call direction (inbound or outbound) |
| `raw_digits` | STRING | Phone number of the caller or callee |
| `missed_call_reason` | STRING | Reason why the call was missed (declined, no_agent_available, out_of_opening_hours, etc.) |
| `archived` | BOOLEAN | Whether the call has been archived |
| `number_id` | INTEGER | ID of the Aircall phone number that handled the call |
| `number_name` | STRING | Display name of the Aircall phone number |
| `number_digits` | STRING | E.164 formatted phone number string |
| `number_country` | STRING | ISO 3166-1 alpha-2 country code of the phone number |
| `user_id` | INTEGER | ID of the agent who handled the call (null for missed calls) |
| `user_name` | STRING | Display name of the agent who handled the call |
| `user_email` | STRING | Email address of the agent who handled the call |
| `contact_id` | INTEGER | ID of the Aircall contact associated with the call |
| `contact_name` | STRING | Display name of the contact associated with the call |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `duration` | INTEGER | Call duration in seconds |

</details>

<!-- End of the pre-built reports -->

## Scheduling

| Setting | Options |
|---|---|
| **Frequency** | Daily (recommended) or Weekly |
| **Lookback window** | 1, 3, or 5 days (default: 5) |
| **Historical load** | Up to 365 days (3, 6, or 12 month quick options) |

{% hint style="info" %}
`calls` uses a **delete-insert** strategy on `started_at` to capture any updates to call status or duration within the lookback window. `numbers` and `users` use **append-only** insertion.
{% endhint %}

***

## Troubleshooting

<details>

<summary>Authentication error — 401 Unauthorized</summary>

Double-check your **API ID** and **API Token**. Both values are available in Aircall Dashboard > Integrations > API Keys. Make sure there are no trailing spaces. If the error persists, regenerate your API key pair — the token is only shown once at creation, so if you've lost it you'll need a new pair.

</details>

<details>

<summary>calls table is missing recent calls</summary>

The lookback window controls how far back calls are re-fetched. If calls are appearing in Aircall but not in your warehouse, extend the lookback to 5 days and trigger a manual sync. Calls are indexed by `started_at`, so calls that started outside the window will not be re-fetched.

</details>

<details>

<summary>user_id is null on some call records</summary>

`user_id` is null for missed calls where no agent answered. This is expected API behavior — missed calls have no handling agent.

</details>

<details>

<summary>Need help?</summary>

Contact QUANTI: support at support@quanti.io or consult our documentation at https://www.quanti.io/learn

</details>
