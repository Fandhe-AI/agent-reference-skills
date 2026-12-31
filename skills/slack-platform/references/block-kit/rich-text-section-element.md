---
source: https://docs.slack.dev/reference/block-kit/block-elements/rich-text-section-element
---

# Rich text section element

`rich_text_section` is the basic container in a rich text block: a sequence of inline elements (text, links, mentions, emoji and so on).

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
                            "type": "emoji",
                            "name": "wave",
                            "unicode": "1f44b"
                        },
                        {
                            "type": "text",
                            "text": " Welcome aboard, "
                        },
                        {
                            "type": "user",
                            "user_id": "U0123456789"
                        },
                        {
                            "type": "text",
                            "text": "."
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

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Required | Always `rich_text_section`. |
| `elements` | object[] | Required | Rich text elements, from the types below. |

| Allowed element types | Page |
| --- | --- |
| `text`, `link`, `emoji`, `color`, `date`, `file`, `canvas`, `canvas_message_unfurl`, `list_record`, `salesforce_data_field` | [Inline elements](./rich-text-inline-elements.md) |
| `attachment_mention`, `broadcast`, `canvas_user_mention`, `channel`, `message_mention`, `team`, `user`, `usergroup`, `work_object_mention`, `workflow_mention` | [Mention elements](./rich-text-mention-elements.md) |
| `citation` | [Citation element](./citation-element.md) |
| `tag` | [Tag element](./tag-element.md) |

## Notes

- Elements flow on one line. For a line break, include `\n` in a `text` element.
- Typical use: one section per paragraph, and one per item of a `rich_text_list`.

## Related

- [Rich text list element](./rich-text-list-element.md)
- [Rich text quote element](./rich-text-quote-element.md)
- [Rich text preformatted element](./rich-text-preformatted-element.md)
- [Rich text block](https://docs.slack.dev/reference/block-kit/blocks/rich-text-block)
