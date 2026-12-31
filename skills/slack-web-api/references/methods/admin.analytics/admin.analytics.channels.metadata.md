---
source: https://docs.slack.dev/reference/methods/admin.analytics.channels.metadata
---

# admin.analytics.channels.metadata

Lists an organization's or workspace's channels with their names, sharing details and member counts.

## Signature / Usage

```http
GET https://slack.com/api/admin.analytics.channels.metadata
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.analytics.channels.metadata` |
| JavaScript (Bolt) | `app.client.admin.analytics.channels.metadata` |
| Python (Bolt) | `app.client.admin_analytics_channels_metadata` |
| Java (Bolt) | `app.client().adminAnalyticsChannelsMetadata` |

Example success response:

```json
{
  "ok": true,
  "date": "2026-09-30",
  "channels": [
    {
      "channel_id": "C0123ABCD",
      "team_id": "T0123ABCD",
      "name": "launch-planning",
      "topic": "Launch on Oct 15",
      "purpose": "Coordinating the fall launch",
      "date_created": 1693526400,
      "is_private": false,
      "is_ext_shared": false,
      "is_org_shared": false,
      "total_member_count": 120,
      "full_member_count": 110,
      "guest_member_count": 10,
      "date_last_message_posted": 1790798400
    }
  ],
  "total_count": 3,
  "response_metadata": {
    "next_cursor": "Y2hhbm5lbHNfbWV0YWRhdGE6QW9JSUtqWTA="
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
| `team_id` | string | no | — | Workspace ID to scope results. Org-level tokens may omit it for org-wide results; workspace-level tokens may pass only their own workspace. Example: `T1234567890`. |
| `privacy` | string | no | `public` | Channels to include: `public` (default), `private` or `all`. The last two require permission to view private channel analytics. Values: `public`, `private`, `all`. Example: `all`. |
| `query` | string | no | — | Space-delimited terms matched against channel names; only matches are returned. Max length 256. Example: `launch`. |
| `cursor` | string | no | — | Pagination cursor taken from `response_metadata.next_cursor` of an earlier call; omit for the first page. Max length 512. Example: `Y2hhbm5lbHNfbWV0YWRhdGE6QW9JSUtqWTA=`. |
| `limit` | integer | no | `100` | Maximum channels per page, up to 500. Non-final pages may be short or empty, so continue while `response_metadata.next_cursor` is present. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `admin_analytics_disabled` | Analytics are unavailable for the moment; retry later. |
| `analytics_unavailable` | No analytics were found for the team. |
| `feature_not_available` | Analytics API access is not part of the team's plan. |
| `incomplete_analytics` | Not all results could be retrieved; wait and retry. |
| `invalid_arguments` | Required arguments are missing or invalid. |
| `invalid_cursor` | The `cursor` value is invalid. |
| `not_an_admin` | The token's user is not an owner or admin and so cannot use the analytics API. |
| `private_channel_analytics_not_permitted` | The token's user lacks permission for private channel analytics in this scope, which `privacy` values `private` and `all` require. |
| `rate_limited` | The organization called this method too often in a short time; wait, then retry. |
| `team_not_on_org` | The token cannot access `team_id`: it is outside the token's organization, or a workspace-level token was used for another workspace. |

## Notes

- Covers the channel analytics dashboard's channels with name, topic, purpose, creation date and sharing; `query` searches by name. Archived and deleted channels are excluded.
- Pairs with `admin.analytics.channels.activity` (daily messages, reactions, viewers, huddles): join on `channel_id`, or pass a page's IDs as that method's `channel_ids`.
- `privacy` defaults to `public`; choosing `private` or `all` requires the private-channel analytics viewing permission, else `private_channel_analytics_not_permitted`.
- Member counts and last-message time reflect the latest day with data, shown in `date`; there is no `date` parameter.
- `total_member_count`, `full_member_count`, `guest_member_count` and `date_last_message_posted` are omitted (not `0`) when there is no data for that day; `date_last_message_posted` is also absent for channels without messages.
- Sorted by channel ID, `cursor`-paginated; `total_count` spans all pages. Non-final pages may be short or empty, so follow `response_metadata.next_cursor` (`response_metadata` is omitted at the end). A cursor is tied to its method and `team_id`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.analytics methods](./README.md)
- [Scopes](../../scopes/README.md)
