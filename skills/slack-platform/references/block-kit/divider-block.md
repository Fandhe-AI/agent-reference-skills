---
source: https://docs.slack.dev/reference/block-kit/blocks/divider-block
---

# Divider block

Horizontal rule between blocks in a message, modal or Home tab.

## Signature / Usage

```json
{
    "blocks": [
        {
            "type": "divider"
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

| Field | Type | Required | Limit | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `divider` |
| `block_id` | `string` | No | Max 255 | Generated when omitted; unique per message and iteration |

## Notes

- Give an updated message a new `block_id`.

## Related

- [Blocks overview](./blocks.md)
