---
source: https://docs.cloud.google.com/api-gateway/docs/oasv3-extensions
---

# OpenAPI 3.x extensions in API Gateway

Google-specific extensions to the OpenAPI 3.x specification that configure API management settings, authentication methods, quota limits, backend integrations, model routing and MCP in API Gateway. The examples are YAML; JSON is also supported. For OpenAPI 2.0 extensions see the OpenAPI 2.0 extensions page.

## Signature / Usage

### `x-google-api-management` (required, root of the document)

Defines top-level API management settings. Backends are defined here and referenced by `x-google-backend`.

### `x-google-quota`

Used on individual operations (or at the top level) to name the metrics from `x-google-api-management.metrics` that requests affect. It is an object of metric name to integer cost:

```yaml
x-google-api-management:
  metrics:
    read-requests:
      displayName: "Greeter requests"
    write-requests:
      displayName: "Greeter requests by name"
  quota:
    limits:
      read-requests-limit:
        metric: read-requests
        values: 1
# Set at the top-level so this applies to all operations (unless overridden)
x-google-quota:
    read-requests: 1
paths:
  /v1/projects/projectId/pets:
    get:
      # Set at the path level, so it overrides the top level quota
      x-google-quota:
          write-requests: 1
```

### `x-google-backend` (required)

References a backend defined in `x-google-api-management.backends`; the value is a string matching a backend name. You must set it for API Gateway. Define it at the top level, or on an individual operation to override the top-level backend.

Adapted (not in the official docs): added the `https://` scheme to `address`, because the backend address must be a URL whose scheme is `http` or `https` (`https` for serverless backends).

```yaml
x-google-api-management:
  backends:
    my-backend:
      address: https://myapp.run.app
x-google-backend: my-backend
```

### `x-google-model-router` (optional)

References a model router defined in `x-google-api-management.ai.models.routing.routers`. The example below is a fragment (the address contains `...` in the source).

```text
x-google-api-management:
  backends:
    gemini-backend:
      address: https://aiplatform.googleapis.com/v1/...
  ai:
    models:
      routing:
        routers:
          my-router:
            defaultModel:
              backend: gemini-backend
              targetModel: google/gemini-3.5-flash-lite
paths:
  /v1/chat:
    post:
      x-google-model-router: my-router
```

### `x-google-mcp-tool` (optional)

Exposes an operation as an MCP tool and optionally overrides the generated tool name and description. Accepts a boolean or an object.

```yaml
paths:
  /v1/shelves/{shelf}:
    delete:
      operationId: deleteShelf
      summary: Delete a shelf.
      x-google-backend: bookstore-backend
      x-google-mcp-tool:
        name: delete_shelf
        description: "Permanently delete a shelf and every book on it."
```

### `x-google-endpoint` (optional, on a `servers` entry)

Configures the one server entry that carries it. It can enable CORS with `allowCors` and set the base path. The following sets `v1` as the base path:

```yaml
servers:
  - url: https://API_NAME.apigateway.PROJECT_ID.cloud.goog/v1
    x-google-endpoint: {}
```

### `x-google-parameter` (optional, on a `parameter` item)

Used with path templating to select double wildcard matching (`pattern` must be `**`). See the path templating page.

## Options / Props

### `x-google-api-management` fields

| Field | Type | Required | Default | Description |
|---|---|---|---|---|
| `metrics` | `map[string]Metric` | No | Empty | Define metrics to enforce quota limits. |
| `quota` | `map[string]Quota` | No | Empty | Specify quota limits for your service. |
| `backends` | `map[string]Backend` | Yes | Empty | Configure backend services. |
| `apiName` | `string` | No | Empty | Associate a name with the operations defined in the OpenAPI document. |
| `ai` | `AI` | No | Empty | Configure artificial intelligence features, including model routing. |
| `mcp` | `MCP` or `bool` | No | Empty | Enable or configure Model Context Protocol (MCP) features. |

### `Metric`

| Field | Type | Required | Default | Description |
|---|---|---|---|---|
| `displayName` | `string` | No | Empty | Display name of the metric. |

### `Quota`

| Field | Type | Required | Default | Description |
|---|---|---|---|---|
| `limits` | `map[string]QuotaLimit` | No | Empty | Specify quota limits. |

### `QuotaLimit`

| Field | Type | Required | Description |
|---|---|---|---|
| `metric` | `string` | Yes | Reference a metric declared in this OpenAPI document. |
| `values` | `int64` | Yes | Set the maximum value the metric can reach before client requests are denied. |

### `Backends` (required; you must set either `jwtAudience` or `disableAuth`)

| Field | Type | Required | Default | Description |
|---|---|---|---|---|
| `address` | `string` | Yes | Empty | The URL of the backend. |
| `jwtAudience` | `string` | No | Empty | By default the instance ID token is created with a JWT audience that matches `address`. Specify it manually only when the backend uses JWT-based authentication and expects a different audience. For backends on App Engine or with IAP you must override the audience (they use their OAuth client ID). |
| `disableAuth` | `bool` | No | `False` | Prevent the data plane proxy from obtaining an instance ID token and attaching it to the request. |
| `pathTranslation` | `string` | No | `APPEND_PATH_TO_ADDRESS` or `CONSTANT_ADDRESS` | Path translation strategy. With `x-google-backend` at the top level and no `path_translation`, the default is `APPEND_PATH_TO_ADDRESS`; at the operation level the default is `CONSTANT_ADDRESS`. |
| `deadline` | `double` | No | `15.0` | Seconds to wait for a full response. Omit or set `0` to use the default; a negative value is rejected. Configurable up to 3600 seconds; a non-streaming gateway enforces a lower maximum of 600 seconds, rejecting a higher deadline at gateway create or update rather than at API config create. On an SSE or chunked-transfer endpoint the deadline bounds the entire stream; on a gRPC or WebSocket endpoint it bounds the gap between messages. |
| `protocol` | `string` | No | `http/1.1` | Supported values include `http/1.1` and `h2`. gRPC: you must set `h2`. WebSockets: you must use `http/1.1`. SSE and incremental response delivery: either; `h2` recommended. |

### AI model routing

| Object | Field | Type | Required | Description |
|---|---|---|---|---|
| `AI` | `models` | `Models` | No | Configure AI model integrations. |
| `Models` | `routing` | `Routing` | No | Configure model routing settings. |
| `Routing` | `routers` | `map[string]Router` | No | Define named model routers. |
| `Router` | `defaultModel` | `DefaultModel` | Yes | Required fallback destination when a request matches no explicit rule. |
| `Router` | `rules` | `[Rule]` | No | List of explicit model routing rules. |
| `DefaultModel` | `backend` | `string` | Yes | A backend declared in `x-google-api-management.backends`. |
| `DefaultModel` | `targetModel` | `string` | Yes | Target model in the form `<provider>/<model-id>`. For OpenAI-compatible routes, forwarded as the outgoing `model` attribute on fallback. |
| `Rule` | `model` | `string` | Yes | Incoming string matched against the `model` attribute of the client's JSON payload. For OpenAI-compatible routes it is forwarded as the outgoing `model` attribute and must be a valid `<provider>/<model-id>` string. |
| `Rule` | `backend` | `string` | Yes | A backend declared in `x-google-api-management.backends`. |
| `Rule` | `targetModel` | `string` | Yes | Target model in the form `<provider>/<model-id>`; selects provider translation and is echoed back in the response `model` field. |

### MCP

| Object | Field | Type | Required | Description |
|---|---|---|---|---|
| `MCP` | `tools-list` | `ToolsList` | No | Settings for the `tools/list` MCP method. `mcp: true` enables MCP globally for all eligible operations with default settings. |
| `ToolsList` | `security` | `map` | No | Enables authentication on `tools/list`; strongly recommended. Must name exactly one JWT or API key security scheme defined under `components.securitySchemes`. |

### `x-google-mcp-tool` as an object

| Field | Type | Required | Default | Description |
|---|---|---|---|---|
| `name` | `string` | No | The operation's `operationId` | The MCP tool name. Must match `[A-Za-z0-9_.-]{1,128}` and be unique across the specification. |
| `description` | `string` | No | The operation's description, falling back to summary | The MCP tool description; the primary signal an LLM uses for tool selection. |

Boolean form: `true` opts the operation in; `false` opts it out, overriding a global enable.

### `x-google-auth` (optional, inside a Security Scheme Object)

| Field | Type | Required | Default | Description |
|---|---|---|---|---|
| `issuer` | `string` | No | Empty | Issuer of a credential; a hostname or email address. |
| `jwksUri` | `string` | No | Empty | URI of the provider's public key set. Supports JWK set format (for example `https://YOUR_ACCOUNT_NAME.YOUR_AUTH_PROVIDER_URL/.well-known/jwks.json`) and X509 (for example `https://www.googleapis.com/service_accounts/v1/metadata/x509/securetoken@system.gserviceaccount.com`). For a symmetric key, set the URI of a file containing the base64url-encoded key string. |
| `audiences` | `[string]` | No | Empty | Audiences the JWT `aud` field must match. |
| `jwtLocations` | `[JwtLocations]` | No | Empty | Custom JWT locations. Default: `Authorization` header (prefixed by "Bearer "), `X-Goog-Iap-Jwt-Assertion` header, or `access_token` query parameter. |

### `JwtLocations`

| Field | Type | Required | Default | Description |
|---|---|---|---|---|
| `header` \| `query` | `string` | Yes | N/A | Name of the header or query parameter containing the JWT. |
| `valuePrefix` | `string` | No | Empty | For header only. When set, it must match the prefix of the header value containing the JWT. |

### `x-google-endpoint` and `x-google-parameter`

| Extension | Field | Type | Required | Default | Description |
|---|---|---|---|---|---|
| `x-google-endpoint` | `allowCors` | `bool` | No | `false` | Allow CORS requests. Only one `servers` entry can use `x-google-endpoint`. |
| `x-google-parameter` | `pattern` | `string` | Yes | n/a | Must be set to `**`. |

## Notes

- Caution (source): API Gateway applies `metrics` and `quota` to the entire API rather than to one API config. Any metric or limit that a new API config declares replaces the definition for the whole API; renaming or removing a metric makes quota-enforced methods of any gateway that still serves an earlier API config return HTTP `500`.
- MCP and Model Routing cannot be used together in the same API configuration: if `x-google-api-management.mcp` is set, no operation can define `x-google-model-router`.
- `x-google-model-router` and `x-google-mcp-tool` are supported only in OpenAPI 3.x, not OpenAPI 2.0 (Swagger), and only at operation level. `x-google-model-router` is only for operations using `POST`; you cannot specify both `x-google-model-router` and `x-google-backend` on the same operation, nor mix model-routing and non-model-routing operations across paths in one specification.
- `x-google-allow` is not supported in OpenAPI 3.x (see the OpenAPI 3.x limitations page).
- Source inconsistency: the page says "You must set either `jwtAudience` or `disableAuth`" for `Backends`, while the `jwtAudience` description says the audience is created from `address` by default; the `x-google-backend` example sets neither field. The example keeps the source's fields as written.
- Corrected from the official docs: `address: myapp.run.app`. The `address` field is "the URL of the backend", and the OpenAPI 2.0 extension reference (https://docs.cloud.google.com/api-gateway/docs/oasv2-extensions#address, retrieved 2026-11-30) says "The address's scheme must be either `http` or `https`" and, for remote (serverless) backends, "the scheme portion should be `https`".
- `x-google-mcp-tool` and the MCP settings are described as Public Preview limitations on the OpenAPI 3.x limitations page.
- `disableAuth: true` means no instance ID token is attached, so the backend must authenticate callers itself.
- The model router example is shown in a `text` fence because its source block contains `...` in `address`.
- Source: https://docs.cloud.google.com/api-gateway/docs/oasv3-extensions (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [oasv2-extensions.md](./oasv2-extensions.md)
- [openapi-v3-limitations.md](./openapi-v3-limitations.md)
- [migrate-oasv3.md](./migrate-oasv3.md)
- [path-templating.md](./path-templating.md)
- [openapi-overview.md](./openapi-overview.md)
