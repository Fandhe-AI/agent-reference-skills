---
source: https://docs.slack.dev/reference/block-kit/blocks/data-visualization-block
---

# Data visualization block

Pie, bar, area or line chart rendered from data in the payload.

## Signature / Usage

```json
{
    "blocks": [
        {
            "type": "data_visualization",
            "title": "My Favorite Candy Bars",
            "chart": {
                "type": "pie",
                "segments": [
                    {
                        "label": "Kit Kat",
                        "value": 45
                    },
                    {
                        "label": "Twix",
                        "value": 28
                    }
                ]
            }
        }
    ]
}
```

Series charts (`bar`, `area`, `line`) use `series` plus `axis_config`:

```json
{
    "blocks": [
        {
            "type": "data_visualization",
            "title": "Daily Active Users",
            "chart": {
                "type": "area",
                "series": [
                    {
                        "name": "Pied Piper Free Tier",
                        "data": [
                            {
                                "label": "Mon",
                                "value": 12000
                            },
                            {
                                "label": "Tues",
                                "value": 13500
                            },
                            {
                                "label": "Wed",
                                "value": 15200
                            },
                            {
                                "label": "Thurs",
                                "value": 14800
                            },
                            {
                                "label": "Fri",
                                "value": 16400
                            }
                        ]
                    }
                ],
                "axis_config": {
                    "categories": [
                        "Mon",
                        "Tues",
                        "Wed",
                        "Thurs",
                        "Fri"
                    ],
                    "x_label": "Day",
                    "y_label": "Users"
                }
            }
        }
    ]
}
```

## Options / Props

### Compatibility

| Item | Value |
| --- | --- |
| Available in surfaces | Messages, Home tabs |

### Fields

| Field | Type | Required | Limit | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `data_visualization` |
| `title` | `string` | Yes | Max 50 | Label above the chart |
| `chart` | `object` | Yes | — | Pie, bar, area or line chart object |
| `block_id` | `string` | No | — | Generated when omitted |

Chart objects:

| Chart | Field | Type | Required | Limit | Description |
| --- | --- | --- | --- | --- | --- |
| Pie | `type` | String | Yes | — | `pie` |
| Pie | `segments` | array of segment | Yes | Min 1, max 12 | Labeled slices |
| Bar | `type` | String | Yes | — | `bar` |
| Bar | `series` | array of data series | Yes | Min 1, max 12 | Bar groups; multiple series group by label |
| Bar | `axis_config` | axis config | Yes | — | Categories and axis titles |
| Area | `type` | String | Yes | — | `area` |
| Area | `series` | array of data series | Yes | Min 1, max 12 | Filled areas, layered in array order (first is at the back) |
| Area | `axis_config` | axis config | Yes | — | Categories and axis titles |
| Line | `type` | String | Yes | — | `line` |
| Line | `series` | array of data series | Yes | Min 1, max 12 | One line per series |
| Line | `axis_config` | axis config | Yes | — | Categories and axis titles |

Nested objects:

| Object | Field | Type | Required | Limit | Description |
| --- | --- | --- | --- | --- | --- |
| Segment | `label` | String | Yes | Max 20 | Slice name in legend and hover |
| Segment | `value` | number | Yes | Greater than 0 | Weight; percentage is value over the sum of all values |
| Data series | `name` | String | Yes | Max 20 | Legend name, unique within the chart |
| Data series | `data` | array of data point | Yes | Min 1, max 20 | Ordered points, exactly one per category |
| Data point | `label` | String | Yes | Max 20 | Must match an entry of `axis_config.categories` |
| Data point | `value` | number | Yes | — | Y value; negatives allowed |
| Axis config | `categories` | array of strings | Yes | 20 characters each | X-axis labels; array order is left-to-right order |
| Axis config | `x_label` | String | No | Max 50 | Title under the x-axis |
| Axis config | `y_label` | String | No | Max 50 | Title beside the y-axis |

## Notes

- Limits per surface: 2 of these blocks in a message, 6 on an [App Home tab](https://docs.slack.dev/surfaces/app-home).

## Related

- [Data table block](./data-table-block.md)
