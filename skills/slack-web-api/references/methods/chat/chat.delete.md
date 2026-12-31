---
source: https://docs.slack.dev/reference/methods/chat.delete
---

# chat.delete

Deletes a message from a conversation.

## Signature / Usage

```http
POST https://slack.com/api/chat.delete
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api chat.delete` |
| JavaScript (Bolt) | `app.client.chat.delete` |
| Python (Bolt) | `app.client.chat_delete` |
| Java (Bolt) | `app.client().chatDelete` |

Example success response:

```json
{
  "ok": true,
  "channel": "C123ABC456",
  "ts": "1401383885.000061"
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
| `channel` | string | yes | — | Channel that holds the message to delete. |
| `ts` | string | yes | — | Timestamp of the message to delete. Example: `"1405894322.002768"`. |
| `as_user` | boolean | no | — | (Legacy) `true` deletes as the authed user with the `chat:write:user` scope; bot users count as authed users here. Example: `true`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cant_delete_message` | The authenticated user may not delete this message. |
| `channel_not_found` | An invalid `channel` was passed. |
| `invalid_channel_id` | The `channel` value is not a valid channel ID. |
| `message_not_found` | No message has the requested timestamp. |

## Notes

- With a user token, only messages that the user could delete in Slack can be removed. With a bot token, only that bot's own messages.
- Impersonation is not handled: a message sent while impersonating another user cannot be deleted with this method.
- A successful response includes the deleted message's `channel` and timestamp.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [chat methods](./README.md)
- [Scopes](../../scopes/README.md)
