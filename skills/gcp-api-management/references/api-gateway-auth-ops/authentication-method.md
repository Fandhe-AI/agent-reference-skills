---
source: https://docs.cloud.google.com/api-gateway/docs/authentication-method
---

# Choosing an Authentication Method for API Gateway

API Gateway supports API keys and service accounts (signed JWTs). API Gateway uses the authentication method specified in your service configuration (the API config) to validate incoming requests before passing them to your API backend. This page is an overview of each supported method.

## Signature / Usage

### API key requirement (OpenAPI 2.0)

```yaml
securityDefinitions:
  # This section configures basic authentication with an API key.
  api_key:
    type: "apiKey"
    name: "key"
    in: "query"
```

### Service account issuer (OpenAPI 2.0)

```yaml
securityDefinitions:
    DEFINITION_NAME:
      authorizationUrl: ""
      flow: "implicit"
      type: "oauth2"
      x-google-issuer: "SA_EMAIL_ADDRESS"
      x-google-jwks_uri: "https://www.googleapis.com/robot/v1/metadata/x509/SA_EMAIL_ADDRESS"
```

## Options / Props

| Method | What it identifies | Use case |
|---|---|---|
| API keys | A string that identifies a Google Cloud project for quota, billing, and monitoring purposes. A developer generates the key in a project in the Google Cloud console and embeds it in every call to your API as a query parameter or in a request header. | Pass the key so API Gateway can identify the Google Cloud project that the client application is associated with, to use features such as quotas. |
| Service accounts | A service that sends requests to your API. The calling service uses the service account's private key to sign a secure JSON Web Token (JWT) and sends the signed JWT in the request. | JWTs and service accounts are well suited for microservices. |

## Notes

- The two configuration blocks above show the OpenAPI 2.0 form only. The OpenAPI 3.x forms (`components.securitySchemes`, `x-google-auth`) are on the two detail pages: [authenticate-api-keys.md](./authenticate-api-keys.md) and [authenticate-service-account.md](./authenticate-service-account.md). User authentication with JWTs from other issuers is in [authenticating-users-jwt.md](./authenticating-users-jwt.md).
- This source page has no code of its own. Snippet taken from https://docs.cloud.google.com/api-gateway/docs/authenticate-api-keys (first block, lines for `securityDefinitions` of the OpenAPI 2.0 sample) and from https://docs.cloud.google.com/api-gateway/docs/authenticate-service-account (OpenAPI 2.0 issuer block).
- Distance line: service accounts, IAM roles and Workload Identity Federation in general are covered by `gcp-foundation`; Apigee API key verification is covered by `gcp-apigee`.
- Source: https://docs.cloud.google.com/api-gateway/docs/authentication-method (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [authenticate-api-keys.md](./authenticate-api-keys.md)
- [authenticate-service-account.md](./authenticate-service-account.md)
- [authenticating-users-jwt.md](./authenticating-users-jwt.md)
