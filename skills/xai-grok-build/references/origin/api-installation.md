---
source: https://docs.grok.com/build/agents-window/api/origin
---

# Origin API installation and receipts

Send a customer workspace admin to the installation URL to approve scopes and repositories; Origin then redirects to the registered callback with a signed installation receipt.

## Signature / Usage

```text
https://cursor.com/codebase/apps/install
  ?client_id=APP_ID
  &scope=SPACE_SEPARATED_SCOPES
  &redirect_uri=REGISTERED_CALLBACK
  &state=RANDOM_ANTI_FORGERY_VALUE
  &summary=SHORT_REASON_FOR_ACCESS
  &include_granted_scopes=true
```

Callback after approval:

```text
https://ci.example.com/origin/callback?installation_id=i_01...&installation_receipt=RECEIPT_JWT&state=ORIGINAL_VALUE
```

Receipt JOSE header:

```json
{
  "alg": "EdDSA",
  "kid": "origin-key-id",
  "typ": "origin-installation-receipt+jwt"
}
```

Receipt claims:

```json
{
  "iss": "https://api.cursor.com/v1/origin",
  "aud": "app_01...",
  "sub": "i_01...",
  "namespace_id": "ns_01...",
  "iat": 1786465200,
  "exp": 1786465500,
  "jti": "RECEIPT_UUID",
  "installedBy": {
    "id": "user_01...",
    "email": "installer@example.com",
    "displayName": "Jane Doe"
  },
  "state": "ORIGINAL_VALUE"
}
```

## Options / Props

| Parameter | Required | Description |
| --- | --- | --- |
| `client_id` | Yes | Origin App ID. |
| `scope` | Yes, unless `use_default_scopes` is `true` | Space-separated scopes. `repository:metadata:read` is added automatically, and so is `repository:members:read` when the app's `defaultScopes` include it. |
| `redirect_uri` | Yes for partner-initiated installs | Exact registered callback URI. |
| `state` | Strongly recommended | Random anti-forgery value echoed as the `state` claim of the installation receipt. |
| `summary` | No | Short explanation displayed during consent. |
| `include_granted_scopes` | No | When `true`, retain existing grants and request only additions. |
| `use_default_scopes` | No | When `true`, request the app's `defaultScopes` instead of a `scope` list. The consent page refuses a link that sends both. |

## Notes

- The workspace admin chooses the target owner, approved scopes, and either all repositories (`all`) or selected repositories (`selected`). Both modes cover mirrored repositories (read-only for the installation).
- Verify the receipt: resolve the signing key from the JWKS by `kid`, require `alg` `EdDSA` and `typ` `origin-installation-receipt+jwt`, validate signature, `iss`, `aud`, `exp`. Store the installation ID from `sub`, not the `installation_id` query parameter. Receipts expire five minutes after issuance; `jti` is unique. `installedBy` never carries `handle`.
- Also check the receipt's `state` claim: `state` is the anti-forgery value echoed as the receipt's `state` claim, so compare it with the one-time value stored for the session that started the install, reject a mismatch, and delete the stored value after use. Otherwise a valid receipt for the same app, issued for a different install, can be replayed into another user's callback (the source's verification list names only the signature, `iss`, `aud`, and `exp`).
- The receipt is not an installation access token; never send it as a Bearer credential.
- Use `GET /installation/repos` with an installation token to discover available repositories. Deleting an installation prevents new tokens from being minted.
- Source: https://docs.grok.com/build/agents-window/api/origin (retrieved 2026-12-07)

## Related

- [Authentication](./api-authentication.md)
- [Scopes](./api-scopes.md)
- [Build an Origin app](./build-app.md)
