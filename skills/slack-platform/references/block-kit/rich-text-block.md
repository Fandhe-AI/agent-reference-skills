---
source: https://docs.slack.dev/reference/block-kit/blocks/rich-text-block
---

# Rich text block

Formatted text built from structured elements (lists, quotes, code, mentions, emoji, dates); preferred over `mrkdwn`.

## Signature / Usage

```json
{
    "blocks": [
        {
            "type": "rich_text",
            "elements": [
                {
                    "type": "rich_text_section",
                    "elements": [
                        {
                            "type": "text",
                            "text": "Launch checklist:"
                        }
                    ]
                },
                {
                    "type": "rich_text_list",
                    "style": "ordered",
                    "indent": 1,
                    "elements": [
                        {
                            "type": "rich_text_section",
                            "elements": [
                                {
                                    "type": "text",
                                    "text": "Check the plan names"
                                }
                            ]
                        }
                    ]
                }
            ]
        }
    ]
}
```

Inline elements inside a `rich_text_section`:

```json
                        {
                            "type": "user",
                            "user_id": "U0123456789"
                        },
                        {
                            "type": "date",
                            "timestamp": 1810314000,
                            "format": "{date_long_pretty}",
                            "fallback": "May 14, 2027"
                        },
                        {
                            "type": "emoji",
                            "name": "sunny",
                            "unicode": "2600-fe0f"
                        },
                        {
                            "type": "channel",
                            "channel_id": "C0123456789"
                        },
                        {
                            "type": "link",
                            "url": "https://example.com/picnic",
                            "text": "signup sheet"
                        },
                        {
                            "type": "broadcast",
                            "range": "here"
                        },
                        {
                            "type": "usergroup",
                            "usergroup_id": "S0123456789"
                        },
                        {
                            "type": "color",
                            "value": "#2eb67d"
                        },
```

## Options / Props

### Compatibility

| Item | Value |
| --- | --- |
| Available in surfaces | Modals, Messages, Home tabs |
| Compatible elements |   |

### Fields

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Yes | Always `rich_text` |
| `elements` | object[] | Yes | Containers: [`rich_text_section`](./rich-text-section-element.md), [`rich_text_list`](./rich-text-list-element.md), [`rich_text_preformatted`](./rich-text-preformatted-element.md), [`rich_text_quote`](./rich-text-quote-element.md) |
| `block_id` | string | No | Generated if omitted; max 255; unique per message or view and revision |

## Notes

- The Slack composer produces this format, so messages typed by people arrive as `rich_text`. It is also the output of [`rich_text_input`](https://docs.slack.dev/reference/block-kit/block-elements/rich-text-input-element).
- Text `style` keys in the examples: `bold`, `italic`, `strike`, `code`, `underline`. List examples also use `offset` and `border`.

## Related

- [Building with Block Kit](./building-with-block-kit.md)
- [Table block](./table-block.md)
