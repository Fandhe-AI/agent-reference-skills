---
source: https://docs.slack.dev/reference/methods/team.externalTeams.disconnect
---

# team.externalTeams.disconnect

Disconnects an external organization from Slack Connect.

## Signature / Usage

```http
POST https://slack.com/api/team.externalTeams.disconnect
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api team.externalTeams.disconnect` |
| JavaScript (Bolt) | `app.client.team.externalTeams.disconnect` |
| Python (Bolt) | `app.client.team_externalTeams_disconnect` |
| Java (Bolt) | `app.client().teamExternalTeamsDisconnect` |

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
| Bot token scopes | `conversations.connect:manage` |
| User token scopes | — |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 1: 1+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `target_team` | — | yes | — | Team ID of the organization to disconnect. Example: `T726G27TT`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `invalid_target_team` | The target team is not valid. |
| `missing_argument` | A required argument was omitted. |
| `restricted_action` | The actor is barred from archiving or disconnecting. |

## Notes

- Enterprise plan only.
- Ends all communication over Slack Connect channels and DMs with that organization; history may remain accessible depending on permissions.
- Runs in the background and can take a while to finish.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [team methods](./README.md)
- [Scopes](../../scopes/README.md)
