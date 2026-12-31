---
source: https://docs.slack.dev/reference/methods/views.update
---

# views.update

Updates an existing view.

## Signature / Usage

```http
POST https://slack.com/api/views.update
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api views.update` |
| JavaScript (Bolt) | `app.client.views.update` |
| Python (Bolt) | `app.client.views_update` |
| Java (Bolt) | `app.client().viewsUpdate` |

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
      "text": "Updated Modal",
      "emoji": true
    },
    "close": {
      "type": "plain_text",
      "text": "Close",
      "emoji": true
    },
    "submit": null,
    "blocks": [
      {
        "type": "section",
        "block_id": "s_block",
        "text": {
          "type": "plain_text",
          "text": "I am but an updated modal",
          "emoji": true
        },
        "accessory": {
          "type": "button",
          "action_id": "button_4",
          "text": {
            "type": "plain_text",
            "text": "Click me"
          }
        }
      }
    ],
    "private_metadata": "",
    "callback_id": "view_2",
    "external_id": "",
    "state": {
      "values": {}
    },
    "hash": "1569262015.55b5e41b",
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
| `view` | — | yes | — | View object, passed as a JSON-encoded string. |
| `view_id` | string | no | — | Unique ID of the view to update. Provide this or `external_id`. Example: `VMM512F2U`. |
| `external_id` | string | no | — | Developer-assigned view identifier, unique across a team's views and up to 255 characters. Provide this or `view_id`. Example: `bmarley_view2`. |
| `hash` | string | no | — | String representing view state, used to guard against race conditions. Example: `156772938.1827394`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `duplicate_external_id` | The given `external_id` is already in use. |
| `hash_conflict` | The supplied `hash` differs from the stored value. |
| `not_found` | No view exists for the given `view_id` or `external_id`. |
| `view_too_large` | The view exceeds 250kb. |

## Notes

- Identify the target with the `view_id` from `views.open` or with `external_id`.
- User input survives an update only when the same `input` blocks and elements come back with unchanged `block_id` and `action_id` values.
- The `hash` argument helps avoid race conditions during updates.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [views methods](./README.md)
- [Scopes](../../scopes/README.md)
