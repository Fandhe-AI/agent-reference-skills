---
source: https://docs.slack.dev/reference/methods/admin.analytics.messages.metadata
---

# admin.analytics.messages.metadata

Returns metadata for a list of messages in a given channel.

## Signature / Usage

```http
GET https://slack.com/api/admin.analytics.messages.metadata
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.analytics.messages.metadata` |
| JavaScript (Bolt) | `app.client.admin.analytics.messages.metadata` |
| Python (Bolt) | `app.client.admin_analytics_messages_metadata` |
| Java (Bolt) | `app.client().adminAnalyticsMessagesMetadata` |

Example success response:

```json
{
  "ok": true,
  "messages": [
    {
      "type": "message",
      "ts": "1234567890.123456",
      "user_id": "U123ABC456",
      "text_character_count": 42,
      "subtype": "bot_message",
      "thread_ts": "1234567890.123456",
      "reactions": [
        {
          "name": "thumbsup",
          "count": 5
        }
      ],
      "files": [
        {
          "id": "F123ABC456",
          "created": 1234567890,
          "timestamp": 1234567890,
          "mimetype": "image/png",
          "filetype": "png",
          "pretty_type": "PNG"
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
| Rate limit | Special rate limits apply. |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Authentication token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | yes | — | ID of the channel containing the messages to query. |
| `oldest_ts` | string | no | — | Oldest timestamp to include. |
| `latest_ts` | string | no | — | Latest timestamp to include; defaults to the current time. |
| `cursor` | string | no | — | Pagination cursor: pass the `next_cursor` from an earlier response's `response_metadata`; omit for the first page. Example: `cGFnZTo0`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `admin_analytics_disabled` | There is a problem returning your analytics; wait, then retry. |
| `analytics_unavailable` | No analytics could be found for you. |
| `channel_not_found` | The specified channel could not be found. |
| `different_team_owns_message_metadata_for_channel` | Message metadata is accessible only to actors from the team owning the channel (the org or a specific enterprise workspace). |
| `invalid_arguments` | Required arguments are missing or invalid. |
| `not_an_admin` | Only org owners or Admins have access to this method. |
| `not_an_enterprise` | The user token is not part of an enterprise. |
| `rate_limited` | Too many requests were sent in a short time. |
| `restricted_action` | The token cannot access the resource, or the channel is not public while the organization has private channel analytics disabled. |
| `restricted_plan_level` | Your current product plan does not include this feature. |
| `two_factor_setup_required` | Two-factor authentication must be configured. |

## Notes

- For org owners and admins; the Org Primary Owner must install the app org-wide, not on one workspace.
- Returns structure only, not message content: character counts, reactions, file attachments and threading. Paginate by passing `response_metadata.next_cursor` as `cursor`.
- Message objects always have `type` and `ts`; optional: `user_id`, `subtype` (e.g. `bot_message`, `channel_join`), `thread_ts` (root of a threaded reply), `display_as_bot`, `client_msg_id`, `text_character_count`, `reactions`, `files`.
- Each reaction has `name` and `count`.
- File objects require `id`, `created`, `timestamp`; optional: `mimetype`, `filetype`, `subtype`, `pretty_type`, `is_external`, `external_type`, `is_public`, `public_url_shared`, `display_as_bot`, `duration_ms`, `media_display_type`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.analytics methods](./README.md)
- [Scopes](../../scopes/README.md)
