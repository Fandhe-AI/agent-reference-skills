---
source: https://docs.slack.dev/reference/block-kit/composition-objects/slack-file-object
---

# Slack file object

Points an image block or image element at an image already uploaded to Slack.

## Signature / Usage

```json
            "accessory": {
                "type": "image",
                "slack_file": {
                    "id": "F0123456789"
                },
                "alt_text": "Borant logo"
            }
```

By URL:

```json
            "slack_file": {
                "url": "https://files.slack.com/files-pri/T0123456-F0123456/xyz.png"
            },
```

## Options / Props

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `url` | string | If no `id` | The file's `url_private` or `permalink` |
| `id` | string | If no `url` | Slack file ID |

## Notes

- Give exactly one of `url` or `id`; sending both gets the payload rejected.
- The file must be `png`, `jpg`, `jpeg` or `gif`, and the user posting the blocks needs access to it.

## Related

- [Image block](./image-block.md)
- [Image element](https://docs.slack.dev/reference/block-kit/block-elements/image-element)
- [File object](https://docs.slack.dev/reference/objects/file-object)
