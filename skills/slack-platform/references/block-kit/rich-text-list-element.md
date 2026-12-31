---
source: https://docs.slack.dev/reference/block-kit/block-elements/rich-text-list-element
---

# Rich text list element

`rich_text_list` renders a bulleted or numbered list in a rich text block, with one `rich_text_section` per item.

## Signature / Usage

Nesting is done with sibling lists: outer list, deeper list with a larger `indent`, then the outer list resumed with `offset` so numbering continues.

```json
{
    "blocks": [
        {
            "type": "rich_text",
            "elements": [
                {
                    "type": "rich_text_list",
                    "style": "ordered",
                    "elements": [
                        {
                            "type": "rich_text_section",
                            "elements": [
                                {
                                    "type": "text",
                                    "text": "Install the Borant app"
                                }
                            ]
                        },
                        {
                            "type": "rich_text_section",
                            "elements": [
                                {
                                    "type": "text",
                                    "text": "Connect your calendar"
                                }
                            ]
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
                                    "text": "Approve access"
                                }
                            ]
                        }
                    ]
                },
                {
                    "type": "rich_text_list",
                    "style": "ordered",
                    "offset": 2,
                    "elements": [
                        {
                            "type": "rich_text_section",
                            "elements": [
                                {
                                    "type": "text",
                                    "text": "Invite your team in "
                                },
                                {
                                    "type": "channel",
                                    "channel_id": "C0123456789"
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

## Options / Props

### Compatibility

| Item | Value |
| --- | --- |
| Available in surfaces | Modals, Messages, Home tabs |
| Works with blocks | Rich text |

### Fields

| Field | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `type` | string | Required | — | Always `rich_text_list`. |
| `style` | string | Required | — | `bullet` or `ordered`. |
| `elements` | object[] | Required | — | `rich_text_section` objects, one for each item. |
| `indent` | integer | Optional | `0` | Nesting level; marker style differs per level. |
| `offset` | integer | Optional | `0` | Shifts the first number of an `ordered` list (`4` starts at 5). |
| `border` | integer | Optional | — | Side border: `1` on, `0` off. |

## Related

- [Rich text section element](./rich-text-section-element.md)
- [Rich text block](https://docs.slack.dev/reference/block-kit/blocks/rich-text-block)
