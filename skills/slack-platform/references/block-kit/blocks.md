---
source:
  - https://docs.slack.dev/reference/block-kit/blocks
  - https://docs.slack.dev/reference/block-kit/blocks/divider-block
---

# Blocks

Blocks are the components you combine to build rich, interactive layouts.

## Signature / Usage

Blocks go in a `blocks` array, in display order:

```json
{
    "blocks": [
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": "*Parks weekly update*\nThree launches shipped this week."
            }
        },
        {
            "type": "divider"
        },
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": "*Next week*\nLeslie Knope leads the planning review on Tuesday."
            }
        }
    ]
}
```

## Options / Props

### Compatibility

| Item | Value |
| --- | --- |
| Available in surfaces | Modals, Messages, Home tabs |

### Fields

| Block | Purpose |
| --- | --- |
| [Actions](./actions-block.md) | Several interactive elements |
| [Alert](./alert-block.md) | Alerts, warnings, information |
| [Auth provider](./auth-provider-block.md) | Provider icon, name and connection state |
| [Card](./card-block.md) | Content as a card |
| [Carousel](./carousel-block.md) | Horizontally scrolling cards |
| [Container](./container-block.md) | Sized wrapper for child blocks |
| [Context](./context-block.md) | Supplementary images and text |
| [Context actions](./context-actions-block.md) | Feedback and icon buttons |
| [Data table](./data-table-block.md) | Paginated, sortable, filterable, interactive table |
| [Data visualization](./data-visualization-block.md) | Pie, bar, area and line charts |
| [Divider](./divider-block.md) | Visual separator |
| [File](./file-block.md) | Remote file information |
| [Header](./header-block.md) | Larger text |
| [Image](./image-block.md) | Image |
| [Input](./input-block.md) | User input through elements |
| [Layout](./layout-block.md) | Grid of rows and side-by-side items |
| [Markdown](./markdown-block.md) | Formatted markdown |
| [Plan](./plan-block.md) | Set of related tasks |
| [Rich text](./rich-text-block.md) | Structured formatted text |
| [Section](./section-block.md) | Text, optionally with elements |
| [Table](./table-block.md) | Tabular data |
| [Task card](./task-card-block.md) | One task representing one action |
| [Video](./video-block.md) | Embedded video player |

## Related

- [Divider block](./divider-block.md)
