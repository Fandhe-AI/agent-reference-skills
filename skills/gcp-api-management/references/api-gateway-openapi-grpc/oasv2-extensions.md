---
source: https://docs.cloud.google.com/api-gateway/docs/oasv2-extensions
---

# OpenAPI 2.0 extensions in API Gateway

Google-specific extensions to OpenAPI specification 2.0 that configure API Gateway behavior such as backend routing, authentication and API management. Extension names begin with `x-google-`. The examples are YAML; JSON is also supported. For OpenAPI 3.x see the OpenAPI 3.x extensions page.

## Signature / Usage

### `x-google-allow` (top level)

`x-google-allow: [configured | all]` selects which URL paths pass through API Gateway. The default `configured` serves only the API methods listed in the OpenAPI specification. With `all`, unconfigured calls, with or without an API key or user authentication, pass through to your API. Calls are processed case-sensitively (`/widgets` and `/Widgets` are different methods).

### `x-google-backend`

The `x-google-backend` extension routes requests to remote backends. It can be set at the top level, at the operation level, or both, and also configures authentication and timeouts per operation. Its fields (`address`, `jwt_audience` or `disable_auth`, `path_translation`, `deadline`, `protocol`) are in the Options table below. The source shows no standalone code block for it; see the gcloud example under `x-google-api-name` and the YAML examples in the passing-data page.

### `x-google-endpoints` (CORS)

If you implement custom CORS support in your backend code, set `allowCors: True` so API Gateway passes all CORS requests through to the backend:

```yaml
x-google-endpoints:
- name: "API_NAME.endpoints.PROJECT_ID.cloud.goog"
  allowCors: True
```

Add the extension at the top level of the OpenAPI document (not indented or nested):

```yaml
swagger: "2.0"
host: "my-cool-api.endpoints.my-project-id.cloud.goog"
x-google-endpoints:
- name: "my-cool-api.endpoints.my-project-id.cloud.goog"
  allowCors: True
```

### `x-google-issuer`, `x-google-jwks_uri`

`x-google-issuer: URI | EMAIL_ADDRESS` (hostname or email address of the credential issuer) and `x-google-jwks_uri: URI` (the provider's public key set, used to validate the JWT signature) are used in the `securityDefinitions` section. `x-google-jwks_uri` (OpenAPI 2.0) or `jwksUri` (OpenAPI 3.x) is required. Two asymmetric public key formats are supported.

JWK set format:

```yaml
x-google-jwks_uri: "https://YOUR_ACCOUNT_NAME.YOUR_AUTH_PROVIDER_URL/.well-known/jwks.json"
```

X509 format:

```yaml
x-google-jwks_uri: "https://www.googleapis.com/service_accounts/v1/metadata/x509/securetoken@system.gserviceaccount.com"
```

For a symmetric key format, set the URI of a file that contains the base64url-encoded key string.

### `x-google-jwt-locations`

```yaml
x-google-jwt-locations:
  # Expect header "Authorization": "MyBearerToken <TOKEN>"
  - header: "Authorization"
    value_prefix: "MyBearerToken "
  # expect header "jwt-header-foo": "jwt-prefix-foo<TOKEN>"
  - header: "jwt-header-foo"
    value_prefix: "jwt-prefix-foo"
  # expect header "jwt-header-bar": "<TOKEN>"
  - header: "jwt-header-bar"
  # expect query parameter "jwt_query_bar=<TOKEN>"
  - query: "jwt_query_bar"
```

To keep only a subset of the default locations, list them explicitly, for example only the `Authorization` header with the `"Bearer "` prefix:

```yaml
x-google-jwt-locations:
  # Support the default header "Authorization": "Bearer <TOKEN>"
  - header: "Authorization"
    value_prefix: "Bearer "
```

### `x-google-audiences`

```yaml
securityDefinitions:
  google_id_token:
    type: oauth2
    authorizationUrl: ""
    flow: implicit
    x-google-issuer: "https://accounts.google.com"
    x-google-jwks_uri: "https://www.googleapis.com/oauth2/v1/certs"
    x-google-audiences: "848149964201.apps.googleusercontent.com,841077041629.apps.googleusercontent.com"
```

### `x-google-management` (metrics and quota)

```yaml
x-google-management:
  metrics:
    - name: read-requests
      displayName: Read requests
      valueType: INT64
      metricKind: DELTA
```

```yaml
quota:
  limits:
    - name: read-requests-limit
      metric: read-requests
      unit: 1/min/{project}
      values:
        STANDARD: 5000
```

```yaml
x-google-quota:
  metricCosts:
    read-requests: 1
```

Full example with read and write metrics, limits and a method that uses `x-google-quota`:

```yaml
x-google-management:
  metrics:
    # Define a metric for read requests.
    - name: "read-requests"
      displayName: "Read requests"
      valueType: INT64
      metricKind: DELTA
    # Define a metric for write requests.
    - name: "write-requests"
      displayName: "Write requests"
      valueType: INT64
      metricKind: DELTA
  quota:
    limits:
      # Rate limit for read requests.
      - name: "read-requests-limit"
        metric: "read-requests"
        unit: "1/min/{project}"
        values:
          STANDARD: 5000
      # Rate limit for write requests.
      - name: "write-request-limit"
        metric: "write-requests"
        unit: "1/min/{project}"
        values:
          STANDARD: 5000

paths:
  "/echo":
    post:
      description: "Echo back a given message."
      operationId: "echo"
      produces:
      - "application/json"
      responses:
        200:
          description: "Echo"
          schema:
            $ref: "#/definitions/echoMessage"
      parameters:
      - description: "Message to echo"
        in: body
        name: message
        required: true
        schema:
          $ref: "#/definitions/echoMessage"
      x-google-quota:
        metricCosts:
          read-requests: 1
      security:
      - api_key: []
```

### `x-google-api-name`

When a service contains more than one API, name each API with `x-google-api-name` and version each independently. Producer API in `producer.yaml`:

```yaml
swagger: 2.0
host: api.example.com
x-google-api-name: producer
info:
  version: 1.0.3
```

Consumer API in `consumer.yaml`:

```yaml
swagger: 2.0
host: api.example.com
x-google-api-name: consumer
info:
  version: 1.1.0
```

Deploy the two OpenAPI documents jointly:

```bash
gcloud api-gateway api-configs create API_CONFIG_ID \
  --api=my-api \
  --openapi-spec="producer.yaml,consumer.yaml" \
  --project=my-project-id
```

## Options / Props

### `x-google-backend` fields

| Name | Type | Description |
|---|---|---|
| `address` | URL | Required. The URL of the target backend. The scheme must be `http` or `https`. When routing to remote backends (Serverless), set the address with scheme `https`. |
| `jwt_audience` | string | Optional. The JWT audience used when API Gateway obtains an instance ID token for the backend request. Defaults to match `address`. Required to override only when the backend uses JWT-based authentication and expects a different audience; for backends on App Engine or with Identity-Aware Proxy (IAP) you must override it (they use their OAuth client ID as the audience). |
| `disable_auth` | bool | Optional. Prevents API Gateway from obtaining an instance ID token and attaching it to the request. Set `true` when the backend allows unauthenticated invocations, or needs the original `Authorization` header and cannot use `X-Forwarded-Authorization`. |
| `path_translation` | `APPEND_PATH_TO_ADDRESS` \| `CONSTANT_ADDRESS` | Optional. Path translation strategy. Defaults to `APPEND_PATH_TO_ADDRESS` when `x-google-backend` is at the top level and `CONSTANT_ADDRESS` when at the operation level. If `address` is missing, it remains unspecified and does not occur. |
| `deadline` | double | Optional. Seconds to wait for a full response. Default `15.0`. Omit it, or set `0` or a negative value, to use the default. Configurable up to `3600` seconds; a non-streaming gateway enforces a lower maximum of `600` seconds, rejecting a higher deadline at gateway create or update rather than at API config create. On an SSE or chunked-transfer endpoint the deadline bounds the entire stream; on a gRPC or WebSocket endpoint it bounds the gap between messages. |
| `protocol` | `http/1.1` \| `h2` | Optional. Protocol used to send requests to the backend. Default `http/1.1` for HTTP and HTTPS backends. `h2` is recommended for Google Cloud Serverless backends and secure HTTP backends that support HTTP/2. gRPC: you must set `h2`. WebSockets: you must use `http/1.1`. SSE and incremental response delivery: either; `h2` recommended. |

Only one of `jwt_audience` and `disable_auth` should be set. If an operation uses `x-google-backend` without either, `jwt_audience` defaults to match `address`; if `address` is not set, `disable_auth` is set to `true`.

### Path translation strategies

| Strategy | OpenAPI path / request path | Target request URL |
|---|---|---|
| `APPEND_PATH_TO_ADDRESS`, `address: https://my-project-id.appspot.com/BASE_PATH` | `/hello/{name}` / `/hello/world` | `https://my-project-id.appspot.com/BASE_PATH/hello/world` |
| `APPEND_PATH_TO_ADDRESS` (no path parameters) | `/hello` / `/hello` | `https://my-project-id.appspot.com/BASE_PATH/hello` |
| `CONSTANT_ADDRESS`, `address: https://us-central1-my-project-id.cloudfunctions.net/helloGET` | `/hello/{name}` / `/hello/world` | `https://us-central1-my-project-id.cloudfunctions.net/helloGET?name=world` |
| `CONSTANT_ADDRESS` (no path parameters) | `/hello` / `/hello` | `https://us-central1-my-project-id.cloudfunctions.net/helloGET` |

### `x-google-jwt-locations` elements

| Element | Description |
|---|---|
| `header/query` | Required. The name for the header containing the JWT, or the name for the query parameter containing the JWT. |
| `value_prefix` | Optional. For header only. When set, its value must match the prefix of the header value containing the JWT. |

### `x-google-management.metrics` elements

| Element | Description |
|---|---|
| `name` | Required. Name that uniquely identifies the metric, typically the request type (for example `read-requests`). |
| `displayName` | Optional, but recommended. Text shown on the Quotas pages; maximum 40 characters. The unit of the associated quota limit is appended in the Google Cloud console (for example "Read requests per minute per project"). If not specified, "unlabeled quota" is displayed. |
| `valueType` | Required. Must be `INT64`. |
| `metricKind` | Required. Must be `DELTA`. |

### `x-google-management.quota.limits` elements

| Element | Description |
|---|---|
| `name` | Required. Unique within the service; letters, numbers and `-`; maximum length 64 characters. |
| `metric` | Required. Must match a metric `name`; otherwise you get an error when you deploy the OpenAPI document. |
| `unit` | Required. Only `1/min/{project}` is supported: enforced per project, usage reset every minute. |
| `values` | Required. `STANDARD: <integer>`, the maximum number of requests per minute per project. |

### `x-google-quota` elements

| Element | Description |
|---|---|
| `metricCosts` | Key-value pairs `"YOUR-METRIC-NAME": METRIC-COST`. The name must match a defined metric. The integer cost is added to the metric on each request: with a limit of 1000, cost 1 allows 1000 requests per minute and cost 2 allows 500. Methods without `x-google-quota` have no quota limits. |

## Notes

- `x-google-allow: all` lets unconfigured calls through without an API key or user authentication, so API key and authentication rules and backend path routing need extra care. The source recommends case-sensitive routing in the backend so a request such as `/Widgets` that is not listed returns `404`.
- When `basePath` is configured as well, `x-google-allow` applies only to URL paths prefixed by the `basePath` value.
- `disable_auth: true` means API Gateway does not attach an instance ID token, so the backend must authenticate callers itself. With `jwt_audience`/default behavior, API Gateway copies an existing `Authorization` header to `X-Forwarded-Authorization` and overrides `Authorization` with the instance ID token; the backend must verify the JWT in `X-Forwarded-Authorization` because API Gateway does not verify it when authentication methods are not configured. If authentication is configured, the source prefers the `X-Endpoint-API-UserInfo` header.
- Source inconsistency: the source says "prefer to use the `X-Endpoint-API-UserInfo` header to retrieve the verified JWT payload" (and links to the Cloud Endpoints page); the API Gateway authentication pages (https://docs.cloud.google.com/api-gateway/docs/authenticating-users-jwt, https://docs.cloud.google.com/api-gateway/docs/authenticate-service-account) say "API Gateway will send the authentication result in the `X-Apigateway-Api-Userinfo`" header (see [authenticating-users-jwt.md](../api-gateway-auth-ops/authenticating-users-jwt.md)).
- A Cloud Run backend can restrict unauthenticated invocations by revoking `roles/run.invoker` from `allUsers` and granting `roles/run.invoker` to the API Gateway runtime service account.
- Long deadlines can overload the proxy with TCP connections when the backend is slow; short deadlines can make expensive requests fail consistently (source warning).
- Requests API Gateway sends to `x-google-jwks_uri` or `jwksUri` contain the `x-forwarded-proto` header. If `x-google-jwt-locations` is specified, all default locations (the `Authorization` header with `Bearer ` prefix, `X-Goog-Iap-Jwt-Assertion`, and the `access_token` query parameter) are ignored. `x-google-audiences` takes a single comma-separated string with no spaces; if absent, the JWT `aud` must match the `host` field.
- The source shows a Beta notice ("Pre-GA Offerings Terms") between the `x-google-audiences` section and the `x-google-management` section; the twin does not state which feature it applies to.
- Quota caution: API Gateway applies `metrics` and `quota` to the entire API, not to one API config. Any metric or limit that a new API config declares replaces the definition for the whole API; renaming or removing a metric makes quota-enforced methods of any gateway still serving an earlier API config return HTTP `500`.
- API names (`x-google-api-name`) must match `[a-z][a-z0-9]{0,39}` (40 characters max, lowercase, no symbols). With one API, the API name equals the service name taken from `host`.
- Try the `gcloud api-gateway api-configs create` example in a disposable project first.
- Distance line: IAM roles in general are covered by `gcp-foundation`, and Cloud Run services by `gcp-run`.
- Source: https://docs.cloud.google.com/api-gateway/docs/oasv2-extensions (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [oasv3-extensions.md](./oasv3-extensions.md)
- [migrate-oasv3.md](./migrate-oasv3.md)
- [passing-data.md](./passing-data.md)
- [path-templating.md](./path-templating.md)
- [openapi-limitations.md](./openapi-limitations.md)
