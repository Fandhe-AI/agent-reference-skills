---
source: https://docs.slack.dev/reference/methods/conversations.rename
---

# conversations.rename

Renames a conversation.

## Signature / Usage

```http
POST https://slack.com/api/conversations.rename
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api conversations.rename` |
| JavaScript (Bolt) | `app.client.conversations.rename` |
| Python (Bolt) | `app.client.conversations_rename` |
| Java (Bolt) | `app.client().conversationsRename` |

Example success response:

```json
{
  "ok": true,
  "channel": {
    "id": "C012AB3CD",
    "name": "general",
    "is_channel": true,
    "is_group": false,
    "is_im": false,
    "created": 1449252889,
    "creator": "W012A3BCD",
    "is_archived": false,
    "is_general": true,
    "unlinked": 0,
    "name_normalized": "general",
    "is_read_only": false,
    "is_shared": false,
    "is_ext_shared": false,
    "is_org_shared": false,
    "pending_shared": [],
    "is_pending_ext_shared": false,
    "is_member": true,
    "is_private": false,
    "is_mpim": false,
    "last_read": "1502126650.228446",
    "topic": {
      "value": "For public discussion of generalities",
      "creator": "W012A3BCD",
      "last_set": 1449709364
    },
    "purpose": {
      "value": "This part of the workspace is for fun. Make fun here.",
      "creator": "W012A3BCD",
      "last_set": 1449709364
    },
    "previous_names": [
      "specifics",
      "abstractions",
      "etc"
    ],
    "num_members": 23,
    "locale": "en-US"
  }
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
| `channel` | string | yes | — | ID of the conversation being renamed. |
| `name` | string | yes | — | The conversation's new name. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | An invalid `channel` was passed. |
| `invalid_name` | An invalid `name` was supplied. |
| `invalid_name_maxlength` | `name` is over the maximum length. |
| `invalid_name_punctuation` | `name` consisted solely of punctuation. |
| `invalid_name_required` | `name` was empty. |
| `invalid_name_specials` | `name` has disallowed special characters or uppercase letters. |
| `is_archived` | Renaming is not possible for archived channels. |
| `method_not_supported_for_channel_type` | This kind of conversation is not supported by the method. |
| `missing_scope` | The calling token lacks required scopes for the operation. |
| `name_taken` | The new channel name is in use. |
| `not_authorized` | The caller may not rename the channel. |
| `not_in_channel` | The caller has not joined the channel. |

## Notes

- Only the channel's original creator, a Workspace Admin or a Channel Manager may rename it; others get `not_authorized`.
- Some conversation types cannot be renamed.
- Names take only lowercase letters, numbers, hyphens and underscores, up to 80 characters. Slack modifies a non-conforming name, so keep the `name` the response returns.
- The response is a channel object.
- A caller who is not in the conversation gets an error.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
