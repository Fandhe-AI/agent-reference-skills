---
source: https://docs.slack.dev/reference/methods/admin.analytics.getFile
---

# admin.analytics.getFile

Downloads one day of analytics data as a gzip-compressed, newline-delimited JSON file.

## Signature / Usage

```http
GET https://slack.com/api/admin.analytics.getFile
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.analytics.getFile` |
| JavaScript (Bolt) | `app.client.admin.analytics.getFile` |
| Python (Bolt) | `app.client.admin_analytics_getFile` |
| Java (Bolt) | `app.client().adminAnalyticsGetFile` |

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.analytics:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `type` | string | yes | — | Analytics type: currently only `member` (Enterprise org members) or `public_channel` (public channels). Example: `member`. |
| `date` | — | no | — | Data date as `YYYY-MM-DD` (UTC). Required unless `metadata_only` is true. Example: `2020-09-01`. |
| `metadata_only` | boolean | no | `false` | Fetch metadata for the given `type` instead of analytics; valid only with `public_channel`. Omit `date` when using it. Example: `true`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `data_not_available` | `date` precedes the API's availability. |
| `feature_not_available` | The user token's team is neither Enterprise nor Business+. |
| `feature_not_enabled` | Your workspace does not have this feature enabled. |
| `file_not_found` | No analytics data was found for the given `date`. |
| `file_not_yet_available` | Analytics data for the given `date` is not ready yet. |
| `invalid_arguments` | Not all arguments were supplied, e.g. `date` is missing. |
| `invalid_date` | Bad `date` argument. |
| `invalid_type` | No analytics data was found for the given `type`. |
| `member_analytics_disabled` | Your organization has member analytics turned off. |
| `metadata_not_available` | There is no metadata for the given analytics `type`. |
| `metadata_only_does_not_support_date` | `metadata_only` fetches the latest metadata file, so `date` cannot be used with it. |
| `missing_scope` | The token lacks the needed scope. |
| `not_an_admin` | The user token lacks admin privileges. |
| `org_level_email_display_disabled` | The API cannot be used by organizations with the 'Hide email addresses' policy. |
| `user_cannot_manage_public_channels` | The user needs Enterprise-level permission to manage public channels. |

## Notes

- Covers member and conversation data. Unlike other Web API methods, success returns an `application/gzip` file (often very large) rather than `"ok": true` JSON; failures are JSON with `"ok": false`. Store and decompress it, then parse line by line.
- As of February 2023, data spans a rolling 13 months. After upgrading from Free or Pro, data starts at the upgrade date and becomes rolling once you have been on a qualifying plan (Business+, Select/Compliance) for 13 months.
- History is not recomputed when workspaces join or leave the organization or members are removed, unlike the Analytics Dashboard's 30-day and all-time metrics.
- Conversation analytics include only public channels (no archived or deleted ones), and the token's account needs the Public Channel Management permission (by default only the org primary owner has it). `shared_with` is documented for `multi_channel_workspace`, though `channel_type` lists `multi_workspace_channel`. `enterprise_id` is "0" outside Enterprise organizations.
- With `metadata_only` set to `true` (`public_channel` only) the lines hold `channel_id`, `name`, `topic`, `description` and `date`; the same `admin.analytics:read` scope suffices.
- In member rows, `is_billable_seat` is accurate only for invoiced customers after July 10, 2023; card-paying or self-serve invoicing customers should not count billable users with it.
- For member data, the pages of `admin.analytics.members.activity` and `admin.analytics.members.metadata` present those two methods as the replacement for the `member` type.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.analytics methods](./README.md)
- [Scopes](../../scopes/README.md)
