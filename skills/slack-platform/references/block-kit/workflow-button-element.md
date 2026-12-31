---
source: https://docs.slack.dev/reference/block-kit/block-elements/workflow-button-element
---

# Workflow button element

Button that runs a workflow's link trigger from a message.

## Signature / Usage

```json
{
    "type": "workflow_button",
    "text": {
        "type": "plain_text",
        "text": "Request time off"
    },
    "style": "primary",
    "action_id": "request_time_off",
    "accessibility_label": "Start the Borant time off request workflow",
    "workflow": {
        "trigger": {
            "url": "https://slack.com/shortcuts/Ft0123ABC456/xyz...zyx",
            "customizable_input_parameters": [
                {
                    "name": "team",
                    "value": "Borant design"
                }
            ]
        }
    }
}
```

## Options / Props

### Compatibility

| Item | Value |
| --- | --- |
| Available in surfaces | Messages |
| Works with blocks | Section, Actions |

### Fields

| Field | Type | Required | Limit / Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `workflow_button` |
| `text` | `object` | Yes | Max 75 | `plain_text` only; may truncate near 30 characters |
| `workflow` | `object` | Yes | — | [Workflow object](https://docs.slack.dev/reference/block-kit/composition-objects/workflow-object) to run on click |
| `action_id` | `string` | Yes | Max 255 | Identifies the action; unique within the block |
| `style` | `string` | No | `primary`, `danger` | Green or red; omit for the default look |
| `accessibility_label` | `string` | No | Max 75 | Screen readers read it instead of `text` |
| `disabled` | `boolean` | No | Default: `false` | Blocks interaction |
| `disabled_reason` | `object` | No | `text` max 150 | `plain_text` tooltip; needs `disabled: true` |

## Notes

- Blocks: [section](https://docs.slack.dev/reference/block-kit/blocks/section-block), [actions](./actions-block.md).
- Use `primary` for one button per set, and `danger` (destructive actions) even more sparingly.

## Related

- [Button](./button-element.md)
- [Workflows](https://docs.slack.dev/workflows)
