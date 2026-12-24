---
source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-mcp/apigee-mcp-overview
---

# MCP in Apigee overview

MCP in Apigee exposes your APIs as Model Context Protocol (MCP) tools to agentic applications. It is available for Subscription, Pay-as-you-go, and Evaluation organizations, including Data Residency-enabled organizations, and, starting with Apigee hybrid version `1.17.0`, for Apigee hybrid. The page applies to Apigee and Apigee hybrid; Apigee Edge is documented separately. MCP in Apigee supports JSON-RPC `tools/list` and `tools/call`, and `server/discover` in the stateless MCP protocol.

## Signature / Usage

### Tool argument placement on the backend request

The `in` value of each OpenAPI parameter decides where Apigee puts the argument on the backend request. For example, an operation with one parameter in each of three locations:

```yaml
paths:
  /orders:
    get:
      operationId: listOrders
      parameters:
        - name: X-Session-Id
          in: header
          schema:
            type: string
        - name: tenantId
          in: cookie
          schema:
            type: string
        - name: limit
          in: query
          schema:
            type: integer
```

A `tools/call` request that supplies all three arguments produces a backend request of this shape:

```text
GET /orders?limit=25
X-Session-Id: sess-abc-123
Cookie: tenantId=tenant-xyz-789
```

### Target endpoint and example endpoints

A managed target endpoint (`ORG_NAME.mcp.apigee.internal`) is deployed using a specialized MCP Discovery proxy in your Apigee organization. Endpoints are configured per host or per environment group. Apigee can host several MCP servers on one hostname, each at its own basepath (see [multiple-mcp-servers.md](./multiple-mcp-servers.md)); Apigee hybrid supports a single server at `/mcp`. Example (organization `cymbal`):

| Hostname and MCP basepath | MCP server target endpoint | API proxy | Environment / Environment group |
|---|---|---|---|
| `api.cymbal.com/mcp` | `cymbal.mcp.apigee.internal` | `mcp-api-proxy1` | `prod` / `prod-env-group` |
| `api-internal.cymbal.com/mcp` | `cymbal.mcp.apigee.internal` | `mcp-api-proxy2` | `internal` / `internal-env-group` |
| `api-service.cymbal.com/mcp` | `cymbal.mcp.apigee.internal` | `mcp-api-proxy3` | `dev` / `dev-env-group` |

In Apigee hybrid the target resolves to the in-cluster MCP data plane Service (label `app=apigee-mcp-server`). Supported target URLs: `https://ORG_NAME.mcp.apigee.internal/mcp` (recommended) and `https://mcp.apigee.internal/mcp` (backward compatible).

## Options / Props

### Supported MCP protocol versions

| Protocol | Versions | Supported methods |
|---|---|---|
| Stateless | `2026-07-28` | `server/discover`, `tools/list`, `tools/call` |
| Stateful | `2025-11-25`, `2025-06-18`, `2025-03-26`, `2024-11-05` | `initialize`, `notifications/initialized`, `tools/list`, `tools/call` |

### Headers on stateless requests

| Header | Required for | Value |
|---|---|---|
| `MCP-Protocol-Version` | All methods | `2026-07-28`; must match `_meta`. |
| `Mcp-Method` | All methods | The JSON-RPC method, for example `tools/list`; must match `method` in the body. |
| `Mcp-Name` | `tools/call` only | The tool name; must match `params.name`. Non-ASCII, control characters, leading or trailing whitespace, or the pattern `=?base64?...?=` require the encoding `=?base64?ENCODED_NAME?=`. Do not send with `tools/list` or `server/discover`. |

### Stateless protocol errors

| Condition | HTTP status | JSON-RPC error code | Error message |
|---|---|---|---|
| `MCP-Protocol-Version`, `Mcp-Method`, or `Mcp-Name` header missing | `400` | `-32020` | `Missing HEADER header` |
| Header does not match the body, is empty, or appears more than once | `400` | `-32020` | `Header mismatch: HEADER header does not match request body` |
| Protocol version not supported (`data` has `requested` and `supported`) | `400` | `-32022` | `Unsupported protocol version` |
| `clientCapabilities` missing from `_meta` | `400` | `-32602` | `Missing io.modelcontextprotocol/clientCapabilities in _meta` |
| `clientCapabilities` is not a JSON object | `400` | `-32602` | `io.modelcontextprotocol/clientCapabilities in _meta is not an object` |
| Method not supported in the stateless protocol (for example `initialize`, `notifications/initialized`, `ping`, `resources/list`, `resources/read`, `prompts/list`, `subscriptions/listen`) | `404` | `-32601` | `Method METHOD is not supported` |

### Argument placement by OpenAPI `in` value

| OpenAPI `in` value | Where the argument is sent on the backend request |
|---|---|
| `header` | As a request header, named exactly as in the specification. |
| `cookie` | In the `Cookie` header as `name=value`; several cookie parameters are joined with `; `. |
| `query` | In the query string. |
| `path` | Substituted into the request URL path. |

### Limitations

| Scope | Limitation |
|---|---|
| Apigee | MCP tool capacity is bounded by size, not by a fixed tool count: OpenAPI specification file size, MCP proxy bundle size and `tools/list` response size per MCP server. To estimate, deploy a representative subset, divide the `tools/list` response size by the number of tools and compare with the TargetEndpoint `response.payload.parse.limit`. |
| Apigee | MCP tool names must be unique across all MCP servers that serve the same hostname. |
| Apigee | Multiple MCP servers per hostname and custom MCP basepaths need runtime `1-18-0-apigee-8` or later. |
| Apigee | Possible capacity limits in `europe-central2`, `europe-southwest1`, `europe-west9`, `me-central2`; if provisioning fails or never reaches **Deployed**, deploy to an environment in a different region. |
| Apigee | OpenAPI versions 3.0.0, 3.0.1, 3.0.2., 3.0.3 (as written in the source). |
| Apigee | Insights in Apigee API hub is not available for MCP APIs and tools in organizations with VPC-SC enabled. |
| Apigee | GET calls on MCP error responses return `405` (no Server-Sent Events streams). |
| Apigee | Insights in Apigee API hub shows MCP style APIs and MCP resource traffic only on runtime `1-17-0-apigee-6` or later. |
| Apigee | The API style attribute cannot be changed to **MCP** for an API resource that has existing API operations. |
| Apigee hybrid | A single MCP server per hostname at the fixed `/mcp` basepath. |
| Apigee hybrid | Tool count is bounded by OpenAPI file size, MCP proxy bundle size, `tools/list` response size per hostname, and hostnames per environment group (about 10,000 tools per organization at the default response size limit for most specifications). |
| Apigee hybrid | Enabling or disabling MCP triggers a staged canary release of Message Processor pods. |
| Apigee hybrid | One MCP data plane per Apigee organization per cluster (version `1.17.0`). |
| Apigee hybrid | MCP must be enabled uniformly across clusters serving one environment group; otherwise requests to a cluster without MCP get `503 Service Unavailable`. |
| Apigee hybrid | One-way TLS between Message Processor and the MCP data plane (`1.17.0`); from `1.17.4`, mTLS to the ingress gateway can be enabled per environment group and is required for any `tlsMode: MUTUAL` environment group serving MCP tool calls. |

## Notes

- Applies to Apigee and Apigee hybrid; MCP is available for Apigee hybrid starting with version `1.17.0`. Apigee Edge is documented separately.
- Expanded tool capacity (release notes of December 7, 2026; Apigee X, not Apigee hybrid): "Existing deployed MCP proxies retain their previous configuration until you deploy a new proxy revision." Do not assume that the size-based capacity, which replaces the earlier fixed 1,000-tool limit, already applies to a proxy deployed before the change (https://docs.cloud.google.com/apigee/docs/release-notes, retrieved 2026-12-23).
- Protocol selection: Apigee selects the protocol from the request body, not from the `MCP-Protocol-Version` header. A request whose `params._meta` contains `io.modelcontextprotocol/protocolVersion` with a JSON string value is stateless (an unsupported string fails with `-32022`, no fallback); otherwise it is stateful. A request with only an `MCP-Protocol-Version: 2026-07-28` header is stateful and is rejected with HTTP `400` and `-32602`. An `initialize` request for `2026-07-28` or an unsupported version negotiates `2025-11-25`. Apigee hybrid supports the stateless protocol from version `1.17.4` (`1.17.0` through `1.17.3`: stateful only).
- Stateless request body: `params._meta["io.modelcontextprotocol/protocolVersion"]` must be the JSON string `"2026-07-28"` and `params._meta["io.modelcontextprotocol/clientCapabilities"]` must be a JSON object (`{}` if none); `io.modelcontextprotocol/clientInfo` is optional. Send each header once; a repeated header is a mismatch. Stateless requests carry no `Mcp-Session-Id` (ignored if sent) and no `initialize`.
- Stateless results include `"resultType": "complete"`; `tools/list` and `server/discover` results also include `"cacheScope": "public"` and `"ttlMs": 0`. Apigee does not add `x-mcp-header` annotations to tool definitions, so clients do not send `Mcp-Param-NAME` headers.
- A stateful `server/discover` request gets HTTP `200` with JSON-RPC error `-32601`; the HTTP `404` in the table above applies only to stateless requests.
- Cookies: when a call supplies any cookie argument, the `Cookie` header is replaced as a whole by the bound cookies, dropping undeclared cookies from the client request. With no cookie arguments supplied, the `Cookie` header is forwarded unchanged. Declare needed cookies as `cookie` parameters.
- Bound headers replace same-named headers; values are percent-encoded (RFC 3986). Give parameters on one operation distinct names: a name declared with two different `in` values receives one value that is sent to both locations.
- Hybrid security: the in-cluster MCP data plane does not independently authenticate callers in `1.17.0`; every MCP request must arrive through an Apigee MCP proxy that enforces an authentication policy. The source recommends cluster ingress controls (NetworkPolicy, Cilium, Calico, Istio AuthorizationPolicy) so that only Message Processor pods (label `app=apigee-runtime`) reach the MCP Service on TCP `443`. By default the data plane does not verify the ingress gateway certificate.
- Security features of hosted endpoints: OAuth 2.1 and OpenID Connect authentication with Protected Resource Metadata, per-client authorization policies in the MCP Discovery proxy; MCP clients are responsible for human oversight of tool invocations.
- API hub integration: a deployed MCP Discovery Proxy is ingested by API hub with API style **MCP**, operations mapped to tools, and **Semantic Search**. Apigee Analytics can segment MCP traffic and show `tools/list` versus `tools/call` volume.
- Distance line: Model Context Protocol itself is specified in `mcp-spec`; Apigee API hub is covered by `gcp-api-management`; hybrid cluster-side enablement (`enableMcpServer: true`, Helm) is covered by `gcp-apigee-ops`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-mcp/apigee-mcp-overview (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- An MCP proxy deployed before per-location argument placement took effect keeps sending `in: header` and `in: cookie` arguments in the query string until its configuration is regenerated; deploy a new revision to adopt the placement above.
- Source inconsistency: this page gives the `tools/list` response size limit per MCP server (per hostname for Apigee hybrid); the release notes entry of December 7, 2026 says per hostname for Apigee (https://docs.cloud.google.com/apigee/docs/release-notes, retrieved 2026-12-23).

## Related

- [apigee-mcp-quickstart.md](./apigee-mcp-quickstart.md)
- [manage-mcp-tool-access.md](./manage-mcp-tool-access.md)
