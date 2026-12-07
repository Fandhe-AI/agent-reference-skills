---
source: https://docs.grok.com/build/agents-window/api/origin/acting-as-users
---

# Acting on behalf of users

Origin Apps use installation user tokens to act on behalf of members of the namespace they're installed in. Each request is limited to permissions held by both the installation and the user.

## Signature / Usage

Request the scope in the installation URL (add `include_granted_scopes=true` for an existing installation):

```text
https://cursor.com/codebase/apps/install
  ?client_id=APP_ID
  &scope=namespace:user_tokens:write%20repository:pull_requests:write
  &redirect_uri=REGISTERED_CALLBACK
  &state=RANDOM_ANTI_FORGERY_VALUE
  &include_granted_scopes=true
```

Optional user confirmation link (name the installation, or your app via `client_id`):

```text
https://cursor.com/codebase/apps/user-confirmation
  ?installation_id=INSTALLATION_ID
  &redirect_uri=REGISTERED_CALLBACK
  &state=RANDOM_ANTI_FORGERY_VALUE
```

Confirmation receipt header and claims:

```json
{
  "alg": "EdDSA",
  "kid": "origin-key-id",
  "typ": "origin-user-confirmation-receipt+jwt"
}
```

```json
{
  "iss": "https://api.cursor.com/v1/origin",
  "aud": "app_01...",
  "sub": "user_01...",
  "installation_id": "i_01...",
  "namespace_id": "ns_01...",
  "email": "user@example.com",
  "iat": 1786465200,
  "exp": 1786465500,
  "jti": "RECEIPT_UUID",
  "state": "ORIGINAL_VALUE"
}
```

Mint an installation user token (`POST /v1/origin/app/installations/{installationId}/user_access_tokens`, app JWT; exactly one of `userId` or `userEmail`):

```bash
curl --request POST \
  --url 'https://api.cursor.com/v1/origin/app/installations/INSTALLATION_ID/user_access_tokens' \
  --header 'Authorization: Bearer APP_JWT' \
  --header 'Content-Type: application/json' \
  --data '{
  "userId": "user_01...",
  "scopes": [
    "repository:pull_requests:write"
  ],
  "repositoryIds": [
    "repo_01..."
  ]
}'
```

```json
{
  "token": "YOUR_INSTALLATION_USER_TOKEN",
  "expiresAt": "2026-01-01T00:15:00Z"
}
```

Use it:

```text
Authorization: Bearer YOUR_INSTALLATION_USER_TOKEN
```

## Options / Props

Confirmation link parameters:

| Parameter | Required | Description |
| --- | --- | --- |
| `installation_id` | One of `installation_id` or `client_id` | The `i_…` ID of your app's active installation in the user's namespace. |
| `client_id` | One of `installation_id` or `client_id` | Your app's `app_…` ID. On its own, resolves to the app's active installations in the user's namespaces. Alongside `installation_id`, `client_id` must be the app it belongs to. |
| `redirect_uri` | Yes | Callback URI; must match an entry in `installationRedirectUris`. Loopback URIs are accepted on any port. |
| `state` | Strongly recommended | Anti-forgery value echoed as the receipt `state` claim. |

Mint request fields:

| Field | Description |
| --- | --- |
| `userId` | The user's `user_…` ID from a receipt's `sub` or an actor payload. |
| `userEmail` | The user's account email. Must match exactly one active member of the installation's namespace. |
| `scopes` | Optional limit. Unique, approved for the installation. `namespace:user_tokens:write` and scopes prefixed `app:` or `installation:` can't be delegated. |
| `repositoryIds` | Optional limit of up to 50 unique repository IDs accessible to the installation. |

Mint errors:

| HTTP status | Cause |
| --- | --- |
| `400` | Not exactly one of `userId` or `userEmail`, invalid ID/email, duplicate/malformed/non-delegable scopes, or duplicate or more than 50 repository IDs. |
| `401` | App JWT invalid or expired, or installation missing, belongs to another app, or suspended. |
| `403` | Installation lacks `namespace:user_tokens:write`, limits exceed the grant, user isn't eligible, or a permission is missing. |
| `429` | App JWT rate limit exhausted. |
| `503` | Origin couldn't look up the user or sign the token. Retry with backoff. |

Confirmation errors: Invalid link; Not authorized; Not installed; Temporarily unavailable.

## Notes

- A workspace admin must approve `namespace:user_tokens:write`; it lets the installation mint tokens for any active namespace member and can't appear in a token's `scopes`.
- User confirmation is optional; receipts prove identity (`user_…` ID, email, membership at confirmation time) and grant no permissions. Verify the receipt: JWKS key by `kid`, `alg: EdDSA`, `typ: origin-user-confirmation-receipt+jwt`, signature, `iss`, `aud`, `exp`, then `state` (and `installation_id`). Receipts expire in five minutes; use each once (record `jti`). Canceling sends no callback.
- Lifetime: `expiresAt` is at most 15 minutes after minting and never later than the app JWT `exp`; no refresh token. Each mint costs 1 point.
- Token also authenticates Git over HTTPS (username `x-access-token`). Actor fields can include `performedVia.app`.
- Revocation: individual tokens can't be revoked. Uninstalling/deleting the app or closing the user's account invalidates tokens (`401`); removing `namespace:user_tokens:write` or suspending the installation stops new mints.
- Security: mint just in time with the smallest `scopes` and `repositoryIds`; key linked accounts on `sub`, not `email`; verify emails before minting with `userEmail`; don't send a receipt as a credential or log it.
- Source: https://docs.grok.com/build/agents-window/api/origin/acting-as-users (retrieved 2026-12-07)

## Related

- [Authentication](./api-authentication.md)
- [Scopes](./api-scopes.md)
- [Origin MCP](./api-mcp.md)
