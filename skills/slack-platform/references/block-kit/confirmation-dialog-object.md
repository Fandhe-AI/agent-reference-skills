---
source: https://docs.slack.dev/reference/block-kit/composition-objects/confirmation-dialog-object
---

# Confirmation dialog object

Dialog shown by an element's `confirm` field; the action reaches the app only after the user confirms.

## Signature / Usage

```json
                    "confirm": {
                        "title": {
                            "type": "plain_text",
                            "text": "Delete this file?"
                        },
                        "text": {
                            "type": "mrkdwn",
                            "text": "This permanently deletes *Borant Q4 roadmap* for everyone in the channel. You can't undo this."
                        },
                        "confirm": {
                            "type": "plain_text",
                            "text": "Delete"
                        },
                        "deny": {
                            "type": "plain_text",
                            "text": "Cancel"
                        },
                        "style": "danger"
                    }
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `title` | object | Yes | — | `plain_text` [text object](./text-object.md); max 100 |
| `text` | object | Yes | — | Text object with the explanation; max 300 |
| `confirm` | object | Yes | — | `plain_text` label of the confirm button; max 30 |
| `deny` | object | Yes | — | `plain_text` label of the cancel button; max 30 |
| `style` | string | No | `primary` | `primary`, `danger` (confirm button color) |

## Notes

- `danger`: red background on desktop, red text on mobile. `primary`: green background on desktop, blue text on mobile. Use `danger` for destructive actions.
- Works on elements with a `confirm` field, for example a [button](https://docs.slack.dev/reference/block-kit/block-elements/button-element) or [select menu](https://docs.slack.dev/reference/block-kit/block-elements/select-menu-element) (the dialog appears after an option is picked).

## Related

- [Text object](./text-object.md)
