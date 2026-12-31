---
source: https://docs.slack.dev/reference/block-kit/blocks/context-actions-block
---

# Context actions block

Row of small actions under a message, such as rating or deleting an [AI app](https://docs.slack.dev/ai) response.

## Signature / Usage

```json
{
    "blocks": [
        {
            "type": "context_actions",
            "elements": [
                {
                    "type": "feedback_buttons",
                    "action_id": "feedback_buttons_1",
                    "positive_button": {
                        "text": {
                            "type": "plain_text",
                            "text": "👍"
                        },
                        "value": "positive_feedback"
                    },
                    "negative_button": {
                        "text": {
                            "type": "plain_text",
                            "text": "👎"
                        },
                        "value": "negative_feedback"
                    }
                }
            ]
        }
    ]
}
```

## Options / Props

### Compatibility

| Item | Value |
| --- | --- |
| Available in surfaces | Messages |
| Compatible elements | Feedback buttons, Icon button |

### Fields

| Field | Type | Required | Limit | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `context_actions` |
| `elements` | `object[]` | Yes | Max 5 items | [Feedback buttons](https://docs.slack.dev/reference/block-kit/block-elements/feedback-buttons-element) and [icon button](https://docs.slack.dev/reference/block-kit/block-elements/icon-button-element) elements |
| `block_id` | `string` | No | Max 255 | Generated when omitted; identifies the source in interaction payloads |

## Notes

- Messages only.
- Keep `block_id` unique per message and iteration; use a new one after an update.

## Related

- [Actions block](./actions-block.md)
- [Handling user interaction](https://docs.slack.dev/interactivity/handling-user-interaction)
