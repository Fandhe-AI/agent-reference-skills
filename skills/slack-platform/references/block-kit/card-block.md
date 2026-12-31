---
source: https://docs.slack.dev/reference/block-kit/blocks/card-block
---

# Card block

Self-contained card for one item (product, event, record), with optional images, text and up to 3 buttons.

## Signature / Usage

```json
{
    "blocks": [
        {
            "type": "card",
            "slack_icon": {
                "type": "icon",
                "name": "calendar"
            },
            "title": {
                "type": "mrkdwn",
                "text": "*Borant quarterly planning*"
            },
            "subtext": {
                "type": "plain_text",
                "text": "12 people accepted"
            },
            "actions": [
                {
                    "type": "button",
                    "text": {
                        "type": "plain_text",
                        "text": "Accept"
                    },
                    "action_id": "accept_invite",
                    "style": "primary"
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
| Compatible elements | Button |

At least one of `hero_image`, `title`, `body` or `actions` is required.

| Field | Type | Required | Limit | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `card` |
| `block_id` | `string` | No | Max 255 | Generated when omitted; unique per message and iteration |
| `hero_image` | `object` | Conditional | `image_url` 3000, `alt_text` 2000 | Large top [image element](https://docs.slack.dev/reference/block-kit/block-elements/image-element) |
| `icon` | `object` | No | `image_url` 3000, `alt_text` 2000 | Small image element beside title and subtitle |
| `title` | `object` | Conditional | Max 150 | [Text object](https://docs.slack.dev/reference/block-kit/composition-objects/text-object), `plain_text` or `mrkdwn` |
| `subtitle` | `object` | No | Max 150 | Text object, `plain_text` or `mrkdwn` |
| `body` | `object` | Conditional | Max 200 | Main content; text object, `plain_text` or `mrkdwn` |
| `actions` | `object[]` | Conditional | Max 3 items | [Button elements](https://docs.slack.dev/reference/block-kit/block-elements/button-element) at the bottom |
| `slack_icon` | `object` | No | — | [Slack icon object](https://docs.slack.dev/reference/block-kit/composition-objects/slack-icon-object) in the `icon` position |
| `subtext` | `object` | No | Max 200 | Text below the body; `plain_text` or `mrkdwn` |

## Notes

- Use either `icon` or `slack_icon`, never both.
- Buttons align right, with `primary` rightmost. A `danger` button goes to the far left when there are 3 buttons; with 2 it stays in the right group, left of the other.
- Card size is fixed by Slack; no field changes it.
- Give an updated message a new `block_id`.

## Related

- [Carousel block](./carousel-block.md)
