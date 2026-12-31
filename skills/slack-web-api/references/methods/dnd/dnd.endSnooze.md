---
source: https://docs.slack.dev/reference/methods/dnd.endSnooze
---

# dnd.endSnooze

Immediately ends the current user's snooze mode.

## Signature / Usage

```http
POST https://slack.com/api/dnd.endSnooze
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api dnd.endSnooze` |
| JavaScript (Bolt) | `app.client.dnd.endSnooze` |
| Python (Bolt) | `app.client.dnd_endSnooze` |
| Java (Bolt) | `app.client().dndEndSnooze` |

Example success response:

```json
    {
        "ok": true,
        "dnd_enabled": true,
        "next_dnd_start_ts": 1450418400,
        "next_dnd_end_ts": 1450454400,
        "snooze_enabled": false 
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

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `snooze_end_failed` | Setting the user's Do Not Disturb status ran into a problem (snooze end). |

## Notes

- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [dnd methods](./README.md)
- [Scopes](../../scopes/README.md)
