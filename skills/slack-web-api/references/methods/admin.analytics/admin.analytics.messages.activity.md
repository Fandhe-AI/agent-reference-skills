---
source: https://docs.slack.dev/reference/methods/admin.analytics.messages.activity
---

# admin.analytics.messages.activity

Returns activity metrics for messages in a given channel.

## Signature / Usage

```http
GET https://slack.com/api/admin.analytics.messages.activity
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.analytics.messages.activity` |
| JavaScript (Bolt) | `app.client.admin.analytics.messages.activity` |
| Python (Bolt) | `app.client.admin_analytics_messages_activity` |
| Java (Bolt) | `app.client().adminAnalyticsMessagesActivity` |

Example success response:

```json
{
  "ok": true,
  "message_activities": [
    {
      "channel_id": "C123ABC456",
      "timestamp": "1234567890.123456",
      "unique_user_reactions_count": 15,
      "unique_user_shares_count": 8,
      "unique_user_views_count": 142,
      "unique_user_clicks_count": 23,
      "unique_views_client": {
        "desktop_views_count": 89,
        "mobile_views_count": 42,
        "web_views_count": 11
      },
      "unique_stats_by_department": [
        {
          "department": "Engineering",
          "views": 45,
          "reactions": 8,
          "shares": 3,
          "clicks": 12
        },
        {
          "department": "Product",
          "views": 32,
          "reactions": 4,
          "shares": 2,
          "clicks": 7
        }
      ],
      "unique_stats_by_org": [
        {
          "team_id": "T123ABC456",
          "views": 98,
          "reactions": 12,
          "shares": 5,
          "clicks": 18
        }
      ]
    }
  ],
  "response_metadata": {
    "next_cursor": "abcd..."
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.analytics:read` |
| Plan | Enterprise+ plan only |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Authentication token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | yes | — | ID of the channel whose message activity to query. |
| `oldest_ts` | string | no | — | Oldest timestamp to include. Defaults to 7 days before now, or 7 days before `latest_ts` if only that is passed. |
| `latest_ts` | string | no | — | Latest timestamp to include. Defaults to now, or 7 days after `oldest_ts` if only that is passed. |
| `cursor` | string | no | — | Pagination cursor from a previous response's `response_metadata.next_cursor`; omit for the first page. Example: `cGFnZTo0`. |
| `limit` | integer | no | `50` | Maximum entries to return; default 50, max 100. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | No channel matching the specification was found. |
| `invalid_arguments` | Required arguments are missing or invalid. |
| `not_an_admin` | Only org owners or Admins have access to this method. |
| `not_an_enterprise` | The user token is not part of an enterprise. |
| `rate_limited` | Too many requests were sent in a short time. |
| `restricted_action` | The token cannot access the resource, or the channel is not public while the organization has private channel analytics disabled. |
| `restricted_plan_level` | The enterprise plan level lacks access to the feature. |
| `two_factor_setup_required` | Two-factor authentication must be configured. |

## Notes

- The Org Primary Owner must install the app on the whole org, not a single workspace.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.analytics methods](./README.md)
- [Scopes](../../scopes/README.md)
