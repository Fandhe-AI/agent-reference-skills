---
source: https://docs.slack.dev/reference/methods/conversations.setPurpose
---

# conversations.setPurpose

Sets a channel's description.

## Signature / Usage

```http
POST https://slack.com/api/conversations.setPurpose
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api conversations.setPurpose` |
| JavaScript (Bolt) | `app.client.conversations.setPurpose` |
| Python (Bolt) | `app.client.conversations_setPurpose` |
| Java (Bolt) | `app.client().conversationsSetPurpose` |

Example success response:

```json
{
    "ok": true,
    "purpose": "This is the random channel, anything goes!"
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `channels:write.topic`, `groups:write.topic`, `mpim:write.topic`, `im:write.topic`, `channels:manage`, `groups:write`, `im:write`, `mpim:write` |
| User token scopes | `channels:write.topic`, `groups:write.topic`, `mpim:write.topic`, `im:write.topic`, `channels:write`, `groups:write`, `im:write`, `mpim:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | yes | — | Channel whose description is set. |
| `purpose` | string | yes | — | The description text. Example: `This is the random channel, anything goes!`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | An invalid `channel` was passed. |
| `is_archived` | The channel is archived. |
| `method_not_supported_for_channel_type` | The method cannot be used on this conversation type. |
| `missing_scope` | The calling token was never granted the scopes this operation needs. |
| `not_in_channel` | The authenticated user is not a channel member. |
| `too_long` | The description exceeds 250 characters. |
| `user_is_restricted` | The user is restricted, so the channel description cannot be set. |

## Notes

- The caller must be a member of the conversation.
- Some conversation types cannot have a description.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
