---
source: https://docs.slack.dev/reference/methods/users.discoverableContacts.lookup
---

# users.discoverableContacts.lookup

Checks whether an email address belongs to a user who is discoverable on Slack.

## Signature / Usage

```http
POST https://slack.com/api/users.discoverableContacts.lookup
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api users.discoverableContacts.lookup` |
| JavaScript (Bolt) | `app.client.users.discoverableContacts.lookup` |
| Python (Bolt) | `app.client.users_discoverableContacts_lookup` |
| Java (Bolt) | `app.client().usersDiscoverableContactsLookup` |

Example success response:

```json
{
  "ok": true,
  "is_discoverable": true
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `conversations.connect:manage`, `team:read` |
| User token scopes | — |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `email` | string | yes | — | Email address to check, at most 100 characters. Example: `scott.slacksalot@example.com`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `invalid_arguments` | Arguments are invalid, which includes exceeding the character count. |
| `not_allowed` | This user is not permitted to call the API. |
| `not_an_enterprise` | The token is not associated with any enterprise. |
| `ratelimited` | Too many attempts were made. |
| `restricted_action` | The user is restricted from calling the API. |

## Notes

- Limited to workspaces on an Enterprise plan; the Developer Program offers a free fully featured sandbox.
- Only discoverability is reported; no other user data is returned. Use `users.lookupByEmail` when you need the user object.
- Users and organizations can each opt out of Slack Connect discoverability.
- Suited to verifying email addresses while limiting exposure of user information.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [users methods](./README.md)
- [Scopes](../../scopes/README.md)
