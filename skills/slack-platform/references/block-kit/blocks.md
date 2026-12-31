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
| [Header](https://docs.slack.dev/reference/block-kit/blocks/header-block) | Larger text |
| [Image](https://docs.slack.dev/reference/block-kit/blocks/image-block) | Image |
| [Input](https://docs.slack.dev/reference/block-kit/blocks/input-block) | User input through elements |
| [Layout](https://docs.slack.dev/reference/block-kit/blocks/layout-block) | Grid of rows and side-by-side items |
| [Markdown](https://docs.slack.dev/reference/block-kit/blocks/markdown-block) | Formatted markdown |
| [Plan](https://docs.slack.dev/reference/block-kit/blocks/plan-block) | Set of related tasks |
| [Rich text](https://docs.slack.dev/reference/block-kit/blocks/rich-text-block) | Structured formatted text |
| [Section](https://docs.slack.dev/reference/block-kit/blocks/section-block) | Text, optionally with elements |
| [Table](https://docs.slack.dev/reference/block-kit/blocks/table-block) | Tabular data |
| [Task card](https://docs.slack.dev/reference/block-kit/blocks/task-card-block) | One task representing one action |
| [Video](https://docs.slack.dev/reference/block-kit/blocks/video-block) | Embedded video player |

## Related

- [Divider block](./divider-block.md)
