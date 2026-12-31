---
source: https://docs.slack.dev/surfaces/lists
---

# Lists

Tables of typed columns and item rows that apps can create, edit, share and export (paid Slack plans only).

## Signature / Usage

`slackLists.create` with a name and `schema` (without a schema the List gets one text column):

```json
{
    "name": "Launch checklist",
    "schema": [
        {
            "key": "task",
            "name": "Task",
            "type": "text",
            "is_primary_column": true
        },
        {
            "key": "owner",
            "name": "Owner",
            "type": "user"
        }
    ]
}
```

`slackLists.items.update` addresses cells by `row_id` and `column_id`:

```json
{
    "list_id": "F1234ABCD",
    "cells": [
        {
            "row_id": "Rec018B8RR603",
            "column_id": "Col056A7BCDE8",
            "user": ["U0123ABC456"]
        }
    ]
}
```

`slackLists.access.set`:

```json
{
    "list_id": "F1234ABCD",
    "access_level": "write",
    "channel_ids": ["C0123ABC456"]
}
```

## Options / Props

| Column field | Required | Description |
| --- | --- | --- |
| `key` | Yes | Column key |
| `name` | Yes | Display name |
| `type` | Yes | Column type |
| `is_primary_column` | No | One per List, must be `text`, cannot be changed later (export CSV and recreate) |
| `options` | No | Type-specific settings |

| Column type | Holds |
| --- | --- |
| `text`, `rich_text`, `number`, `date`, `checkbox`, `email`, `phone`, `link` | Plain values |
| `select`, `multi_select` | Choice values |
| `user`, `channel`, `attachment`, `canvas`, `message`, `reference` | Slack entities |
| `rating`, `vote` | Shown with the column emoji |
| `created_by`, `last_edited_by`, `created_time`, `last_edited_time` | Set by Slack |
| `todo_completed`, `todo_assignee`, `todo_due_date` | Added by to-do mode |

| Option | Used by | Description |
| --- | --- | --- |
| `choices` | `select` | Up to 100 items with `value`, `label`, `color` (`indigo`, `blue`, `cyan`, `pink`, `yellow`, `green`, `gray`, `red`, `purple`, `orange`, `brown`) |
| `format` | `select`, `user`, `channel` | `single_select` / `multi_select`, or `single_entity` / `multi_entity` |
| `precision` | `number` | Decimal places |
| `date_format` | `date` | `default`, `DD/MM/YYYY`, `MM/DD/YYYY`, `YYYY/MM/DD`, `MMMM DD, YYYY`, `DD MMMM YYYY` |
| `emoji` | `rating`, `vote` | For example `:star:` |
| `emoji_team_id` | `rating` | Team owning the emoji |
| `max` | `rating` | Highest rating |
| `default_value_typed` | `user`, `channel`, `select` | Default IDs or choice values; up to 50 select values per cell |
| `show_member_name` | `user`, `channel`, `canvas` | Default `true` |
| `notify_users` | `user` | Notify on column updates |

| Cell field | Content |
| --- | --- |
| `column_id` / `key` | Column identity; `column_id` is replacing `key` |
| `value` | Older untyped form being phased out |
| `text`, `rich_text` | Text and rich text blocks |
| `number`, `select`, `user`, `channel`, `attachment`, `email`, `phone` | Arrays of values or IDs |
| `date` | `YYYY-MM-DD` or `YYYY-MM-DD:YYYY-MM-DD` |
| `checkbox` | Boolean |
| `rating`, `timestamp` | Integer arrays |
| `message` | `value` (URL), `channel_id`, `ts`, `thread_ts` |
| `link` | `originalUrl`, optional `displayName`, `displayAsUrl`, `attachment` |
| `reference` | One of `message`, `list_record` (`list_id`, `row_id`), `file`, `canvas_section` |

| Method | Purpose |
| --- | --- |
| `slackLists.create` / `slackLists.update` | Create or change a List (`update` can enable to-do mode) |
| `slackLists.items.create` / `update` / `delete` / `deleteMultiple` | Change items; `initial_fields` on create, `parent_item_id` for subtasks |
| `slackLists.items.list` / `info` | Read items |
| `slackLists.access.set` / `delete` | Grant or revoke access |
| `slackLists.download.start` / `get` | Export: poll until `status` is `COMPLETED`, then use `download_url` |

## Notes

- Scopes: `lists:read` to read, `lists:write` to create and change; both work as bot and user scopes.
- A List is a file (ID starts `F`, owned by the token's user); column IDs start `Col`, item IDs `Rec`.
- Items carry `id`, `list_id`, `date_created`, `fields`, and sometimes `archived`, `parent_record_id`, `saved` / `saved_fields` reminders (`state`: `in_progress`, `completed`, `archived`).
- `slackLists.items.list` paginates with `response_metadata.next_cursor`; `include_list: true` returns the schema, and a `view_id` from `list_metadata.views` applies that view's order and filters.
- Agents can also use the [Slack MCP server](https://docs.slack.dev/ai/slack-mcp-server), whose tools address columns by name or key.

## Related

- [Choosing a surface](./surfaces.md)
- [`slackLists.create`](https://docs.slack.dev/reference/methods/slacklists.create)
- [`slackLists.items.create`](https://docs.slack.dev/reference/methods/slacklists.items.create)
