---
source: https://docs.slack.dev/reference/methods/chat.meMessage
---

# chat.meMessage

Posts a me message to a channel as the calling user.

## Signature / Usage

```http
POST https://slack.com/api/chat.meMessage
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api chat.meMessage` |
| JavaScript (Bolt) | `app.client.chat.meMessage` |
| Python (Bolt) | `app.client.chat_meMessage` |
| Java (Bolt) | `app.client().chatMeMessage` |

Example success response:

```json
{
  "ok": true,
  "channel": "C123ABC456",
  "ts": "1417671948.000006"
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `chat:write` |
| User token scopes | `chat:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | yes | — | Target public channel, private group or IM channel, given as an encoded ID or a name. |
| `text` | string | yes | — | Message text to send. Example: `Hello world`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | An invalid `channel` was passed. |
| `is_archived` | The channel is archived. |
| `msg_too_long` | The message text exceeds the allowed length. |
| `no_text` | The message has no text. |
| `not_in_channel` | User messages cannot be posted to a channel the user is not in. |
| `rate_limited` | The app has posted too many messages; see the Web API rate limit documentation. |

## Notes

- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [chat methods](./README.md)
- [Scopes](../../scopes/README.md)
