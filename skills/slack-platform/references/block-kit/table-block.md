---
source: https://docs.slack.dev/reference/block-kit/blocks/table-block
---

# Table block

Rows and columns in a message, modal, or Home tab; the first row is the header.

## Signature / Usage

```json
{
    "blocks": [
        {
            "type": "table",
            "column_settings": [
                {},
                {
                    "align": "right"
                }
            ],
            "rows": [
                [
                    {
                        "type": "raw_text",
                        "text": "Region"
                    },
                    {
                        "type": "raw_text",
                        "text": "Units sold"
                    }
                ],
                [
                    {
                        "type": "raw_text",
                        "text": "Europe"
                    },
                    {
                        "type": "raw_number",
                        "value": 830,
                        "text": "830"
                    }
                ]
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
| Compatible elements | Rich text input |

### Fields

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Yes | Always `table` |
| `block_id` | string | No | Generated if omitted; max 255. Identifies the source in [interaction payloads](https://docs.slack.dev/interactivity/handling-user-interaction#payloads); unique per message and revision |
| `rows` | object[][] | Yes | Max 100 rows, each up to 20 cells |
| `column_settings` | object[] | No | One entry per column in order, `{}` keeps defaults; max 20 |

### Cell types

| `type` | Content |
| --- | --- |
| `raw_text` | `text`: plain characters |
| `raw_number` | `value`: number, `text`: how to display it |
| `rich_text` | `elements` as in a [rich text block](./rich-text-block.md) |

### Column settings

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `align` | string | `left` | `left`, `center`, `right` |
| `is_wrapped` | boolean | `false` | Wrap cell contents |

## Notes

- All tables in one message share a 10,000 character cap; split large data across messages.
- Columns without an entry use the defaults.
- For sorting, pagination or buttons in cells, use the [data table block](./data-table-block.md).

## Related

- [Rich text block](./rich-text-block.md)
