---
source: https://docs.slack.dev/reference/block-kit/block-elements/radio-button-group-element
---

# Radio button group element

Single choice from a list of at most 10 options.

## Signature / Usage

```json
{
    "type": "radio_buttons",
    "action_id": "this_is_an_action_id",
    "initial_option": {
        "value": "A1",
        "text": {
            "type": "plain_text",
            "text": "Radio 1"
        }
    },
    "options": [
        {
            "value": "A1",
            "text": {
                "type": "plain_text",
                "text": "Radio 1"
            }
        },
        {
            "value": "A2",
            "text": {
                "type": "plain_text",
                "text": "Radio 2"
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
| `type` | `string` | Yes | — | Always `radio_buttons` |
| `action_id` | `string` | No | Max 255 | Identifies the change; unique within the block |
| `options` | `object[]` | Yes | Max 10 items | [Option objects](./option-object.md) |
| `initial_option` | `object` | No | — | Preselected entry; must match one of `options` exactly |
| `confirm` | `object` | No | — | [Confirmation dialog](./confirmation-dialog-object.md) after clicking a button |
| `focus_on_load` | `boolean` | No | Default: `false` | Auto focus in a view; one element only |
| `disabled` | `boolean` | No | Default: `false` | Blocks interaction |
| `disabled_reason` | `object` | No | `text` max 150 | `plain_text` tooltip; needs `disabled: true` |

## Notes

- Blocks: [section](./section-block.md), [actions](./actions-block.md), [input](./input-block.md).
- Outside input blocks, choosing an option sends an interaction payload.
- An option may carry a `description` shown under its text.

## Related

- [Checkboxes](./checkboxes-element.md)
- [Select menu](./select-menu-element.md)
