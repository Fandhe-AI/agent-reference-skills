---
source: https://docs.cloud.google.com/api-gateway/docs/mcp-configure
---

# Configure Model Context Protocol (API Gateway)

How to configure API Gateway as a remote MCP server from an OpenAPI 3.x specification (MCP is not supported for OpenAPI 2.0). This feature is in Preview (subject to the "Pre-GA Offerings Terms"; Pre-GA features are available "as is" and might have limited support). Enable MCP globally with `x-google-api-management.mcp`, or per operation with `x-google-mcp-tool`.

## Signature / Usage

### Enable MCP globally

```yaml
openapi: 3.0.3
info:
  title: Bookstore API
  version: 1.0.0
x-google-api-management:
  mcp: true
  backends:
    bookstore-backend:
      address: https://bookstore-backend-12345678.us-central1.run.app
```

By default the tool name is the operation's `operationId` and the description is the operation's description or summary. Operations need a backend (`x-google-backend` at operation level or global defaults) to be eligible as MCP tools.

### Configure a tool per operation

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

Set `x-google-mcp-tool: false` to opt an operation out when MCP is globally enabled.

### Authenticate `tools/list` with a JWT

```yaml
x-google-api-management:
  mcp:
    tools-list:
      security:
        myJWT: []
```

### Authenticate `tools/list` with an API key

Clients must send the key in the `x-api-key` HTTP header; `tools/list` does not read API keys from query parameters. A request without a valid key receives a JSON-RPC error and no tool list.

```yaml
x-google-api-management:
  mcp:
    tools-list:
      security:
        api_key: []
components:
  securitySchemes:
    api_key:
      type: apiKey
      name: x-api-key
      in: header
```

### Verify the gateway

Handshake (clients should send `MCP-Protocol-Version` on every later request; if absent the gateway falls back to `2025-03-26`). After it, send `notifications/initialized` (the gateway answers `HTTP 202 Accepted`):

```bash
curl -X POST https://my-gateway-12345.uc.a.run.app/mcp \
  -H "Content-Type: application/json" \
  -d '{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "initialize",
  "params": {
    "protocolVersion": "2025-11-25",
    "capabilities": {},
    "clientInfo": {"name": "demo-client", "version": "1.0.0"}
  }
}'
```

List tools (add `Authorization: Bearer` for a JWT or `x-api-key` for an API key if `tools-list.security` is configured):

```bash
curl -X POST https://my-gateway-12345.uc.a.run.app/mcp \
  -H "Content-Type: application/json" \
  -H "MCP-Protocol-Version: 2025-11-25" \
  -d '{"jsonrpc": "2.0", "id": 2, "method": "tools/list"}'
```

Invoke a tool (include the tokens the underlying REST operation requires):

```bash
curl -X POST https://my-gateway-12345.uc.a.run.app/mcp \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -H "MCP-Protocol-Version: 2025-11-25" \
  -d '{
  "jsonrpc": "2.0",
  "id": 3,
  "method": "tools/call",
  "params": {
    "name": "delete_shelf",
    "arguments": {"shelf": "sci-fi"}
  }
}'
```

### Update exposed tools

API configs are immutable, so `tools/list` is static per deployed API config. Create a new API config, update each gateway, then delete the superseded config:

```bash
gcloud api-gateway api-configs create NEW_CONFIG_ID \
    --api=API_ID \
    --openapi-spec=API_DEFINITION \
    --project=PROJECT_ID \
    --backend-auth-service-account=SERVICE_ACCOUNT_EMAIL
```

```bash
gcloud api-gateway gateways update GATEWAY_ID \
    --api=API_ID \
    --api-config=NEW_CONFIG_ID \
    --location=GCP_REGION \
    --project=PROJECT_ID
```

```bash
gcloud api-gateway api-configs delete OLD_CONFIG_ID \
    --api=API_ID \
    --project=PROJECT_ID
```

### Find MCP calls in request logs

```text
resource.type="apigateway.googleapis.com/Gateway"
jsonPayload.mcp.method="tools/call"
jsonPayload.mcp.tool="TOOL_NAME"
```

## Options / Props

### Configuration validation on upload

| Rule | Detail |
|---|---|
| Location | `x-google-mcp-tool` only at the individual operation level |
| HTTP method | Only `GET`, `POST`, `PUT`, `PATCH`, `DELETE` can be tools |
| Tool name | Must match `[A-Za-z0-9_.-]{1,128}` and be unique across the specification |
| Description | Must resolve to non-empty (operation description, summary, or override); otherwise rejected |
| Security | For `tools/list`, name exactly one scheme under `components.securitySchemes` (JWT or API key); a JWT scheme must also be named in the top-level `security` requirement |

### Authentication by MCP method

| Method | Authentication |
|---|---|
| `initialize`, `notifications/initialized` | Unauthenticated |
| `tools/call` | Same API key / JWT requirements as the underlying operation |
| `tools/list` | Unauthenticated by default; protect it with `tools-list.security` (JWT or API key) |

### Argument mapping to the REST request

| MCP argument | REST request |
|---|---|
| Path and query parameters | Top-level properties of `arguments`, keyed by OpenAPI parameter names |
| Request body | Nested under a single property named `body`, for example `{"body": {"fieldName": "value"}}` |
| Headers | Top-level properties, injected as HTTP headers in the backend call |

### Troubleshooting MCP failures

| Symptom | JSON-RPC code | HTTP status | Meaning and typical fix |
|---|---|---|---|
| Method Not Allowed | n/a | `405` | A non-POST request reached `/mcp`; only `POST` is supported |
| JSON parse error | `-32700` | `400` | Request body is not valid JSON |
| Missing/Invalid Method or ID | `-32600` | `200` | Valid JSON but not a valid JSON-RPC request; check `jsonrpc`, `method`, `id` |
| Method is not supported | `-32601` | `200` | Method outside the supported scope (for example `ping`) |
| Unsupported protocol version | `-32602` | `200` | `protocolVersion` names an unsupported version |
| Missing Protocol Version | `-32602` | `200` | `initialize` params omit `protocolVersion` or it is not a string |
| Unknown tool | `-32602` | `200` | Tool not in the deployed API config; refresh the client tool cache |
| Invalid tool arguments | `-32602` | `200` | Arguments missing or invalid; verify `body` nesting |
| Body too large | `-32000` | `200` | Response payload exceeded size limits |
| Transport body too large | n/a | `413` | Raw HTTP request body exceeded gateway transport limits |
| Server error | `-32000` | `200` | Unparseable backend response; check logs |
| Unauthorized / Forbidden | n/a | `401` / `403` | Authentication failure; the response carries a `WWW-Authenticate` header pointing at protected resource metadata |

## Notes

- Preview. OpenAPI 3.x only; MCP and `x-google-model-router` cannot be combined in one API config.
- Configuring `mcp` as an object (for example to enable `tools/list` authentication) also enables MCP globally for all eligible operations. To avoid exposing everything, opt operations out with `x-google-mcp-tool: false`.
- Permissive defaults (kept as the source writes them): `tools/list`, `initialize` and `notifications/initialized` are unauthenticated by default. The source strongly recommends protecting tool discovery with `tools-list.security`.
- You cannot bind parameters to reserved system headers or headers starting with `x-google-`. The transcoded backend request is indistinguishable from a direct REST request, so backends cannot tell the two apart.
- The `curl` examples keep the source's sample gateway host and protocol version `2025-11-25`; the source also shows the acknowledge-handshake request, omitted here.
- Update rollout: gateways update without downtime, but some requests might briefly reach the previous API config; update each gateway or region separately. The gateway does not emit `notifications/tools/list_changed`, so clients that cache tools must call `tools/list` again.
- Limits: each API is limited to 100 API configs. Create API configs one at a time. Do not delete an API config while a gateway still uses it; if the new config renames or removes quota metrics, gateways on an older config can return HTTP `500` errors until updated.
- Observability: each MCP request has a `jsonPayload.mcp` object with `method` and, for `tools/call`, `tool` (each truncated to 256 bytes). Do not use the request path to find MCP traffic: for a successful `tools/call`, `httpRequest.requestUrl` shows the REST path of the tool's operation. For many MCP errors `jsonPayload.responseDetails` starts with `MCP:` (for example `MCP:unknown_tool`). Protocol and application errors return HTTP 200 with a JSON-RPC error; backend application errors surface as HTTP 200 with `result.isError: true`.
- The delete command removes an API config; try the update flow in a disposable project first.
- Distance: Cloud Logging queries are in `gcp-observability`; Apigee as an MCP server is in `gcp-apigee`.
- Source: https://docs.cloud.google.com/api-gateway/docs/mcp-configure (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [mcp-overview.md](./mcp-overview.md)
- [model-routing-configure.md](./model-routing-configure.md)
- [streaming-configure.md](./streaming-configure.md)
