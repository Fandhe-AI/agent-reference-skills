---
source:
  - https://docs.slack.dev/block-kit
  - https://docs.slack.dev/block-kit/formatting-with-rich-text
  - https://docs.slack.dev/reference/block-kit
  - https://docs.slack.dev/reference/block-kit/blocks
  - https://docs.slack.dev/reference/block-kit/composition-objects
---

# Building with Block Kit

Slack UI is built from blocks (layout), block elements (mostly interactive) and composition objects (text, options and similar), all as JSON.

## Signature / Usage

Each block is an object with a `type`; a surface takes them in a `blocks` array, in visual order:

```json
{
  "blocks": [
    {
      "type": "section",
      "text": {
        "type": "mrkdwn",
        "text": "This is a section block with a button."
      },
      "accessory": {
        "type": "button",
        "text": {
          "type": "plain_text",
          "text": "Click Me",
          "emoji": true
        },
        "value": "click_me_123",
        "action_id": "button-action"
      }
    }
  ]
}
```

Rich text for a heading line plus a list, with a nested list made by a second list with `indent`:

```json
{
    "type": "rich_text",
    "elements": [
        {
            "type": "rich_text_section",
            "elements": [
                {
                    "type": "emoji",
                    "name": "office"
                },
                {
                    "type": "text",
                    "text": " Company business",
                    "style": {
                        "bold": true
                    }
                }
            ]
        },
        {
            "type": "rich_text_list",
            "style": "bullet",
            "elements": [
                {
                    "type": "rich_text_section",
                    "elements": [
                        {
                            "type": "text",
                            "text": "Enroll in "
                        },
                        {
                            "type": "link",
                            "text": "benefits",
                            "url": "https://salesforcebenefits.com"
                        }
                    ]
                }
            ]
        },
        {
            "type": "rich_text_list",
            "style": "ordered",
            "indent": 1,
            "elements": [
                {
                    "type": "rich_text_section",
                    "elements": [
                        {
                            "type": "text",
                            "text": "Time zone"
                        }
                    ]
                }
            ]
        }
    ]
}
```

## Options / Props

| Topic | Rule |
| --- | --- |
| Surfaces | [Messages](https://docs.slack.dev/messaging), [modals](https://docs.slack.dev/surfaces/modals), [Home tabs](https://docs.slack.dev/surfaces/app-home) |
| Block limit | 50 per message; 100 per modal or Home tab |
| Surface support | Some blocks work only on certain surfaces; check each block's page |

### Blocks in this directory

| Block | Purpose |
| --- | --- |
| [Header](./header-block.md) | Larger heading text |
| [Section](./section-block.md) | Text, fields, accessory |
| [Image](./image-block.md) | Image |
| [Input](./input-block.md) | Collect user input |
| [Rich text](./rich-text-block.md) | Structured formatted text |
| [Markdown](./markdown-block.md) | Standard Markdown |
| [Table](./table-block.md) | Rows and columns |
| [Layout](./layout-block.md) | Grid of blocks |
| [Task card](./task-card-block.md) | One agent task |
| [Plan](./plan-block.md) | Set of tasks |
| [Video](./video-block.md) | Embedded player |

Other blocks: [actions](./actions-block.md), [alert](./alert-block.md), [auth provider](./auth-provider-block.md), [card](./card-block.md), [carousel](./carousel-block.md), [container](./container-block.md), [context](./context-block.md), [context actions](./context-actions-block.md), [data table](./data-table-block.md), [data visualization](./data-visualization-block.md), [divider](./divider-block.md), [file](./file-block.md).

### Composition objects

| Object | Purpose |
| --- | --- |
| [Text](./text-object.md) | Text for blocks and elements |
| [Confirmation dialog](./confirmation-dialog-object.md) | Confirm step for interactive elements |
| [Option](./option-object.md) | Selectable item |
| [Option group](./option-group-object.md) | Grouped options |
| [Conversation filter](./conversation-filter-object.md) | Filter conversation menus |
| [Dispatch action configuration](./dispatch-action-configuration-object.md) | When inputs send payloads |
| [Workflow](./workflow-object.md) | Workflow for a button |
| [Trigger](./trigger-object.md) | Link trigger details |
| [Slack file](./slack-file-object.md) | Slack-hosted image |
| [Slack icon](./slack-icon-object.md) | Built-in icon |

## Notes

- Interactive elements send requests that the app must [handle and respond to](https://docs.slack.dev/interactivity/handling-user-interaction).
- Accessibility: screen readers read a message's top-level `text`, not its `blocks`. Either put all needed content in `text`, or omit `text` and let Slack try to build it from supported blocks.
- A `block_id` is generated when you don't set one; set it on blocks you need to reference later.
- Agent UIs: use rich text for generated output, container to group, alert for warnings or errors, carousel for multiple results, data visualization for charts, task card for action items, and [streaming messages](https://docs.slack.dev/reference/methods/chat.startstream) for long-running work. See [agent sessions](https://docs.slack.dev/ai/agent-sessions), [code channels](https://docs.slack.dev/ai/slack-code/code-channel-properties) and [developing agents](https://docs.slack.dev/ai/developing-agents).
- Preview and edit layouts in [Block Kit Builder](https://api.slack.com/tools/block-kit-builder).
- In a `context` block, text elements can be only `mrkdwn` or `plain_text`, not rich text. A header's text is `plain_text` only.
- The rich text guide lists `user_group` among section element types, while the rich text block examples use `usergroup`; this is a likely error in the guide.

## Related

- [Rich text block](./rich-text-block.md)
- [Designing with Block Kit](https://docs.slack.dev/concepts/designing-with-block-kit)
- [Block elements](https://docs.slack.dev/reference/block-kit/block-elements)
- [View objects](https://docs.slack.dev/reference/views)
