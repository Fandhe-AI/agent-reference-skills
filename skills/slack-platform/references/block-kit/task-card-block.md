---
source: https://docs.slack.dev/reference/block-kit/blocks/task-card-block
---

# Task card block

Shows one action of an app or agent (search, tool call) with a status icon, details, output and sources.

## Signature / Usage

```json
{
    "blocks": [
        {
            "type": "task_card",
            "task_id": "task_1",
            "title": "Fetching weather data",
            "status": "in_progress",
            "output": {
                "type": "rich_text",
                "elements": [
                    {
                        "type": "rich_text_section",
                        "elements": [
                            {
                                "type": "text",
                                "text": "Found weather data for Chicago from 2 sources"
                            }
                        ]
                    }
                ]
            },
            "sources": [
                {
                    "type": "url",
                    "url": "https://weather.com/",
                    "text": "weather.com"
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
| Available in surfaces | Messages |
| Compatible elements | URL source |

### Fields

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Yes | Always `task_card` |
| `task_id` | string | Yes | Task ID |
| `title` | string | Yes | Plain-text title |
| `status` | string | Yes | `in_progress`, `complete`, `error` |
| `details` | object | No | A single [rich text block](./rich-text-block.md) |
| `output` | object | No | A single rich text block |
| `sources` | object[] | No | [URL source elements](https://docs.slack.dev/reference/block-kit/block-elements/url-source-element) |
| `block_id` | string | No | Generated if omitted; max 255; unique per message and revision |
| `icon` | object | No | [Slack icon object](./slack-icon-object.md) |
| `hide_title` | boolean | No | Hide `title` so `details` is on top; `title` stays required |

## Notes

- To show several tasks together, use a [plan block](./plan-block.md).
- The plan block page's examples also use status `pending`, which this field table does not list.

## Related

- [Plan block](./plan-block.md)
- [Slack icon object](./slack-icon-object.md)
