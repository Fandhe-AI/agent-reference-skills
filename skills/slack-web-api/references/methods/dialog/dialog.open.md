---
source: https://docs.slack.dev/reference/methods/dialog.open
---

# dialog.open

Opens a dialog with a user.

## Signature / Usage

```http
POST https://slack.com/api/dialog.open
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api dialog.open` |
| JavaScript (Bolt) | `app.client.dialog.open` |
| Python (Bolt) | `app.client.dialog_open` |
| Java (Bolt) | `app.client().dialogOpen` |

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
| Rate limit | Tier 4: 100+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `dialog` | string | yes | — | Dialog definition as a JSON-encoded string. |
| `trigger_id` | string | yes | — | Trigger to exchange for posting to the user. Example: `12345.98765.abcd2358fdea`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_missing_action_url` | The token's app has no Action URL set in its interactive components settings. |
| `cannot_create_dialog` | The dialog couldn't be created due to an exceptional failure. |
| `failed_sending_dialog` | An exceptional error prevented sending the dialog. |
| `invalid_trigger` | The `trigger_id` is invalid or this token cannot use it. |
| `missing_dialog` | The `dialog` argument was not supplied. |
| `missing_trigger` | The `trigger_id` argument was not supplied. |
| `trigger_exchanged` | This `trigger_id` was already used in an exchange. |
| `trigger_expired` | The `trigger_id` was used after its 3 second window. |
| `validation_errors` | Validation of the provided `dialog` failed. |

## Notes

- Dialogs are outmoded and being replaced by modals; upgrade to Block Kit modals.
- Requires a `trigger_id` received from another interaction.
- Arguments are primarily URL-encoded, with `dialog` a JSON string inside `application/x-www-form-urlencoded`; posting a JSON body avoids that encoding.
- An invalid form yields `validation_errors`, with readable details in `response_metadata.messages`.
- Errors on specific elements are identified by zero-based index: `0` is the first element, `1` the second.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [dialog methods](./README.md)
- [Scopes](../../scopes/README.md)
