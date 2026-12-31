---
source: https://docs.slack.dev/reference/block-kit/blocks/actions-block
---

# Actions block

Row of interactive elements (buttons, select menus, date pickers and so on) for messages, modals and Home tabs.

## Signature / Usage

```json
{
    "blocks": [
        {
            "type": "actions",
            "block_id": "expense_review",
            "elements": [
                {
                    "type": "button",
                    "text": {
                        "type": "plain_text",
                        "text": "Approve"
                    },
                    "style": "primary",
                    "value": "approve",
                    "action_id": "approve_expense"
                },
                {
                    "type": "button",
                    "text": {
                        "type": "plain_text",
                        "text": "View receipt"
                    },
                    "url": "https://example.com/expenses/1287",
                    "action_id": "view_receipt"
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
| Available in surfaces | Modals, Messages, Home tabs |
| Compatible elements | Button, Checkboxes, Date picker, Datetime picker, Multi-select menu, Overflow menu, Radio button, Rich text input, Select menu, Time picker, Workflow buttons |

### Fields

| Field | Type | Required | Limit / Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `actions` |
| `elements` | `object[]` | Yes | Max 25 items | Interactive [block elements](https://docs.slack.dev/reference/block-kit/block-elements), e.g. button, select menu, overflow menu, date picker |
| `block_id` | `string` | No | Max 255 characters | Generated when omitted; appears in interaction payloads to identify the source |

## Notes

- Elements sit side by side and wrap to further lines when space runs out.
- Keep `block_id` unique per message and per iteration; give an updated message a new one.

## Related

- [Context actions block](./context-actions-block.md)
- [Handling user interaction](https://docs.slack.dev/interactivity/handling-user-interaction)
