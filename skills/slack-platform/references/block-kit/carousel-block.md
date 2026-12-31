---
source: https://docs.slack.dev/reference/block-kit/blocks/carousel-block
---

# Carousel block

Horizontally scrolling row of 1 to 10 card blocks, for sets of related choices.

## Signature / Usage

```json
{
    "blocks": [
        {
            "type": "carousel",
            "elements": [
                {
                    "type": "card",
                    "block_id": "product-1",
                    "title": {
                        "type": "mrkdwn",
                        "text": "*Starter*"
                    },
                    "body": {
                        "type": "plain_text",
                        "text": "Messaging and file sharing for small teams."
                    },
                    "actions": [
                        {
                            "type": "button",
                            "text": {
                                "type": "plain_text",
                                "text": "Details"
                            },
                            "action_id": "details_1",
                            "value": "product_1"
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

| Field | Type | Required | Limit | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `carousel` |
| `elements` | `object[]` | Yes | Min 1, max 10 items | [Card blocks](./card-block.md) to display |
| `block_id` | `string` | No | Max 255 | Generated when omitted; unique per message and iteration |

## Notes

- Give an updated message a new `block_id`.

## Related

- [Card block](./card-block.md)
