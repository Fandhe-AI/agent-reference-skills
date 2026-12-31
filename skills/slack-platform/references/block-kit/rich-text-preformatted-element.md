---
source: https://docs.slack.dev/reference/block-kit/block-elements/rich-text-preformatted-element
---

# Rich text preformatted element

`rich_text_preformatted` is the code block of rich text: monospace, with whitespace and newlines preserved.

## Signature / Usage

```json
{
    "blocks": [
        {
            "type": "rich_text",
            "elements": [
                {
                    "type": "rich_text_preformatted",
                    "language": "python",
                    "elements": [
                        {
                            "type": "text",
                            "text": "import requests\n\nresponse = requests.get(\"https://example.com/health\")\nprint(response.status_code)"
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
| `type` | string | Required | Always `rich_text_preformatted`. |
| `elements` | object[] | Required | Only `text` or `link` elements. |
| `border` | integer | Optional | Border around the block: `1` on, `0` off. |
| `language` | string | Optional | Syntax highlighting language, e.g. `python`, `javascript`, `json`. |

## Related

- [Inline elements (`text`, `link`)](./rich-text-inline-elements.md)
- [Rich text section element](./rich-text-section-element.md)
- [Rich text block](https://docs.slack.dev/reference/block-kit/blocks/rich-text-block)
