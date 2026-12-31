---
source: https://docs.slack.dev/reference/methods/conversations.create
---

# conversations.create

Creates a new public or private channel.

## Signature / Usage

```http
POST https://slack.com/api/conversations.create
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api conversations.create` |
| JavaScript (Bolt) | `app.client.conversations.create` |
| Python (Bolt) | `app.client.conversations_create` |
| Java (Bolt) | `app.client().conversationsCreate` |

Example success response:

```json
{
  "ok": true,
  "channel": {
    "id": "C0EAQDV4Z",
    "name": "endeavor",
    "is_channel": true,
    "is_group": false,
    "is_im": false,
    "created": 1504554479,
    "creator": "U0123456",
    "is_archived": false,
    "is_general": false,
    "unlinked": 0,
    "name_normalized": "endeavor",
    "is_shared": false,
    "is_ext_shared": false,
    "is_org_shared": false,
    "pending_shared": [],
    "is_pending_ext_shared": false,
    "is_member": true,
    "is_private": false,
    "is_mpim": false,
    "last_read": "0000000000.000000",
    "latest": null,
    "unread_count": 0,
    "unread_count_display": 0,
    "topic": {
      "value": "",
      "creator": "",
      "last_set": 0
    },
    "properties": {
      "canvas": {
        "file_id": "F123ABC456",
        "is_empty": true,
        "quip_thread_id": "JAB1CDefGhI"
      }
    },
    "purpose": {
      "value": "",
      "creator": "",
      "last_set": 0
    },
    "previous_names": [],
    "priority": 0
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
| `name` | string | yes | — | Name for the new public or private channel. Example: `mychannel`. |
| `is_private` | boolean | no | — | Makes the new channel private rather than public. Example: `true`. |
| `team_id` | — | no | — | Encoded ID of the team where the channel is created; required with an org token. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cannot_create_channel` | The channel can't be created. |
| `canvas_disabled_user_team` | The user's team has Canvas disabled. |
| `invalid_name` | An invalid `name` was supplied. |
| `invalid_name_maxlength` | `name` is over the maximum length. |
| `invalid_name_punctuation` | `name` consisted solely of punctuation. |
| `invalid_name_required` | `name` was empty. |
| `invalid_name_specials` | `name` has disallowed special characters or uppercase letters. |
| `missing_argument` | A required argument was omitted. |
| `missing_scope` | The calling token lacks required scopes for the operation. |
| `name_taken` | That name cannot be used to create a channel. |
| `no_channel` | An empty `name` was passed. |
| `restricted_action` | A workspace (team) preference blocks the authenticated user from creating channels. |

## Notes

- For direct messages or multi-person direct messages, use `conversations.open` instead.
- Channel names are limited to 80 characters: lowercase letters, numbers, hyphens and underscores. Store both the returned `id` and `name`.
- `team_id` matters only with an org-level token and is ignored for workspace-level tokens.
- A successful call returns a conversation object.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
