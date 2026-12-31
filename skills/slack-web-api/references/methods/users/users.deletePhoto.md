---
source: https://docs.slack.dev/reference/methods/users.deletePhoto
---

# users.deletePhoto

Removes the user's current profile photo.

## Signature / Usage

```http
GET https://slack.com/api/users.deletePhoto
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api users.deletePhoto` |
| JavaScript (Bolt) | `app.client.users.deletePhoto` |
| Python (Bolt) | `app.client.users_deletePhoto` |
| Java (Bolt) | `app.client().usersDeletePhoto` |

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
| User token scopes | `users.profile:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `internal_error` | An unexpected error happened. |

## Notes

- Use `users.setPhoto` to upload a replacement.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [users methods](./README.md)
- [Scopes](../../scopes/README.md)
