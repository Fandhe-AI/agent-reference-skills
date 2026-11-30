---
source: https://docs.cloud.google.com/endpoints/docs/openapi/authenticating-users-google-id
---

# Authenticate Users with Google ID Tokens

To authenticate a user, the client application sends a JWT (a Google ID token) in the authorization header of the HTTP request. The proxy validates the token on your behalf, so your API needs no authentication code, but your OpenAPI document must declare the security definition. The source page says "ESP"; ESP validates JWTs by using the issuer's public keys.

## Signature / Usage

### OpenAPI 2.0

Add the security definition, then a `security` section at the API level (whole API) or the method level (one method).

```yaml
securityDefinitions:
  google_id_token:
    authorizationUrl: ""
    flow: "implicit"
    type: "oauth2"
    x-google-issuer: "https://accounts.google.com"
    x-google-jwks_uri: "https://www.googleapis.com/oauth2/v3/certs"
    # Optional. Replace CLIENT_ID with your client ID
    x-google-audiences: "CLIENT_ID"
```

```yaml
security:
   -   google_id_token: []
```

### OpenAPI 3.x

```yaml
components:
  securitySchemes:
    google_id_token:
      type: oauth2
      flows:
       implicit:
         authorizationUrl: ""
         scopes: {}
      x-google-auth:
        issuer: https://accounts.google.com
        jwksUri: https://www.googleapis.com/oauth2/v3/certs
        # Optional. Replace CLIENT_ID with your client ID(s) as a list of strings.
        audiences:
          - CLIENT_ID
```

```yaml
security:
  - google_id_token: []
```

### Make an authenticated call

For security reasons put the token in the `Authorization:Bearer` header. Replace `ENDPOINTS_HOST` and `TOKEN` with your API hostname and authentication token.

Adapted (not in the official docs): the `<var>TOKEN</var>` / `<var>ENDPOINTS_HOST</var>` markup (read by the shell as redirections) is replaced by `${TOKEN}` / `${ENDPOINTS_HOST}`, the form used by the other examples of this documentation, and `https://` is added before the host.

```bash
curl -H "Authorization: Bearer ${TOKEN}" "https://${ENDPOINTS_HOST}/echo"
```

If you cannot use the header, put the token in a query parameter called `access_token`:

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
| `x-google-issuer` | `issuer` | Must be `https://accounts.google.com` for Google ID tokens; each definition must have a different issuer. |
| `x-google-jwks_uri` | `jwksUri` | Public keys URI. |
| `x-google-audiences` (optional) | `audiences` (optional; list) | Allowed client IDs. |

## Notes

- ESP caches the issuer public keys for five minutes, and caches validated JWTs for five minutes or until JWT expiry, whichever happens first.
- The audience field isn't required. ESP accepts all JWTs with the backend service name in the form `https://SERVICE_NAME` in the `aud` claim. To allow additional client IDs, specify them in `x-google-audiences` or `audiences` (the source says comma-separated values); ESP then accepts JWTs with any of the specified client IDs in `aud`. Omitting it means no client ID restriction beyond the service-name audience.
- You can define multiple security definitions, each with a different issuer. If you use `security` sections at both the API level and the method level, method-level settings override API-level settings.
- You can customize JWT locations with `x-google` extensions (`x-google-jwt-locations` for OpenAPI 2.0; the OpenAPI 3.x extensions page for 3.x). Custom JWT locations are supported by ESPv2 only.
- Authentication results: ESP usually forwards all headers, but overrides the original `Authorization` header when the backend address is specified by `x-google-backend` (OpenAPI) or `BackendRule` (gRPC service configuration). It sends the result in `X-Endpoint-API-UserInfo` (base64url-encoded JSON). ESPv2: the JSON object is exactly the original JWT payload. ESP: different field names, with the original payload under `claims`. Use this header instead of `Authorization`.
- Google ID token authentication is recommended when all users have Google Accounts, for example when your API accompanies a Google application such as a Google Drive companion. It can be used to call Google APIs and Endpoints-managed APIs. Compared with other methods: Firebase Authentication and Auth0 sign a JWT after sign-in (`iss` must match `x-google-issuer`); service accounts suit microservices; custom authentication supports any JWT RFC 7519 platform (merged from the source "Authentication methods" overview, see the service account page).
- Omitted: the Console steps; the "Before you begin" requirement to add client sign-in code with a Google Account.
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/authenticating-users-google-id (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: `curl -H "Authorization: Bearer <var>TOKEN</var>" "<var>ENDPOINTS_HOST</var>/echo"` and `curl "<var>ENDPOINTS_HOST</var>/echo?access_token=<var>TOKEN</var>"`.
- Adapted from the official docs: the requests that send the token use `https://${ENDPOINTS_HOST}`. `ENDPOINTS_HOST` is the API host name without a scheme, so the URL is written with `https://`; with a bare host name curl uses plain HTTP and the credential would be sent unencrypted.

## Related

- [authenticating-users-custom.md](./authenticating-users-custom.md)
- [service-account-authentication.md](./service-account-authentication.md)
- [restricting-api-access-with-api-keys.md](./restricting-api-access-with-api-keys.md)
