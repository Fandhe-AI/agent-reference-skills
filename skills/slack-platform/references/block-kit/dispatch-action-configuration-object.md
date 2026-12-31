---
source: https://docs.slack.dev/reference/block-kit/composition-objects/dispatch-action-configuration-object
---

# Dispatch action configuration object

Chooses when a plain-text or rich text input sends a `block_actions` payload.

## Signature / Usage

```json
{
    "blocks": [
        {
            "type": "input",
            "dispatch_action": true,
            "element": {
                "type": "plain_text_input",
                "multiline": true,
                "dispatch_action_config": {
                    "trigger_actions_on": [
                        "on_character_entered"
                    ]
                }
            },
            "label": {
                "type": "plain_text",
                "text": "This is a multiline plain-text input",
                "emoji": true
            }
        }
    ]
}
```

## Options / Props

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `trigger_actions_on` | string[] | No | One or both of `on_enter_pressed`, `on_character_entered` |

### `trigger_actions_on` values

| Value | Payload is sent when |
| --- | --- |
| `on_enter_pressed` | Enter is pressed with the input focused; a hint under the input says so |
| `on_character_entered` | A character is typed or removed |

## Notes

- Put the object in the element's `dispatch_action_config` and set `dispatch_action: true` on the enclosing [input block](./input-block.md).

## Related

- [Plain-text input element](https://docs.slack.dev/reference/block-kit/block-elements/plain-text-input-element)
- [Rich text input element](https://docs.slack.dev/reference/block-kit/block-elements/rich-text-input-element)
- [block_actions payload](https://docs.slack.dev/reference/interaction-payloads/block_actions-payload)
