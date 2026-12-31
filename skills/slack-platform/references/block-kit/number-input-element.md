---
source: https://docs.slack.dev/reference/block-kit/block-elements/number-input-element
---

# Number input element

Single-line field for whole or decimal numbers, negatives included.

## Signature / Usage

```json
{
    "type": "number_input",
    "action_id": "hours_input",
    "is_decimal_allowed": true,
    "initial_value": "8.5",
    "min_value": "0",
    "max_value": "24"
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
| `type` | `string` | Yes | — | Always `number_input` |
| `is_decimal_allowed` | `boolean` | Yes | — | `false` restricts to whole numbers |
| `action_id` | `string` | No | Max 255 | Identifies the value in `view_submission`; unique within the block |
| `initial_value` | `string` | No | — | Prefilled number |
| `min_value` | `string` | No | ≤ `max_value` | Lower bound |
| `max_value` | `string` | No | ≥ `min_value` | Upper bound |
| `dispatch_action_config` | `object` | No | — | [When to emit `block_actions`](https://docs.slack.dev/reference/block-kit/composition-objects/dispatch-action-configuration-object) while typing |
| `focus_on_load` | `boolean` | No | Default: `false` | Auto focus in a view; one element only |
| `placeholder` | `object` | No | `text` max 150 | `plain_text` hint |
| `disabled` | `boolean` | No | Default: `false` | Blocks interaction |
| `disabled_reason` | `object` | No | `text` max 150 | `plain_text` tooltip; needs `disabled: true` |

## Notes

- Blocks: [input](https://docs.slack.dev/reference/block-kit/blocks/input-block).
- Numeric bounds and the initial value are passed as strings.
- The app has to [handle the interaction](https://docs.slack.dev/interactivity/handling-user-interaction).

## Related

- [Plain-text input](./plain-text-input-element.md)
