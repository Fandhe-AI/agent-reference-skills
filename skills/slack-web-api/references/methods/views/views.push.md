---
source: https://docs.slack.dev/reference/methods/views.push
---

# views.push

Pushes a new view onto an existing modal's view stack.

## Signature / Usage

```http
POST https://slack.com/api/views.push
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api views.push` |
| JavaScript (Bolt) | `app.client.views.push` |
| Python (Bolt) | `app.client.views_push` |
| Java (Bolt) | `app.client().viewsPush` |

Example success response:

```json
{
  "ok": true,
  "view": {
    "id": "VNM522E2U",
    "team_id": "T9M4RL1JM",
    "type": "modal",
    "title": {
      "type": "plain_text",
      "text": "Pushed Modal",
      "emoji": true
    },
    "close": {
      "type": "plain_text",
      "text": "Back",
      "emoji": true
    },
    "submit": {
      "type": "plain_text",
      "text": "Save",
      "emoji": true
    },
    "blocks": [
      {
        "type": "input",
        "block_id": "edit_details",
        "element": {
          "type": "plain_text_input",
          "action_id": "detail_input"
        },
        "label": {
          "type": "plain_text",
          "text": "Edit details"
        }
      }
    ],
    "private_metadata": "",
    "callback_id": "view_4",
    "external_id": "",
    "state": {
      "values": {}
    },
    "hash": "1569362015.55b5e41b",
    "clear_on_close": true,
    "notify_on_close": false,
    "root_view_id": "VNN729E3U",
    "previous_view_id": null,
    "app_id": "AAD3351BQ",
    "bot_id": "BADF7A34H"
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 4: 100+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `view` | — | yes | — | JSON-encoded string holding the view payload. |
| `trigger_id` | — | no | — | Trigger to exchange for posting to the user. Example: `12345.98765.abcd2358fdea`. |
| `interactivity_pointer` | — | no | — | Interactivity pointer exchanged in order to post to the user. Example: `12345.98765.abcd2358fdea`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `duplicate_external_id` | The given `external_id` is already in use. |
| `exchanged_trigger_id` | An earlier call already exchanged this `trigger_id`. |
| `expired_trigger_id` | The `trigger_id` has expired. |
| `invalid_trigger_id` | Bad `trigger_id`; the expected format looks like `132456.7890123.abcdef`. |
| `not_found` | The requested view could not be located. |
| `push_limit_reached` | The view push limit, currently 3, has been reached. |
| `view_too_large` | The view exceeds 250kb. |

## Notes

- The usage text requires a view object and a valid `trigger_id` from an interaction inside the current modal. The arguments also include an optional `interactivity_pointer`.
- The new view sits on top; completing or cancelling it returns the user to the previous one.
- Once a modal is open, only 2 more views can be pushed.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [views methods](./README.md)
- [Scopes](../../scopes/README.md)
