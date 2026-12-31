---
source: https://docs.slack.dev/reference/block-kit/block-elements/date-picker-element
---

# Date picker element

Calendar-style control for choosing or typing a date.

## Signature / Usage

```json
{
    "type": "datepicker",
    "action_id": "datepicker123",
    "initial_date": "1990-04-28",
    "placeholder": {
        "type": "plain_text",
        "text": "Select a date"
    }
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
| `type` | `string` | Yes | — | Always `datepicker` |
| `action_id` | `string` | No | Max 255 | Identifies the selection; unique within the block |
| `initial_date` | `string` | No | `YYYY-MM-DD` | Preselected date |
| `confirm` | `object` | No | — | [Confirmation dialog](https://docs.slack.dev/reference/block-kit/composition-objects/confirmation-dialog-object) after selecting |
| `focus_on_load` | `boolean` | No | Default: `false` | Auto focus in a view; one element only |
| `placeholder` | `object` | No | Max 150 | `plain_text` hint on the picker |
| `disabled` | `boolean` | No | Default: `false` | Blocks interaction |
| `disabled_reason` | `object` | No | `text` max 150 | `plain_text` tooltip; needs `disabled: true` |

## Notes

- Blocks: [section](https://docs.slack.dev/reference/block-kit/blocks/section-block), [actions](./actions-block.md), [input](https://docs.slack.dev/reference/block-kit/blocks/input-block).
- Users see `MM/DD/YYYY`; the app receives `YYYY-MM-DD`.
- Outside input blocks, picking a date sends an interaction payload.

## Related

- [Datetime picker](./datetime-picker-element.md)
- [Time picker](./time-picker-element.md)
