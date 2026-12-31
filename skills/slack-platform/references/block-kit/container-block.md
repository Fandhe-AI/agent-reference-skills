---
source: https://docs.slack.dev/reference/block-kit/blocks/container-block
---

# Container block

Wrapper that groups up to 10 child blocks under one title, with adjustable width and optional collapsing.

## Signature / Usage

```json
{
    "blocks": [
        {
            "type": "container",
            "title": {
                "type": "plain_text",
                "text": "Weekly digest"
            },
            "width": "wide",
            "has_header_divider": true,
            "child_blocks": [
                {
                    "type": "context",
                    "elements": [
                        {
                            "type": "mrkdwn",
                            "text": "Sent every Friday. Reply in the thread to change the schedule."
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
| Available in surfaces | Messages, Home tabs |

### Fields

| Field | Type | Required | Limit / Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `container` |
| `title` | `object` | If no `rich_text_title` | Max 150 | `plain_text` [text object](https://docs.slack.dev/reference/block-kit/composition-objects/text-object) |
| `rich_text_title` | `object` | If no `title` | — | [Rich text block](https://docs.slack.dev/reference/block-kit/blocks/rich-text-block); wins over `title` when both are set |
| `subtitle` | `object` | No | Max 150 | Text object, `plain_text` or `mrkdwn` |
| `child_blocks` | `object[]` | Yes | Max 10 items | Contained blocks (supported types below) |
| `block_id` | `string` | No | Max 255 | Generated when omitted; unique per message and iteration |
| `width` | `string` | No | Default `standard`; `narrow`, `standard`, `wide`, `full` | `full` fills available space; the others are platform-defined widths |
| `icon` | `object` | No | `image_url` 3000, `alt_text` 2000 | [Image element](https://docs.slack.dev/reference/block-kit/block-elements/image-element) beside the title |
| `is_collapsible` | `boolean` | No | Default `false` | Lets users collapse to the title only |
| `default_collapsed` | `boolean` | No | Default `false` | Start collapsed; requires `is_collapsible: true` |
| `has_header_divider` | `boolean` | No | Default `false` | Border under the header; only for non-collapsible containers |

| Supported child block types |
| --- |
| `actions`, `context`, `divider`, `file`, `header`, `image`, `input`, `layout`, `rich_text`, `section`, `table`, `video` |

## Notes

- Layout and container blocks can nest each other, limited to 2 levels: layout > container > rich_text works, while layout > container > layout > rich_text is rejected as invalid.
- Give an updated message a new `block_id`.

## Related

- [Blocks overview](./blocks.md)
- [Layout block](https://docs.slack.dev/reference/block-kit/blocks/layout-block)
