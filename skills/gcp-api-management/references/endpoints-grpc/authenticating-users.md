---
source: https://docs.cloud.google.com/endpoints/docs/grpc/authenticating-users
---

# Authenticating users (Endpoints for gRPC)

Authentication lets the Extensible Service Proxy (ESP) identify the users calling your gRPC service's methods and decide whether to let them use a method. ESP supports Firebase, Auth0 and Google ID tokens, all set up in the `authentication` section of the gRPC API configuration. The client sends a JSON web token (JWT) and ESP validates it on behalf of your API, so you need no special authentication code. API keys and authentication restrict who can call methods but do not provide the same level of security.

## Signature / Usage

### Firebase

```yaml
authentication:
  providers:
  - id: firebase
    jwks_uri: https://www.googleapis.com/service_accounts/v1/metadata/x509/securetoken@system.gserviceaccount.com
    # Replace FIREBASE-PROJECT-ID with your Firebase project ID
    issuer: https://securetoken.google.com/FIREBASE-PROJECT-ID
    audiences: "FIREBASE-PROJECT-ID"
    # Optional.
    jwt_locations:
    # expect header "jwt-header-foo": "jwt-prefix-foo<TOKEN>"
    - header: "jwt-header-foo"
      value_prefix: "jwt-prefix-foo"
    - query: "jwt_query_bar"
  rules:
  - selector: "*"
    requirements:
      - provider_id: firebase
```

### Auth0

```yaml
authentication:
  providers:
  - id: auth0_jwk
    # Replace YOUR-ACCOUNT-NAME with your service account's email address.
    issuer: https://YOUR-ACCOUNT-NAME.auth0.com/
    jwks_uri: "https://YOUR-ACCOUNT-NAME.auth0.com/.well-known/jwks.json"
    # Optional. Replace YOUR-CLIENT-ID with your client ID
    audiences: "YOUR-CLIENT-ID"
  rules:
  - selector: "*"
    requirements:
      - provider_id: auth0_jwk
```

### Google ID token

```yaml
authentication:
  providers:
  - id: google_id_token
    # This "issuer" field has to match the field "iss" in the JWT token.
     # Sometime it is "accounts.google.com".
    issuer: https://accounts.google.com
    # Optional. Replace YOUR-CLIENT-ID with your client ID
    audiences: "YOUR-CLIENT-ID"
  rules:
  - selector: "*"
    requirements:
      - provider_id: google_id_token
```

### Custom

Adapted (not in the official docs): re-indented the `rules:` section by one space so it is a sibling of `providers:` under `authentication:` (the original is not valid YAML).

```yaml
authentication:
  providers:
  - id: custom_auth_id
    # The value below should be unique
    issuer: issuer of the token
    jwks_uri: url to the public key
    # Optional. Replace YOUR-CLIENT-ID with your client ID
    audiences: "YOUR-CLIENT-ID"
  rules:
  - selector: "*"
    requirements:
      - provider_id: custom_auth_id
```

## Options / Props

### `authentication.providers` fields

| Field | Meaning |
|-------|---------|
| `id` | identifies the auth provider in `rules`; typically the name of the authentication method, but it does not have to be |
| `issuer` | issuer of the required tokens, and hence the authentication method |
| `jwks_uri` | URI of the provider's public key used to validate tokens; some methods (Google ID tokens) do not need it because ESP obtains it automatically |
| `audiences` | allowed `aud` values; required for Firebase (must be your Firebase project ID), optional otherwise |
| `jwt_locations` | locations to extract the JWT; if specified, Endpoints ignores all default locations; supported only by ESPv2 so far |

### Client and backend headers

| Item | Detail |
|------|--------|
| `authorization` gRPC metadata | `Bearer JWT_TOKEN` (key `authorization`) sent by the gRPC client |
| `x-api-key` gRPC metadata | API key when the method requires one |
| `X-Endpoint-API-UserInfo` | authentication result sent to the backend, `base64url`-encoded JSON; for ESPv2 the JSON is exactly the original JWT payload; for ESP the JSON uses different field names and puts the original payload under `claims` |

## Notes

- You can define multiple security providers in the same file, but each must have a different `issuer`. Rules select the methods that use them (`AuthenticationRule`).
- If `audiences` is not specified, ESP accepts all JWTs with the back-end service name in the form `https://SERVICE_NAME` in the `aud` claim. To permit additional client IDs, specify them in `audiences` as comma-separated values.
- ESP usually forwards all headers, but it overrides the original `Authorization` header when the backend address is specified by `x-google-backend` in an OpenAPI specification or `BackendRule` in the gRPC service configuration; the source recommends reading `X-Endpoint-API-UserInfo` instead.
- The source marks `audiences` optional for the Google ID token and custom examples; without `audiences`, ESP accepts only JWTs whose `aud` claim is the back-end service name in the form `https://SERVICE_NAME`.
- Corrected from the official docs: in the custom example the source indents `rules:` by one space under `authentication:` (`     rules:` after `    authentication:`), which cannot parse beside `providers:`.
- Not shown: the Python, Java and Node.js client examples for passing the `authorization` header (the Python block in the source is a truncated `def run(` signature). See "Authenticating using a service account" (Authentication between services) for a complete working example of generating a token.
- Distance: service accounts and Workload Identity Federation are in `gcp-foundation`; Firebase is not covered by this skill.
- Source: https://docs.cloud.google.com/endpoints/docs/grpc/authenticating-users (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [grpc-service-config.md](./grpc-service-config.md)
- [set-up-cloud-run-espv2.md](./set-up-cloud-run-espv2.md)
- [troubleshoot-gke-deployment.md](./troubleshoot-gke-deployment.md)
