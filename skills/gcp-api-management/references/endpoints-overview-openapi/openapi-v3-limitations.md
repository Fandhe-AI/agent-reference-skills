---
source: https://docs.cloud.google.com/endpoints/docs/openapi/openapi-v3-limitations
---

# OpenAPI 3.x limitations on Endpoints

Feature limitations for using OpenAPI 3.x with Endpoints: the single `x-google-endpoint` server, multi-file rules, relative URLs, the unsupported `x-google-allow`, and the OpenAPI 2.0 limitations that still apply.

## Signature / Usage

### Valid `servers` definitions

```yaml
servers:
  - url: https://my-api.endpoints.my-project-id.cloud.goog
    x-google-endpoint: {}
```

```yaml
servers:
  - url: https://my-api.endpoints.my-project-id.cloud.goog
    x-google-endpoint: {}
  - url: https://example.com
```

### Invalid `servers` definitions

Two servers with `x-google-endpoint`:

```yaml
servers:
  - url: https://my-api-1.endpoints.my-project-id.cloud.goog
    x-google-endpoint: {}
  - url: https://my-api-2.endpoints.my-project-id.cloud.goog
    x-google-endpoint: {}
```

No server with `x-google-endpoint` (a hostname is required):

```yaml
servers:
  - url: https://my-api.endpoints.my-project-id.cloud.goog
```

## Options / Props

### New OpenAPI 3.x limitations

| Area | Limitation |
|---|---|
| Servers | Only the server with the `x-google-endpoint` extension is used for hostname and base path; define it on exactly one server |
| Servers across multiple files | If one file has a server with `x-google-endpoint`, all files must; all such servers must use an identical host and identical `x-google-endpoint` configuration; the base path in the server URL can differ |
| Relative URL | Not supported (a hostname is required) |
| Unsupported extensions | `x-google-allow` |

### Limitations carried over from OpenAPI 2.0

| Area | Limitation |
|---|---|
| Scopes | Can be defined in a security scheme object but ESP or Cloud Endpoints Frameworks don't check them |
| Security requirements with an API key | No alternative (logical OR) requirements when one of the schemes is an API key; conjunctions (logical AND) are supported, so you can require both an API key and OAuth2 |
| Security requirements for OAuth2 | Alternative (logical OR) requirements for different OAuth2 schemes are supported; conjunctions (logical AND) are not, unless the additional requirement is an API key |
| Optional security requirements | An empty requirement (`{}`) is supported for API keys but not for OAuth |
| Security definition validation | An undefined security scheme results in an error and the specification is rejected (OpenAPI 2.0 only produced a warning) |
| URL path templating | Only parameters for entire path segments (delimited by `/`): `/items/{itemId}` is supported, `/items/overview.{format}` is not |
| Root path `/` | Accepted in the document; Extensible Service Proxy rejects requests to the root path; ESPv2 supports it |
| Parameters, schemas, request bodies, types | Ignored by the proxy, which forwards requests; required parameters and types are not enforced; only primitive types in request parameters |
| External type references | Not supported (for example `$ref` to an external URL) |
| Custom port | Not allowed in the `url` of a `servers` object |
| YAML aliases | Maximum of 200 YAML alias nodes |
| Request body | Only one `requestBody` per operation, of a non-repeating type |

## Notes

- Security: for OpenAPI 3.x an undefined security scheme is an error, unlike OpenAPI 2.0 where it was only a warning.
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/openapi-v3-limitations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [oasv3-extensions.md](./oasv3-extensions.md)
- [openapi-limitations.md](./openapi-limitations.md)
- [migrate-oasv3.md](./migrate-oasv3.md)
