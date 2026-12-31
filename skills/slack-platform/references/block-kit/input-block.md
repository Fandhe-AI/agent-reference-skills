---
source: https://docs.slack.dev/reference/block-kit/blocks/input-block
---

# Input block

Gathers user input through a single element, with a label above and an optional hint below.

## Signature / Usage

```json
{
    "blocks": [
        {
            "type": "input",
            "block_id": "project_notes",
            "optional": true,
            "label": {
                "type": "plain_text",
                "text": "Project notes"
            },
            "element": {
                "type": "plain_text_input",
                "action_id": "notes_input",
                "multiline": true,
                "placeholder": {
                    "type": "plain_text",
                    "text": "Add any context for the Borant design team"
                }
            },
            "hint": {
                "type": "plain_text",
                "text": "Notes are shared with everyone on the project."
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
| Compatible elements | Checkboxes, Date picker, Datetime picker, Email input, File input, Multi-select menu, Number input, Plain-text input, Radio button, Rich text input, Select menu, Time picker, URL input |

### Fields

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `type` | string | Yes | — | Always `input` |
| `label` | object | Yes | — | `plain_text` [text object](./text-object.md); max 2000 |
| `element` | object | Yes | — | A compatible [block element](https://docs.slack.dev/reference/block-kit/block-elements) |
| `dispatch_action` | boolean | No | `false` | Send a [`block_actions`](https://docs.slack.dev/reference/interaction-payloads/block_actions-payload) payload when the element is used |
| `block_id` | string | No | generated | Max 255; unique per message or view and per revision |
| `hint` | object | No | — | `plain_text` text object shown in lighter gray; max 2000 |
| `optional` | boolean | No | `false` | Whether the field may be left empty on modal submit |

## Notes

- Mostly used in modals: values arrive with the view submission. See [gathering input](https://docs.slack.dev/surfaces/modals#gathering_input) and the [Home tab](https://docs.slack.dev/surfaces/app-home).
- `dispatch_action: true` with a [`file_input`](https://docs.slack.dev/reference/block-kit/block-elements/file-input-element) element raises an unsupported type error.

## Related

- [Dispatch action configuration object](./dispatch-action-configuration-object.md)
- [Plain-text input element](https://docs.slack.dev/reference/block-kit/block-elements/plain-text-input-element)
