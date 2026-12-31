---
source: https://docs.slack.dev/reference/methods/chat.scheduledMessages.list
---

# chat.scheduledMessages.list

Lists pending scheduled messages.

## Signature / Usage

```http
POST https://slack.com/api/chat.scheduledMessages.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api chat.scheduledMessages.list` |
| JavaScript (Bolt) | `app.client.chat.scheduledMessages.list` |
| Python (Bolt) | `app.client.chat_scheduledMessages_list` |
| Java (Bolt) | `app.client().chatScheduledMessagesList` |

Example success response:

```json
{
  "ok": true,
  "scheduled_messages": [
    {
      "id": 1298393284,
      "channel_id": "C1H9RESGL",
      "post_at": 1551991428,
      "date_created": 1551891734,
      "text": "Here's a message for you in the future"
    }
  ],
  "response_metadata": {
    "next_cursor": ""
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | no | — | Channel whose scheduled messages to list. Example: `C123456789`. |
| `cursor` | string | no | — | Pagination `cursor` from a previous call, marking where to resume. Example: `dXNlcjpVMDYxTkZUVDI=`. |
| `latest` | string | no | — | Unix timestamp for the upper end of the time range. Example: `1562137200`. |
| `limit` | integer | no | — | Maximum number of original entries to return. Example: `100`. |
| `oldest` | string | no | — | Unix timestamp for the lower end of the time range. Example: `1562137200`. |
| `team_id` | string | no | — | Encoded ID of the team to list channels in; required with an org token. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `invalid_channel` | The channel given is invalid. |
| `invalid_cursor` | The supplied cursor is invalid. |
| `invalid_token` | An invalid token was used. |

## Notes

- Only messages scheduled through `chat.scheduleMessage` with the same token are returned; those scheduled in the UI are not.
- `team_id` matters only for org-level tokens and is ignored for workspace tokens.
- `oldest` and `latest` are Unix timestamps bounding the range; when both are given, `oldest` must be smaller.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [chat methods](./README.md)
- [Scopes](../../scopes/README.md)
