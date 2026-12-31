---
source: https://docs.slack.dev/reference/block-kit/blocks/video-block
---

# Video block

Embedded video player for messages, link unfurls, modals and the Home tab; apps need the `links.embed:write` scope.

## Signature / Usage

```json
{
    "blocks": [
        {
            "type": "video",
            "title": {
                "type": "plain_text",
                "text": "Borant product tour"
            },
            "title_url": "https://example.com/videos/product-tour",
            "description": {
                "type": "plain_text",
                "text": "A five-minute walkthrough of the new Borant dashboard."
            },
            "video_url": "https://example.com/embed/product-tour",
            "alt_text": "Borant product tour",
            "thumbnail_url": "https://docs.slack.dev/img/guides/block-kit/block_kit_changelog_preview.png",
            "author_name": "Leslie Knope",
            "provider_name": "Borant Video",
            "provider_icon_url": "https://docs.slack.dev/img/logos/slackbot.png"
        }
    ]
}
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
| `type` | string | Yes | Always `video` |
| `alt_text` | string | Yes | Tooltip, needed for accessibility |
| `author_name` | string | No | Max 49 |
| `block_id` | string | No | Generated if omitted; max 255; unique per message and revision |
| `description` | object | Preferred | `plain_text` [text object](./text-object.md); max 199 |
| `provider_icon_url` | string | No | Provider icon |
| `provider_name` | string | No | Originating app or domain |
| `title` | object | Yes | `plain_text` text object; max 199 |
| `title_url` | string | Preferred | HTTPS, non-embeddable URL of the video |
| `thumbnail_url` | string | Yes | Thumbnail image URL |
| `video_url` | string | Yes | HTTPS embed URL matching one of the app's [unfurl domains](https://docs.slack.dev/messaging/unfurling-links-in-messages#configuring_domains) |

## Notes

- Only apps can post video blocks. `links.embed:write` is required for both user and bot tokens.
- `video_url` must work in an embeddable iFrame, return 2xx (or under 5 redirects ending in 2xx), and not point to a Slack domain.
- `video_url` should be public, unless the app uses [Events API](https://docs.slack.dev/apis/events-api) data to control viewer access, for example with a URL reachable only via Slack.
- Player rules: embeddable video (audio-only allowed); no navigation, scrolling or overlays in the iFrame. Interactions such as likes or comments are allowed as long as they do not completely obscure the video or navigate away from it; they are anonymous because no user data reaches the embed.
- Title, description and provider line come from the block's metadata.

## Related

- [links.embed:write scope](https://docs.slack.dev/reference/scopes/links.embed.write)
