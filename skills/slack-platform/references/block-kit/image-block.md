---
source: https://docs.slack.dev/reference/block-kit/blocks/image-block
---

# Image block

Standalone image with an optional title, taken from a public URL or a Slack-hosted file.

## Signature / Usage

```json
{
    "blocks": [
        {
            "type": "image",
            "title": {
                "type": "plain_text",
                "text": "Please enjoy this photo of a puppy"
            },
            "block_id": "image4",
            "image_url": "https://docs.slack.dev/img/logos/oslo.png",
            "alt_text": "A black and tan puppy against a blue background."
        }
    ]
}
```

Using a file already in Slack instead of `image_url`:

```json
            "slack_file": {
                "id": "F0123456789"
            },
```

## Options / Props

### Compatibility

| Item | Value |
| --- | --- |
| Available in surfaces | Modals, Messages, Home tabs |
| Compatible elements |   |

### Fields

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Yes | Always `image` |
| `alt_text` | string | Yes | Plain-text summary without markup; max 2000 |
| `image_url` | string | If no `slack_file` | Publicly hosted image URL; max 3000 |
| `slack_file` | object | If no `image_url` | [Slack file object](./slack-file-object.md) |
| `title` | object | No | [Text object](./text-object.md) of type `plain_text`; max 2000 |
| `block_id` | string | No | Generated if omitted; max 255. Keep unique per message and message revision |

## Notes

- Supported file types: `png`, `jpg`, `jpeg`, `gif`.

## Related

- [Slack file object](./slack-file-object.md)
- [Image element](https://docs.slack.dev/reference/block-kit/block-elements/image-element)
