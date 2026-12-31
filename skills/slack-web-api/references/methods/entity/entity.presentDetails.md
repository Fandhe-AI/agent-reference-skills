---
source: https://docs.slack.dev/reference/methods/entity.presentDetails
---

# entity.presentDetails

Sends per-user flexpane metadata to customize a Work Object's flexpane.

## Signature / Usage

```http
POST https://slack.com/api/entity.presentDetails
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api entity.presentDetails` |
| JavaScript (Bolt) | `app.client.entity.presentDetails` |
| Python (Bolt) | `app.client.entity_presentDetails` |
| Java (Bolt) | `app.client().entityPresentDetails` |

Example success response:

```json
{
  "ok": true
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
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Authentication token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `trigger_id` | string | yes | — | Reference to the user action behind the request, possibly a non-work-object Block Kit button click (message or channel Block Kit tab). Success consumes such a trigger, so `views.open` cannot reuse it. After required authentication, a Refresh link sends a new `entity_details_requested` event with a new `trigger_id`. |
| `metadata` | object | no | — | URL-encoded JSON flexpane metadata following a Work Object metadata schema, keyed by entity ID. With a non-work-object button trigger, `external_ref` and `url` identify the entity; if `user_auth_required` or `error` is set, these are the only required fields. |
| `user_auth_required` | boolean | no | `0` | Set `true` (or `1`) when the user must authenticate to view the full flexpane data. |
| `user_auth_url` | string | no | — | Custom URL where users are sent to authenticate, if required. Example: `https://example.com/onboarding?user_id=xxx`. |
| `error` | — | no | — | Error argument; the source gives no description. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `entity_metadata_does_not_match_trigger` | The supplied entity's ID differs from the ID of the entity that was used to initiate the request. |
| `feature_not_enabled` | The API is temporarily gated. |
| `invalid_app_id` | The app ID is badly formatted. |
| `invalid_auth` | The supplied token is invalid. |
| `invalid_metadata` | Slack could not parse or understand `metadata`. |
| `invalid_trigger_id` | The trigger ID is not valid. |
| `missing_interactivity_url` | The app has no interactivity URL configured. |
| `missing_options_load_url` | The app has no options load URL configured. |
| `user_auth_url_missing` | When `user_auth_required` is true, a user auth URL must be given. |

## Notes

- The `error` object takes `status` (`restricted`, `internal_error`, `not_found`, `custom`, `custom_partial_view`, `timeout`, `edit_error`), and optionally `actions` (buttons), `custom_title`, `custom_message` and `message_format` (`markdown`).
- `custom_message` and `custom_title` supply the text for a `custom` status.
- Action buttons require `action_id` and `text`; optional: `accessibility_label`, `processing_state`, `style` (`primary` or `danger`), `url`. `value` is also listed, its requirement marked unclearly.
- `processing_state` requires boolean `enabled` and optionally takes string `interstitial_text`.
- On Enterprise Grid, checking whether the user linked their accounts need not use the event's `team_id`: Slack user IDs are globally unique and the flexpane is not team-scoped.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [entity methods](./README.md)
- [Scopes](../../scopes/README.md)
