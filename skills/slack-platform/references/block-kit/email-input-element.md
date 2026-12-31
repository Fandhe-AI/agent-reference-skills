---
source: https://docs.slack.dev/reference/block-kit/block-elements/email-input-element
---

# Email input element

Single-line field for an email address.

## Signature / Usage

```json
{
    "type": "input",
    "block_id": "input123",
    "label": {
        "type": "plain_text",
        "text": "Email Address"
    },
    "element": {
        "type": "email_text_input",
        "action_id": "email_text_input-action",
        "placeholder": {
            "type": "plain_text",
            "text": "Enter an email"
        }
    }
}
```

## Options / Props

### Compatibility

| Item | Value |
| --- | --- |
| Available in surfaces | Modals |
| Works with blocks | Input |

### Fields

| Field | Type | Required | Limit / Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `email_text_input` |
| `action_id` | `string` | No | Max 255 | Identifies the value in `view_submission`; unique within the block |
| `initial_value` | `string` | No | — | Prefilled text |
| `dispatch_action_config` | `object` | No | — | [When to emit `block_actions`](https://docs.slack.dev/reference/block-kit/composition-objects/dispatch-action-configuration-object) while typing |
| `focus_on_load` | `boolean` | No | Default: `false` | Auto focus in a view; one element only |
| `placeholder` | `object` | No | `text` max 150 | `plain_text` hint |
| `disabled` | `boolean` | No | Default: `false` | Blocks interaction |
| `disabled_reason` | `object` | No | `text` max 150 | `plain_text` tooltip; needs `disabled: true` |

## Notes

- Blocks: [input](https://docs.slack.dev/reference/block-kit/blocks/input-block).
- Events during typing need `dispatch_action_config` (element) plus `dispatch_action` (input block).

## Related

- [Plain-text input](./plain-text-input-element.md)
- [URL input](./url-input-element.md)
