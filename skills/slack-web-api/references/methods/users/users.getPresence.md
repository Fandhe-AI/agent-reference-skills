---
source: https://docs.slack.dev/reference/methods/users.getPresence
---

# users.getPresence

Returns a user's presence information.

## Signature / Usage

```http
GET https://slack.com/api/users.getPresence
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api users.getPresence` |
| JavaScript (Bolt) | `app.client.users.getPresence` |
| Python (Bolt) | `app.client.users_getPresence` |
| Java (Bolt) | `app.client().usersGetPresence` |

Example success response:

```json
{
  "ok": true,
  "presence": "active"
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `users:read` |
| User token scopes | `users:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `user` | string | no | — | User whose presence to fetch; defaults to the authed user. |

## Notes

- For another user only `presence` (`active` or `away`) is returned; for the authed user the response also shows how it was derived.
- `online` means a client is currently connected. `auto_away` means no activity has been detected for 10 minutes; `manual_away` means the user set `away` by hand.
- `connection_count` is the total number of connections.
- `last_activity` is the last activity seen by Slack's servers and is absent when no client is connected.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [users methods](./README.md)
- [Scopes](../../scopes/README.md)
