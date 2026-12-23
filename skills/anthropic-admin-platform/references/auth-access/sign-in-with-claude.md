<!-- source: https://platform.claude.com/docs/en/manage-claude/oauth-apps/sign-in-with-claude / last verified: 2026-12-23 -->

# Sign in with Claude (beta)

Add Claude as a sign-in option (OAuth 2.0 authorization code flow with PKCE and an OpenID Connect ID token). Users approve on Claude's page and your app receives a signed ID token with an identifier and, if requested, email and name. Beta service that may not be suitable for production use. Signing in does not let your app use Claude on the user's behalf or bill them.

## Signature / Usage

Step 1: redirect the browser to `https://auth.claude.com/oauth/authorize` with `response_type=code`, `client_id`, `redirect_uri`, `scope` (for example `openid email`), `state`, `nonce`, `code_challenge`, `code_challenge_method=S256`. Create `state`, `nonce` and the PKCE code verifier anew for each sign-in and bind them to the browser session (a `SameSite=Lax` cookie).

Step 2: check the callback (success form below). Stop unless `state` matches the value stored for this browser session and `iss` is exactly `https://identity.anthropic.com/users`; then check for `error`.

```text
https://app.example.com/claude/callback?code=AUTH_CODE&iss=https%3A%2F%2Fidentity.anthropic.com%2Fusers&state=RANDOM_STATE
```

Step 3: exchange the code (single-use, expires after 5 minutes) from your back end, only after the checks above:

```bash
# Send this only after you check the callback's state, iss, and error
curl https://auth.claude.com/v1/oauth/token \
  -H "content-type: application/json" \
  -d @- <<'JSON'
{
  "grant_type": "authorization_code",
  "code": "AUTH_CODE",
  "code_verifier": "ORIGINAL_CODE_VERIFIER",
  "redirect_uri": "https://app.example.com/claude/callback",
  "client_id": "clid_01ABcDeFgHiJkLmNoPqRsTuV",
  "client_assertion_type": "urn:ietf:params:oauth:client-assertion-type:jwt-bearer",
  "client_assertion": "YOUR_CLIENT_ASSERTION_JWT"
}
JSON
```

Step 4: verify the ID token with a JWT library (keys from the discovery document's `jwks_uri`; allow only your app's algorithm, ES256 unless switched to RS256). Reject it unless `iss` is `https://identity.anthropic.com/users`, `aud` is your client ID, `exp` is in the future and `nonce` matches.

Step 5: find the account by `sub` (not email). If `sub` is new and an account has the same email, use it only when `email_verified` is `true`; otherwise require the user to log in to that account once. Compare addresses exactly, lowercasing only A-Z; do not link by address upsert.

Optional pushed authorization request (keeps the values out of the browser):

```bash
curl https://auth.claude.com/v1/oauth/par \
  -H "content-type: application/json" \
  -d @- <<'JSON'
{
  "response_type": "code",
  "client_id": "clid_01ABcDeFgHiJkLmNoPqRsTuV",
  "redirect_uri": "https://app.example.com/claude/callback",
  "scope": "openid email",
  "state": "RANDOM_STATE",
  "nonce": "RANDOM_NONCE",
  "code_challenge": "BASE64URL_SHA256_OF_VERIFIER",
  "code_challenge_method": "S256",
  "client_assertion_type": "urn:ietf:params:oauth:client-assertion-type:jwt-bearer",
  "client_assertion": "YOUR_CLIENT_ASSERTION_JWT"
}
JSON
```

## Options / Props

| Item | Value |
|------|-------|
| Discovery document | `https://identity.anthropic.com/users/.well-known/openid-configuration` |
| Token endpoint | `https://auth.claude.com/v1/oauth/token` (no CORS; no SDK or `ant` CLI covers `auth.claude.com`) |
| `openid` | ID token identifying the person |
| `email` / `profile` | Email address / name in the ID token (need `openid`) |
| `offline_access` | Refresh token; turn on **Offline access** in the app's Permissions tab first |
| Access token | Expires after 1 hour; sign-in does not use it |
| ID token | Expires 10 minutes after issue; `sub` is pairwise (different for every app) |
| Claims | `iss`, `sub`, `aud`, `iat`, `exp`, `nbf`, `jti`, `auth_time`, `nonce`, `email`, `email_verified` (`true` or absent), `name`, `amr` |
| Refresh | Each refresh replaces the token; send one at a time; on no response, 429 or 5xx retry with the same token |

## Notes

- App setup: create an OAuth app in a Claude Console organization (first-party Claude API; Admin role). Choose **confidential** (back end; client secret sent as `client_secret` in the body, or `private_key_jwt` client assertion) or **public** (desktop / mobile / CLI without a back end). A browser-only app needs a back end and a confidential client. HTTP Basic authentication is not supported.
- A new app is in testing (only test users, up to 10, can sign in) until it is published and reviewed; publishing needs a proven homepage domain. An app limited to your organization needs no review. Changing name, logo, homepage or some redirect URIs of a live app starts a review; a new homepage hostname limits sign-in to test users.
- `redirect_uri` for desktop / CLI apps can be `localhost`, `127.0.0.1` or `[::1]` (register `*` as the port to accept any port). If an app waits for the result, complete the sign-in on that device; never let anyone paste a callback URL or code into the app.
- To let a logged-in user add Claude as a login, start from a CSRF-protected `POST` form and re-check the account before exchanging the code. If you replace an authentication library's token request, the library might skip the Step 2 and Step 4 checks.
- Give every account another way to log in: some Claude Enterprise members cannot approve sign-in requests, and you are not notified when a Claude account is deleted. Under the Linked Identity Terms, keep a privacy policy for sign-in data and delete it within 30 days after the account closes or on request, unless law requires keeping it.
- Refresh ID tokens lack `nonce`, `auth_time`, `email_verified`, `amr`. Revoke with `token` (a sign-in has no `connection_id`).
- Paying for users' Claude usage is a separate feature (Linked billing), not covered here.
- Source: https://platform.claude.com/docs/en/manage-claude/oauth-apps/sign-in-with-claude, https://platform.claude.com/docs/en/manage-claude/oauth-apps/sign-in-with-claude-setup (retrieved 2026-12-23)
- Source: https://platform.claude.com/docs/en/manage-claude/oauth-apps/sign-in-with-claude-flow, https://platform.claude.com/docs/en/manage-claude/oauth-apps/sign-in-with-claude-scopes-tokens-and-claims, https://platform.claude.com/docs/en/manage-claude/oauth-apps/sign-in-with-claude-id-token-signatures (retrieved 2026-12-23)

## Related

- [authentication](./authentication.md)
- [workload-identity-federation](./workload-identity-federation.md)
