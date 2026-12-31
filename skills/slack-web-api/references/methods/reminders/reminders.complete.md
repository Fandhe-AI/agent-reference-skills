---
source: https://docs.slack.dev/reference/methods/reminders.complete
---

# reminders.complete

Marks a reminder complete.

## Signature / Usage

```http
POST https://slack.com/api/reminders.complete
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api reminders.complete` |
| JavaScript (Bolt) | `app.client.reminders.complete` |
| Python (Bolt) | `app.client.reminders_complete` |
| Java (Bolt) | `app.client().remindersComplete` |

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
| User token scopes | `reminders:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `reminder` | string | yes | — | ID of the reminder to complete. Example: `Rm12345678`. |
| `team_id` | string | no | — | Encoded team ID, required with an org token. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cannot_complete_others` | You can't complete reminders belonging to other members. |
| `cannot_complete_recurring` | Completing a recurring reminder isn't possible. |
| `missing_argument` | There is a missing argument. |
| `not_found` | The reminder was not found. |

## Notes

- Deprecated since March 2023.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [reminders methods](./README.md)
- [Scopes](../../scopes/README.md)
