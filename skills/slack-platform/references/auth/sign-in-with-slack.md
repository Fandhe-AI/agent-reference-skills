---
source: https://docs.slack.dev/authentication/sign-in-with-slack
---

# Sign in with Slack

OpenID Connect login built on OAuth 2.0 that lets users sign into your service with their Slack profile.

## Signature / Usage

1. Configure a **Redirect URL** under **OAuth & Permissions**.
2. Redirect the user to `https://slack.com/openid/connect/authorize`:

Adapted (not in the official docs): the `Host` header value is a bare host name, without `https://`.

```
  GET /openid/connect/authorize?
    response_type=code
    &scope=openid%20profile%20email
    &client_id=s6BhdRkqt3
    &state=af0ifjsldkj
    &team=T1234
    &nonce=abcd
    &redirect_uri=https%3A%2F%2Fclient.example.org%2Fcb HTTP/1.1
  Host: slack.com
```

3. Exchange `code` with [`openid.connect.token`](https://docs.slack.dev/reference/methods/openid.connect.token), passing `code`, `client_id`, `client_secret` and `redirect_uri`.
4. Validate the `id_token` JWT with an OIDC library before trusting it: signature (keys at `jwks_uri`), `iss`, `aud` (your `client_id`), `exp`, and `nonce` equal to the one you sent.

```json
{
  "ok": true,
  "access_token": "xoxp-...-...-...-123",
  "token_type": "Bearer",
  "id_token": "123abc...456"
}
```

## Options / Props

| Parameter | Description |
| --- | --- |
| `response_type` | `code` |
| `scope` | `openid` is always required; `email` and `profile` are optional |
| `client_id` | From **Basic Information** |
| `state` | Unique per user; check it when the code returns (forgery protection) |
| `nonce` | Verify against the decoded token |
| `redirect_uri` | Exact match of, or subdirectory of, a configured redirect URL |
| `team` | Workspace to authenticate; if previously authenticated, consent is skipped |

| Discovery field (`https://slack.com/.well-known/openid-configuration`) | Value |
| --- | --- |
| `issuer` | `https://slack.com` |
| `authorization_endpoint` | `https://slack.com/openid/connect/authorize` |
| `token_endpoint` | `https://slack.com/api/openid.connect.token` |
| `userinfo_endpoint` | `https://slack.com/api/openid.connect.userInfo` |
| `jwks_uri` | `https://slack.com/openid/connect/keys` |
| `id_token_signing_alg_values_supported` | `RS256` |
| `token_endpoint_auth_methods_supported` | `client_secret_post`, `client_secret_basic` |

| `id_token` claim | Example |
| --- | --- |
| `sub` | `U123ABC456` |
| `https://slack.com/team_id` | `T0123ABC456` |
| `https://slack.com/user_id` | `U123ABC456` |
| `email`, `email_verified` | `alice@example.com`, `true` |
| `iat`, `exp`, `auth_time` | `1626874655`, `1626874955`, `1626874655` |

## Notes

- Do not mix SIWS user scopes with other scopes in one OAuth flow; run separate flows.
- Use a certified OpenID Connect library for the boilerplate.
- Updated profile and team images come from [`openid.connect.userInfo`](https://docs.slack.dev/reference/methods/openid.connect.userinfo).
- Token rotation works as usual, except you send `grant_type=refresh_token` and `refresh_token` to `openid.connect.token`.
- A button generator is at `https://api.slack.com/sign-in-with-slack-button-generator`.
- Corrected from the official docs: the source example shows `Host: https://slack.com`, but an HTTP `Host` header takes no scheme.

### Migrating from legacy `identity.*`

| Legacy | Current |
| --- | --- |
| `/oauth/v2/authorize` | `/openid/connect/authorize` |
| `oauth.v2.access` | `openid.connect.token` |
| `identity.basic` | `openid` |
| `identity.email` | `email` |
| `identity.avatar`, `identity.team` | `profile` |
| `users.identity` / `users.info` | `openid.connect.userInfo` |

### Button design guidelines

Show it prominently and above the fold, include the Slack logo, label it "Sign in with Slack" (capital S), and match other sign-in buttons in size.

| Size | Text button | Logo | Font (Lato bold) | Icon button | Icon logo |
| --- | --- | --- | --- | --- | --- |
| Max | 296x56px | 24px | 18px | 56x56px | 28px |
| Default | 256x48px | 20px | 16px | 48x48px | 24px |
| Min | 224x44px | 16px | 14px | 36x36px | 18px |

| Property | Value |
| --- | --- |
| Spacing | Center-aligned logo: margin between 12px; border-aligned: margin left 16px |
| Border radius | 4px up to the button height (text and icon buttons) |
| Default theme | Background `#FFFFFF`, text `#000000`, border `#DDDDDD` |
| Dark theme (needs contrast) | Background `#4A154B`, text `#FFFFFF`, no border |

## Related

- [Sign in with Slack links](./sign-in-with-slack-links.md)
- [Token rotation](./token-rotation.md)
- [Installing via OAuth](./oauth-installation.md)
