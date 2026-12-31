---
source: https://docs.slack.dev/reference/block-kit/block-elements/time-picker-element
---

# Time picker element

Chooses a time of day, delivered in 24-hour `HH:mm` form.

## Signature / Usage

```json
{
    "type": "timepicker",
    "timezone": "America/Los_Angeles",
    "action_id": "timepicker123",
    "initial_time": "11:40",
    "placeholder": {
        "type": "plain_text",
        "text": "Select a time"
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
| `type` | `string` | Yes | — | Always `timepicker` |
| `action_id` | `string` | No | Max 255 | Identifies the selection; unique within the block |
| `initial_time` | `string` | No | `HH:mm` | Preselected time, `00:00` style with leading zeros |
| `confirm` | `object` | No | — | [Confirmation dialog](https://docs.slack.dev/reference/block-kit/composition-objects/confirmation-dialog-object) after selecting |
| `focus_on_load` | `boolean` | No | Default: `false` | Auto focus in a view; one element only |
| `placeholder` | `object` | No | Max 150 | `plain_text` hint on the picker |
| `timezone` | `string` | No | IANA name | Shown as hint text and passed to the app |
| `disabled` | `boolean` | No | Default: `false` | Blocks interaction |
| `disabled_reason` | `object` | No | `text` max 150 | `plain_text` tooltip; needs `disabled: true` |

## Notes

- Blocks: [section](https://docs.slack.dev/reference/block-kit/blocks/section-block), [actions](./actions-block.md), [input](https://docs.slack.dev/reference/block-kit/blocks/input-block).
- `timezone` reaches the app on some interactions, for example `view_submission`.
- Desktop shows a typeable dropdown; mobile uses the native picker.
- Outside input blocks, picking a time sends an interaction payload.
- Possible source error: an example and an SDK docstring describe this element as picking a date or entering numbers.

## Related

- [Date picker](./date-picker-element.md)
- [Datetime picker](./datetime-picker-element.md)
