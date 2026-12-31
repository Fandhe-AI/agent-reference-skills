---
source: https://docs.slack.dev/reference/methods/users.identity
---

# users.identity

Returns the identity of a user who signed in with Slack.

## Signature / Usage

```http
GET https://slack.com/api/users.identity
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api users.identity` |
| JavaScript (Bolt) | `app.client.users.identity` |
| Python (Bolt) | `app.client.users_identity` |
| Java (Bolt) | `app.client().usersIdentity` |

Example success response:

```json
{
  "ok": true,
  "user": {
    "name": "Sonny Whether",
    "id": "U0G9QF9C6"
  },
  "team": {
    "id": "T0G9PQBBK"
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `identity.basic` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `email_not_verified` | The user's email is unverified. |
| `internal_error` | An internal error occurred. |
| `invalid_user_id` | The user ID given is invalid. |

## Notes

- Call it with the identity token from Sign in with Slack; traditional apps must use individual user tokens with `identity.basic`.
- Extra scopes add fields: `identity.email` (email, if available), `identity.avatar` (avatar images, sizes may change) and `identity.team` (workspace name).
- Sign in with Slack does not work for users who sign in via Apple, whose emails appear as anonymized relay addresses.
- User IDs are now globally unique; outside an Enterprise organization, one person gets a separate ID in each unrelated workspace.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [users methods](./README.md)
- [Scopes](../../scopes/README.md)
