---
source: https://docs.slack.dev/reference/block-kit/block-elements/plain-text-input-element
---

# Plain-text input element

Freeform text field, single-line or multi-line.

## Signature / Usage

```json
{
    "type": "plain_text_input",
    "action_id": "feedback_input",
    "multiline": true,
    "min_length": 10,
    "max_length": 500,
    "placeholder": {
        "type": "plain_text",
        "text": "Tell us about your experience"
    }
}
```

Dispatching on Enter:

```json
{
    "type": "input",
    "block_id": "project_name_block",
    "label": {
        "type": "plain_text",
        "text": "Project name"
    },
    "element": {
        "type": "plain_text_input",
        "action_id": "project_name_input",
        "initial_value": "Borant Q4 roadmap",
        "dispatch_action_config": {
            "trigger_actions_on": [
                "on_enter_pressed"
            ]
        }
    },
    "dispatch_action": true
}
```

## Options / Props

### Compatibility

| Item | Value |
| --- | --- |
| Available in surfaces | Modals, Messages, Home tabs |
| Works with blocks | Input |

### Fields

| Field | Type | Required | Limit / Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `plain_text_input` |
| `action_id` | `string` | No | Max 255 | Identifies the value in `view_submission`; unique within the block |
| `initial_value` | `string` | No | — | Prefilled text |
| `multiline` | `boolean` | No | Default: `false` | `true` renders a textarea |
| `min_length` | `integer` | No | 0 to 3000 | Shorter input is rejected with an error |
| `max_length` | `integer` | No | 1 to 3000 | Longer input is rejected with an error |
| `dispatch_action_config` | `object` | No | — | [When to emit `block_actions`](https://docs.slack.dev/reference/block-kit/composition-objects/dispatch-action-configuration-object) while typing |
| `focus_on_load` | `boolean` | No | Default: `false` | Auto focus in a view; one element only |
| `placeholder` | `object` | No | `text` max 150 | `plain_text` hint |
| `disabled` | `boolean` | No | Default: `false` | Blocks interaction |
| `disabled_reason` | `object` | No | `text` max 150 | `plain_text` tooltip; needs `disabled: true` |

## Notes

- Blocks: [input](https://docs.slack.dev/reference/block-kit/blocks/input-block).
- Events during typing need `dispatch_action_config` (element) plus `dispatch_action` (input block).

## Related

- [Rich text input](./rich-text-input-element.md)
- [Email input](./email-input-element.md)
- [URL input](./url-input-element.md)
- [Number input](./number-input-element.md)
