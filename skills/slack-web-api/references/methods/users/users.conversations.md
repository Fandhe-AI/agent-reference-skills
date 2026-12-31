---
source: https://docs.slack.dev/reference/methods/users.conversations
---

# users.conversations

Lists the channel-like conversations that a user or app belongs to.

## Signature / Usage

```http
GET https://slack.com/api/users.conversations
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api users.conversations` |
| JavaScript (Bolt) | `app.client.users.conversations` |
| Python (Bolt) | `app.client.users_conversations` |
| Java (Bolt) | `app.client().usersConversations` |

Example success response:

```json
{
  "ok": true,
  "channels": [
    {
      "id": "C012AB3CD",
      "name": "general",
      "is_channel": true,
      "is_group": false,
      "is_im": false,
      "created": 1449252889,
      "creator": "U012A3CDE",
      "is_archived": false,
      "is_general": true,
      "unlinked": 0,
      "name_normalized": "general",
      "is_shared": false,
      "is_ext_shared": false,
      "is_org_shared": false,
      "pending_shared": [],
      "is_pending_ext_shared": false,
      "is_private": false,
      "is_mpim": false,
      "topic": {
        "value": "Company-wide announcements and work-based matters",
        "creator": "",
        "last_set": 0
      },
      "purpose": {
        "value": "This channel is for team-wide communication and announcements. All team members are in this channel.",
        "creator": "",
        "last_set": 0
      },
      "previous_names": []
    },
    {
      "id": "C061EG9T2",
      "name": "random",
      "is_channel": true,
      "is_group": false,
      "is_im": false,
      "created": 1449252889,
      "creator": "U061F7AUR",
      "is_archived": false,
      "is_general": false,
      "unlinked": 0,
      "name_normalized": "random",
      "is_shared": false,
      "is_ext_shared": false,
      "is_org_shared": false,
      "pending_shared": [],
      "is_pending_ext_shared": false,
      "is_private": false,
      "is_mpim": false,
      "topic": {
        "value": "Non-work banter and water cooler conversation",
        "creator": "",
        "last_set": 0
      },
      "purpose": {
        "value": "A place for non-work-related flimflam, faffing, hodge-podge or jibber-jabber you'd prefer to keep out of more focused work-related channels.",
        "creator": "",
        "last_set": 0
      },
      "previous_names": []
    }
  ],
  "response_metadata": {
    "next_cursor": "dGVhbTpDMDYxRkE1UEI="
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `groups:read`, `im:read`, `mpim:read`, `channels:read` |
| User token scopes | `groups:read`, `im:read`, `mpim:read`, `channels:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `cursor` | string | no | — | Pagination cursor: pass the `next_cursor` from an earlier response's `response_metadata`; omit for the first page. Example: `dXNlcjpVMDYxTkZUVDI=`. |
| `exclude_archived` | boolean | no | `false` | `true` leaves archived channels out of the results. Example: `true`. |
| `exclude_muted` | boolean | no | `false` | `true` leaves muted channels out of the results. Example: `true`. |
| `limit` | number | no | `100` | Maximum items to return, an integer up to 999. A page may hold fewer even before the list ends. Example: `20`. |
| `team_id` | string | no | — | Encoded team ID whose conversations are listed; required with an org token. |
| `types` | string | no | `public_channel` | Comma-separated combination of channel types: `public_channel`, `private_channel`, `mpim`, `im`. Example: `im,mpim`. |
| `user` | string | no | — | User ID whose memberships to browse. Non-public channels appear only if the caller is also a member. Example: `W0B2345D`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `invalid_cursor` | The `cursor` is invalid or has stopped being valid. |
| `invalid_limit` | Slack could not understand the `limit` value. |
| `invalid_types` | The `type` value is unusable given the method's capabilities or the token's granted scopes. |
| `method_not_supported_for_channel_type` | This kind of conversation is not supported by the method. |
| `missing_argument` | A required argument was omitted. |
| `missing_scope` | The calling token lacks required scopes for the operation. |

## Notes

- Results reflect membership of the token's user or app; `user` browses another user's public channels, and `types` filters by conversation type.
- Another user's private channel membership is shown only where the caller (user, bot or app) shares a DM, group DM or private channel with them.
- Conversation objects are limited and omit `is_member` and `num_members`; call `conversations.info` for the full object.
- `team_id` applies to org-level tokens only; with a workspace-level token it is ignored.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [users methods](./README.md)
- [Scopes](../../scopes/README.md)
