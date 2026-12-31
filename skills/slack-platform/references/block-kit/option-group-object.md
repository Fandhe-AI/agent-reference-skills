---
source: https://docs.slack.dev/reference/block-kit/composition-objects/option-group-object
---

# Option group object

Labeled group of options in a select or multi-select menu.

## Signature / Usage

```json
                "option_groups": [
                    {
                        "label": {
                            "type": "plain_text",
                            "text": "Group 2"
                        },
                        "options": [
                            {
                                "text": {
                                    "type": "plain_text",
                                    "text": "*this is plain_text text*"
                                },
                                "value": "value-3"
                            }
                        ]
                    }
                ]
```

## Options / Props

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `label` | object | Yes | `plain_text` [text object](./text-object.md) heading; max 75 |
| `options` | object[] | Yes | [Option objects](./option-object.md) in this group; max 100 |

## Notes

- Use the menu's `option_groups` field instead of `options`. A menu can hold up to 100 groups.

## Related

- [Option object](./option-object.md)
- [Select menu element](https://docs.slack.dev/reference/block-kit/block-elements/select-menu-element)
