---
source: https://docs.slack.dev/reference/methods/conversations.leave
---

# conversations.leave

Leaves a conversation.

## Signature / Usage

```http
POST https://slack.com/api/conversations.leave
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api conversations.leave` |
| JavaScript (Bolt) | `app.client.conversations.leave` |
| Python (Bolt) | `app.client.conversations_leave` |
| Java (Bolt) | `app.client().conversationsLeave` |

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
| `channel` | — | yes | — | The conversation to leave. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cant_leave_general` | The authenticated user can't leave the general channel. |
| `cant_leave_permission_denied` | An admin setting blocks the authenticated user from leaving this conversation; an org or workspace admin can change who may leave channels. |
| `channel_not_found` | An invalid `channel` was passed. |
| `is_archived` | The channel is archived. |
| `last_member` | The only remaining member of a channel cannot leave until someone else joins. |
| `method_not_supported_for_channel_type` | This kind of conversation is not supported by the method. |
| `missing_scope` | The calling token lacks required scopes for the operation. |
| `user_is_restricted` | Restricted and guest users are not allowed to leave the channel. |

## Notes

- Leaving a conversation you were not in is not an error; the response carries `not_in_channel`.
- The workspace's "general" channel cannot be left (returns an error).
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
