---
source: https://docs.slack.dev/reference/methods/chat.deleteScheduledMessage
---

# chat.deleteScheduledMessage

Removes a pending scheduled message before it is sent.

## Signature / Usage

```http
POST https://slack.com/api/chat.deleteScheduledMessage
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api chat.deleteScheduledMessage` |
| JavaScript (Bolt) | `app.client.chat.deleteScheduledMessage` |
| Python (Bolt) | `app.client.chat_deleteScheduledMessage` |
| Java (Bolt) | `app.client().chatDeleteScheduledMessage` |

Example success response:

```json
{
  "ok": true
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
| `channel` | string | yes | — | Channel the scheduled message is going to be posted in. Example: `C123456789`. |
| `scheduled_message_id` | string | yes | — | The `scheduled_message_id` that `chat.scheduleMessage` returned. Example: `Q1234ABCD`. |
| `as_user` | boolean | no | — | (Legacy) `true` deletes as the authed user (bot users count as authed users). The source ties this to `chat:write:user`, and `false` or unused to `chat:write:bot`; both are legacy scopes, and the current one is `chat:write`. Example: `true`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `bad_token` | The supplied `token` is invalid. |
| `channel_not_found` | `channel` is an invalid ID or names a nonexistent channel. |
| `invalid_scheduled_message_id` | `scheduled_message_id` is invalid, or its message was already sent or deleted. |

## Notes

- Get the `scheduled_message_id` from the `chat.scheduleMessage` response, or list your scheduled messages with `chat.scheduledMessages.list`.
- A message that is already posted, or due within 60 seconds of the request, cannot be deleted; the call returns `invalid_scheduled_message_id`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [chat methods](./README.md)
- [Scopes](../../scopes/README.md)
