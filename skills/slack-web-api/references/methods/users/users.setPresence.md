---
source: https://docs.slack.dev/reference/methods/users.setPresence
---

# users.setPresence

Sets the calling user's manual presence.

## Signature / Usage

```http
POST https://slack.com/api/users.setPresence
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api users.setPresence` |
| JavaScript (Bolt) | `app.client.users.setPresence` |
| Python (Bolt) | `app.client.users_setPresence` |
| Java (Bolt) | `app.client().usersSetPresence` |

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
| `presence` | string | yes | — | Either `auto` or `away`. Values: `auto`, `away`. Example: `away`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `invalid_presence` | The `presence` value is not valid. |

## Notes

- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [users methods](./README.md)
- [Scopes](../../scopes/README.md)
