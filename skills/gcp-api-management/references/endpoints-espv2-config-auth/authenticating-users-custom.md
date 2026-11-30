---
source: https://docs.cloud.google.com/endpoints/docs/openapi/authenticating-users-custom
---

# Authenticate Users with a Custom Method

Support any authentication platform that conforms to the JSON Web Token RFC 7519 (Firebase Authentication and Auth0 are described on separate pages). The client sends a JWT in the authorization header; the proxy validates it on behalf of your API. The source page says "ESP"; the OpenAPI settings below are validated by ESP and ESPv2.

## Signature / Usage

### OpenAPI 2.0

Add the security definition, then a `security` section at the API level or the method level.

```yaml
securityDefinitions:
  your_custom_auth_id:
    authorizationUrl: ""
    flow: "implicit"
    type: "oauth2"
    # The value below should be unique
    x-google-issuer: "issuer of the token"
    x-google-jwks_uri: "url to the public key"
    # Optional. Replace YOUR_CLIENT_ID with your client ID
    x-google-audiences: "YOUR_CLIENT_ID"
```

```yaml
security:
  - your_custom_auth_id: []
```

### OpenAPI 3.x

```yaml
components:
  securitySchemes:
    your_custom_auth_id:
      type: oauth2
      flows:
        implicit:
          authorizationUrl: ""
          scopes: {}
      x-google-auth:
        issuer: "issuer of the token"
        jwksUri: "url to the public key"
        audiences:
          - "YOUR_CLIENT_ID"
```

```yaml
security:
  - your_custom_auth_id: []
```

### Public key formats

ESP supports two asymmetric public key formats defined by `x-google-jwks_uri` (OpenAPI 2.0) and `jwksUri` (OpenAPI 3.x): JWK set format (RFC 7517), for example

```text
x-google-jwks_uri: "https://YOUR_ACCOUNT_NAME.YOUR_AUTH_PROVIDER_URL/.well-known/jwks.json"
```

or X509 (RFC 5280), for example

```text
x-google-jwks_uri: "https://www.googleapis.com/service_accounts/v1/metadata/x509/securetoken@system.gserviceaccount.com"
```

For OpenAPI 3.x use `x-google-auth` with `jwksUri` set to the same values.

### Make an authenticated call

Adapted (not in the official docs): the `<var>TOKEN</var>` / `<var>ENDPOINTS_HOST</var>` markup (read by the shell as redirections) is replaced by `${TOKEN}` / `${ENDPOINTS_HOST}`, and `https://` is added before the host.

```bash
curl -H "Authorization: Bearer ${TOKEN}" "https://${ENDPOINTS_HOST}/echo"
```

If you cannot use the header, put the token in the `access_token` query parameter:

Adapted (not in the official docs): the `<var>...</var>` markup is replaced by `${ENDPOINTS_HOST}` / `${TOKEN}`, and `https://` is added before the host.

```bash
curl "https://${ENDPOINTS_HOST}/echo?access_token=${TOKEN}"
```

## Options / Props

### Client request requirements

The authorization header in the client request must contain these JWT claims.

| Claim | Meaning |
|---|---|
| `iss` | issuer |
| `sub` | subject |
| `aud` | audience |
| `iat` | issued at |
| `exp` | expiration time |

### Security definition fields

| OpenAPI 2.0 | OpenAPI 3.x | Description |
|---|---|---|
| `x-google-issuer` | `issuer` | Issuer of the token; should be unique, each definition must have a different issuer. |
| `x-google-jwks_uri` | `jwksUri` | URI of the public key (JWK set, X509, or a file containing a base64url-encoded key string for a symmetric key). |
| `x-google-audiences` (optional) | `audiences` (optional) | Allowed client IDs. |

## Notes

- ESP caches issuer public keys for five minutes, and validated JWTs for five minutes or until JWT expiry, whichever happens first.
- The audience field isn't required. ESP accepts all JWTs with `https://SERVICE_NAME` (the backend service name) in `aud`; additional client IDs in `x-google-audiences` / `audiences` (the source says comma-separated values) are also accepted.
- With a symmetric key format, set `x-google-jwks_uri` or `jwksUri` to the URI of a file that contains the base64url-encoded key string.
- If you omit `x-google-jwks_uri` or `jwksUri`, ESP follows OpenID Connect Discovery: it requests `x-google-issuer/.well-known/openid-configuration` and reads the JWKS URI from the top-level `jwks_uri` field. This results in higher cold start times because of an extra remote call on startup, so omit it only if the JWKS URI changes often; most certified OpenID providers (Google, Auth0, Okta) have stable JWKS URIs.
- You can customize JWT locations with `x-google` extensions; custom JWT locations are supported by ESPv2 only.
- `X-Endpoint-API-UserInfo`: ESP overrides the original `Authorization` header when the backend address is specified by `x-google-backend` or a gRPC `BackendRule`, and sends the result in `X-Endpoint-API-UserInfo` (base64url JSON). ESPv2: exactly the original JWT payload. ESP: different field names, original payload under `claims`.
- Omitted: the "Before you begin" requirement to add client authentication code following the provider's documentation; `ESPv2` JWKS fetch flags are on the startup options page.
- Corrected from the official docs: `curl -H "Authorization: Bearer <var>TOKEN</var>" "<var>ENDPOINTS_HOST</var>/echo"` and `curl "<var>ENDPOINTS_HOST</var>/echo?access_token=<var>TOKEN</var>"`.
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/authenticating-users-custom (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the requests that send the token use `https://${ENDPOINTS_HOST}`. `ENDPOINTS_HOST` is the API host name without a scheme, so the URL is written with `https://`; with a bare host name curl uses plain HTTP and the credential would be sent unencrypted.

## Related

- [authenticating-users-google-id.md](./authenticating-users-google-id.md)
- [service-account-authentication.md](./service-account-authentication.md)
- [specify-esp-v2-startup-options.md](./specify-esp-v2-startup-options.md)
