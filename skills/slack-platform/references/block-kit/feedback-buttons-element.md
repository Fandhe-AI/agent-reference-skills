---
source: https://docs.slack.dev/reference/block-kit/block-elements/feedback-buttons-element
---

# Feedback buttons element

Thumbs-up / thumbs-down pair for rating a reply.

## Signature / Usage

```json
{
    "type": "context_actions",
    "elements": [
        {
            "type": "feedback_buttons",
            "action_id": "feedback_buttons_1",
            "positive_button": {
                "text": {
                    "type": "plain_text",
                    "text": "Good"
                },
                "value": "positive_feedback",
                "accessibility_label": "Mark this response as good"
            },
            "negative_button": {
                "text": {
                    "type": "plain_text",
                    "text": "Bad"
                },
                "value": "negative_feedback",
                "accessibility_label": "Mark this response as bad"
            }
        }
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
| `type` | `string` | Yes | — | Always `feedback_buttons` |
| `positive_button` | `object` | Yes | — | Positive rating button |
| `negative_button` | `object` | Yes | — | Negative rating button |
| `action_id` | `string` | No | Max 255 | Identifies the action; unique within the block |
| `disabled` | `boolean` | No | Default: `false` | Blocks interaction |
| `disabled_reason` | `object` | No | `text` max 150 | `plain_text` tooltip; needs `disabled: true` |

### Button object (`positive_button`, `negative_button`)

| Field | Type | Required | Limit / Default | Description |
| --- | --- | --- | --- | --- |
| `text` | `object` | Yes | `text` max 75 | `plain_text` only |
| `value` | `string` | Yes | Max 2000 | Returned in the interaction payload |
| `accessibility_label` | `string` | No | Max 75 | Screen readers read it instead of `text` |

## Notes

- Blocks: [context actions](https://docs.slack.dev/reference/block-kit/blocks/context-actions-block).
- A click delivers a [`block_actions` payload](https://docs.slack.dev/reference/interaction-payloads/block_actions-payload) carrying the chosen button's `value`.

## Related

- [Icon button](./icon-button-element.md)
- [Button](./button-element.md)
