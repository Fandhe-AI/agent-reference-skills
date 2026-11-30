---
source: https://docs.cloud.google.com/api-gateway/docs/about-api-gateway
---

# About API Gateway and its architecture

API Gateway provides secure access to backend services through a well-defined REST API that is consistent across all services, regardless of service implementation. It is a distributed API management system that provides hosting, logging, monitoring and other features, natively integrated with Google Cloud, and handles traffic management, authorization and monitoring for concurrent API calls. An API deployed on API Gateway is defined as an OpenAPI 2.0 spec (the architecture page also names OpenAPI 3.x specs) and is uploaded and deployed with `gcloud`. This page merges the twins "About API Gateway" and "API Gateway Architecture".

## Signature / Usage

### Example REST API call

The source describes a sample books API (URL `https://www.mybooksapi.com/books/info`, HTTP verb `GET`, query param `isbn`, response code 200) and this request:

Adapted (not in the official docs): quoted the URL that contains `?`, because zsh treats an unquoted `?` as a glob pattern.

```bash
curl -X GET 'https://www.mybooksapi.com/books/info?isbn=0385504217'
```

### Lifecycle in the source

- Define the API as an OpenAPI 2.0 spec: backend entry URL, request data format, response data format, authentication mechanism.
- Upload the definition with `gcloud` to create an API config.
- Deploy the API config on API Gateway with `gcloud`; clients then make REST calls.
- Manage: API Gateway logs request and response information and tracks latency, traffic and errors. To update a deployed API, update the OpenAPI spec, upload it and redeploy.
- Control access: API keys, authentication methods at Google, Google ID tokens (same mechanism and syntax as Cloud Endpoints).

## Options / Props

### Components

| Component | Role |
|---|---|
| API Gateway | Manages all aspects of a deployed API; fully managed, pay-per-use hosting |
| Service Control | Applies API management rules at runtime. Methods: `Check` (verifies authentication and API keys, indicates whether a call should be permitted) and `Report` (notifies the systems of record for logging and monitoring) |
| Service Management | Receives the uploaded OpenAPI spec and creates the API config; also sharing the API, enabling / disabling the API in projects, generating API keys |
| gcloud CLI | Uploads the OpenAPI spec and deploys the API config |
| Google Cloud console | Monitoring and logging data recorded by Service Control, authentication and authorization configuration, API key generation by developers |

### Endpoint types in an API configuration

| Endpoint | Meaning |
|---|---|
| API endpoint | Publicly available endpoint that clients use to consume the API |
| Backend endpoint | Endpoint the API uses to connect to the backend; security settings such as HTTP or HTTPS access are defined by the backend implementation |

### Request route

| Step | Behavior |
|---|---|
| 1 | API Gateway creates a trace token for Cloud Trace |
| 2 | Matches the path of the incoming request with the target API, then performs the authentication steps for that API |
| 3 | If JWT validation is necessary, validates with the public key for the signer and validates the audience field; if an API key is required, calls the Service Control API |
| 4 | Service Control looks up the key and ensures the project associated with the key has enabled the API; otherwise the call is rejected and logged via Service Control |
| 5 | On success the request, all original headers plus a JWT validation header if appropriate, is forwarded to the backend |
| 6 | The backend response is returned to the caller; final timing information goes to Trace; Service Control writes metrics and logs |

## Notes

- Source: https://docs.cloud.google.com/api-gateway/docs/about-api-gateway (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/api-gateway/docs/architecture-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The architecture page states each API is defined by "an OpenAPI 2.0 or OpenAPI 3.x spec"; the overview page says "OpenAPI 2.0 spec". Both statements are kept as written.
- A single API on API Gateway can be configured to access different backends based on information passed in the request. A backend hosted outside Google Cloud can still use Google Cloud authentication and authorization services.
- Backends named in the source: Cloud Run functions, Cloud Run, App Engine standard environment. This skill covers API Gateway; `gcp-run` holds those backend products.
- Adapted from the official docs: the URLs that contain `?` are quoted; the source leaves them unquoted, and zsh (the macOS default shell) treats an unquoted `?` as a glob pattern and stops with `no matches found`.

## Related

- [deployment-model.md](./deployment-model.md)
- [configure-dev-env.md](./configure-dev-env.md)
