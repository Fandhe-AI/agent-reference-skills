---
source: https://docs.slack.dev/reference/methods/admin.analytics.slackbot.tools
---

# admin.analytics.slackbot.tools

Returns per-user Slackbot tool usage in an Enterprise organization for one date.

## Signature / Usage

```http
GET https://slack.com/api/admin.analytics.slackbot.tools
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.analytics.slackbot.tools` |
| JavaScript (Bolt) | `app.client.admin.analytics.slackbot.tools` |
| Python (Bolt) | `app.client.admin_analytics_slackbot_tools` |
| Java (Bolt) | `app.client().adminAnalyticsSlackbotTools` |

Example success response:

```json
{
  "ok": true,
  "date": "2026-09-13",
  "available_date_range": {
    "start_date": "2025-09-14",
    "end_date": "2026-09-13"
  },
  "tool_usage": [
    {
      "date": "2026-09-13",
      "enterprise_id": "E123ABC456",
      "user_id": "W111AAA111",
      "email_address": "person@acme.com",
      "tools": [
        {
          "name": "Web Search",
          "use_count": 5
        },
        {
          "name": "Update Slack Canvas",
          "use_count": 3
        }
      ]
    },
    {
      "date": "2026-09-13",
      "enterprise_id": "E123ABC456",
      "user_id": "W222BBB222",
      "tools": [
        {
          "name": "Web Search",
          "use_count": 1
        }
      ]
    }
  ],
  "response_metadata": {
    "next_cursor": "rINXW545qlMoCHsOvVoSbLyn"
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
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `date` | — | no | — | Date as `YYYY-MM-DD` (UTC); defaults to the latest date with data. See `available_date_range` for the requestable span. Example: `2026-09-13`. |
| `cursor` | string | no | — | Pagination cursor from a previous response's `response_metadata.next_cursor`; omit for the first page. Example: `rINXW545qlMoCHsOvVoSbLyn`. |
| `limit` | integer | no | `500` | Maximum tool entries per page, counted across all rows. Default 500, max 1000. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `data_not_available_for_date` | No analytics exist for `date`; call without it and read `available_date_range` for supported dates. |
| `date_before_created_date` | `date` is earlier than the organization's creation. |
| `feature_not_available` | This organization has no access to Slackbot analytics. |
| `internal_error` | A Slack-side error occurred; retry. |
| `invalid_arguments` | Required arguments are missing or invalid, including a `date` that is not an actual calendar day. |
| `invalid_cursor` | The `cursor` is invalid or belongs to a different `date`. |
| `not_an_enterprise` | The token is not from an Enterprise organization. |
| `restricted_action` | The token is not permitted to access Slackbot analytics. |
| `restricted_plan_level` | The enterprise plan level lacks access to the feature. |

## Notes

- Rows are per user; a user appears only if Slackbot ran a user-facing tool for them that day. Each tool carries a usage count.
- Without `date`, the latest date with data is returned; `available_date_range` shows the requestable span.
- `limit` counts tool entries, not rows. A user's tools may spill onto the next page under the same `user_id`, so merge those rows.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.analytics methods](./README.md)
- [Scopes](../../scopes/README.md)
