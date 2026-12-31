---
source: https://docs.slack.dev/reference/methods/apps.event.authorizations.list
---

# apps.event.authorizations.list

Lists the authorizations (app installations) that can see the event identified by an event context.

## Signature / Usage

```http
POST https://slack.com/api/apps.event.authorizations.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api apps.event.authorizations.list` |
| JavaScript (Bolt) | `app.client.apps.event.authorizations.list` |
| Python (Bolt) | `app.client.apps_event_authorizations_list` |
| Java (Bolt) | `app.client().appsEventAuthorizationsList` |

Example success response:

```json
{
  "ok": true,
  "authorizations": [
    {
      "enterprise_id": "string",
      "team_id": "string",
      "user_id": "string",
      "is_bot": "string"
    },
    {
      "enterprise_id": "string2",
      "team_id": "string2",
      "user_id": "string2",
      "is_bot": "string2"
    }
  ]
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | — |
| App-level token scopes | `authorizations:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Special rate limits apply. |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | App-level token with the scope above, sent in the `Authorization` HTTP header. A POST parameter is rejected. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `event_context` | string | yes | — | Event context identifying the event to look up. |
| `cursor` | string | no | — | Pagination cursor; no further description is given. |
| `limit` | integer | no | — | Result limit; no further description is given. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `auth_mismatch` | The authorization token doesn't belong to the app that sent this event. |
| `internal_error` | Finding authorizations for this event failed unexpectedly. |
| `invalid_cursor` | The `cursor` argument is invalid. |
| `invalid_event_context` | No event matches the supplied `event_context`. |

## Notes

- Get `event_context` from event payloads; not every event includes one.
- An authorization is an installation of your app; multiple installs can yield several, and some events are visible only to certain installations.
- Needs an app-level token with `authorizations:read`, sent in the `Authorization` header (a POST parameter errors).
- Default rate limit: 600 requests per minute per app per team, with per-team overrides.
- Corrected from the official docs: the argument table of the official page also allows a POST parameter for `token`, which its usage text rules out.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [apps methods](./README.md)
- [Scopes](../../scopes/README.md)
