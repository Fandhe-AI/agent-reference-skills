---
source: https://docs.slack.dev/reference/methods/apps.uninstall
---

# apps.uninstall

Uninstalls your app from a workspace.

## Signature / Usage

```http
POST https://slack.com/api/apps.uninstall
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api apps.uninstall` |
| JavaScript (Bolt) | `app.client.apps.uninstall` |
| Python (Bolt) | `app.client.apps_uninstall` |
| Java (Bolt) | `app.client().appsUninstall` |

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
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 1: 1+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `client_id` | string | yes | — | Client ID issued when the app was created. Example: `56579136444.26251006572`. |
| `client_secret` | string | yes | — | Client secret issued when the app was created. Example: `f25b5ceaf8a3c2a2c4f52bb4f0b0499e`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `bad_client_secret` | An invalid `client_secret` value was passed. |
| `client_id_token_mismatch` | The client ID and token belong to different apps. |
| `internal_error` | An internal error occurred during uninstall. |
| `invalid_client_id` | The `client_id` supplied is invalid. |
| `no_permission` | A granular bot is not allowed to uninstall. |

## Notes

- Revokes every token of that single installation, whereas `auth.revoke` revokes just one token.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [apps methods](./README.md)
- [Scopes](../../scopes/README.md)
