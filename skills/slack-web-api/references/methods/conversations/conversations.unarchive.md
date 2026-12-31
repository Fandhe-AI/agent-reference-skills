---
source: https://docs.slack.dev/reference/methods/conversations.unarchive
---

# conversations.unarchive

Unarchives a conversation.

## Signature / Usage

```http
POST https://slack.com/api/conversations.unarchive
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api conversations.unarchive` |
| JavaScript (Bolt) | `app.client.conversations.unarchive` |
| Python (Bolt) | `app.client.conversations_unarchive` |
| Java (Bolt) | `app.client().conversationsUnarchive` |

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
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | yes | — | ID of the conversation to unarchive. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_frozen` | A frozen channel can't be unarchived. |
| `channel_not_found` | An invalid `channel` was passed. |
| `method_not_supported_for_channel_type` | This kind of conversation is not supported by the method. |
| `missing_scope` | The calling token lacks required scopes for the operation. |
| `not_archived` | The channel is not in an archived state. |

## Notes

- The calling user is added to the conversation.
- Known bug: bot tokens (`xoxb-`) currently cannot unarchive; use a user token (`xoxp-`).
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
