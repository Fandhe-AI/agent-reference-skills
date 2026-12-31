---
source: https://docs.slack.dev/reference/block-kit/composition-objects/option-object
---

# Option object

One selectable item in a select, multi-select, checkbox, radio button or overflow element.

## Signature / Usage

```json
                    {
                        "text": {
                            "type": "mrkdwn",
                            "text": "*Roadmap review*"
                        },
                        "value": "roadmap",
                        "description": {
                            "type": "mrkdwn",
                            "text": "Led by _Leslie Knope_, 10:00 AM"
                        }
                    },
```

Overflow menu option that opens a URL:

```json
                    {
                        "text": {
                            "type": "plain_text",
                            "text": "Open in browser"
                        },
                        "value": "open",
                        "url": "https://example.com/roadmap"
                    }
```

## Options / Props

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `text` | object | Yes | [Text object](./text-object.md), max 75. `plain_text` only in overflow, select and multi-select; `mrkdwn` allowed in radio buttons and checkboxes |
| `value` | string | Yes | Unique value sent to the app; max 150 |
| `description` | object | No | Line under `text`; `plain_text`, or `mrkdwn` in checkboxes and radio buttons; max 75 |
| `url` | string | No | Overflow menus only; opens in the browser; max 3000 |

## Notes

- With `url`, the app still gets an [interaction payload](https://docs.slack.dev/interactivity/handling-user-interaction#payloads) and must [acknowledge it](https://docs.slack.dev/interactivity/handling-user-interaction#acknowledgment_response).

## Related

- [Option group object](./option-group-object.md)
- [Overflow menu element](https://docs.slack.dev/reference/block-kit/block-elements/overflow-menu-element)
