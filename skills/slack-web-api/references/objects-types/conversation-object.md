---
source: https://docs.slack.dev/reference/objects/conversation-object
---

# Conversation object

The single shape for any channel-like thing (public or private channel, DM, MPIM, huddle) returned by the Conversations API; fields vary by conversation type.

## Signature / Usage

`conversations.info` response, trimmed:

```json
{
    "channel": {
        "id": "C123456",
        "name": "general",
        "is_channel": true,
        "is_group": false,
        "is_im": false,
        "is_mpim": false,
        "is_private": false,
        "created": 1449252889,
        "is_archived": false,
        "updated": 1689965803820,
        "context_team_id": "T12345ABCDE",
        "topic": {
            "value": "For public discussion of generalities",
            "creator": "W123456",
            "last_set": 1449709364
        }
    }
}
```

## Options / Props

### Booleans

| Field | Meaning |
| --- | --- |
| `has_pins` | Has pinned items |
| `is_archived` | Archived |
| `is_channel` | Is a channel; `false` for `G`-prefixed private channels made before March 2021 |
| `is_channel_agent_enabled` | A channel agent is enabled |
| `is_ext_shared` | Slack Connect share with a remote org (`is_shared` is also `true`) |
| `is_ext_ws_shared` | Shared on an external workspace |
| `is_file` | File channel |
| `is_frozen` | Frozen, e.g. read-only copy left on the away side after a Slack Connect disconnect |
| `is_general` | The workspace "general" channel, whatever its name |
| `is_group` | Private channel created before March 2021 (`is_private` also `true`) |
| `is_im` | DM between two people or a user and a bot (`is_private` also `true`) |
| `is_member` | The token's user, bot user or app belongs to the conversation |
| `is_non_threadable` | Threads disabled |
| `is_open` | DM is open (DM/MPIM only) |
| `is_mpim` | Unnamed multi-person private conversation (`is_private` also `true`) |
| `is_org_default` | Org-wide default channel; new members are added automatically |
| `is_org_mandatory` | Mandatory org channel; members cannot leave |
| `is_org_shared` | Shared between workspaces of one Enterprise org (`is_shared` is `true`) |
| `is_pending_ext_shared` | Awaiting approval to become externally shared; treat as shared |
| `is_private` | Private; use this to tell private from public |
| `is_read_only` | The calling user cannot write |
| `is_shared` | Shared across workspaces in some way; check `is_ext_shared` / `is_org_shared` |
| `is_starred` | Starred by the user |
| `is_thread_only` | Calling user can only reply in threads |
| `num_members` | Member count (listed with the booleans in the source); may be absent for DMs |

### Other attributes

| Field | Type | Description |
| --- | --- | --- |
| `connected_team_ids` | Array of `team_id` | Connected external teams |
| `context_team_id` | String (`team_id`) | Workspace of the conversation; required |
| `conversation_host_id` | String | Host of a shared channel; a `T` workspace ID or an `E` org ID |
| `created` | Int | Creation time in seconds |
| `creator` | String | Creator's ID |
| `enterprise_id` | String | Enterprise org ID |
| `frozen_reason` | String | Why it is frozen |
| `internal_team_ids` | Array of `workspace_id` | Internal teams of a shared channel |
| `is_moved` | Integer | Time the channel was moved (Enterprise orgs) |
| `name` | String | Name without `#`; can change, so key on IDs |
| `name_normalized` | String | Normalized name; required |
| `parent_conversation` | String | Parent conversation ID or `null` |
| `pending_connected_team_ids` | Array of `workspace_id` | Pending connected teams |
| `pending_shared` | Array of `workspace_id` | Pending shared workspaces |
| `previous_names` | Array of strings | Earlier names |
| `purpose` | Object | `{value: string, creator: string, last_set: integer}` |
| `retention_duration` | Integer | Days; present only with a custom retention policy (`admin.conversations.setCustomRetention`), otherwise the workspace/org default applies |
| `shared_team_ids` | Array of `workspace_id` | Workspaces sharing the channel |
| `topic` | Object | `{value: string, creator: string, last_set: integer}` |
| `unlinked` | Integer | Was shared and later disconnected |
| `updated` | Int | Settings change time in milliseconds (not seconds) |
| `use_case` | String | Use-case classification |
| `user` | String (`user_id`) | The other user in a DM |

### Extra state for members

Returned by some methods, such as `conversations.join`, when the caller is a member.

| Field | Type | Description |
| --- | --- | --- |
| `last_read` | Timestamp | Last message the caller read |
| `unread_count` | Int | All visible unread messages |
| `unread_count_display` | Int | Unread messages that matter (no join/leave) |
| `latest` | String | Latest message; `no_latest=true` for non-first party requests |
| `properties` | Object | See below |

### `properties`

| Field | Type | Description |
| --- | --- | --- |
| `at_channel_restricted` | Boolean | `@channel` restricted |
| `at_here_restricted` | Boolean | `@here` restricted |
| `auto_open_tab_id` | String | Tab that opens automatically |
| `canvas` | Object | Channel canvas |
| `channel_solutions` | Object | `workflow_trigger_ids`, `workflow_workflow_ids`, `canvas_ids`, `list_ids` |
| `channel_workflows` | Array | Workflows in the channel |
| `crm` | Object | Slack CRM properties |
| `default_tab_id` | String | Default tab |
| `huddles` | Object | Huddle properties |
| `huddles_restricted` | Boolean | Huddles restricted |
| `meeting_notes` | Object | Meeting notes properties |
| `membership_limit` | Integer | Maximum users |
| `posting_restricted_to` | Object | Arrays `subteam`, `type`, `user` limiting who may post |
| `record_channel` | Object | Salesforce channel properties |
| `sharing_disabled` | Boolean | Sharing disabled |
| `tabs` | Object | Tabs with `id`, `label`, `type`, `data`, `is_disabled`; types `list`, `canvas`, `files`, `bookmarks`, `folder`, `pins`, `workflows`, `channel_canvas`, `record_list`, `record_overview`, `record_summary`, `record_related_list`, `salesforce_list_view` |
| `threads_restricted_to` | Object | Arrays `subteam`, `type`, `user` limiting who may post in threads |
| `who_can_manage_channel_agent` | String | `everyone` or `channel_managers` |
| `workflow` | Object | Currently only `primary_workflow_url` |

## Notes

- The legacy channel, group, im and mpim objects are all represented by this object now.
- The source types `latest` as String here, while the legacy object pages describe it as an object.

## Related

- [Channel object](./channel-object.md)
- [Group object](./group-object.md)
- [IM object](./im-object.md)
- [MPIM object](./mpim-object.md)
- [Using the Conversations API](https://docs.slack.dev/apis/web-api/using-the-conversations-api)
- [conversations.history](https://docs.slack.dev/reference/methods/conversations.history)
