---
source: https://docs.grok.com/build/agents-window/security/oauth-applications
---

# OAuth applications

An OAuth application lets software you build act for a Grok Build user with that user's consent. The user approves scopes on a Grok Build consent page and the application receives an access token limited to those scopes. Grok Build uses the OAuth 2.0 authorization code flow with PKCE. Team admins register applications on the OAuth Applications page of the dashboard (https://grok.com/dashboard/oauth-applications).

## Signature / Usage

Send the user's browser to the authorization endpoint (PKCE code verifier of 43 to 128 characters and its S256 challenge):

```text
https://cursor.com/oauth/authorize
  ?response_type=code
  &client_id=YOUR_CLIENT_ID
  &redirect_uri=https%3A%2F%2Fapp.example.com%2Fcallback
  &scope=agent%3A%2A
  &state=RANDOM_STATE
  &code_challenge=YOUR_CODE_CHALLENGE
  &code_challenge_method=S256
```

Exchange the code for tokens from your server (form-encoded):

```bash
curl -X POST https://api2.cursor.sh/oauth/applications/token \
  -u "YOUR_CLIENT_ID:YOUR_CLIENT_SECRET" \
  -d grant_type=authorization_code \
  -d code=AUTHORIZATION_CODE \
  -d code_verifier=YOUR_CODE_VERIFIER \
  --data-urlencode "redirect_uri=https://app.example.com/callback"
```

Response:

```json
{
  "access_token": "ACCESS_TOKEN",
  "token_type": "Bearer",
  "expires_in": 3600,
  "refresh_token": "REFRESH_TOKEN",
  "scope": "agent:*"
}
```

Use the access token as a Bearer token:

```bash
curl https://api.cursor.com/v1/agents \
  -H "Authorization: Bearer ACCESS_TOKEN"
```

Refresh (each refresh returns a new refresh token and retires the old one):

```bash
curl -X POST https://api2.cursor.sh/oauth/applications/token \
  -u "YOUR_CLIENT_ID:YOUR_CLIENT_SECRET" \
  -d grant_type=refresh_token \
  -d refresh_token=REFRESH_TOKEN
```

Introspect and revoke:

```bash
curl -X POST https://api2.cursor.sh/oauth/introspect \
  -u "YOUR_CLIENT_ID:YOUR_CLIENT_SECRET" \
  -d token=ACCESS_TOKEN
```

```bash
curl -X POST https://api2.cursor.sh/oauth/revoke \
  -u "YOUR_CLIENT_ID:YOUR_CLIENT_SECRET" \
  -d token=REFRESH_TOKEN
```

## Options / Props

### Authorization request parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `response_type` | Yes | Must be `code`. |
| `client_id` | Yes | The application's client ID (starts with `oauth_client_`). |
| `redirect_uri` | Yes | Must exactly match a registered redirect URI. |
| `scope` | Yes | Space-separated scopes; each must be one the application is registered for. |
| `state` | Yes | An unguessable value that you check when the user returns. |
| `code_challenge` | Yes | The PKCE challenge derived from your code verifier. |
| `code_challenge_method` | Yes | Must be `S256`. |

### Lifetimes

| Credential | Lifetime |
| --- | --- |
| Authorization code | 5 minutes, single use |
| Access token | 1 hour |
| Refresh token | 90 days without a successful refresh, and never more than 365 days after consent |

### Token endpoint errors

| Status | `error` | Cause |
| --- | --- | --- |
| `400` | `invalid_request` | A required field is missing or malformed. |
| `400` | `unsupported_grant_type` | The grant type isn't `authorization_code` or `refresh_token`. |
| `400` | `invalid_grant` | The code or refresh token is expired, already used, or no longer authorized. |
| `400` | `invalid_scope` | The request names a scope the application or grant doesn't cover. |
| `401` | `invalid_client` | Client authentication failed (`WWW-Authenticate: Basic` header). |
| `429` | | Too many requests; retry with backoff. |
| `503` | `temporarily_unavailable` | Grok Build couldn't complete a check; retry. |

### Scope groups

| Group | Access |
| --- | --- |
| Personal account | Resources owned by the person who authorizes the application |
| Teams | Only the teams the person explicitly selects during authorization |
| Organizations | Only the organizations the person explicitly selects during authorization |

## Notes

- OAuth applications are currently available to select partners; contact your account manager for early access.
- Register: OAuth Applications page, New application; set Name, optional Logo, Redirect URIs, and scopes; copy the Client ID and client secret into a secret manager. Redirect URIs: up to 10, absolute HTTPS (HTTP allowed for `localhost`), no credentials or fragment, exact match.
- A user must hold every requested permission to approve; most API key permissions are available as scopes except Run Cloud Agents, Use Grok Bot, Sign in to the Grok Build CLI and SDK, View model access, and Manage model access.
- Authenticate the client with HTTP Basic or with `client_id` and `client_secret` in the form body, not both. Check `state` on return; a declined consent returns `error=access_denied`. A retired refresh token fails with `invalid_grant`.
- `sub` in the introspection response is the account subject identifier of the approving user; an expired, revoked, or unknown token returns `{"active": false}`. Revocation returns `200` with an empty object.
- Manage: Edit, Rotate secret (the previous secret keeps working for an overlap period), Disable application (revokes granted access and tokens; Enable application restores it, users authorize again), Delete application. The dashboard has no per-user control; Authorized apps in settings doesn't list OAuth applications.
- Use a trusted issuer instead when your backend acts only for members of your own team or organization.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/security/oauth-applications (retrieved 2026-12-07; product naming re-checked against the source 2026-12-10)

## Related

- [Trusted issuers](./trusted-issuers.md)
- [API keys and service tokens](./api-keys.md)
- [Security overview](./overview.md)
