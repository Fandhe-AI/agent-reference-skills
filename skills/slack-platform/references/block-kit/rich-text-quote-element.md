---
source: https://docs.slack.dev/reference/block-kit/block-elements/rich-text-quote-element
---

# Rich text quote element

`rich_text_quote` is a block quote with a side bar, accepting the same inline elements as `rich_text_section`.

## Signature / Usage

```json
{
    "blocks": [
        {
            "type": "rich_text",
            "elements": [
                {
                    "type": "rich_text_quote",
                    "elements": [
                        {
                            "type": "text",
                            "text": "What we need is good examples in our documentation."
                        }
                    ]
                },
                {
                    "type": "rich_text_section",
                    "elements": [
                        {
                            "type": "text",
                            "text": "Yes - I completely agree, Luke!"
                        }
                    ]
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
| Works with blocks | Rich text |

### Fields

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Required | Always `rich_text_quote`. |
| `elements` | object[] | Required | Rich text elements (same set as a [section](./rich-text-section-element.md)). |
| `border` | integer | Optional | Side border: `1` on, `0` off. |

## Notes

- Break lines inside the quote with `\n` in a `text` element.

## Related

- [Rich text section element](./rich-text-section-element.md)
- [Rich text block](https://docs.slack.dev/reference/block-kit/blocks/rich-text-block)
