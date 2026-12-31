---
source: https://docs.slack.dev/reference/methods/views.open
---

# views.open

Opens a modal view for a user.

## Signature / Usage

```http
POST https://slack.com/api/views.open
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api views.open` |
| JavaScript (Bolt) | `app.client.views.open` |
| Python (Bolt) | `app.client.views_open` |
| Java (Bolt) | `app.client().viewsOpen` |

Example success response:

```json
{
  "ok": true,
  "view": {
    "id": "VMHU10V25",
    "team_id": "T8N4K1JN",
    "type": "modal",
    "title": {
      "type": "plain_text",
      "text": "Quite a plain modal"
    },
    "submit": {
      "type": "plain_text",
      "text": "Create"
    },
    "blocks": [
      {
        "type": "input",
        "block_id": "a_block_id",
        "label": {
          "type": "plain_text",
          "text": "A simple label",
          "emoji": true
        },
        "optional": false,
        "element": {
          "type": "plain_text_input",
          "action_id": "an_action_id"
        }
      }
    ],
    "private_metadata": "Shh it is a secret",
    "callback_id": "identify_your_modals",
    "external_id": "",
    "state": {
      "values": {}
    },
    "hash": "156772938.1827394",
    "clear_on_close": false,
    "notify_on_close": false,
    "root_view_id": "VMHU10V25",
    "app_id": "AA4928AQ",
    "bot_id": "BA13894H"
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
| `view_too_large` | The view exceeds 250kb. |

## Notes

- The usage text opens a modal by exchanging a `trigger_id` from another interaction, such as an interactive component. The arguments also include `interactivity_pointer`, which can be exchanged to post to the user; both are marked optional.
- An optional `external_id` in the `view` object lets you use your own identifier; it must be unique across a team's views and at most 255 characters.
- Calling it on an already opened view returns `200`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [views methods](./README.md)
- [Scopes](../../scopes/README.md)
