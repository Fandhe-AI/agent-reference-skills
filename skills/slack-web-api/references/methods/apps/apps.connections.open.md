---
source: https://docs.slack.dev/reference/methods/apps.connections.open
---

# apps.connections.open

Returns a temporary WebSocket URL for receiving events and interactive payloads via Socket Mode.

## Signature / Usage

```http
POST https://slack.com/api/apps.connections.open
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api apps.connections.open` |
| JavaScript (Bolt) | `app.client.apps.connections.open` |
| Python (Bolt) | `app.client.apps_connections_open` |
| Java (Bolt) | `app.client().appsConnectionsOpen` |

Example success response:

```json
{
  "ok": true,
  "url": "wss://wss-somethiing.slack.com/link/?ticket=12348&app_id=5678"
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | — |
| App-level token scopes | `connections:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | App-level token with the scope above, sent in the `Authorization` HTTP header. A POST parameter is rejected. Example: `xxxx-xxxxxxxxx-xxxx`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `forbidden_team` | The authenticated team is barred from this API. |
| `insecure_request` | The method must be called with `POST`. |
| `internal_error` | The service raised an unexpected exception. |
| `invalid_auth` | The app-level token is not valid. |
| `missing_args` | No app-level token was supplied. |

## Notes

- Uses an app-level token, which must be sent in the `Authorization` HTTP header; sending it as a POST parameter errors.
- Socket Mode replaces a public HTTP Request URL.
- Corrected from the official docs: the argument table of the official page also allows a POST parameter for `token`, which its usage text rules out.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [apps methods](./README.md)
- [Scopes](../../scopes/README.md)
