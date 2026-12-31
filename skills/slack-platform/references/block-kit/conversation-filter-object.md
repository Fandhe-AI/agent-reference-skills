---
source: https://docs.slack.dev/reference/block-kit/composition-objects/conversation-filter-object
---

# Conversation filter object

Limits the conversations listed by a conversations select or multi-select menu.

## Signature / Usage

```json
                "filter": {
                    "include": [
                        "public",
                        "mpim"
                    ],
                    "exclude_bot_users": true
                }
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `include` | string[] | If no other filter field | — | `im`, `mpim`, `private`, `public`; other types are excluded; non-empty |
| `exclude_external_shared_channels` | boolean | If no other filter field | `false` | Drop externally [shared channels](https://docs.slack.dev/apis/slack-connect); does not exclude users from shared channels |
| `exclude_bot_users` | boolean | If no other filter field | `false` | Drop bot users |

## Notes

- At least one of the three fields must be set.
- Known iOS issues: the placeholder becomes "0 selected" when nothing is selected, and multi-select menus show UI inconsistencies during selection.

## Related

- [conversations select](https://docs.slack.dev/reference/block-kit/block-elements/select-menu-element#conversations_select)
- [Multi-select menu element](https://docs.slack.dev/reference/block-kit/block-elements/multi-select-menu-element)
