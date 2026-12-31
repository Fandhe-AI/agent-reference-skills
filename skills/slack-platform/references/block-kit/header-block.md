---
source: https://docs.slack.dev/reference/block-kit/blocks/header-block
---

# Header block

Large bold plain text that opens a new group of content in a message, modal, or Home tab.

## Signature / Usage

```json
{
    "blocks": [
        {
            "type": "header",
            "text": {
                "type": "plain_text",
                "text": "A Heartfelt Header"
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
| Compatible elements | — |

### Fields

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Yes | Always `header` |
| `text` | object | Yes | [Text object](./text-object.md) of type `plain_text`; max 150 |
| `block_id` | string | No | Block identifier, generated if omitted; max 255. Keep unique per message and message revision |
| `level` | integer | No | Heading level: `1`, `2`, `3`, `4` (H1 to H4) |

## Related

- [Section block](./section-block.md)
- [Text object](./text-object.md)
