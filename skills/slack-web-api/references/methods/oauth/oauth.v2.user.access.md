---
source: https://docs.slack.dev/reference/methods/oauth.v2.user.access
---

# oauth.v2.user.access

Trades a temporary OAuth verification code for a user access token.

## Signature / Usage

```http
POST https://slack.com/api/oauth.v2.user.access
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api oauth.v2.user.access` |
| JavaScript (Bolt) | `app.client.oauth.v2.user.access` |
| Python (Bolt) | `app.client.oauth_v2_user_access` |
| Java (Bolt) | `app.client().oauthV2UserAccess` |

Example success response:

```json
{
  "ok": true,
  "access_token": "xoxp-your-token...",
  "token_type": "Bearer",
  "scope": "users:read",
  "user_id": "U12345",
  "app_id": "A12345",
  "team": {
    "id": "T012345",
    "name": "Example Workspace"
  },
  "enterprise": null,
  "is_enterprise_install": false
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
| Rate limit | Special rate limits apply. |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `client_id` | string | no | — | Client ID issued at app creation. Prefer HTTP Basic authentication over sending `client_id` and `client_secret` as parameters. Example: `2141029472.691202649728`. |
| `client_secret` | string | no | — | Client secret issued at app creation. Prefer HTTP Basic authentication over sending `client_id` and `client_secret` as parameters. Example: `e1b9e11dfcd19c1982d5de12921e17e8c`. |
| `code` | string | no | — | The `code` value received in the OAuth callback. Example: `4724469134.4644010092847.232b4e6d82c333b475fc30f5f5a341d294feb1a94392c2fd791f7ab7731a443d1a`. |
| `code_verifier` | string | no | — | Original PKCE verifier from which the `code_challenge` was generated. Example: `secret12345`. |
| `redirect_uri` | string | no | — | Must equal the URI submitted originally, if one was sent. Example: `http://example.com`. |
| `grant_type` | string | no | — | OAuth `grant_type` value as defined by the spec. Example: `authorization_code`. |
| `refresh_token` | string | no | — | OAuth `refresh_token` value as defined by the spec. Example: `xoxe-your-token`. |
| `assertion` | string | no | — | JWT identity assertion used as the authorization grant. Example: `eyJhbGciOiJSUzI1NiIsInR…`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_not_admin_approved` | No tokens can be issued for this user until an org admin approves the app; get approval before requesting a token with the `urn:ietf:params:oauth:grant-type:jwt-bearer` grant. |
| `app_not_org_installed` | The app lacks an org-level install, which the `urn:ietf:params:oauth:grant-type:jwt-bearer` grant type requires. |
| `bad_client_secret` | An invalid `client_secret` value was passed. |
| `bad_redirect_uri` | The passed `redirect_uri` doesn't match what the original request used. |
| `cannot_install_an_org_installed_app` | The org-installed app can't be installed onto a workspace. |
| `client_id_mismatch` | The passed `client_id` differs from the assertion's `client_id`. |
| `ema_disabled` | Enterprise-managed auth is turned off. |
| `ema_issuer_mismatch` | The assertion's issuer differs from the one configured for enterprise-managed auth. |
| `ema_tenant_mismatch` | An assertion lacking `sub_id` has an `aud_tenant` that is absent or is not the ID of the org or workspace whose identity provider issued it. |
| `expired_token` | The assertion's `exp` has passed; get a new one from the identity provider. |
| `idp_keys_unavailable` | Fetching the `/.well-known/openid-configuration` document or `jwks_uri` of the identity provider in `iss` failed or returned an HTTP error; retry, and if it persists confirm both are served over HTTPS. |
| `invalid_aud_tenant` | The assertion's `aud_tenant` is not a string; it must be the ID of the org or workspace whose identity provider issued the assertion. |
| `invalid_audience` | This token endpoint does not support the assertion's audience. |
| `invalid_client_id` | `client_id` is invalid, or the assertion's `client_id` is not a string. |
| `invalid_code` | The supplied `code` is invalid. |
| `invalid_code_verifier` | The `code_verifier` is invalid. |
| `invalid_email` | The assertion's `email` must be a string. |
| `invalid_exp` | The assertion's `exp` must be an integer expiration time in epoch seconds. |
| `invalid_grant_type` | An invalid `grant_type` was supplied. |
| `invalid_header_encoding` | The assertion header must be base64url-encoded JSON. |
| `invalid_issuer` | The assertion's `iss` must be a string holding the issuing identity provider's issuer URL. |
| `invalid_jti` | The assertion's `jti` must be a string that uniquely identifies the assertion. |
| `invalid_jwks` | The identity provider's `jwks_uri` did not serve a JWK Set containing a `keys` array. |
| `invalid_jwt_format` | `assertion` must be a compact-serialized JWT with exactly three `.`-separated segments. |
| `invalid_openid_provider_metadata` | The identity provider's `/.well-known/openid-configuration` document must be JSON with `issuer` and `jwks_uri` as strings. |
| `invalid_payload_encoding` | The assertion payload must be base64url-encoded JSON. |
| `invalid_refresh_token` | The refresh token supplied is not valid. |
| `invalid_resource` | The assertion's `resource` is malformed or tokens cannot be issued for it. |
| `invalid_scope` | The assertion's `scope` must be a string of space-delimited scopes. |
| `invalid_signature` | The assertion signature fails verification with the identity provider key identified by its `kid`. |
| `invalid_sub` | The assertion's `sub` must be a string. |
| `invalid_sub_id` | The assertion's `sub_id` must be a JSON object identifying the user in `saml-nameid` format. |
| `invalid_sub_id_format` | The `format` in the assertion's `sub_id` must be a string; only `saml-nameid` is supported. |
| `invalid_token` | Assertion verification failed, e.g. the header lacks `alg` or `kid`, `alg` is unsupported or mismatches the signing key, or `nbf`, `iat`, or `exp` is non-numeric. |
| `invalid_typ_header` | The assertion header `typ` must equal `oauth-id-jag+jwt`. |
| `jwks_uri_not_https` | The discovery document's `jwks_uri` must use `https`. |
| `jwt_already_used` | Assertions are single-use and this one was already exchanged; get a new one with a new `jti` from the identity provider. |
| `jwt_expired` | A previously presented assertion has now expired; get a new one with a new `jti` from the identity provider. |
| `missing_audience` | The assertion lacks `aud`, which must name this token endpoint as an audience. |
| `missing_client_id` | The assertion lacks `client_id`, which must match that of the app requesting the token. |
| `missing_email` | An assertion without `sub_id` must carry a non-empty `email` for the user the token is for. |
| `missing_exp` | The assertion lacks `exp`, its expiration time in epoch seconds. |
| `missing_issuer` | The assertion lacks `iss`, the issuer URL of the issuing identity provider. |
| `missing_jti` | The assertion needs a non-empty `jti` that uniquely identifies it. |
| `missing_scope` | The identity assertion JWT must include a space-delimited `scope` claim. |
| `missing_sub` | The assertion needs a non-empty `sub`. |
| `missing_sub_id` | The assertion needs a `sub_id` identifying the user in `saml-nameid` format, unless it has an `aud_tenant` for an organization configured to accept assertions without one. |
| `missing_sub_id_format` | The assertion's `sub_id` lacks `format`; only `saml-nameid` is supported. |
| `missing_sub_id_issuer` | The assertion's `sub_id` lacks a string `issuer`, which must be the identity provider's SAML EntityID. |
| `missing_sub_id_nameid` | The assertion's `sub_id` lacks a string `nameid`, which must be the SAML NameID of the user. |
| `missing_typ_header` | The assertion header lacks `typ`, which must be `oauth-id-jag+jwt`. |
| `no_app_scopes_requested` | The app is configured with none of the scopes in the identity assertion; request only declared scopes. |
| `no_approved_scopes_requested` | The app is admin-approved, but none of the requested scopes are; ask an org admin to approve them. |
| `no_assertion` | The request has no `assertion`. |
| `no_idp_config_for_entity_id` | The SAML EntityID in the assertion's `sub_id` has no Enterprise-Managed Authorization (cross-app access) setup; an org admin has to configure External Identity / cross-app access for that provider before the `urn:ietf:params:oauth:grant-type:jwt-bearer` grant works. |
| `no_scopes` | The request has no `scope`. |
| `no_user_scopes` | The auth request is missing the user `scope`. |
| `not_implemented` | The method is not supported yet. |
| `oauth_authorization_url_mismatch` | Wrong authorization URL version: the flow has to begin at `/oauth/v2/authorize`. |
| `openid_provider_issuer_mismatch` | The `issuer` in the identity provider's OIDC discovery document must match the assertion's `iss` exactly, and it does not. |
| `pkce_not_allowed` | The app may not use the PKCE flow. |
| `preview_feature_not_available` | The team in context does not have this API method yet. |
| `token_not_yet_valid` | The assertion's `nbf` or `iat` is still in the future; check the identity provider's clock. |
| `unknown_kid` | The assertion header `kid` matches no signing key at the identity provider's `jwks_uri`. |
| `unknown_saml_issuer_for_team` | The org or workspace has no SAML identity provider matching the `issuer` given in the assertion's `sub_id`. |
| `unsupported_sub_id_format` | The assertion's `sub_id` `format` is unsupported; only `saml-nameid` is accepted. |
| `user_email_unverified` | The user's email has not been verified. |
| `user_not_authenticated` | The user has never signed in through SSO. |
| `user_not_found` | No active org or workspace user matches the assertion's `sub_id` NameID (or `email` if there is no `sub_id`); external guests cannot be identified this way. |
| `well_known_url_not_https` | OpenID Connect discovery needs an `https` URL in the assertion's `iss`, and this one is not. |
| `workspace_denied_app` | The org-installed app is denied (by the workspace or the org) for a workspace the install would add it to, so it cannot be added there. |

## Notes

- For OAuth with user scopes only (no bot scopes).
- Intended for apps that need no bot token and for MCP integrations with desktop IDE clients such as Cursor or Claude Code.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [oauth methods](./README.md)
- [Scopes](../../scopes/README.md)
