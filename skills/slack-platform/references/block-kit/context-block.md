---
source: https://docs.slack.dev/reference/block-kit/blocks/context-block
---

# Context block

Small muted row of secondary information (author, time, location) made of text and images.

## Signature / Usage

```json
{
    "blocks": [
        {
            "type": "context",
            "elements": [
                {
                    "type": "mrkdwn",
                    "text": "Posted by <https://example.com/users/leslie|Leslie Knope>"
                },
                {
                    "type": "plain_text",
                    "text": "Last updated March 3"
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
| Compatible elements | Image |

### Fields

| Field | Type | Required | Limit | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `context` |
| `elements` | `object[]` | Yes | Max 10 items | [Image elements](https://docs.slack.dev/reference/block-kit/block-elements/image-element) and [text objects](https://docs.slack.dev/reference/block-kit/composition-objects/text-object), shown in array order |
| `block_id` | `string` | No | Max 255 | Generated when omitted; unique per message and iteration |

## Notes

- Give an updated message a new `block_id`.
- The source's first example writes `**Dogpatch**` in an `mrkdwn` object, which looks inconsistent with the single-asterisk bold used in its other examples.

## Related

- [Blocks overview](./blocks.md)
