---
source: https://docs.slack.dev/reference/block-kit/block-elements/url-input-element
---

# URL input element

Single-line field for a web address.

## Signature / Usage

```json
{
    "type": "url_text_input",
    "action_id": "website_input",
    "placeholder": {
        "type": "plain_text",
        "text": "https://example.com"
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
| `type` | `string` | Yes | — | Always `url_text_input` |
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
- [Email input](./email-input-element.md)
