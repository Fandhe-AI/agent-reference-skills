---
source: https://docs.cloud.google.com/api-gateway/docs/openapi-v3-limitations
---

# OpenAPI 3.x feature limitations

Limitations of OpenAPI 3.x on API Gateway: how `servers` is interpreted, upload size limits, unsupported extensions, Model Context Protocol (MCP) limits during Public Preview, and limitations carried over from OpenAPI 2.0.

## Signature / Usage

### Servers

API Gateway uses a single server object, identified by the `x-google-endpoint` extension, to configure the service. You may define multiple servers, but only the one with `x-google-endpoint` is considered, and only one such server is permitted. A server URL is not required: you can have no servers, or one server with `x-google-endpoint`.

Valid:

```yaml
servers:
  - url: https://example.com
    x-google-endpoint: {}
```

Valid:

```yaml
servers:
  - url: https://example.com
    x-google-endpoint: {}
  - url: https://example2.com
```

Invalid, because it contains multiple `x-google-endpoint` extensions:

```yaml
servers:
  - url: https://example.com
    x-google-endpoint: {}
  - url: https://example2.com
    x-google-endpoint: {}
```

Valid for API Gateway, but API Gateway ignores the server object:

```yaml
servers:
  - url: https://example.com
```

## Options / Props

### New OpenAPI 3.x limitations

| Area | Limitation |
|---|---|
| Servers across multiple files | If you upload multiple OpenAPI files and one file contains a server with `x-google-endpoint`, all files must also have a server with an identical `x-google-endpoint` extension and an identical host in the server URL. The basepath may differ between files. |
| Relative URL | Relative URLs in `servers` are treated as a basepath on their own (for example `url: /v1`), unlike standard OpenAPI. Basepaths must begin with `/`; URLs that have no scheme or do not begin with `/` are rejected. |
| Unsupported extensions | The `x-google-allow` extension is not supported for OpenAPI 3.x. |
| File size limits | Total size limit of 10MB and a file count limit of 50 for uploaded OpenAPI 3.x files. |

### MCP limitations (Public Preview)

| Area | Limitation |
|---|---|
| Tool count | Maximum of 1,000 MCP tools per Gateway. |
| HTTP methods | Only `GET`, `POST`, `PUT`, `PATCH` and `DELETE` can be exposed as MCP tools; `HEAD`, `OPTIONS` and `TRACE` are not supported. |
| Streaming | Server-Sent Events (SSE) streaming of long-running tool calls is not supported. |
| Batch requests | JSON-RPC batch arrays are rejected. |
| Multi-modal payloads | Tool responses are limited to UTF-8 text; binary responses are not supported. |
| Statelessness | Stateless; session identifiers (like `MCP-Session-Id`) are not used or maintained. |
| Unsupported MCP methods | `resources/*`, `prompts/*`, `sampling/*`, `completion/*`, `ping` and `logging/*` are not supported and return JSON-RPC error code `-32601`. |
| Tool annotations | Hints such as `destructiveHint` or `readOnlyHint` are not emitted in tool declarations. |
| CORS preflight | Automated CORS preflight handling (`OPTIONS`) on the `/mcp` path is not managed by the gateway. |
| Model routing | MCP and Model Routing cannot be used in the same API configuration. |
| Empty responses | Operations that return empty bodies, such as HTTP 204 responses, are not supported. |
| Schema discovery | Complex nested object schemas derived from the OpenAPI specification may not render fully or correctly in the `tools/list` discovery response because of a known configuration processing limitation. |
| Tool-list change notifications | The gateway does not emit `notifications/tools/list_changed`; after you deploy a new API config, clients must call `tools/list` again. |

### Limitations carried over from OpenAPI 2.0

| Area | Limitation |
|---|---|
| Scopes | Accepted in a security scheme object but not checked or enforced. |
| API key requirements | Alternative (logical OR) requirements with an API key are supported only if every alternative includes an API key; if any alternative includes an OAuth2 scheme, every alternative must also include one (examples below). Conjunctions (logical AND) are supported, for example API key plus OAuth2 token. |
| OAuth2 requirements | Alternative (logical OR) requirements are supported for different OAuth2 schemes. Conjunctions (logical AND) are not supported unless the additional security requirement is an API key. |
| Optional security | An empty requirement (`- {}`) makes security optional for an API key; not supported for OAuth. |
| Security definition validation | A specification that uses a security requirement without a corresponding definition in the `securityDefinitions` section is rejected. |
| URL path templating | Only whole-segment parameters (for example `/items/{itemId}`); partial segments such as `/items/prefix_{id}_suffix` are rejected. |
| Parameters, schemas, request bodies, types | Accepted but not enforced (for example `required` parameters, array formats); requests are forwarded regardless. Only primitive types are supported in request parameters. |
| External type references | A `$ref` to an external URL is rejected. |
| Custom port | Custom ports are not allowed in `servers.url`. |
| YAML aliases | Maximum of 200 YAML alias nodes per submitted OpenAPI document. |

### API key requirement examples

| Security requirement | Result |
|---|---|
| `[{api_key: [], firebase: []}, {api_key: [], google_id: []}]` | Supported. |
| `[{api_key: []}, {firebase: []}]` | Unsupported. API Gateway rejects this configuration. |
| `[{api_key: [], firebase: []}, {api_key: []}]` | Unsupported. API Gateway accepts this configuration without an error, but requires both an API key and a `firebase` token on every request. |

## Notes

- OpenAPI 2.0 differs for `[{api_key: []}, {firebase: []}]`: it is accepted without an error and the API key requirement is ignored (see [openapi-limitations.md](./openapi-limitations.md)).
- The MCP limitations apply "During Public Preview".
- An empty security requirement (`- {}`) lets callers reach an operation without an API key; unenforced parameters and types mean the backend must validate input.
- Source inconsistency: the "Security definition validation" row refers to the `securityDefinitions` section, which is the OpenAPI 2.0 name; OpenAPI 3.x documents define schemes under `components.securitySchemes` (as the OpenAPI 3.x extensions page uses for `tools-list` security). The text is kept as the source writes it.
- Source: https://docs.cloud.google.com/api-gateway/docs/openapi-v3-limitations (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [oasv3-extensions.md](./oasv3-extensions.md)
- [openapi-limitations.md](./openapi-limitations.md)
- [openapi-overview.md](./openapi-overview.md)
- [migrate-oasv3.md](./migrate-oasv3.md)
