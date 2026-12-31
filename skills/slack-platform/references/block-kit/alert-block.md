---
source: https://docs.slack.dev/reference/block-kit/blocks/alert-block
---

# Alert block

Short highlighted message, such as a warning or confirmation, for modals and Home tabs.

## Signature / Usage

```json
{
    "blocks": [
        {
            "type": "alert",
            "text": {
                "type": "mrkdwn",
                "text": "Your trial ends in *3 days*."
            },
            "level": "warning"
        }
    ]
}
```

## Options / Props

### Compatibility

| Item | Value |
| --- | --- |
| Available in surfaces | Modals, Home tabs |

### Fields

| Field | Type | Required | Limit / Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `alert` |
| `text` | `object` | Yes | Max 200 characters | [Text object](https://docs.slack.dev/reference/block-kit/composition-objects/text-object), `plain_text` or `mrkdwn` |
| `level` | `string` | No | Default `default`; `default`, `info`, `warning`, `error`, `success` | Severity; controls color and icon |
| `block_id` | `string` | No | — | Generated when omitted |

## Related

- [Blocks overview](./blocks.md)
