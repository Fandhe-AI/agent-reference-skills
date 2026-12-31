---
source:
  - https://docs.slack.dev/reference/views
  - https://docs.slack.dev/reference/views/modal-views
  - https://docs.slack.dev/reference/views/home-tab-views
---

# View objects

JSON objects for modals (`views.open`, `views.update`, `views.push`) and Home tabs (`views.publish`).

## Signature / Usage

```json
{
    "type": "modal",
    "title": {
        "type": "plain_text",
        "text": "Modal title"
    },
    "blocks": [
        {
            "type": "input",
            "label": {
                "type": "plain_text",
                "text": "Input label"
            },
            "element": {
                "type": "plain_text_input",
                "action_id": "input1",
                "placeholder": {
                    "type": "plain_text",
                    "text": "Type in here"
                },
                "multiline": false
            },
            "optional": false
        }
    ],
    "close": {
        "type": "plain_text",
        "text": "Cancel"
    },
    "submit": {
        "type": "plain_text",
        "text": "Save"
    },
    "private_metadata": "Shhhhhhhh",
    "callback_id": "view_identifier_12"
}
```

## Options / Props

| Field | Type | Modal | Home | Description |
| --- | --- | --- | --- | --- |
| `type` | String | Required | Required | `modal` or `home` |
| `blocks` | Array | Required | Required | Up to 100 blocks |
| `title` | Object | Required | — | `plain_text`, max 24 characters |
| `close` | Object | Optional | — | `plain_text` close button label, max 24 characters |
| `submit` | Object | Optional | — | `plain_text`, max 24 characters; required if an `input` block is present |
| `private_metadata` | String | Optional | Optional | Echoed in `view_submission` and `block_actions`; max 3000 characters |
| `callback_id` | String | Optional | Optional | Identifies the view in interactions; max 255 characters; not for sensitive data |
| `external_id` | String | Optional | Optional | Custom ID, unique per team |
| `clear_on_close` | Boolean | Optional | — | Close button clears the whole stack; default `false` |
| `notify_on_close` | Boolean | Optional | — | Send `view_closed` on close; default `false` |
| `submit_disabled` | Boolean | Optional | — | Disables submit until inputs are completed; for [configuration modals](https://docs.slack.dev/changelog/2023-08-workflow-steps-from-apps-step-back) |

## Notes

- Non-standard characters, including diacritics, come back in unicode form in callback payloads.
- Input values are preserved across `views.update` when `block_id` and `action_id` stay identical.
- The Home tab is for Bolt apps only, not Deno Slack SDK apps.

## Related

- [Modals](./modals.md)
- [App Home](./app-home.md)
