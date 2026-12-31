---
source: https://docs.slack.dev/ai/slack-code/code-channel-properties
---

# Code channel properties

Read `channel.properties` with `conversations.info`; write with `agents.conversations.setProperties` and related methods.

## Signature / Usage

Context bar (the array replaces the current set):

```json
{
  "channel_id": "C9876543210",
  "code_channel": {
    "context_bar_items": [
      {
        "key": "repo",
        "label": "borant/billing",
        "icon": "folder",
        "url": "https://github.com/borant/billing"
      },
      {
        "key": "create-pr",
        "label": "Create PR",
        "icon": "hierarchy",
        "item_type": "action"
      }
    ]
  }
}
```

Recognizing a code channel:

```json
{
  "properties": {
    "record_channel": {
      "record_id": "AC:9819220113844:11770567636866:C0BR6NP78F5",
      "record_type": "agent_channel"
    }
  }
}
```

## Options / Props

### `agent_session`

| Property | Type | Description |
| --- | --- | --- |
| `status` | string | `active`, `processing`, `suspended`, `closed`; set via `agents.sessions.setStatus` |
| `encoded_agent_bot_user_ids` | string[] | Assigned agent bots |
| `title` | string | Set via `agents.sessions.rename` |
| `origin_link` | object | `channel_id` and `ts` of the starting message, when any |

### `code_channel`

| Property | Set by | Description |
| --- | --- | --- |
| `context_bar_items` | App | Up to 5 items |
| `summary_message` | App, or `archive` with `summary_message_ts` | `message_ts` (required), `thread_ts` (if a reply) |
| `pr_status` | App | `open`, `draft`, `merged`, `closed`, `blocked`; see [PR tabs](./slack-code-pr-tabs.md) |
| `agent_session_views` | Slack (from `setView`) | Views other than Slack List views |

### Context bar item

| Property | Required | Description |
| --- | --- | --- |
| `key` | Yes | Unique in channel, max 64 characters |
| `label` | Yes | Max 128 characters |
| `icon` | No | `branch`, `folder`, `hierarchy`, `life-ring`, `link`, `globe`, `terminal`, `code`, `search`, `lock` |
| `url` | No | Link, max 2048 characters |
| `item_type` | No | `info` (default) or `action` (sends `code_channel_action`) |

`bot_user_id` appears on read; do not set it.

### `agent_session_views` entry

| Property | Type | Description |
| --- | --- | --- |
| `view_id` | string | Tab ID; `code` for the unkeyed diff; a `pull_request` view uses the tab ID or `pr-` plus 16 hex characters |
| `type` | string | `html`, `diff`, `block_kit`, `canvas`, `pull_request` |
| `file_id` | string | `html`, `diff`, `block_kit` |
| `canvas_id` | string | `canvas` |
| `view_key` | string | Agent-assigned; absent for Code tab diff and canvas |
| `name` | string | Tab label |
| `pr_url` | string | Canonical github.com URL |
| `date_added` | integer | Unix timestamp |
| `content_version` | integer | Server-assigned |

### `agent_resource`

| Property | Max length |
| --- | --- |
| `url` | 2048 |
| `resource_type` | 64 |
| `title` | 255 |
| `provider` | 64 |

## Notes

- Use `record_channel.record_type === "agent_channel"` to detect code channels. `code_channel` is `{}` until written (older channels may lack it), so it is not a reliable signal.
- `agent_resource` can be sent instead of, or with, `code_channel`.
- `listViews` returns all views including Slack List views.
- A PR tab already shows PR state, checks and reviews; no context bar items are needed for them.

## Related

- [Lifecycle](./slack-code-lifecycle.md)
- [PR tabs](./slack-code-pr-tabs.md)
