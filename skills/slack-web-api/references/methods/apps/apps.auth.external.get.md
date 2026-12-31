---
source: https://docs.slack.dev/reference/methods/apps.auth.external.get
---

# apps.auth.external.get

Retrieves the access token that corresponds to a token ID.

## Signature / Usage

```http
POST https://slack.com/api/apps.auth.external.get
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api apps.auth.external.get` |
| JavaScript (Bolt) | `app.client.apps.auth.external.get` |
| Python (Bolt) | `app.client.apps_auth_external_get` |
| Java (Bolt) | `app.client().appsAuthExternalGet` |

Example success response:

```json
{
  "ok": true,
  "external_token": "your-external-token"
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `external_token_id` | string | yes | — | ID of the token to retrieve. Example: `Et12345ABCDE`. |
| `force_refresh` | boolean | no | — | Refresh the existing token before returning it, even if it has not expired. Example: `true`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `access_token_exchange_failed` | Exchanging or refreshing the token failed. |
| `method_not_supported` | This API method is unsupported. |
| `no_refresh_token` | No refresh token exists for the given `external_token_id`. |
| `token_not_found` | No token matches the passed `external_token_id`. |

## Notes

- Use after configuring an OAuth2 provider, to get the token for calling the external service.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [apps methods](./README.md)
- [Scopes](../../scopes/README.md)
