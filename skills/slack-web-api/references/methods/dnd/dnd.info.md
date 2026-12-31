---
source: https://docs.slack.dev/reference/methods/dnd.info
---

# dnd.info

Returns a user's current Do Not Disturb settings and status.

## Signature / Usage

```http
GET https://slack.com/api/dnd.info
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api dnd.info` |
| JavaScript (Bolt) | `app.client.dnd.info` |
| Python (Bolt) | `app.client.dnd_info` |
| Java (Bolt) | `app.client().dndInfo` |

Example success response:

```jsonc
    {
        "ok": true,
        "dnd_enabled": true,
        "next_dnd_start_ts": 1450416600,
        "next_dnd_end_ts": 1450452600,
        "snooze_enabled": true,
        "snooze_endtime": 1450416600,
        "snooze_remaining": 1196,
        "snooze_is_indefinite": false // There is no way to set this to true.
    }
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `dnd:read` |
| User token scopes | `dnd:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `user` | string | no | — | User whose status is fetched; defaults to the current user. Example: `U1234`. |
| `team_id` | string | no | — | Encoded ID of the team the `user` belongs to; required with an org token. Without `user`, pass a team that has access to the app. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `user_not_found` | The `user` value is invalid. |
| `user_not_visible` | The user is not visible for this request. |

## Notes

- The official example contains a comment, so it is not strict JSON.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [dnd methods](./README.md)
- [Scopes](../../scopes/README.md)
