---
source: https://docs.slack.dev/reference/block-kit/block-elements/datetime-picker-element
---

# Datetime picker element

Picks a date and a time of day together, returned as a UNIX timestamp in seconds.

## Signature / Usage

```json
{
    "type": "datetimepicker",
    "action_id": "publish_at_selected",
    "initial_date_time": 1628633820
}
```

## Options / Props

### Compatibility

| Item | Value |
| --- | --- |
| Available in surfaces | Modals, Messages |
| Works with blocks | Actions, Input |

### Fields

| Field | Type | Required | Limit / Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `datetimepicker` |
| `action_id` | `string` | No | Max 255 | Identifies the value in `view_submission`; unique within the block |
| `initial_date_time` | `integer` | No | 10 digits | Preselected UNIX timestamp in seconds |
| `confirm` | `object` | No | — | [Confirmation dialog](https://docs.slack.dev/reference/block-kit/composition-objects/confirmation-dialog-object) after a time is chosen |
| `focus_on_load` | `boolean` | No | Default: `false` | Auto focus in a view; one element only |
| `disabled` | `boolean` | No | Default: `false` | Blocks interaction |
| `disabled_reason` | `object` | No | `text` max 150 | `plain_text` tooltip; needs `disabled: true` |

## Notes

- Blocks: [actions](./actions-block.md), [input](https://docs.slack.dev/reference/block-kit/blocks/input-block). Section blocks are not listed.
- Desktop offers a calendar and a time dropdown, both typeable; mobile uses native pickers.
- Slack displays the time in the viewer's time zone.

## Related

- [Date picker](./date-picker-element.md)
- [Time picker](./time-picker-element.md)
