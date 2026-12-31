---
source: https://docs.slack.dev/reference/objects/channel-object
---

# Channel object

Legacy description of a workspace channel; channels are now a kind of conversation object.

## Signature / Usage

```json
{
    "channel": {
        "id": "C1H9RESGL",
        "name": "busting",
        "is_channel": true,
        "created": 1466025154,
        "creator": "U0G9QF9C6",
        "is_archived": false,
        "is_member": true,
        "is_private": false,
        "last_read": "1503435939.000101",
        "unread_count": 1,
        "members": [
            "U0G9QF9C6",
            "U1QNSQB9U"
        ],
        "topic": {
            "value": "Spiritual containment strategies",
            "creator": "U0G9QF9C6",
            "last_set": 1503435128
        }
    }
}
```

## Options / Props

| Field | Type | Description |
| --- | --- | --- |
| `accepted_user` | `user_id` | Who accepted a shared channel invite |
| `connected_team_ids` | Array of `team_id` | External workspaces linked by Slack Connect |
| `context_team_id` | `team_id` | Workspace or enterprise context; required |
| `created` | Unix timestamp | Creation time |
| `creator` | String | Creator's user ID |
| `enterprise_id` | `enterprise_id` | Owning Enterprise org |
| `frozen_reason` | String | Why it was frozen |
| `id` | String | Channel ID |
| `internal_team_ids` | Array of `workspace_id` | Connected home-org workspaces |
| `is_archived` | Boolean | Archived |
| `is_channel` | Boolean | Is a channel |
| `is_frozen` | Boolean | Frozen (read-only copy after a Slack Connect disconnect) |
| `is_general` | Boolean | The "general" channel with all regular members; may be renamed |
| `is_global_shared` | Boolean | Shared across an entire Grid org |
| `is_member` | Boolean | Caller is a member |
| `is_moved` | Integer | Non-zero after a move |
| `is_mpim` | Boolean | Is a multi-party IM |
| `is_non_threadable` | Boolean | Threading disabled |
| `is_org_default` | Boolean | Org-wide default channel |
| `is_org_mandatory` | Boolean | Members cannot leave |
| `is_org_shared` | Boolean | Organization is shared |
| `is_pending_ext_shared` | Boolean | External invite sent, not accepted |
| `is_private` | Boolean | Private |
| `is_read_only` | Boolean | Members cannot post |
| `is_shared` | Boolean | Shared |
| `is_starred` | Boolean | Starred by the user |
| `is_thread_only` | Boolean | New messages only as thread replies |
| `last_read` | Unix timestamp | Last message the caller read |
| `latest` | Object | Latest message |
| `members` | Array | All member user IDs, including accounts disabled while members |
| `name` | String | Name without `#`; may change, so rely on IDs |
| `name_normalized` | String | Normalized name |
| `num_members` | Integer | Member count |
| `pending_shared` | Array of `workspace_id` | Workspaces with a pending share invite |
| `previous_names` | Array | Earlier names |
| `priority` | Number | Sidebar sort priority |
| `properties` | Object | Additional properties |
| `purpose` | Object | Purpose |
| `retention_duration` | Integer | Custom retention, days |
| `shared_team_ids` | Array of `workspace_id` | All workspaces in the shared channel |
| `topic` | Object | Topic |
| `unlinked` | Integer | Whether it was ever shared/disconnected |
| `unread_count` | Integer | All visible unread messages |
| `unread_count_display` | Integer | Unread messages that matter (no join/leave) |

## Notes

- Not the same object type as older private channels, which are [group objects](./group-object.md).

## Related

- [Conversation object](./conversation-object.md)
