---
source: https://docs.slack.dev/reference/methods/auth.revoke
---

# auth.revoke

Revokes an access token.

## Signature / Usage

```http
GET https://slack.com/api/auth.revoke
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api auth.revoke` |
| JavaScript (Bolt) | `app.client.auth.revoke` |
| Python (Bolt) | `app.client.auth_revoke` |
| Java (Bolt) | `app.client().authRevoke` |

Example success response:

```json
{
  "ok": true,
  "revoked": true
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
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `test` | boolean | no | — | `1` enables testing mode: the token is not actually revoked. Example: `true`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `internal_error` | The system hit an internal error. |
| `not_bearer_token` | The token type is incompatible. |

## Notes

- Use it for unneeded tokens, e.g. logging a user out of a Sign In With Slack app. The boolean `revoked` field reports whether revocation happened.
- Revoking a bot token does not uninstall the app or bot user, but deactivates the bot user and removes it from channels. A new token can be obtained through OAuth again.
- For legacy workspace token apps, consider a bot token; uninstall with `apps.uninstall`. Org-wide apps must be removed by an org admin in the admin console to be fully removed from a workspace or org.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [auth methods](./README.md)
- [Scopes](../../scopes/README.md)
