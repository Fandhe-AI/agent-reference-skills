---
source: https://docs.slack.dev/reference/methods/dnd.setSnooze
---

# dnd.setSnooze

Turns on snooze (Do Not Disturb) for the current user or changes its duration.

## Signature / Usage

```http
POST https://slack.com/api/dnd.setSnooze
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api dnd.setSnooze` |
| JavaScript (Bolt) | `app.client.dnd.setSnooze` |
| Python (Bolt) | `app.client.dnd_setSnooze` |
| Java (Bolt) | `app.client().dndSetSnooze` |

Example success response:

```json
{
  "ok": true,
  "snooze_enabled": true,
  "snooze_endtime": 1450373897,
  "snooze_remaining": 60,
  "snooze_is_indefinite": false
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `dnd:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `num_minutes` | string | yes | — | Required. How many minutes from now the snooze lasts. Example: `60`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `missing_duration` | `num_minutes` was not provided. |
| `snooze_failed` | Setting the user's Do Not Disturb status failed. |
| `too_long` | `num_minutes` is too large. |

## Notes

- Starts a new snooze session if none is active.
- The response's `snooze_remaining` is in seconds: `num_minutes` of `1` gives `60`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [dnd methods](./README.md)
- [Scopes](../../scopes/README.md)
