---
source: https://docs.slack.dev/reference/objects/im-object
---

# IM object

Legacy object for a direct message channel, now expressed as a conversation object.

## Signature / Usage

```json
{
    "id": "D024BFF1M",
    "is_im": true,
    "user": "U024BE7LH",
    "created": 1360782804,
    "is_user_deleted": false
}
```

## Options / Props

| Field | Type | Description |
| --- | --- | --- |
| `id` | String | Object ID |
| `user` | String | The other participant; one of the two users is always the caller |
| `target_user_id` | String | Other participant's user ID |
| `created` | Unix timestamp | Creation time |
| `updated` | Integer | Unix time of last update |
| `context_team_id` | `workspace_id` (String) | Workspace context; required |
| `is_archived` | Boolean | Archived; required |
| `is_org_shared` | Boolean | Shared across the org; required |
| `is_im` | Boolean | Is an IM |
| `is_user_deleted` | Boolean | Other user's account is disabled |
| `is_open` | Boolean | Open in the client |
| `is_starred` | Boolean | Starred by the caller |
| `is_shared` | Boolean | Shared across workspaces |
| `is_ext_shared` | Boolean | Externally shared (Slack Connect) |
| `is_pending_ext_shared` | Boolean | External share pending |
| `is_frozen` | Boolean | Frozen |
| `frozen_reason` | String | Why it was frozen |
| `is_migrating` | Boolean | Migration in progress |
| `has_barrier` | Boolean | Information barrier applies |
| `has_pins` | Boolean | Has pinned items |
| `pin_count` | Integer | Number of pins |
| `connected_team_ids` | Array of `team_id` | Slack Connect teams |
| `internal_team_ids` | Array of `workspace_id` | Internal workspaces |
| `shared_team_ids` | Array of `workspace_id` | All sharing workspaces |
| `pending_connected_team_ids` | Array of `workspace_id` | Pending Slack Connect invites |
| `members` | Array of `user_id` | Member IDs |
| `last_read` | `ts` (String) | Last read message timestamp |
| `latest` | Message object | Most recent message |
| `locale` | String | Locale setting |
| `priority` | Number | Sidebar sort priority |
| `properties` | Object | Channel properties |
| `purpose` | Object | `value`, `creator`, `last_set` |
| `topic` | Object | `value`, `creator`, `last_set` |
| `unread_count` | Integer | All unread messages |
| `unread_count_display` | Integer | Unread messages that matter |

## Related

- [Conversation object](./conversation-object.md)
