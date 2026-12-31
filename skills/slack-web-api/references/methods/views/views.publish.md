---
source: https://docs.slack.dev/reference/methods/views.publish
---

# views.publish

Publishes a static view to a specific user.

## Signature / Usage

```http
POST https://slack.com/api/views.publish
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api views.publish` |
| JavaScript (Bolt) | `app.client.views.publish` |
| Python (Bolt) | `app.client.views_publish` |
| Java (Bolt) | `app.client().viewsPublish` |

Example success response:

```json
{
  "ok": true,
  "view": {
    "id": "VMHU10V25",
    "team_id": "T8N4K1JN",
    "type": "home",
    "close": null,
    "submit": null,
    "blocks": [
      {
        "type": "section",
        "block_id": "2WGp9",
        "text": {
          "type": "mrkdwn",
          "text": "A simple section with some sample sentence.",
          "verbatim": false
        }
      }
    ],
    "private_metadata": "Shh it is a secret",
    "callback_id": "identify_your_home_tab",
    "state": {
      "values": {}
    },
    "hash": "156772938.1827394",
    "clear_on_close": false,
    "notify_on_close": false,
    "root_view_id": "VMHU10V25",
    "previous_view_id": null,
    "app_id": "AA4928AQ",
    "external_id": "",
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
| `user_id` | string | yes | — | The `id` of the user who receives the published view. Example: `U0BPQUNTA`. |
| `view` | — | yes | — | JSON-encoded string holding the view payload. |
| `hash` | string | no | — | String representing view state, used to guard against race conditions. Example: `156772938.1827394`. |
| `interactivity_pointer` | string | no | — | Interactivity pointer; the docs give no further description. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `duplicate_external_id` | The given `external_id` is already in use. |
| `hash_conflict` | The supplied `hash` differs from the stored value. |
| `missing_profile_id` | Publishing a `profile` type view requires a profile ID. |
| `not_allowed_token_type` | Your app called the method with a token type that is not permitted. |
| `not_enabled` | A `home` view was published while the app's Home tab is disabled. |
| `not_implemented` | The user does not have the profile view experiment enabled. |
| `view_too_large` | The view exceeds 250kb. |

## Notes

- Creates or updates the view shown in the app's Home tab for that user.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [views methods](./README.md)
- [Scopes](../../scopes/README.md)
