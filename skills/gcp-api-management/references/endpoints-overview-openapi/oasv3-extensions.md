---
source: https://docs.cloud.google.com/endpoints/docs/openapi/oasv3-extensions
---

# Endpoints extensions for OpenAPI 3.x

Google-specific extensions to the OpenAPI specification 3.x that configure the gateway: API management settings, authentication, quota limits and backends. Examples are YAML; JSON is also supported.

## Signature / Usage

### `x-google-endpoint`: base path on the server

Only one server entry can use `x-google-endpoint`. The base path set on that server is used for the API; this sets `v1` as the base path:

Adapted (not in the official docs): the host is written `API_NAME.endpoints.PROJECT_ID.cloud.goog`, the Endpoints `cloud.goog` service name form, instead of the source's `API_NAME.apigateway.PROJECT_ID.cloud.goog`.

```yaml
servers:
  - url: https://API_NAME.endpoints.PROJECT_ID.cloud.goog/v1
    x-google-endpoint: {}
```

## Options / Props

### `x-google-api-management` (required, at the document root)

| Field | Type | Required | Default | Description |
|---|---|---|---|---|
| `metrics` | `map[string]Metric` | No | Empty | Define metrics to enforce quota limits. |
| `quota` | `map[string]Quota` | No | Empty | Specify quota limits for your service. |
| `backends` | `map[string]Backend` | No | Empty | Configure backend services. |
| `apiName` | `string` | No | Empty | Associate a name with the operations defined in the OpenAPI document. |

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

### `Backend` (you must set either `jwtAudience` or `disableAuth`)

| Field | Type | Required | Default | Description |
|---|---|---|---|---|
| `address` | `string` | No | Empty | Specify the URL of the backend. |
| `jwtAudience` | `string` | No | Empty | By default, Endpoints will create the instance ID token with a JWT audience that matches the address field. Manually specifying `jwt_audience` is only required when the target backend uses JWT-based authentication and the expected audience is different than the value specified in the address field. For remote backends deployed on App Engine or with IAP, you must override the JWT audience. App Engine and IAP use their OAuth client ID as the expected audience. |
| `disableAuth` | `bool` | No | `False` | Prevent the data plane proxy from obtaining an instance ID token and attaching it to the request. |
| `pathTranslation` | `string` | No | `APPEND_PATH_TO_ADDRESS` or `CONSTANT_ADDRESS` | Path translation strategy when proxying to the backend. When `x-google-backend` is set at the top level, the default is `APPEND_PATH_TO_ADDRESS`. When set on an operation, the default is `CONSTANT_ADDRESS`. |
| `deadline` | `double` | No | `15.0` | Number of seconds to wait for a full response from a request. Responses that exceed this deadline time out. |
| `protocol` | `string` | No | `http/1.1` | Protocol for sending a request to the backend. Supported values include `http/1.1` and `h2`. |

### `x-google-auth` (optional, within a Security Scheme Object)

| Field | Type | Required | Default | Description |
|---|---|---|---|---|
| `issuer` | `string` | No | Empty | Issuer of a credential. Values can be a hostname or email address. |
| `jwksUri` | `string` | No | Empty | URI of the provider's public key set to validate the JSON Web Token signature. |
| `audiences` | `[string]` | No | Empty | Audiences that the JWT `aud` field must match during JWT authentication. |
| `jwtLocations` | `[JwtLocations]` | No | Empty | Customize locations for the JWT token. By default, a JWT passes in the `Authorization` header (prefixed by "Bearer "), `X-Goog-Iap-Jwt-Assertion` header, or the `access_token` query parameter. |

### `JwtLocations`

| Field | Type | Required | Default | Description |
|---|---|---|---|---|
| `header` \| `query` | `string` | Yes | N/A | Name of the header containing the JWT, or of the query parameter containing the JWT. |
| `valuePrefix` | `string` | No | Empty | For header only. When set, its value must match the prefix of the header value containing the JWT. |

### `x-google-quota` (optional; top level or per operation)

| Field | Type | Required | Description |
|---|---|---|---|
| `self` | `map[string]int64` | Yes | The `quota` object (`self`) references metrics defined within the object: map a metric (such as `read-requests`) to an amount to increment the metric. Requests are rejected when the metric value meets the quota limit. |

### `x-google-backend` (required; top level or per operation)

| Field | Type | Required | Description |
|---|---|---|---|
| `self` | `string` | Yes | Reference the ID of a backend defined in `x-google-api-management`. |

### `x-google-endpoint` (required; on one entry of `servers`)

| Field | Type | Required | Default | Description |
|---|---|---|---|---|
| `target` | `string` | No |   | Specify the IP address that the host resolves to. |
| `allowCors` | `bool` | No | `false` | Allow CORS requests. |

## Notes

- Setting `allowCors` to `true` enables Cross-Origin Resource Sharing (CORS) for the backend.
- Limitations of these extensions are in the OpenAPI 3.x limitations page of this category.
- Corrected from the official docs: the example writes the server URL as `https://API_NAME.apigateway.PROJECT_ID.cloud.goog/v1`. For Endpoints, the configuration page (https://docs.cloud.google.com/endpoints/docs/openapi/configure-endpoints, retrieved 2026-11-30) gives the `cloud.goog` service name as `YOUR_API_NAME.endpoints.YOUR_PROJECT_ID.cloud.goog` (see [configure-endpoints.md](./configure-endpoints.md)), and the OpenAPI 3.x limitations page uses `https://my-api.endpoints.my-project-id.cloud.goog`; the page uses the `endpoints` form.
- The same extension set is also documented for API Gateway; see the API Gateway pages in `gcp-api-management` for that product.
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/oasv3-extensions (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [openapi-overview.md](./openapi-overview.md)
- [openapi-v3-limitations.md](./openapi-v3-limitations.md)
- [migrate-oasv3.md](./migrate-oasv3.md)
