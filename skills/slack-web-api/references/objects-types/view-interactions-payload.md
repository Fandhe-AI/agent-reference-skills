---
source: https://docs.slack.dev/reference/interaction-payloads/view-interactions-payload
---

# View interaction payloads

`view_submission` and `view_closed` report what users do with modals, delivered to the app's Request URL.

## Signature / Usage

`view_submission` (trimmed):

```json
{
    "type": "view_submission",
    "team": {
        "id": "T1234567",
        "domain": "example-domain"
    },
    "user": {
        "id": "U1234567",
        "username": "example-user"
    },
    "view": {
        "id": "VNHU13V36",
        "type": "modal",
        "private_metadata": "shhh-its-secret",
        "callback_id": "modal-with-inputs",
        "state": {
            "values": {
                "multiline": {
                    "mlvalue": {
                        "type": "plain_text_input",
                        "value": "This is my example inputted value"
                    }
                },
                "target_channel": {
                    "target_select": {
                        "type": "conversations_select",
                        "selected_conversation": "C123B12DE"
                    }
                }
            }
        }
    }
}
```

`view_closed`:

```json
{
    "type": "view_closed",
    "team": {
        "id": "TXXXXXX",
        "domain": "coverbands"
    },
    "user": {
        "id": "UXXXXXX",
        "name": "dreamweaver"
    },
    "view": {
        "id": "VXXXXXX",
        "type": "modal",
        "title": {
            "type": "plain_text",
            "text": "Modal Title"
        },
        "blocks": []
    },
    "api_app_id": "AXXXXXX",
    "is_cleared": false
}
```

## Options / Props

### view_submission

| Property | Sent to | Required | Description |
| --- | --- | --- | --- |
| `type` | Both | Required | `view_submission` |
| `team` | Both | Required | Submitting workspace; null for org installs |
| `user` | Both | Required | Acting user |
| `view` | Both | Required | Submitted view |
| `enterprise` | Both | Required | Org, for org installs or workspace installs on an org |
| `api_app_id` | Both | Required | App ID |
| `function_data` | Functions | Required | Function execution that generated the view |
| `interactivity` | Functions | Required | Interactivity object from the submission |
| `bot_access_token` | Functions | Required | Just-in-time workflow token |
| `view.state.values` | Both | Optional | Keyed by `block_id`, then `action_id`; leaf holds `type` and submitted `value` |
| `hash` | Both | Optional | Pass to `views.update` / `views.publish` so only the latest view is updated |
| `response_urls` | Non-Functions | Optional | Objects with `response_url`, `block_id`, `action_id`, `channel_id` |

### view_closed

| Field | Description |
| --- | --- |
| `type` | `view_closed` |
| `team` | Workspace |
| `user` | User who dismissed the modal |
| `view` | Dismissed view with its full state, excluding input blocks |
| `is_cleared` | Whether the whole view stack was cleared |

## Notes

- "Sent to" refers to functions (Deno Slack SDK apps) versus other apps.
- `view_closed` is sent only if the modal was created with `notify_on_close` set to `true`.
- `response_urls` exists only when the view has block elements configured to produce a response URL (`response_url_enabled`), and it is deprecated for Deno Slack SDK apps.

## Related

- [Interaction payloads overview](./interaction-payloads.md)
- [Modals](https://docs.slack.dev/surfaces/modals#interactions)
- [Modal view fields](https://docs.slack.dev/reference/views/modal-views#modal-fields)
