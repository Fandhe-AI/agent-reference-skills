---
source: https://docs.slack.dev/reference/block-kit/block-elements/rich-text-input-element
---

# Rich text input element

WYSIWYG composer like Slack's message box, returning a rich text object.

## Signature / Usage

```json
{
    "type": "rich_text_input",
    "action_id": "answer_input",
    "placeholder": {
        "type": "plain_text",
        "text": "Share what you worked on this week"
    },
    "min_lines": 3
}
```

## Options / Props

### Compatibility

| Item | Value |
| --- | --- |
| Available in surfaces | Modals, Home tabs |
| Works with blocks | Input, Table |

### Fields

| Field | Type | Required | Limit / Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `rich_text_input` |
| `action_id` | `string` | Yes | Max 255 | Identifies the value in `view_submission`; unique within the block |
| `initial_value` | `object` | No | — | Prefill, given as a [rich text block](https://docs.slack.dev/reference/block-kit/blocks/rich-text-block) |
| `dispatch_action_config` | `object` | No | — | [When to emit `block_actions`](https://docs.slack.dev/reference/block-kit/composition-objects/dispatch-action-configuration-object) while typing |
| `focus_on_load` | `boolean` | No | Default: `false` | Auto focus in a view; one element only |
| `placeholder` | `object` | No | `text` max 150 | `plain_text` hint |
| `min_lines` | `integer` | No | 1 to 100 | Initial visible height in lines |
| `max_lines` | `integer` | No | 1 to 100, default `8` | Growth limit before scrolling |
| `disabled` | `boolean` | No | Default: `false` | Blocks interaction |
| `disabled_reason` | `object` | No | `text` max 150 | `plain_text` tooltip; needs `disabled: true` |

## Notes

- Blocks: [input](https://docs.slack.dev/reference/block-kit/blocks/input-block). The source shows it in modals and on a Home tab.
- Unlike most elements, `action_id` is mandatory here.
- Formatting covers bold, italic, strikethrough, links, lists, quotes and code.
- Possible source error: the Home tab example promises an action per typed character but omits `dispatch_action` on the input block, which other input element pages require.

## Related

- [Plain-text input](./plain-text-input-element.md)
