---
description: Frequently asked questions about Google Analytics 4
---

# Google Analytics 4 — FAQ

***

### Why do I see `(data not available)` or `(not set)` as source values in my acquisition report?

**`(data not available)`** — This value appears when GA4 has not yet finalized attribution processing for recent sessions. Google typically takes 2 to 3 days to fully process acquisition data. During that window, affected rows are returned with `(data not available)` as a placeholder and are corrected retroactively once processing is complete.

For this correction to apply in your BigQuery table, two conditions must be met:
- The connector must have a **lookback window of at least 3 days**
- The insertion method must be **REPLACE or UPSERT** — with an INSERT-only setup, rows containing `(data not available)` are never overwritten

**`(not set)`** — GA4 has no attribution information for these sessions at all. This is permanent and will not change over time. Common causes: direct traffic (URL typed manually or via bookmark), referrer blocked by the browser, or events imported without acquisition context.

Neither value originates from Quanti — the connector returns data exactly as exposed by the GA4 Data API.

### Why is my report empty on older dates, while recent dates load fine?

GA4 does not serve some dimensions on older dates.
When a report contains one of them, GA4 returns **no rows at all** for those dates, not just an empty column.
The API flags it with `DATA_TRUNCATION_TYPE_DATE_RANGE`.

Dimensions affected in Quanti prebuilt reports:

| Dimension | Reports |
|---|---|
| `browser_version` | Funnel Tech |
| `manual_creative_format`, `source_platform` | Data Driven Transaction IDs |
| `first_user_manual_creative_format`, `first_user_manual_marketing_tactic` | First User Acquisition |
| `sessionmanual_creative_format`, `sessionmanual_marketing_tactic`, `session_source_platform` | Session Acquisition |

**To load your history**, remove these dimensions from the report, then run a history reload.

This limit comes from Google, not from Quanti: the connector returns data exactly as exposed by the GA4 Data API.
