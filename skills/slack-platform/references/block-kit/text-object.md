---
source: https://docs.slack.dev/reference/block-kit/composition-objects/text-object
---

# Text object

Text used by blocks and elements, either literal (`plain_text`) or formatted (`mrkdwn`).

## Signature / Usage

```json
{
    "blocks": [
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": "Questions? Ask in #help-it or visit https://example.com/help.",
                "verbatim": true
            }
        }
    ]
}
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `type` | string | Yes | — | `plain_text`, `mrkdwn` |
| `text` | string | Yes | — | Length 1 to 3000; `mrkdwn` accepts the [formatting markup](https://docs.slack.dev/messaging/formatting-message-text) |
| `emoji` | boolean | No | — | `plain_text` only: whether emojis are escaped into colon format |
| `verbatim` | boolean | No | `false` | `mrkdwn` only: see below |

## Notes

- `verbatim: false` auto-links URLs and conversation names and [parses some mentions](https://docs.slack.dev/messaging/formatting-message-text#automatic-parsing). With `true`, markdown and [manual parsing strings](https://docs.slack.dev/messaging/formatting-message-text#advanced) still apply, but plain content is left as is.
- Some fields accept only `plain_text`; check each field. Individual fields may set a shorter maximum length.

## Related

- [Section block](./section-block.md)
- [Header block](./header-block.md)
