---
source: https://docs.slack.dev/reference/block-kit/blocks/file-block
---

# File block

Displays a remote file inside a message.

## Signature / Usage

```json
{
    "blocks": [
        {
            "type": "file",
            "external_id": "ABCD1",
            "source": "remote"
        }
    ]
}
```

## Options / Props

### Compatibility

| Item | Value |
| --- | --- |
| Available in surfaces | Messages |
| Compatible elements |   |

### Fields

| Field | Type | Required | Limit | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `file` |
| `external_id` | `string` | Yes | — | ID given when the file was registered with [`files.remote.add`](https://docs.slack.dev/reference/methods/files.remote.add) |
| `source` | `string` | Yes | — | `remote` for remote files |
| `block_id` | `string` | No | Max 255 | Generated when omitted; unique per message and iteration |

## Notes

- You cannot add this block to a surface directly. It appears when an app shares a remote file, and shows up when [retrieving messages](https://docs.slack.dev/messaging/retrieving-messages).
- To attach remote files to messages, see [working with files](https://docs.slack.dev/messaging/working-with-files#remote).
- Give an updated message a new `block_id`.

## Related

- [Blocks overview](./blocks.md)
