---
source: https://docs.cloud.google.com/api-gateway/docs/authenticating-users-jwt
---

# Using JWT to authenticate users in API Gateway

To authenticate a user, a client application sends a JSON Web Token (JWT) in the authorization header of the HTTP request to your backend API. API Gateway validates the token on behalf of your API, so no authentication code is needed in your API, but the API config for your gateway must be configured for your chosen authentication methods.

## Signature / Usage

### Security definition (OpenAPI 2.0)

```yaml
securityDefinitions:
  your_custom_auth_id:
    authorizationUrl: ""
    flow: "implicit"
    type: "oauth2"
    # The issuer value should be unique
    x-google-issuer: "ISSUER"
    x-google-jwks_uri: "URL_PUBLIC_KEY"
    # Optional.
    x-google-audiences: "CLIENT_ID"
```

```yaml
security:
  - your_custom_auth_id: []
```

### Security scheme (OpenAPI 3.x)

```yaml
components:
  securitySchemes:
    SCHEME_NAME:
      type: oauth2
      flows:
       implicit:
         authorizationUrl: ""
         scopes: {}
      x-google-auth:
        issuer: ISSUER
        jwksUri: URL_PUBLIC_KEY
        # Optional. Replace CLIENT_ID with your client ID(s) as a list of strings.
        audiences:
          - CLIENT_ID
        jwtLocations:
          - header: Authorization
            valuePrefix: "Bearer "
```

```yaml
security:
  - SCHEME_NAME: []
```

### JWKS URI examples

JWK set format, OpenAPI 2.0:

```yaml
x-google-jwks_uri: "https://YOUR_ACCOUNT_NAME.YOUR_AUTH_PROVIDER_URL/.well-known/jwks.json"
```

JWK set format, OpenAPI 3.x:

```yaml
jwksUri: "https://YOUR_ACCOUNT_NAME.YOUR_AUTH_PROVIDER_URL/.well-known/jwks.json"
```

X509 format, OpenAPI 2.0:

```yaml
x-google-jwks_uri: "https://www.googleapis.com/service_accounts/v1/metadata/x509/securetoken@system.gserviceaccount.com"
```

X509 format, OpenAPI 3.x:

```yaml
jwksUri: "https://www.googleapis.com/service_accounts/v1/metadata/x509/securetoken@system.gserviceaccount.com"
```

### Make an authenticated call

```bash
curl -H "Authorization: Bearer TOKEN" "GATEWAY_URL/hello"
```

If you can't use the header, put the token in the `access_token` query parameter:

```bash
curl "GATEWAY_URL/hello?access_token=TOKEN"
```

## Options / Props

### Configuration field names by OpenAPI version

| Purpose | OpenAPI 2.0 | OpenAPI 3.x |
|---|---|---|
| Definition section | `securityDefinitions` | `components.securitySchemes` |
| Issuer (must be unique per definition) | `x-google-issuer` | `x-google-auth.issuer` |
| Public key URI (required) | `x-google-jwks_uri` | `x-google-auth.jwksUri` |
| Allowed audiences (not required) | `x-google-audiences` (multiple audiences as comma-separated values) | `x-google-auth.audiences` (a list of strings) |
| Token location | Not shown in the source's sample | `x-google-auth.jwtLocations` with `header: Authorization` and `valuePrefix: "Bearer "` |

### JWT claims the client's authorization header must contain

| Claim | Meaning |
|---|---|
| `iss` | issuer |
| `sub` | subject |
| `aud` | audience |
| `iat` | issued at |
| `exp` | expiration time |

### Supported public key formats

| Format | Notes |
|---|---|
| JWK set (RFC 7517 section 5) | Asymmetric public keys. |
| X509 (RFC 5280) | Asymmetric public keys. |
| Symmetric key | Set the JWKS URI field to the URI of a file that contains the base64url-encoded key string. |

## Notes

- API Gateway validates a JWT using the JWT issuer's JSON Web Key Set (JWKS), located by the URI in the API config. API Gateway caches the JWKS for five minutes and refreshes it every five minutes.
- You can define multiple security definitions in the API config, but each must have a different issuer. If you use `security` sections at both the API level and the method level, the method-level settings override the API-level settings.
- Audience: if no audience field is set, API Gateway accepts all JWTs with the backend service name in the form `https://SERVICE_NAME` in the `aud` claim. API Gateway does not accept the following URI types in the `aud` claim: internal addresses, and IPv4 or IPv6 addresses. To allow additional client IDs, list them in the audiences field; API Gateway then accepts JWTs with any of the specified client IDs in the `aud` claim.
- When API Gateway sends requests to the `x-google-jwks_uri` or `jwksUri`, the request contains the `x-forwarded-proto` header.
- The source's X509 example uses the `securetoken@system.gserviceaccount.com` URI; the source does not show Auth0 or Okta definitions, only the generic `YOUR_ACCOUNT_NAME.YOUR_AUTH_PROVIDER_URL` JWK set form.
- Source inconsistency: the audience sentence repeats "by using comma-separated values" after the list form for OpenAPI 3.x; the 3.x sample uses a YAML list.
- The source recommends putting the token in the `Authorization: Bearer` header; the `access_token` query parameter is the fallback when the header cannot be used. The source's curl samples are tagged `yaml`; they are shown as `bash` here.
- API Gateway usually forwards all headers it receives, but overrides the original `Authorization` header when the backend address is specified by `x-google-backend` in the API config. It sends the authentication result in `X-Apigateway-Api-Userinfo` to the backend API (`base64url` encoded, contains the JWT payload); the source recommends using it instead of the original `Authorization` header.
- Client-side: add authentication code to your client application following the authentication provider's documentation (source prerequisite).
- Distance line: Firebase Authentication and Identity Platform token issuance are covered by their own products (`gcp-security` for Identity Platform); this page covers only the API Gateway configuration.
- Source: https://docs.cloud.google.com/api-gateway/docs/authenticating-users-jwt (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [authenticate-service-account.md](./authenticate-service-account.md)
- [authentication-method.md](./authentication-method.md)
- [authenticate-api-keys.md](./authenticate-api-keys.md)
