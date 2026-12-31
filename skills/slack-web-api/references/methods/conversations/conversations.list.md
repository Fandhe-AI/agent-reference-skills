---
source: https://docs.slack.dev/reference/methods/conversations.list
---

# conversations.list

Lists the channel-like conversations in a workspace.

## Signature / Usage

```http
GET https://slack.com/api/conversations.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api conversations.list` |
| JavaScript (Bolt) | `app.client.conversations.list` |
| Python (Bolt) | `app.client.conversations_list` |
| Java (Bolt) | `app.client().conversationsList` |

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
      "is_member": true,
      "is_private": false,
      "is_mpim": false,
      "updated": 1678229664302,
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
      "previous_names": [],
      "num_members": 4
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
      "is_member": true,
      "is_private": false,
      "is_mpim": false,
      "updated": 1678229664302,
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
      "previous_names": [],
      "num_members": 4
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
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `cursor` | string | no | — | Pagination cursor: pass the `next_cursor` from an earlier response's `response_metadata`; omit for the first page. Example: `dXNlcjpVMDYxTkZUVDI=`. |
| `exclude_archived` | boolean | no | `false` | When `true`, archived channels are left out of the list. Example: `true`. |
| `limit` | number | no | `100` | Maximum number of items to return; must be an integer under 1000. Fewer may come back even before the list ends. Example: `20`. |
| `team_id` | string | no | — | Encoded ID of the team whose channels are listed; required for an org-wide app token. |
| `types` | string | no | `public_channel` | Comma-separated combination of channel types: `public_channel`, `private_channel`, `mpim`, `im`. Example: `public_channel,private_channel`. |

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

- Results depend on what the token can access and on `types`. Items are limited conversation objects; use `conversations.info` for full ones and `conversations.members` for membership.
- Filters apply after a page's `limit` is fetched: with `exclude_archived=true` and `limit=20`, a page holding 15 archived channels returns only 5 results. Continue with the next `cursor`.
- Cursor pagination: set `limit` under `1000` (no more than `200` recommended) and pass `response_metadata.next_cursor` back as `cursor`.
- `team_id` matters only with an org-level token and is ignored for workspace-level tokens.
- `unread_count` and `unread_count_display` appear only for DMs.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
