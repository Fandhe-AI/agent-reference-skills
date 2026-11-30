---
source: https://docs.cloud.google.com/api-gateway/docs/mcp-overview
---

# Model Context Protocol overview (API Gateway)

API Gateway can act as a remote Model Context Protocol (MCP) server so that existing REST APIs are exposed to AI agents and LLMs without rewriting backends. This feature is in Preview (subject to the "Pre-GA Offerings Terms"; Pre-GA features are available "as is" and might have limited support). The gateway proxies MCP JSON-RPC messages into standard HTTP REST requests toward the existing backend, using an OpenAPI 3.x specification with custom extensions.

## Signature / Usage

### Request flow

The canonical path for MCP requests is `<basepath>/mcp`, where `<basepath>` is derived from the gateway's URL or `x-google-endpoint` configuration (for example `POST /mcp`, or `POST /v1/mcp` if a version prefix is used).

1. An MCP client sends a JSON-RPC request to the gateway's MCP endpoint.
2. The gateway validates the request and checks authentication.
3. The gateway inspects the payload to determine which tool is being called.
4. The gateway translates the MCP payload into a standard HTTP request (path, parameters, body) based on the mapping defined in the API config.
5. The gateway forwards the request to the backend service.
6. The backend returns a standard HTTP response.
7. The gateway translates the HTTP response back into an MCP JSON-RPC response.

### Discovery through API hub and Agent Registry

If the gateway is integrated with API hub, an MCP-enabled gateway is published to API hub as an MCP server with additional MCP-specific metadata, and it also appears in Agent Registry automatically. Gateways without MCP enabled publish standard API metadata only. No separate registration step is needed. To query Agent Registry, enable its API in your project:

```bash
gcloud services enable agentregistry.googleapis.com
```

## Options / Props

### Supported features (Public Preview)

| Feature | Detail |
|---|---|
| Remote MCP server | Receives MCP requests over HTTP (POST) |
| OpenAPI 3.x integration | MCP configuration is derived from the OpenAPI 3.x specification using custom extensions |
| `initialize` | Establishes protocol version and capabilities |
| `notifications/initialized` | Acknowledges the handshake |
| `tools/list` | Lets clients discover available tools and their schemas |
| `tools/call` | Lets clients invoke a tool with arguments |

### Limitations

| Limitation | Detail |
|---|---|
| Resources and prompts | `resources/*` and `prompts/*` are not supported |
| Transport | Stdio transport is not supported |
| OpenAPI version | OpenAPI 2.0 is not supported (OpenAPI 3.x only) |
| Streaming | Streaming or long-running tool calls are not supported |
| Model Routing | MCP and Model Routing cannot be enabled in the same API config: if `x-google-api-management.mcp` is enabled, `x-google-model-router` cannot be used |

## Notes

- All other MCP methods (such as `resources/*` or `prompts/*`) are not supported and return JSON-RPC error code `-32601`.
- Use cases named by the source: expose existing REST APIs as MCP tools without changing backend code, select tools per operation (choose which API paths and methods are exposed), and protect the tool surface with existing API Gateway security policies (API keys or OAuth).
- For the complete list of technical limits the source points to the OpenAPI 3.x feature limitations page (`https://docs.cloud.google.com/api-gateway/docs/openapi-v3-limitations#mcp-limitations`).
- Boundary: the API hub entries produced for MCP-enabled gateways are described from the API Gateway side here; API hub itself has its own categories in this skill. Agent Registry is covered by `gcp-agent-platform`; MCP on Apigee is covered by `gcp-apigee`.
- Source: https://docs.cloud.google.com/api-gateway/docs/mcp-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [mcp-configure.md](./mcp-configure.md)
- [get-started-api-hub.md](./get-started-api-hub.md)
- [streaming-configure.md](./streaming-configure.md)
- [model-routing-overview.md](./model-routing-overview.md)
