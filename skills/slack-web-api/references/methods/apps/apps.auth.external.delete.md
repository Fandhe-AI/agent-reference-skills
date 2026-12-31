---
source: https://docs.slack.dev/reference/methods/apps.auth.external.delete
---

# apps.auth.external.delete

Deletes external auth tokens on Slack's side only.

## Signature / Usage

```http
POST https://slack.com/api/apps.auth.external.delete
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api apps.auth.external.delete` |
| JavaScript (Bolt) | `app.client.apps.auth.external.delete` |
| Python (Bolt) | `app.client.apps_auth_external_delete` |
| Java (Bolt) | `app.client().appsAuthExternalDelete` |

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 4: 100+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `app_id` | string | no | — | App whose tokens are to be deleted. Example: `A12345`. |
| `provider_key` | string | no | — | Key of the provider whose tokens are to be deleted. |
| `external_token_id` | string | no | — | ID of the specific token to delete. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_not_found` | No app was found for the supplied `app_id`. |
| `invalid_args` | This API received invalid arguments. |
| `invalid_auth` | The calling token lacks permission to delete the token identified by `external_token_id`. |
| `method_not_supported` | This API method is unsupported. |
| `no_tokens_found` | There were no tokens to delete. |
| `providers_not_found` | `provider_key` is invalid. |
| `token_not_found` | The token referenced by the `external_token_id` input does not exist. |
| `unable_to_delete` | Deleting the tokens failed. |

## Notes

- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [apps methods](./README.md)
- [Scopes](../../scopes/README.md)
