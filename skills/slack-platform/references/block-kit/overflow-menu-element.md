---
source: https://docs.slack.dev/reference/block-kit/block-elements/overflow-menu-element
---

# Overflow menu element

Ellipsis button that reveals up to five secondary actions.

## Signature / Usage

```json
{
    "type": "overflow",
    "action_id": "roadmap_menu",
    "options": [
        {
            "text": {
                "type": "plain_text",
                "text": "Edit details"
            },
            "value": "edit"
        },
        {
            "text": {
                "type": "plain_text",
                "text": "Open in browser"
            },
            "value": "open",
            "url": "https://example.com/roadmap/q3"
        }
    ]
}
```

## Options / Props

### Compatibility

| Item | Value |
| --- | --- |
| Available in surfaces | Modals, Messages, Home tabs |
| Works with blocks | Section, Actions |

### Fields

| Field | Type | Required | Limit / Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `overflow` |
| `action_id` | `string` | No | Max 255 | Identifies the selection; unique within the block |
| `options` | `object[]` | Yes | Max 5 items | [Option objects](https://docs.slack.dev/reference/block-kit/composition-objects/option-object); a `url` opens a link |
| `confirm` | `object` | No | — | [Confirmation dialog](https://docs.slack.dev/reference/block-kit/composition-objects/confirmation-dialog-object) after an item is picked |
| `disabled` | `boolean` | No | Default: `false` | Blocks interaction |
| `disabled_reason` | `object` | No | `text` max 150 | `plain_text` tooltip; needs `disabled: true` |

## Notes

- Blocks: [section](https://docs.slack.dev/reference/block-kit/blocks/section-block), [actions](./actions-block.md).
- The button label is fixed to an ellipsis, unlike a select menu, so it suits the end of a button row.

## Related

- [Select menu](./select-menu-element.md)
- [Button](./button-element.md)
