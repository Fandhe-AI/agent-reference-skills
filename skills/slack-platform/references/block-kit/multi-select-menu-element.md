---
source: https://docs.slack.dev/reference/block-kit/block-elements/multi-select-menu-element
---

# Multi-select menu element

Drop-down for choosing several options, each shown as a removable item.

## Signature / Usage

`multi_static_select`:

```json
{
    "type": "multi_static_select",
    "action_id": "days_select",
    "placeholder": {
        "type": "plain_text",
        "text": "Select days"
    },
    "options": [
        {
            "text": {
                "type": "plain_text",
                "text": "Monday"
            },
            "value": "monday"
        }
    ],
    "max_selected_items": 3
}
```

`multi_external_select`:

```json
{
    "action_id": "text1234",
    "type": "multi_external_select",
    "placeholder": {
        "type": "plain_text",
        "text": "Select items"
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

`multi_conversations_select` with a filter:

```json
{
    "type": "multi_conversations_select",
    "action_id": "conversations_select",
    "initial_conversations": [
        "C0123456789",
        "C0987654321"
    ],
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

### `multi_static_select`

| Field | Type | Required | Limit / Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `multi_static_select` |
| `action_id` | `string` | No | Max 255 | Identifies the selection; unique within the block |
| `options` | `object[]` | If no `option_groups` | Max 100; text under 76 characters | [Option objects](https://docs.slack.dev/reference/block-kit/composition-objects/option-object); omit when using groups |
| `option_groups` | `object[]` | No | Max 100 items | [Option groups](https://docs.slack.dev/reference/block-kit/composition-objects/option-group-object); omit when using `options` |
| `initial_options` | `object[]` | No | — | Must match listed options exactly |
| `confirm` | `object` | No | — | [Confirmation dialog](https://docs.slack.dev/reference/block-kit/composition-objects/confirmation-dialog-object) before submitting choices |
| `max_selected_items` | `integer` | No | Min 1 | Selection cap |
| `focus_on_load` | `boolean` | No | Default: `false` | Auto focus in a view; one element only |
| `placeholder` | `object` | No | `text` max 150 | `plain_text` hint |
| `disabled` | `boolean` | No | Default: `false` | Blocks interaction |
| `disabled_reason` | `object` | No | `text` max 150 | `plain_text` tooltip; needs `disabled: true` |

### `multi_external_select`

| Field | Type | Required | Limit / Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `multi_external_select` |
| `action_id` | `string` | No | Max 255 | Identifies the selection; unique within the block |
| `min_query_length` | `integer` | No | Default: `3` | Characters typed before a request is sent |
| `initial_options` | `object[]` | No | — | Must match loaded options exactly |
| `confirm` | `object` | No | — | Confirmation dialog before submitting choices |
| `max_selected_items` | `integer` | No | Min 1 | Selection cap |
| `placeholder` | `object` | No | `text` max 150 | `plain_text` hint |
| `disabled` | `boolean` | No | Default: `false` | Blocks interaction |
| `disabled_reason` | `object` | No | `text` max 150 | `plain_text` tooltip; needs `disabled: true` |

### `multi_users_select`

| Field | Type | Required | Limit / Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `multi_users_select` |
| `action_id` | `string` | No | Max 255 | Identifies the selection; unique within the block |
| `initial_users` | `string[]` | No | — | Preselected user IDs |
| `confirm` | `object` | No | — | Confirmation dialog before submitting choices |
| `max_selected_items` | `integer` | No | Min 1 | Selection cap |
| `focus_on_load` | `boolean` | No | Default: `false` | Auto focus in a view; one element only |
| `placeholder` | `object` | No | `text` max 150 | `plain_text` hint |
| `disabled` | `boolean` | No | Default: `false` | Blocks interaction |
| `disabled_reason` | `object` | No | `text` max 150 | `plain_text` tooltip; needs `disabled: true` |

### `multi_conversations_select`

| Field | Type | Required | Limit / Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `multi_conversations_select` |
| `action_id` | `string` | No | Max 255 | Identifies the selection; unique within the block |
| `initial_conversations` | `string[]` | No | — | Preselected IDs; ignored if `default_to_current_conversation` is supplied |
| `default_to_current_conversation` | `boolean` | No | Default: `false` | Preselects the conversation open when the modal launched, if any |
| `confirm` | `object` | No | — | Confirmation dialog before submitting choices |
| `max_selected_items` | `integer` | No | Min 1 | Selection cap |
| `filter` | `object` | No | — | [Conversation filter](https://docs.slack.dev/reference/block-kit/composition-objects/conversation-filter-object) narrowing the list |
| `focus_on_load` | `boolean` | No | Default: `false` | Auto focus in a view; one element only |
| `placeholder` | `object` | No | `text` max 150 | `plain_text` hint |
| `disabled` | `boolean` | No | Default: `false` | Blocks interaction |
| `disabled_reason` | `object` | No | `text` max 150 | `plain_text` tooltip; needs `disabled: true` |

### `multi_channels_select`

| Field | Type | Required | Limit / Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `multi_channels_select` |
| `action_id` | `string` | No | Max 255 | Identifies the selection; unique within the block |
| `initial_channels` | `string[]` | No | — | Preselected public channel IDs |
| `confirm` | `object` | No | — | Confirmation dialog before submitting choices |
| `max_selected_items` | `integer` | No | Min 1 | Selection cap |
| `focus_on_load` | `boolean` | No | Default: `false` | Auto focus in a view; one element only |
| `placeholder` | `object` | No | `text` max 150 | `plain_text` hint |
| `disabled` | `boolean` | No | Default: `false` | Blocks interaction |
| `disabled_reason` | `object` | No | `text` max 150 | `plain_text` tooltip; needs `disabled: true` |

## Notes

- Blocks: [section](https://docs.slack.dev/reference/block-kit/blocks/section-block), [actions](./actions-block.md), [input](https://docs.slack.dev/reference/block-kit/blocks/input-block). The app must [handle the interaction](https://docs.slack.dev/interactivity/handling-user-interaction).
- The list filters as the user types.
- User and conversation lists only contain what the current user can see in the active workspace. Conversations include DMs, MPIMs, private and public channels.
- Possible source contradiction: the single `conversations_select` gives `initial_conversation` precedence, the reverse of the multi version.

### External data source setup and limits

- Add an **Options Load URL** under Select Menus in **Interactivity & Shortcuts** of the app settings.
- Slack calls it when the menu opens or the user types.
- Return `options` or `option_groups`; the source states a limit of 100 groups with 100 options.
- A choice is required by default; wrap the element in an input block with `optional` to relax this.

## Related

- [Select menu](./select-menu-element.md)
- [Checkboxes](./checkboxes-element.md)
