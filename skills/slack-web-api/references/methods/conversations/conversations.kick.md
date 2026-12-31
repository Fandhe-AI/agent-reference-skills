---
source: https://docs.slack.dev/reference/methods/conversations.kick
---

# conversations.kick

Removes another member from a conversation.

## Signature / Usage

```http
POST https://slack.com/api/conversations.kick
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api conversations.kick` |
| JavaScript (Bolt) | `app.client.conversations.kick` |
| Python (Bolt) | `app.client.conversations_kick` |
| Java (Bolt) | `app.client().conversationsKick` |

Example success response:

```json
{
  "ok": true,
  "errors": {}
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `groups:write`, `channels:manage` |
| User token scopes | `groups:write`, `channels:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | — | yes | — | ID of the conversation the user is removed from. |
| `user` | — | no | — | ID of the user to remove. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cant_kick_from_general` | Users can't be removed from #general. |
| `cant_kick_self` | You can't kick yourself out of a channel. |
| `channel_not_found` | An invalid `channel` was passed. |
| `leave_failed` | Removal from the conversation failed, for instance when the user's organization requires members to remain. |
| `method_not_supported_for_channel_type` | This kind of conversation is not supported by the method. |
| `missing_scope` | The calling token lacks required scopes for the operation. |
| `no_user` | Neither `user` nor `users` got a value. |
| `not_in_channel` | The user was not a member of the channel. |
| `not_supported` | This combination of channel and user is unsupported. |
| `restricted_action` | A team preference blocks the authenticated user from kicking members. |
| `user_not_found` | The `user` value is invalid. |

## Notes

- Private channels count as groups, so they require the `groups:write` scope.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
