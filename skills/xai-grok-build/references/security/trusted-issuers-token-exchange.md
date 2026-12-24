---
source: https://docs.grok.com/build/agents-window/security/trusted-issuers/token-exchange
---

# Trusted issuer token exchange

A trusted issuer gets tokens from one endpoint, `POST /auth/authority/token` on `https://api2.cursor.sh` (the endpoint keeps its `cursor.sh` host). Two grants: JWT bearer (RFC 7523; your backend signs one assertion and gets an access token) and refresh token (the issuer must have refresh tokens on). Requests are form-encoded; responses are JSON and must not be cached.

## Signature / Usage

Assertion header (`typ` must be `authority-subject-assertion+jwt`):

```json
{
  "alg": "ES256",
  "kid": "YOUR_KEY_ID",
  "typ": "authority-subject-assertion+jwt"
}
```

Assertion claims for a CLI sign-in token:

```json
{
  "iss": "YOUR_CLIENT_KEY",
  "sub": "user_PDSPmvukpYgZEDXsoNirw3CFhy",
  "aud": "https://api2.cursor.sh/auth/authority/token",
  "scopes": ["cli:session"],
  "iat": 1767225600,
  "exp": 1767225660,
  "jti": "UNIQUE_ASSERTION_ID",
  "cursor_mint_mode": "member"
}
```

Token request (placeholders, not real credentials):

```bash
curl -X POST https://api2.cursor.sh/auth/authority/token \
  -d grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer \
  -d client_id=authority_client_EXAMPLE \
  -d assertion=SIGNED_ASSERTION_JWT \
  -d expires_in=900
```

Token response:

```json
{
  "access_token": "ACCESS_TOKEN_REDACTED",
  "token_type": "Bearer",
  "expires_in": 899,
  "scope": "cli:session"
}
```

Use a team or organization scoped token as a Bearer token:

```bash
curl https://api.cursor.com/teams/members \
  -H "Authorization: Bearer ACCESS_TOKEN_REDACTED"
```

Refresh:

```bash
curl -X POST https://api2.cursor.sh/auth/authority/token \
  -d grant_type=refresh_token \
  -d refresh_token=REFRESH_TOKEN_REDACTED
```

Error format:

```json
{
  "error": "invalid_scope",
  "error_description": "DESCRIPTION"
}
```

## Options / Props

### Signing keys

| Algorithm | Key type | Required JWK members |
| --- | --- | --- |
| `RS256` | RSA, 2048 bits or more | `kty`, `alg`, `use`, `n`, `e` |
| `ES256` | EC, curve P-256 | `kty`, `alg`, `use`, `crv`, `x`, `y` |

### Assertion claims

| Claim | Required | Value |
| --- | --- | --- |
| `iss` | Yes | The issuer's client key |
| `sub` | Yes | Who the token acts as, not the client key |
| `aud` | Yes | `https://api2.cursor.sh/auth/authority/token`, as one string, not an array |
| `iat`, `exp` | Yes | Whole seconds; `exp` at most 60 seconds after `iat` |
| `jti` | Yes | Accepted once |
| `scopes` | Yes | Array of one or more scope names, no duplicates, each one of the mode's scopes |
| `cursor_mint_mode` | No | `member`, `team`, or `service_token`; defaults to `member` |

### Subject and mint mode

| `cursor_mint_mode` | Dashboard mode | `sub` |
| --- | --- | --- |
| `member`, or left out | On behalf of a member | The member's `user_...` ID (the `id` from the Admin API Get Team Members endpoint) |
| `team` | Team-level | The numeric ID of a team that is the owner, or belongs to the owning organization, as a string |
| `service_token` | Admin-owned service token | The public ID of a live API key that belongs to a team service account inside the owner |

### Token request fields

| Field | Required | Description |
| --- | --- | --- |
| `grant_type` | Yes | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| `client_id` | Yes | The issuer's client key |
| `assertion` | Yes | The signed assertion JWT (the field is `assertion`, not `client_assertion`) |
| `expires_in` | No | A shorter token lifetime than the mode's maximum, positive whole seconds |

### Token response fields

| Field | Description |
| --- | --- |
| `access_token` | An opaque token (not a JWT) |
| `token_type` | Always `Bearer` |
| `expires_in` | Seconds until expiry; never more than 3,600, the mode's maximum, or the `expires_in` you sent (can be a second lower) |
| `scope` | Space-separated scopes the token carries |
| `refresh_token` | Only on member-mode exchanges when Issue refresh tokens is on |

### Refresh request fields

| Field | Required | Description |
| --- | --- | --- |
| `grant_type` | Yes | `refresh_token` |
| `refresh_token` | Yes | The newest refresh token from this chain |
| `scope` | No | A space-separated subset of the scopes a refresh would return; narrows this one access token only |

### Errors

| Status | `error` | Cause |
| --- | --- | --- |
| `400` | `invalid_request` | `client_id` or `assertion` missing; `expires_in` not a positive whole number; a `subject_token` field sent; on refresh, `refresh_token` missing |
| `400` | `unsupported_grant_type` | `grant_type` isn't one of the two grants |
| `400` | `invalid_grant` | Bad signature, missing or wrong claim, lifetime too long or expired, reused `jti`, or `sub` not naming a user, team, or key inside the owner; empty or excessive `scopes` in team-level and service token modes; on refresh, an invalid, expired, or already-used refresh token or an issuer that no longer allows refresh |
| `400` | `invalid_scope` | `scopes` includes a scope the mode can't carry or that is never available (such as `agent:*`); an issuer not owned by a team asking for `cli:session`; empty or unselected scopes in member mode; on refresh, `scope` asking for more than was granted |
| `401` | `invalid_client` | Unknown client key, disabled or revoked issuer, or no registered key (`WWW-Authenticate: Bearer`) |
| `403` | `mint_mode_not_enabled` | The mint mode isn't allowed on the issuer |
| `403` | `access_denied` | A team the member belongs to doesn't allow minting on behalf of its members |
| `403` | `team_ip_allowlist_violation` | The request came from an address not on a required IP allowlist |
| `403` | `tenant_restriction_violation` | Your network's tenancy restriction doesn't allow the member's account |
| `429` | | Too many requests from one address, for one issuer, or for one subject |
| `503` | `temporarily_unavailable` or `team_ip_allowlist_unavailable` | A check couldn't complete; retry with backoff |

## Notes

- Register a public key before the first exchange. Set `use` to `sig` and `alg` to the algorithm; leave out `kid` (Grok Build assigns a key ID shown in the issuer's key list; put it in the JWT `kid` header). Register the public key only; a JWK with private members or extra members is refused.
- Assertion rules: the header can contain only `alg`, `kid`, and `typ`; the JWT is at most 8 KiB; 30 seconds of clock skew is allowed; a `jti` can't be reused, so sign a fresh assertion for every exchange; keep server clocks in sync.
- In member mode pass the `user_...` ID as received; on a team's issuer the user must be a member of that team or an admin of its organization, on an organization's issuer a member of that organization. Only a team's issuer can mint `cli:session`. A token from another trusted issuer exchange can't be the source of a `service_token` exchange.
- Refresh: no client proof (the refresh token alone is the credential); without `scope` a refresh returns every scope member mode allows; each refresh token works once (store the new one first); each member-mode exchange starts its own chain; a client with no response may resend the same token within 60 seconds, after which presenting a replaced token revokes the member's grant; each new refresh token lasts the issuer's maximum (30 days at most) and never past the grant; every refresh rechecks issuer, refresh setting, membership, tenancy restrictions, and IP allowlists.
- Use a `cli:session` token as the API key of the CLI or SDK.
- Branch on `error`, not `error_description`. `invalid_grant` and `invalid_client` return the same description for every assertion cause.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/security/trusted-issuers/token-exchange (retrieved 2026-12-24)

## Related

- [Trusted issuers](./trusted-issuers.md)
- [CLI sign-in](./trusted-issuers-cli.md)
- [OAuth applications](./oauth-applications.md)
- [Network controls](./network-controls.md)
- [Tenancy restriction](../enterprise/tenancy-restriction.md)
