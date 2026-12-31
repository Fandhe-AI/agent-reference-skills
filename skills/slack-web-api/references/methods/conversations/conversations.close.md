---
source: https://docs.slack.dev/reference/methods/conversations.close
---

# conversations.close

Closes a 1:1 or multi-person direct message.

## Signature / Usage

```http
POST https://slack.com/api/conversations.close
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api conversations.close` |
| JavaScript (Bolt) | `app.client.conversations.close` |
| Python (Bolt) | `app.client.conversations_close` |
| Java (Bolt) | `app.client().conversationsClose` |

Example success response:

```json
{
  "ok": true,
  "no_op": true,
  "already_closed": true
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
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | — | yes | — | The conversation to close. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | An invalid `channel` was passed. |
| `external_channel_migrating` | An external channel migration is underway. |
| `method_not_supported_for_channel_type` | This kind of conversation is not supported by the method. |
| `missing_scope` | The calling token lacks required scopes for the operation. |
| `not_permitted` | The request is not permitted. |
| `user_does_not_own_channel` | The caller is not the owner of this DM channel. |

## Notes

- Closing an already closed conversation succeeds as a no-op, with `no_op` and `already_closed` in the response.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
