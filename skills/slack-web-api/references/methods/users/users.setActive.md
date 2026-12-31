---
source: https://docs.slack.dev/reference/methods/users.setActive
---

# users.setActive

Formerly marked the user as active; deprecated and now does nothing.

## Signature / Usage

```http
POST https://slack.com/api/users.setActive
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api users.setActive` |
| JavaScript (Bolt) | `app.client.users.setActive` |
| Python (Bolt) | `app.client.users_setActive` |
| Java (Bolt) | `app.client().usersSetActive` |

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
| Bot token scopes | `users:write` |
| User token scopes | `users:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |

## Notes

- Deprecated since January 2018.
- It once stopped Slack from switching the user to `Away`. To change presence use `users.setPresence`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [users methods](./README.md)
- [Scopes](../../scopes/README.md)
