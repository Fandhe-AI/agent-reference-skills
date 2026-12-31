---
source: https://docs.slack.dev/reference/block-kit/blocks/layout-block
---

# Layout block

Arranges child blocks in a grid: up to 5 rows of 1 to 3 items each.

## Signature / Usage

```json
{
    "blocks": [
        {
            "type": "layout",
            "block_id": "deal_summary_layout",
            "label": "Deal summary for Borant Corp",
            "is_label_visible": true,
            "rows": [
                {
                    "items": [
                        {
                            "block": {
                                "type": "section",
                                "text": {
                                    "type": "mrkdwn",
                                    "text": "*Stage*\nNegotiation"
                                }
                            }
                        },
                        {
                            "block": {
                                "type": "section",
                                "text": {
                                    "type": "mrkdwn",
                                    "text": "*Amount*\n$125,000"
                                }
                            }
                        },
                        {
                            "block": {
                                "type": "section",
                                "text": {
                                    "type": "mrkdwn",
                                    "text": "*Close*\n2026-08-15"
                                }
                            }
                        }
                    ]
                },
                {
                    "items": [
                        {
                            "block": {
                                "type": "section",
                                "text": {
                                    "type": "mrkdwn",
                                    "text": "*Next Steps*\nSchedule sponsor meeting and finalize agreement"
                                }
                            }
                        }
                    ]
                },
                {
                    "items": [
                        {
                            "width": "narrow",
                            "horizontal_alignment": "end",
                            "block": {
                                "type": "actions",
                                "elements": [
                                    {
                                        "type": "button",
                                        "text": {
                                            "type": "plain_text",
                                            "text": "View in Salesforce"
                                        },
                                        "style": "primary"
                                    },
                                    {
                                        "type": "button",
                                        "text": {
                                            "type": "plain_text",
                                            "text": "Update Stage"
                                        },
                                        "style": "danger"
                                    }
                                ]
                            }
                        }
                    ]
                }
            ]
        }
    ]
}
```

(excerpt) `fallback`, a property of the layout block, for clients that cannot render layouts:

```jsonc
"fallback": [
  {
    "type": "section",
    "text": {
      "type": "mrkdwn",
      "text": "*Deal summary for Borant Corp*\nStage: Negotiation · Amount: $125,000 · Close: 2026-10-15"
    }
  }
]
```

## Options / Props

### Compatibility

| Item | Value |
| --- | --- |
| Available in surfaces | Modals, Messages, Home tabs |
| Compatible elements | — |

### Fields

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `type` | string | Yes | — | Always `layout` |
| `label` | string | Yes | — | Describes the block; bold text above the grid only if `is_label_visible`; max 150 |
| `rows` | object[] | Yes | — | Layout rows; min 1, max 5 |
| `is_label_visible` | boolean | No | `false` | Show `label` |
| `grid_lines` | string | No | `none` | `none`, `rows`, `outer` |
| `fallback` | object[] | No | `[]` | Blocks rendered by clients without layout support; always present on output |
| `block_id` | string | No | generated | Max 255; unique per message and revision |

### Layout row

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `items` | array | Yes | 1 to 3 layout items, placed left to right in order. A row has no other properties and no alignment |

### Layout item

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `block` | object | Yes | — | One allowed child block; at most 15 per layout block |
| `width` | string | No | `standard` | `narrow` (weight 1), `standard` (weight 2), `wide` (weight 3) |
| `horizontal_alignment` | string | No | fill | `start`, `center`, `end`; follows text direction |

### `grid_lines` values

| Value | Borders |
| --- | --- |
| `none` | No border or dividers |
| `rows` | Outer border plus a divider between rows |
| `outer` | Outer border only |

## Notes

- Width is a proportional hint based on the other items in the row (narrow beside wide splits 1:3). Items have minimum sizes and wrap in source order when space runs out; on mobile they always stack. There are no vertical dividers.
- Allowed children: `actions`, `alert`, `card`, `carousel`, `container`, `context`, `data_table`, `data_visualization`, `divider`, `file`, `header`, `image`, `input`, `rich_text`, `section`, `table`, `video`.
- A child must also be valid on the surface, otherwise: `Block type is not supported in this container`.
- Layout and container can nest in each other up to 2 levels of recursion: layout > container > rich_text is valid, layout > container > layout > rich_text is not.
- Carousel, data table and data visualization cannot share a row with one another; data visualization needs more than half of the row.
- `markdown` blocks are invalid; use `rich_text` or a `mrkdwn` section.
- The label and all nested child blocks count toward the surface's block and character limits.
- `fallback` accepts only `context`, `divider`, `header`, `image`, `rich_text`, `section`, `table`, `video`; anything else fails with `invalid_block`. Slack builds no fallback from rows: if omitted, older clients show nothing (and no update warning), so supply it for essential content.
- Accessibility: purely visual, no grid or group semantics. Reading and tab order follow source order. A hidden label is not exposed to screen readers, and a visible one is not announced as a heading; add a `header` block if the group needs announcing. Use the table block for tabular data.

## Related

- [Table block](./table-block.md)
- [Container block](./container-block.md)
