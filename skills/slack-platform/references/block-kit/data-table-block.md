---
source: https://docs.slack.dev/reference/block-kit/blocks/data-table-block
---

# Data table block

Rich table with pagination, sorting, filtering and interactive cells; use it instead of the [table block](https://docs.slack.dev/reference/block-kit/blocks/table-block) when users page through, sort or act on rows.

## Signature / Usage

```json
{
    "blocks": [
        {
            "type": "data_table",
            "caption": "Parks launch tasks",
            "rows": [
                [
                    {
                        "type": "raw_text",
                        "text": "Task"
                    },
                    {
                        "type": "raw_text",
                        "text": "Action"
                    }
                ],
                [
                    {
                        "type": "raw_text",
                        "text": "Publish the release notes"
                    },
                    {
                        "type": "action_cell",
                        "element": {
                            "type": "button",
                            "text": {
                                "type": "plain_text",
                                "text": "Mark done"
                            },
                            "action_id": "mark_done",
                            "value": "task_123"
                        },
                        "fallback": {
                            "type": "raw_text",
                            "text": "Open"
                        }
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
| Available in surfaces | Messages, Home tabs |
| Compatible elements | Button |

### Fields

| Field | Type | Required | Limit / Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `data_table` |
| `rows` | `object[][]` | Yes | 2 to 201 rows, 1 to 20 cells each | Header row first; all rows need equal cell counts |
| `block_id` | `string` | No | — | Generated when omitted |
| `page_size` | `integer` | No | 1 to 100; default `5` | Rows per page |
| `caption` | `string` | Yes | — | Becomes the HTML `caption` element |
| `row_header_column_index` | `integer` | No | Default `0` | 0-based column identifying each row for screen readers |

Cell types (a `rich_text` cell takes the same `elements` as a [rich text block](https://docs.slack.dev/reference/block-kit/blocks/rich-text-block) and is not allowed in the header):

| Cell `type` | Field | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `raw_text` | `type` | string | Yes | Always `raw_text` |
| `raw_text` | `text` | string | Yes | Cell text, at least 1 character |
| `raw_number` | `type` | string | Yes | Always `raw_number` |
| `raw_number` | `value` | number | Yes | Number used for sorting |
| `raw_number` | `text` | string | Yes | Display string (e.g. formatted currency), at least 1 character |
| `action_cell` | `type` | string | Yes | Always `action_cell` |
| `action_cell` | `element` | object | Yes | [Button element](https://docs.slack.dev/reference/block-kit/block-elements/button-element) |
| `action_cell` | `fallback` | object | No | `raw_text` or `raw_number` cell for clients without action cell support |

## Notes

- Up to 20,000 characters across all cells, counting button text; the limit covers every table in one message combined. Split large tables over several messages.
- Columns sort alphabetically, or numerically if every cell in the column is `raw_number`.
- Button clicks send a [`block_actions` payload](https://docs.slack.dev/reference/interaction-payloads/block_actions-payload); encode the row in the button `value`.
- Action cells are exclusive to data tables. Buttons are disabled in copies shared to another conversation.
- Cells can also link out, and the table can open a [Work Object flexpane](https://docs.slack.dev/messaging/work-objects-overview#flexpane).

## Related

- [Data visualization block](./data-visualization-block.md)
