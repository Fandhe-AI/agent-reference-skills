---
source: https://docs.slack.dev/reference/block-kit/block-elements/image-element
---

# Image element

Small image placed next to other content, such as a thumbnail or icon.

## Signature / Usage

From a public URL:

```json
{
    "type": "image",
    "image_url": "https://docs.slack.dev/img/logos/oslo.png",
    "alt_text": "Oslo, the office dog"
}
```

From a file uploaded to Slack (`url` or `id`):

```json
{
    "type": "image",
    "slack_file": {
        "id": "F01234567"
    },
    "alt_text": "Slack file object."
}
```

## Options / Props

### Compatibility

| Item | Value |
| --- | --- |
| Available in surfaces | Modals, Messages, Home tabs |
| Works with blocks | Section, Context |

### Fields

| Field | Type | Required | Limit / Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `image` |
| `alt_text` | `string` | Yes | — | Plain-text summary without markup |
| `image_url` | `string` | If no `slack_file` | Max 3000 | Publicly hosted image URL |
| `slack_file` | `object` | If no `image_url` | — | [Slack file object](https://docs.slack.dev/reference/block-kit/composition-objects/slack-file-object) |

## Notes

- Blocks: [section](https://docs.slack.dev/reference/block-kit/blocks/section-block), [context](https://docs.slack.dev/reference/block-kit/blocks/context-block).
- For a large standalone picture, use the [image block](https://docs.slack.dev/reference/block-kit/blocks/image-block).

## Related

- [File input](./file-input-element.md)
