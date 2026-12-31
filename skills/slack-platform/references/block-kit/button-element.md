---
source: https://docs.slack.dev/reference/block-kit/block-elements/button-element
---

# Button element

Clickable button that triggers an action, opens a link or sends a prompt to Slackbot.

## Signature / Usage

```json
{
    "type": "button",
    "text": {
        "type": "plain_text",
        "text": "Save"
    },
    "style": "primary",
    "value": "click_me_123",
    "action_id": "button"
}
```

Sending a prompt to Slackbot:

```json
{
    "type": "button",
    "text": {
        "type": "plain_text",
        "text": "Summarize with Slackbot"
    },
    "action_id": "summarize_incident",
    "agent_prompt": "Summarize this incident and suggest next steps.",
    "agent_prompt_display": "Summarize this incident"
}
```

## Options / Props

### Compatibility

| Item | Value |
| --- | --- |
| Available in surfaces | Modals, Messages, Home tabs |
| Works with blocks | Section, Actions, Data table |

### Fields

| Field | Type | Required | Limit / Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `button` |
| `text` | `object` | Yes | Max 75 | `plain_text` only; may truncate near 30 characters |
| `action_id` | `string` | No | Max 255 | Identifies the action; unique within the block |
| `url` | `string` | No | Max 3000 | Opened in the user's browser on click |
| `value` | `string` | No | Max 2000 | Returned in the interaction payload |
| `style` | `string` | No | `primary`, `danger` | Green or red; omit for the default look |
| `confirm` | `object` | No | — | [Confirmation dialog](https://docs.slack.dev/reference/block-kit/composition-objects/confirmation-dialog-object) after click |
| `accessibility_label` | `string` | No | Max 75 | Screen readers read it instead of `text` |
| `agent_prompt` | `string` | No | Max 4000 | Prompt sent to Slackbot on click |
| `agent_prompt_display` | `string` | No | Default: `text` | Short form shown instead of `agent_prompt`, which it requires |
| `visible_to_user_ids` | `string[]` | No | Default: all users | Only these users see the button |
| `disabled` | `boolean` | No | Default: `false` | Blocks interaction |
| `disabled_reason` | `object` | No | `text` max 150 | `plain_text` tooltip; needs `disabled: true` |

## Notes

- Blocks: [section](https://docs.slack.dev/reference/block-kit/blocks/section-block), [actions](./actions-block.md), [data table](https://docs.slack.dev/reference/block-kit/blocks/data-table-block).
- A `url` button still sends an interaction payload, which the app must acknowledge.
- Use `primary` for one button per set, and `danger` (destructive actions) even more sparingly.
- `agent_prompt` works for any app and needs Slackbot AI available to the user. Without it, a click only sends the payload.
- Prompt buttons send a normal [`block_actions` payload](https://docs.slack.dev/reference/interaction-payloads/block_actions-payload): set `action_id` and acknowledge within 3 seconds.

## Related

- [Workflow button](./workflow-button-element.md)
- [Icon button](./icon-button-element.md)
- [Overflow menu](./overflow-menu-element.md)
- [Handling user interaction](https://docs.slack.dev/interactivity/handling-user-interaction)
