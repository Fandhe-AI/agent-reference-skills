---
source: https://docs.slack.dev/reference/objects/mpim-object
---

# MPIM object

Legacy object for a multi-party instant message, now expressed as a conversation object.

## Signature / Usage

```json
{
    "id": "G024BE91L",
    "name": "mpdm-user1--user2--user3-1",
    "is_mpim": true,
    "is_group": false,
    "created": 1360782804,
    "creator": "U024BE7LH",
    "members": [
        "U024BE7LH"
    ],
    "last_read": "1401383885.000061",
    "latest": {},
    "unread_count": 0,
    "unread_count_display": 0
}
```

## Options / Props

### Identity and metadata

| Field | Type | Description |
| --- | --- | --- |
| `id` | String | MPIM ID |
| `name` | String | Name |
| `name_normalized` | String | Normalized name; required |
| `previous_names` | Array of string | Earlier names |
| `created` | Unix timestamp | Creation time |
| `creator` | String | Creator's user ID |
| `updated` | Integer | Unix time of last update; required |
| `version` | Integer | Conversation object version |
| `purpose` | Object | `value`, `creator`, `last_set`; required |
| `topic` | Object | `value`, `creator`, `last_set`; required |
| `parent_conversation` | `channel_id` or null | Parent conversation |
| `user` | `user_id` | User ID for DM-like contexts |
| `target_user_id` | String | Target user |
| `priority` | Number | Sidebar sort priority |

### Flags

| Field | Type | Description |
| --- | --- | --- |
| `is_channel` | Boolean | Is a channel; required |
| `is_im` | Boolean | Is a 1:1 DM; required |
| `is_mpim` | Boolean | MPIM emulated as a group (older clients see groups unless `rtm.start` uses `mpim_aware=1`) |
| `is_group` | Boolean | Is a group |
| `is_private` | Boolean | Private; required |
| `is_archived` | Boolean | Archived; required |
| `is_general` | Boolean | Is #general; required |
| `is_shared` | Boolean | Shared across workspaces; required |
| `is_org_shared` | Boolean | Shared across the org; required |
| `is_ext_shared` | Boolean | Slack Connect share |
| `is_pending_ext_shared` | Boolean | External share pending |
| `is_frozen` | Boolean | Frozen |
| `frozen_reason` | String | Why it was frozen |
| `is_member` | Boolean | Caller is a member |
| `is_moved` | Integer | Moved across workspaces |
| `is_non_threadable` | Boolean | Threading disabled |
| `is_thread_only` | Boolean | Only threaded messages |
| `is_read_only` | Boolean | Read-only |
| `is_open` | Boolean | Open in the client |
| `is_starred` | Boolean | Starred by the caller |
| `unlinked` | Integer | Ever shared/disconnected |

### Sharing

| Field | Type | Description |
| --- | --- | --- |
| `accepted_user` | `user_id` | Accepted a shared channel invite |
| `conversation_host_id` | `team_id` | Host team |
| `context_team_id` | `team_id` | Workspace context; required |
| `connected_team_ids` | Array of `workspace_id` | Slack Connect teams |
| `internal_team_ids` | Array of `workspace_id` | Internal workspaces |
| `shared_team_ids` | Array of `workspace_id` | Sharing workspaces |
| `pending_connected_team_ids` | Array of `workspace_id` | Pending Slack Connect invites |
| `pending_shared` | Array of `workspace_id` | Pending shares |
| `shares` | Array of objects | `team`, `user`, `is_active`, optional `accepted_user` |

### Members and messages

| Field | Type | Description |
| --- | --- | --- |
| `members` | Array | User IDs, including accounts disabled while members |
| `num_members` | Integer or null | Member count |
| `display_counts` | Object | `display_counts`, `guest_counts` |
| `timezone_count` | Integer | Timezones among members |
| `pin_count` | Integer | Pinned items |
| `last_read` | `ts` (String) | Last read message timestamp |
| `latest` | Message object or null | Most recent message |
| `unread_count` | Integer | All unread messages |
| `unread_count_display` | Integer | Unread messages that matter |

## Related

- [Conversation object](./conversation-object.md)
