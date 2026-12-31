---
source: https://docs.slack.dev/reference/methods/admin.analytics.channels.activity
---

# admin.analytics.channels.activity

Returns one day of per-channel activity metrics for an organization or workspace.

## Signature / Usage

```http
GET https://slack.com/api/admin.analytics.channels.activity
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.analytics.channels.activity` |
| JavaScript (Bolt) | `app.client.admin.analytics.channels.activity` |
| Python (Bolt) | `app.client.admin_analytics_channels_activity` |
| Java (Bolt) | `app.client().adminAnalyticsChannelsActivity` |

Example success response:

```json
{
  "ok": true,
  "date": "2026-09-30",
  "available_date_range": {
    "start_date": "2025-11-01",
    "end_date": "2026-09-30"
  },
  "channels": [
    {
      "channel_id": "C0123ABCD",
      "team_id": "T0123ABCD",
      "message_count": 42,
      "member_message_count": 40,
      "members_who_posted_count": 15,
      "reaction_count": 30,
      "members_who_reacted_count": 12,
      "members_who_viewed_count": 80
    }
  ],
  "total_count": 860,
  "response_metadata": {
    "next_cursor": "Y2hhbm5lbHNfYWN0aXZpdHk6QW9JSUtqWTA="
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.analytics:read` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `date` | — | no | — | Reporting day in `YYYY-MM-DD` (UTC); metrics count that day's activity. Defaults to the latest day with data; `available_date_range` in the response gives the requestable span. Example: `2026-09-30`. |
| `team_id` | string | no | — | Workspace ID to scope results. Org-level tokens may omit it for org-wide results; workspace-level tokens may pass only their own workspace. Example: `T1234567890`. |
| `privacy` | string | no | `public` | Channels to include: `public` (default), `private` or `all`. The last two require permission to view private channel analytics. Values: `public`, `private`, `all`. Example: `all`. |
| `channel_ids` | array | no | — | Up to 500 comma-separated channel IDs (find them by name with `admin.analytics.channels.metadata`); omit for all. Slack Connect channels count for every connected org. IDs not belonging to the token's org or workspace, or outside `team_id` or `privacy`, are dropped; `invalid_arguments` if none belongs to the org or workspace. Example: `C0123ABCD,C0456EFGH`. |
| `cursor` | string | no | — | Pagination cursor taken from `response_metadata.next_cursor` of an earlier call; omit for the first page. Max length 512. Example: `Y2hhbm5lbHNfYWN0aXZpdHk6QW9JSUtqWTA=`. |
| `limit` | integer | no | `100` | Maximum channels per page, up to 500. Non-final pages may be short or empty, so continue while `response_metadata.next_cursor` is present. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `admin_analytics_disabled` | Analytics are unavailable for the moment; retry later. |
| `analytics_unavailable` | No analytics were found for the team. |
| `data_not_available_for_date` | No analytics exist for `date`; call without it and read `available_date_range` for supported days. |
| `date_before_created_date` | `date` is earlier than the creation of the team or organization. |
| `feature_not_available` | Analytics API access is not part of the team's plan. |
| `incomplete_analytics` | Not all results could be retrieved; wait and retry. |
| `invalid_arguments` | Required arguments are missing or invalid, including a `date` that is not an actual calendar day. |
| `invalid_cursor` | The `cursor` value is invalid. |
| `not_an_admin` | The token's user is not an owner or admin and so cannot use the analytics API. |
| `private_channel_analytics_not_permitted` | The token's user lacks permission for private channel analytics in this scope, which `privacy` values `private` and `all` require. |
| `rate_limited` | The organization called this method too often in a short time; wait, then retry. |
| `team_not_on_org` | The token cannot access `team_id`: it is outside the token's organization, or a workspace-level token was used for another workspace. |

## Notes

- Same figures as the channel analytics dashboard (messages, reactions, viewers, huddles), one day per call; loop over dates to backfill. Sorted by channel ID, paginated by `cursor`.
- Rows identify channels by ID alone; descriptive data (names, topics and the like) and member or last-message figures are absent. Get those from `admin.analytics.channels.metadata` (supports name search) by joining on `channel_id`, or feed its page IDs into `channel_ids`.
- `private` or `all` for `privacy` also requires permission to view private channel analytics, otherwise `private_channel_analytics_not_permitted`.
- `date` in the response names the day covered and `available_date_range` lists days with data, so call once without `date` before backfilling. Out-of-range dates return `data_not_available_for_date`.
- Inactive channels still appear with `0` counts; archived, deleted and later-created channels are excluded. `huddle_count` is Enterprise-only. `team_id` is the owning workspace, the organization ID for org-shared channels, or the host organization's ID for Slack Connect channels hosted elsewhere.
- `total_count` covers all pages. A non-final page may be short or empty, so continue while `response_metadata.next_cursor` exists (`response_metadata` is omitted at the end). A cursor only works with the issuing method and `team_id`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.analytics methods](./README.md)
- [Scopes](../../scopes/README.md)
