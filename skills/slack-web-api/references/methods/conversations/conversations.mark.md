---
source: https://docs.slack.dev/reference/methods/conversations.mark
---

# conversations.mark

Sets the read cursor in a conversation.

## Signature / Usage

```http
POST https://slack.com/api/conversations.mark
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api conversations.mark` |
| JavaScript (Bolt) | `app.client.conversations.mark` |
| Python (Bolt) | `app.client.conversations_mark` |
| Java (Bolt) | `app.client().conversationsMark` |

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
| Bot token scopes | `groups:write`, `im:write`, `mpim:write`, `channels:write`, `channels:manage` |
| User token scopes | `groups:write`, `im:write`, `mpim:write`, `channels:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | yes | — | Channel or conversation whose read cursor is set. Example: `C012345678`. |
| `ts` | string | yes | — | Unique identifier of the message to mark as the most recently seen. Example: `1593473566.000200`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | An invalid `channel` was passed. |
| `invalid_timestamp` | The `timestamp` value is not valid. |
| `not_in_channel` | The caller has not joined the channel. |

## Notes

- Moves the cursor for the token's owner, who must be a member of the channel. Bot users can do this too.
- The mark is stored and broadcast to all of the calling user's open connections.
- Avoid frequent calls: debounce with a timer so there is at most one call per channel in the window, e.g. while reading scroll-back or following a busy channel. 5 seconds is a good starting timeout.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
