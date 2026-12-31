---
source: https://docs.slack.dev/reference/block-kit/block-elements/icon-button-element
---

# Icon button element

Compact button showing an icon instead of a text label.

## Signature / Usage

```json
{
    "type": "icon_button",
    "icon": "trash",
    "text": {
        "type": "plain_text",
        "text": "Delete"
    },
    "accessibility_label": "Delete this summary",
    "action_id": "delete_summary",
    "value": "summary_123",
    "visible_to_user_ids": [
        "U0123456789"
    ]
}
```

## Options / Props

### Compatibility

| Item | Value |
| --- | --- |
| Available in surfaces | Messages |
| Works with blocks | Context actions |

### Fields

| Field | Type | Required | Limit / Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `icon_button` |
| `icon` | `string` | Yes | `trash` | Currently the sole available icon |
| `text` | `object` | Yes | — | `plain_text` only |
| `action_id` | `string` | No | Max 255 | Identifies the action; unique within the block |
| `value` | `string` | No | Max 2000 | Returned in the interaction payload |
| `confirm` | `object` | No | — | [Confirmation dialog](https://docs.slack.dev/reference/block-kit/composition-objects/confirmation-dialog-object) after click |
| `accessibility_label` | `string` | No | Max 75 | Screen readers read it instead of `text` |
| `visible_to_user_ids` | `string[]` | No | Default: all users | Only these users see the button |
| `disabled` | `boolean` | No | Default: `false` | Blocks interaction |
| `disabled_reason` | `object` | No | `text` max 150 | `plain_text` tooltip; needs `disabled: true` |

## Notes

- Blocks: [context actions](https://docs.slack.dev/reference/block-kit/blocks/context-actions-block).

## Related

- [Button](./button-element.md)
- [Feedback buttons](./feedback-buttons-element.md)
