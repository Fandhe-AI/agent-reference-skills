---
source: https://docs.slack.dev/reference/block-kit/block-elements/checkboxes-element
---

# Checkboxes element

Lets users tick any number of up to 10 options.

## Signature / Usage

```json
{
    "type": "checkboxes",
    "action_id": "this_is_an_action_id",
    "initial_options": [
        {
            "value": "A1",
            "text": {
                "type": "plain_text",
                "text": "Checkbox 1"
            }
        }
    ],
    "options": [
        {
            "value": "A1",
            "text": {
                "type": "plain_text",
                "text": "Checkbox 1"
            }
        },
        {
            "value": "A2",
            "text": {
                "type": "plain_text",
                "text": "Checkbox 2"
            },
            "description": {
                "type": "mrkdwn",
                "text": "*A description of option two*"
            }
        }
    ]
}
```

## Options / Props

### Compatibility

| Item | Value |
| --- | --- |
| Available in surfaces | Modals, Messages, Home tabs |
| Works with blocks | Section, Actions, Input |

### Fields

| Field | Type | Required | Limit / Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `checkboxes` |
| `action_id` | `string` | No | Max 255 | Identifies the change; unique within the block |
| `options` | `object[]` | Yes | Max 10 items | [Option objects](https://docs.slack.dev/reference/block-kit/composition-objects/option-object) |
| `initial_options` | `object[]` | No | — | Pre-checked entries; must match items in `options` exactly |
| `confirm` | `object` | No | — | [Confirmation dialog](https://docs.slack.dev/reference/block-kit/composition-objects/confirmation-dialog-object) after clicking a box |
| `focus_on_load` | `boolean` | No | Default: `false` | Auto focus in a view; one element only |
| `visible_to_user_ids` | `string[]` | No | Default: all users | Only these users see the element |
| `disabled` | `boolean` | No | Default: `false` | Blocks interaction |
| `disabled_reason` | `object` | No | `text` max 150 | `plain_text` tooltip; needs `disabled: true` |

## Notes

- Blocks: [section](https://docs.slack.dev/reference/block-kit/blocks/section-block), [actions](./actions-block.md), [input](https://docs.slack.dev/reference/block-kit/blocks/input-block).
- Outside input blocks, checking or clearing a box sends an interaction payload.
- Option `text` can be `mrkdwn`, and an option may carry a `description` shown under it.

## Related

- [Radio button group](./radio-button-group-element.md)
- [Multi-select menu](./multi-select-menu-element.md)
- [Handling user interaction](https://docs.slack.dev/interactivity/handling-user-interaction)
