---
source: https://docs.slack.dev/reference/block-kit/blocks/section-block
---

# Section block

Text, two-column fields, or both, with an optional element beside it.

## Signature / Usage

```json
{
    "blocks": [
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": "*Borant Q4 planning* starts Monday. Add your agenda items by Friday."
            },
            "accessory": {
                "type": "button",
                "text": {
                    "type": "plain_text",
                    "text": "Add agenda item"
                },
                "style": "primary",
                "action_id": "add_agenda_item",
                "value": "q4_planning"
            }
        }
    ]
}
```

Fields only:

```json
{
    "blocks": [
        {
            "type": "section",
            "fields": [
                {
                    "type": "mrkdwn",
                    "text": "*Requester*\nSandra Slacksalot"
                },
                {
                    "type": "mrkdwn",
                    "text": "*Status*\nApproved"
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
| Compatible elements | Button, Checkboxes, Date picker, Image, Multi-select menu, Overflow menu, Radio button, Select menu, Time picker, Workflow buttons |

### Fields

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Yes | Always `section` |
| `text` | object | If no `fields` | [Text object](./text-object.md), preferred over `fields`; length 1 to 3000 |
| `block_id` | string | No | Generated if omitted; max 255. Identifies the source in [interaction payloads](https://docs.slack.dev/interactivity/handling-user-interaction#payloads); unique per message and revision |
| `fields` | object[] | If no `text` | Text objects shown compactly in 2 columns; max 10 items, each text up to 2000 |
| `accessory` | object | No | A compatible [block element](https://docs.slack.dev/reference/block-kit/block-elements) |
| `expand` | boolean | No | Always show the full text; otherwise it may collapse behind **See more**. Useful for AI apps posting long messages |

## Notes

- Use only accessory elements that work with `section`; the compatible ones are listed under Compatibility above.

## Related

- [Text object](./text-object.md)
- [Header block](./header-block.md)
