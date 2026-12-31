---
source: https://docs.slack.dev/reference/interaction-payloads/block_actions-payload
---

# block_actions payload

Delivered when a user interacts with a Block Kit interactive component.

## Signature / Usage

From a component in a message (verification token and `response_url` omitted):

```json
{
    "type": "block_actions",
    "team": {
        "id": "T9TK3CUKW",
        "domain": "example"
    },
    "user": {
        "id": "UA8RXUSPL",
        "username": "jtorrance",
        "team_id": "T9TK3CUKW"
    },
    "api_app_id": "AABA1ABCD",
    "container": {
        "type": "message_attachment",
        "message_ts": "1548261231.000200",
        "attachment_id": 1,
        "channel_id": "CBR2V3XEX",
        "is_ephemeral": false,
        "is_app_unfurl": false
    },
    "trigger_id": "12321423423.333649436676.d8c1bb837935619ccad0f624c448ffb3",
    "channel": {
        "id": "CBR2V3XEX",
        "name": "review-updates"
    },
    "actions": [
        {
            "action_id": "WaXA",
            "block_id": "=qXel",
            "text": {
                "type": "plain_text",
                "text": "View",
                "emoji": true
            },
            "value": "click_me_123",
            "type": "button",
            "action_ts": "1548426417.840180"
        }
    ]
}
```

In a Home tab the `container` is a view:

```json
    "container": {
        "type": "view",
        "view_id": "V0PKB1ZFV"
    }
```

## Options / Props

### When the payload is sent

| Component | Moment |
| --- | --- |
| `button` | Click |
| `checkboxes` | Tick or untick |
| `datepicker` | Date chosen and picker closes |
| `multi_*_select` | Each item picked |
| `overflow` | Menu item clicked |
| `plain_text_input` | Per `dispatch_action_config` |
| `radio` | Selection changes |
| `*_select` | Item chosen |
| `rich_text_input` | Per `dispatch_action_config` |

### Properties

| Property | Sent to | Required | Description |
| --- | --- | --- | --- |
| `type` | Both | Required | `block_actions` for blocks; `interactive_message` for message attachments |
| `trigger_id` | Both | Required | Short-lived ID for opening modals |
| `user` | Both | Required | Acting user |
| `team` | Both | Required | Install workspace; null for org installs |
| `container` | Both | Required | Where the action happened |
| `api_app_id` | Both | Required | App ID |
| `actions.block_id` | Both | Required | Block holding the component |
| `actions.action_id` | Both | Required | The component itself; `block_id` alone may be ambiguous |
| `actions.value` | Both | Required | Value your app set, or the chosen option |
| `token` | Non-Functions | Required | Deprecated verification token; verify with the signing secret instead |
| `hash` | Both | Required | Pass to `views.update` / `views.publish` so only the latest view is updated |
| `function_data` | Functions | Required | Function execution that generated the block |
| `interactivity` | Functions | Required | Interactivity object from the action |
| `bot_access_token` | Functions | Required | Just-in-time workflow token |
| `enterprise` | Both | Optional | Org, for org installs or workspace installs on an org |
| `channel` | Both | Optional | Channel of the action |
| `message` | Both | Optional | Source message |
| `view` | Both | Optional | Source view |
| `actions` | Both | Optional | Data from the used component(s) |
| `state` | Both | Optional | All stateful elements, not only input blocks |
| `response_url` | Non-Functions | Optional | Short-lived webhook for replying; deprecated for Deno Slack SDK apps |

## Notes

- "Sent to" refers to functions (Deno Slack SDK apps) versus other apps.
- Elements inside input blocks send `block_actions` only when the block has `dispatch_action: true`; their values also arrive in `view_submission`.
- Deselecting the selected option of a static option element returns `null`.
- An untouched form field has its value returned as `None`.

## Related

- [View interaction payloads](./view-interactions-payload.md)
- [Interaction payloads overview](./interaction-payloads.md)
- [Verifying requests from Slack](https://docs.slack.dev/authentication/verifying-requests-from-slack)
