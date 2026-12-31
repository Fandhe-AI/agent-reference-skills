---
source: https://docs.slack.dev/reference/block-kit/block-elements/tag-element
---

# Tag element

`tag` renders a short label as a colored pill, for things like status or category.

## Signature / Usage

```json
{
    "type": "rich_text_section",
    "elements": [
        {
            "type": "text",
            "text": "Billing page redesign "
        },
        {
            "type": "tag",
            "text": "Shipped",
            "color": "green"
        }
    ]
}
```

## Options / Props

### Compatibility

| Item | Value |
| --- | --- |
| Available in surfaces | Modals, Messages, Home tabs |
| Works with blocks | Rich text |

### Fields

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Required | Always `tag`. |
| `text` | string | Required | Label shown in the pill. |
| `color` | string | Optional | `gray`, `brown`, `purple`, `indigo`, `blue`, `green`, `yellow`, `orange`, `red`. |
| `style` | object | Optional | Booleans `bold`, `italic`, `strike`, `highlight`, `client_highlight`, `underline`, `unlink`. |

## Notes

- Place it in a `rich_text_section` or `rich_text_quote`; in a list, inside an item's section.

## Related

- [Rich text section element](./rich-text-section-element.md)
- [Rich text list element](./rich-text-list-element.md)
