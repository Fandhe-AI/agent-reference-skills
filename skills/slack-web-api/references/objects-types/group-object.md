---
source: https://docs.slack.dev/reference/objects/group-object
---

# Group object

Legacy object for private channels created before March 2021, whose IDs start with `G`.

## Signature / Usage

```json
{
    "id": "G123456",
    "name": "secretplans",
    "is_group": "true",
    "created": 1360782804,
    "creator": "U123456",
    "is_archived": false,
    "is_mpim": false,
    "members": [
        "U012AB3CD"
    ],
    "topic": {
        "value": "Secret plans on hold",
        "creator": "U123456",
        "last_set": 1369677212
    },
    "last_read": "1401383885.000061",
    "latest": {},
    "unread_count": 0,
    "unread_count_display": 0
}
```

## Options / Props

| Field | Type | Description |
| --- | --- | --- |
| `created` | Unix timestamp | Creation time |
| `creator` | String | Creator's user ID |
| `id` | String | Private channel ID |
| `is_archived` | Boolean | Archived |
| `is_group` | Boolean | Described by the source as whether the object is a conversation |
| `is_mpim` | Boolean | An MPIM emulated as a private channel (older clients see this unless `rtm.start` uses `mpim_aware=1`) |
| `members` | Array | Member user IDs, including accounts disabled while members |
| `name` | String | Channel name |
| `purpose` | Object | Purpose |
| `topic` | Object | Topic |
| `priority` | Number | Sidebar sort priority |
| `parent_group` | `group_id` | Parent group of a nested private channel |
| `is_deleted` | Boolean | Deleted |
| `is_moved` | Integer | Moved, e.g. across workspaces |
| `is_open` | Boolean | Open in the client |
| `is_pending_ext_shared` | Boolean | External share invite pending |
| `is_read_only` | Boolean | Read-only |
| `is_thread_only` | Boolean | Only threaded messages allowed |
| `name_normalized` | String | Lowercased, cleaned name |
| `num_members` | Integer | Member count |

Member-only state from methods such as `conversations.create`:

| Field | Description |
| --- | --- |
| `last_read` | Unix time of the last message the caller read |
| `unread_count` | All visible unread messages |
| `unread_count_display` | Unread messages that matter (no join/leave) |
| `latest` | Latest message |

## Notes

- Use `is_private` from the Conversations API to know whether a conversation is private.
- The source example sends `is_group` as the string `"true"` although the field is typed Boolean.

## Related

- [Conversation object](./conversation-object.md)
- [conversations.create](https://docs.slack.dev/reference/methods/conversations.create)
