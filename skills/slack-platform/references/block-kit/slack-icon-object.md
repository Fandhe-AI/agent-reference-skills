---
source: https://docs.slack.dev/reference/block-kit/composition-objects/slack-icon-object
---

# Slack icon object

Built-in Slack icon for a card block's `slack_icon` or a task card block's `icon`.

## Signature / Usage

```json
            "slack_icon": {
                "type": "icon",
                "name": "rocket"
            },
```

## Options / Props

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Yes | Always `icon` |
| `name` | string | Yes | One of the names below |

### Allowed `name` values

| Names |
| --- |
| `archive`, `book`, `bookmark`, `bot`, `bug`, `calendar`, `call`, `caret-left`, `caret-right` |
| `check`, `clipboard`, `code`, `comment`, `compass`, `copy`, `cube`, `download`, `edit` |
| `email`, `eye-closed`, `eye-open`, `file`, `flag`, `folder`, `gear`, `globe`, `heart` |
| `help`, `image`, `info`, `key`, `lightbulb`, `link`, `map`, `mobile`, `new-window` |
| `pin`, `plus`, `refine`, `refresh`, `rocket`, `save`, `screen`, `share`, `sparkle` |
| `star`, `star-filled`, `tag`, `thumbs-down`, `thumbs-up`, `trash`, `upload`, `user`, `warning` |

## Related

- [Task card block](./task-card-block.md)
- [Card block](./card-block.md)
