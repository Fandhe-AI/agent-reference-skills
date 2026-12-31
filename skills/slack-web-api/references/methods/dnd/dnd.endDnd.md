---
source: https://docs.slack.dev/reference/methods/dnd.endDnd
---

# dnd.endDnd

Immediately ends the current user's Do Not Disturb session.

## Signature / Usage

```http
POST https://slack.com/api/dnd.endDnd
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api dnd.endDnd` |
| JavaScript (Bolt) | `app.client.dnd.endDnd` |
| Python (Bolt) | `app.client.dnd_endDnd` |
| Java (Bolt) | `app.client().dndEndDnd` |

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
| `not_in_dnd` | The authenticated user does not currently have DND on. |

## Notes

- Applies to the user's currently scheduled session.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [dnd methods](./README.md)
- [Scopes](../../scopes/README.md)
