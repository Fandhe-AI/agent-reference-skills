---
source: https://docs.slack.dev/reference/block-kit/block-elements/select-menu-element
---

# Select menu element

Drop-down for choosing one option, from a static list, an external source, or users, conversations and channels.

## Signature / Usage

`static_select` with a searchable list:

```json
{
    "type": "static_select",
    "action_id": "office_select",
    "show_search_input": true,
    "placeholder": {
        "type": "plain_text",
        "text": "Search for an office"
    },
    "options": [
        {
            "text": {
                "type": "plain_text",
                "text": "Amsterdam"
            },
            "value": "ams"
        }
    ]
}
```

`external_select`:

```json
{
    "action_id": "text1234",
    "type": "external_select",
    "placeholder": {
        "type": "plain_text",
        "text": "Select an item"
    },
    "min_query_length": 3
}
```

Options Load URL response (HTTP 200, `application/json`):

```json
{
    "options": [
        {
            "text": {
                "type": "plain_text",
                "text": "*this is plain_text text*"
            },
            "value": "value-0"
        }
    ]
}
```

`conversations_select` in a modal input block:

```json
{
    "type": "conversations_select",
    "action_id": "conversation_select",
    "placeholder": {
        "type": "plain_text",
        "text": "Select a channel"
    },
    "initial_conversation": "C0123456789",
    "response_url_enabled": true,
    "filter": {
        "include": [
            "public",
            "private"
        ],
        "exclude_bot_users": true
    }
}
```

## Options / Props

### Compatibility

| Item | Value |
| --- | --- |
| Available in surfaces | Modals, Messages, Home tabs |
| Works with blocks | Section, Actions, Input |

### `static_select`

| Field | Type | Required | Limit / Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `static_select` |
| `action_id` | `string` | No | Max 255 | Identifies the selection; unique within the block |
| `options` | `object[]` | If no `option_groups` | Max 100 items | [Option objects](https://docs.slack.dev/reference/block-kit/composition-objects/option-object); omit when using groups |
| `option_groups` | `object[]` | No | Max 100 items | [Option groups](https://docs.slack.dev/reference/block-kit/composition-objects/option-group-object); omit when using `options` |
| `initial_option` | `object` | No | — | Must match an option exactly |
| `confirm` | `object` | No | — | [Confirmation dialog](https://docs.slack.dev/reference/block-kit/composition-objects/confirmation-dialog-object) after selecting |
| `focus_on_load` | `boolean` | No | Default: `false` | Auto focus in a view; one element only |
| `placeholder` | `object` | No | `text` max 150 | `plain_text` hint |
| `disabled` | `boolean` | No | Default: `false` | Blocks interaction |
| `disabled_reason` | `object` | No | `text` max 150 | `plain_text` tooltip; needs `disabled: true` |
| `show_search_input` | `boolean` | No | Default is changing | Filtering search box; see Notes |

### `external_select`

| Field | Type | Required | Limit / Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `external_select` |
| `action_id` | `string` | No | Max 255 | Identifies the selection; unique within the block |
| `initial_option` | `object` | No | — | Must match a loaded option exactly |
| `min_query_length` | `integer` | No | Default: `3` | Characters typed before a request is sent |
| `confirm` | `object` | No | — | Confirmation dialog after selecting |
| `focus_on_load` | `boolean` | No | Default: `false` | Auto focus in a view; one element only |
| `placeholder` | `object` | No | `text` max 150 | `plain_text` hint |
| `disabled` | `boolean` | No | Default: `false` | Blocks interaction |
| `disabled_reason` | `object` | No | `text` max 150 | `plain_text` tooltip; needs `disabled: true` |

### `users_select`

| Field | Type | Required | Limit / Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `users_select` |
| `action_id` | `string` | No | Max 255 | Identifies the selection; unique within the block |
| `initial_user` | `string` | No | — | Preselected user ID |
| `confirm` | `object` | No | — | Confirmation dialog after selecting |
| `focus_on_load` | `boolean` | No | Default: `false` | Auto focus in a view; one element only |
| `placeholder` | `object` | No | `text` max 150 | `plain_text` hint |
| `disabled` | `boolean` | No | Default: `false` | Blocks interaction |
| `disabled_reason` | `object` | No | `text` max 150 | `plain_text` tooltip; needs `disabled: true` |

### `conversations_select`

| Field | Type | Required | Limit / Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `conversations_select` |
| `action_id` | `string` | No | Max 255 | Identifies the selection; unique within the block |
| `initial_conversation` | `string` | No | — | Preselected ID; wins over `default_to_current_conversation` |
| `default_to_current_conversation` | `boolean` | No | Default: `false` | Preselects the conversation open when the modal launched, if any |
| `confirm` | `object` | No | — | Confirmation dialog after selecting |
| `response_url_enabled` | `boolean` | No | — | Modal input blocks only; adds a `response_url` on submit |
| `filter` | `object` | No | — | [Conversation filter](https://docs.slack.dev/reference/block-kit/composition-objects/conversation-filter-object) narrowing the list |
| `focus_on_load` | `boolean` | No | Default: `false` | Auto focus in a view; one element only |
| `placeholder` | `object` | No | `text` max 150 | `plain_text` hint |
| `disabled` | `boolean` | No | Default: `false` | Blocks interaction |
| `disabled_reason` | `object` | No | `text` max 150 | `plain_text` tooltip; needs `disabled: true` |

### `channels_select`

| Field | Type | Required | Limit / Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `channels_select` |
| `action_id` | `string` | No | Max 255 | Identifies the selection; unique within the block |
| `initial_channel` | `string` | No | — | Preselected public channel ID |
| `confirm` | `object` | No | — | Confirmation dialog after selecting |
| `response_url_enabled` | `boolean` | No | — | Modal input blocks only; adds a `response_url` on submit |
| `focus_on_load` | `boolean` | No | Default: `false` | Auto focus in a view; one element only |
| `placeholder` | `object` | No | `text` max 150 | `plain_text` hint |
| `disabled` | `boolean` | No | Default: `false` | Blocks interaction |
| `disabled_reason` | `object` | No | `text` max 150 | `plain_text` tooltip; needs `disabled: true` |

## Notes

- Blocks: [section](https://docs.slack.dev/reference/block-kit/blocks/section-block), [actions](./actions-block.md), [input](https://docs.slack.dev/reference/block-kit/blocks/input-block). The app must [handle the interaction](https://docs.slack.dev/interactivity/handling-user-interaction).
- Most types filter as the user types.
- User and conversation lists only contain what the current user can see in the active workspace. Conversations include DMs, MPIMs, private and public channels.
- With `response_url_enabled`, the selected conversation or channel is the target of [message responses](https://docs.slack.dev/interactivity/handling-user-interaction) through the URL in the [`view_submission` payload](https://docs.slack.dev/reference/interaction-payloads/view-interactions-payload).
- Possible source contradiction: here `initial_conversation` takes precedence, while the multi-select page says `initial_conversations` is ignored when `default_to_current_conversation` is set.

### Search input default change (`static_select`)

- Rollout begins January 13, 2027 and reaches every workspace by January 20, 2027.
- Before it reaches a workspace, omitting `show_search_input` still shows a search box. Afterwards it gives a plain list, where typing jumps to options by prefix (fine for short lists).
- Set `show_search_input: true` for long lists. For over 100 options or frequently changing data, use `external_select`.
- Updates via `chat.update`, `response_url` or `views.update` take the workspace default current at update time unless the field is set.
- Menus sent earlier without the field keep their search box. Before rollout starts, reading them back (history, replies, events, interaction payloads, App Home) returns `show_search_input: true`; resending unchanged preserves the box.
- Applies to desktop and web only; mobile apps ignore the field.

### External data source setup and limits

- Without [Socket Mode](https://docs.slack.dev/apis/events-api/using-socket-mode), add an **Options Load URL** under Select Menus in **Interactivity & Shortcuts** of the app settings.
- Slack calls it when the menu opens or the user types.
- Return `options` (up to 100) or `option_groups` (up to 100 groups of 100 options).

## Related

- [Multi-select menu](./multi-select-menu-element.md)
- [Overflow menu](./overflow-menu-element.md)
- [Radio button group](./radio-button-group-element.md)
