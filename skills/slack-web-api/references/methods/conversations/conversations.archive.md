---
source: https://docs.slack.dev/reference/methods/conversations.archive
---

# conversations.archive

Archives a conversation.

## Signature / Usage

```http
POST https://slack.com/api/conversations.archive
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api conversations.archive` |
| JavaScript (Bolt) | `app.client.conversations.archive` |
| Python (Bolt) | `app.client.conversations_archive` |
| Java (Bolt) | `app.client().conversationsArchive` |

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
| `channel` | — | yes | — | ID of the conversation to archive. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `already_archived` | The channel was archived previously. |
| `cant_archive_general` | Archiving the general channel isn't allowed. |
| `cant_archive_required` | A required channel can't be archived. |
| `channel_not_found` | An invalid `channel` was passed. |
| `method_not_supported_for_channel_type` | This kind of conversation is not supported by the method. |
| `missing_scope` | The calling token lacks required scopes for the operation. |
| `not_in_channel` | The token was not found in the channel. |
| `restricted_action` | A team preference blocks the authenticated user from archiving. |

## Notes

- Some conversation types cannot be archived.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
