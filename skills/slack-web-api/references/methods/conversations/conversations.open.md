---
source: https://docs.slack.dev/reference/methods/conversations.open
---

# conversations.open

Opens or resumes a direct message or multi-person direct message.

## Signature / Usage

```http
POST https://slack.com/api/conversations.open
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api conversations.open` |
| JavaScript (Bolt) | `app.client.conversations.open` |
| Python (Bolt) | `app.client.conversations_open` |
| Java (Bolt) | `app.client().conversationsOpen` |

Example success response:

```json
{
  "ok": true,
  "channel": {
    "id": "D069C7QFK"
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `channels:manage`, `groups:write`, `im:write`, `mpim:write` |
| User token scopes | `channels:write`, `groups:write`, `im:write`, `mpim:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | — | no | — | ID of an `im` or `mpim` to resume. Supply this or `users`. |
| `return_im` | boolean | no | — | Set to get the full IM channel definition in the response. |
| `users` | string | no | — | Comma-separated user IDs; a single user creates a 1:1 DM. Order is preserved when a multi-person DM is returned. Provide `channel` if this is omitted. |
| `prevent_creation` | boolean | no | — | Prevents creating a DM or multi-person DM; useful for checking whether one already exists. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_cannot_join_channel` | This conversation can't have this app added to it. |
| `channel_not_found` | An invalid `channel` was passed. |
| `invalid_user_combination` | Sending requires all external people to already share at least one channel. |
| `method_not_supported_for_channel_type` | This kind of conversation is not supported by the method. |
| `missing_scope` | The calling token lacks required scopes for the operation. |
| `not_enough_users` | Opening requires at least 2 users. |
| `restricted_action` | The user does not have rights to do this. |
| `too_many_users` | Opening requires no more than 8 users. |
| `user_disabled` | One of the specified `user` values is disabled. |
| `user_not_found` | One or more `users` values are invalid. |
| `user_not_visible` | Restrictions prevent the caller from seeing the requested user. |
| `users_list_not_supplied` | The request is missing `users`. |

### Warnings

| Code | Meaning |
| --- | --- |
| `already_open` | Nothing was done because the conversation was open already. |
| `no_op` | The request did not fail, but Slack took no action. |

## Notes

- Pass 1 to 8 user IDs in `users`: one gives a DM, more give an `mpim`. Leave out the user you are calling on behalf of, who is added automatically.
- Repeating the call with the same member set returns the existing conversation; otherwise a new one starts.
- By default only the conversation ID is returned; `return_im=true` returns the whole conversation object.
- Send messages afterwards with `chat.postMessage`. For public or private channels use `conversations.create`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
