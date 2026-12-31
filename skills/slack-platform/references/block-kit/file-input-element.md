---
source: https://docs.slack.dev/reference/block-kit/block-elements/file-input-element
---

# File input element

Lets users upload files from a modal.

## Signature / Usage

```json
{
    "type": "input",
    "block_id": "input_block_id",
    "label": {
        "type": "plain_text",
        "text": "Upload Files"
    },
    "element": {
        "type": "file_input",
        "action_id": "file_input_action_id_1",
        "filetypes": [
            "jpg",
            "png"
        ],
        "max_files": 5
    }
}
```

## Options / Props

### Compatibility

| Item | Value |
| --- | --- |
| Available in surfaces | Modals |
| Works with blocks | Input |

### Fields

| Field | Type | Required | Limit / Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `file_input` |
| `action_id` | `string` | No | Max 255 | Identifies the value in `view_submission`; unique within the block |
| `filetypes` | `string[]` | No | Default: all extensions | Accepted [file extensions](https://docs.slack.dev/reference/objects/file-object) |
| `max_files` | `integer` | No | 1 to 10, default `10` | Upload count limit |
| `disabled` | `boolean` | No | Default: `false` | Blocks interaction |
| `disabled_reason` | `object` | No | `text` max 150 | `plain_text` tooltip; needs `disabled: true` |

## Notes

- Blocks: [input](https://docs.slack.dev/reference/block-kit/blocks/input-block).
- Requires the [`files:read`](https://docs.slack.dev/reference/scopes/files.read) scope.
- Maximum size is 100 MB per file.
- `filetypes` is a convenience check only: validate the file type in your own app.
- To make the upload optional, set `optional: true` on the input block.

## Related

- [Image element](./image-element.md)
