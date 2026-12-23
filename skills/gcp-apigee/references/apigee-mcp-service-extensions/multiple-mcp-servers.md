---
source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-mcp/multiple-mcp-servers
---

# Multiple MCP servers per hostname

More than one MCP server can share a hostname, each at its own basepath and served by its own API proxy with `<ProxyOperationMode>MCP</ProxyOperationMode>`. **Apigee only**; Apigee hybrid supports a single MCP server at the fixed `/mcp` basepath on each hostname. Custom basepaths require runtime `1-18-0-apigee-8` or later (check `runtimeVersion` from `GET /v1/organizations/ORG/instances`); on earlier versions only `/mcp` proxies are MCP servers.

## Signature / Usage

A bundle declares an MCP server with three files. `apiproxy/payments-mcp.xml`:

```xml
<APIProxy name="payments-mcp">
  <DisplayName>Payments MCP server</DisplayName>
  <ProxyOperationMode>MCP</ProxyOperationMode>
</APIProxy>
```

`apiproxy/proxies/default.xml`:

```xml
<ProxyEndpoint name="default">
  <HTTPProxyConnection>
    <BasePath>/payments/mcp</BasePath>
  </HTTPProxyConnection>
  <RouteRule name="default">
    <TargetEndpoint>default</TargetEndpoint>
  </RouteRule>
</ProxyEndpoint>
```

`apiproxy/targets/default.xml`:

```xml
<TargetEndpoint name="default">
  <HTTPTargetConnection>
    <URL>https://cymbal.mcp.apigee.internal/payments/mcp</URL>
  </HTTPTargetConnection>
</TargetEndpoint>
```

The example omits CORS and authentication policies, the `oauth-prm-endpoint` proxy and target files, and the `apiproxy/resources/oas/` specification (without it the server has no tools). Attach an authentication policy before deploying the proxy (see [manage-mcp-tool-access.md](./manage-mcp-tool-access.md)). A minimal specification with one tool, `listOrders`:

```yaml
openapi: 3.0.3
info:
  title: Orders tools
  version: 1.0.0
servers:
  - url: https://api.example.com
paths:
  /orders:
    get:
      operationId: listOrders
      responses:
        '200':
          description: OK
```

## Options / Props

### OpenAPI requirements

- Version 3.0.0 to 3.0.3 only. OpenAPI 3.1 and Swagger 2.0 are not supported.
- `servers.url` is the backend base URL, not the MCP basepath. Its host must exactly match an environment group hostname where the proxy is deployed; its path is prefixed to each `paths` entry.
- The tool name comes from `operationId` (generated when missing).

### Rules

- One MCP endpoint basepath per server, plus an optional `/.well-known/oauth-protected-resourceBASEPATH`.
- Basepaths are unique per hostname. A same-environment duplicate is rejected at deployment, a cross-environment MCP duplicate during provisioning; an MCP / non-MCP collision across environments is not rejected (first claim wins).
- A trailing slash and leading double slashes are normalized; the basepath starts with `/` and cannot contain `?` or `#`.
- Tool names are unique across all MCP servers on a hostname.

### Target URL and URL patterns

The target URL is `https://ORG_NAME.mcp.apigee.internalBASEPATH` (bare `mcp.apigee.internal` also works; port omitted or `443`). Its path must equal the normalized basepath, without trailing or doubled slash.

| URL | Pattern | Used by |
|---|---|---|
| MCP client URL | `https://HOSTNAMEBASEPATH` | MCP clients |
| Discovery URL | `https://HOSTNAME/.well-known/oauth-protected-resourceBASEPATH` | Clients finding the authorization server |
| Target URL | `https://ORG_NAME.mcp.apigee.internalBASEPATH` | Apigee, internally |

OAuth 2.0 and OpenID Connect schemes of all MCP servers on a hostname are merged, so they return the same discovery metadata; use different hostnames for distinct metadata.

### Limits

- Capacity is bounded by size, not tool count: OpenAPI file size (per file), MCP proxy bundle size (per proxy) and `tools/list` response size (each server serves its own), shared per organization.
- A custom-basepath proxy can report `READY` a couple of minutes before requests stop returning 404. Poll `tools/list` before sending traffic.

### Migrate an existing `/mcp` proxy

Existing `/mcp` proxies keep working unchanged. Optionally add `<ProxyOperationMode>MCP</ProxyOperationMode>` as a new revision (with the API, deploy with `override=true`), or add a sibling proxy at another basepath with a matching target URL and distinct tool names.

### Troubleshoot HTTP 404

1. Wait for provisioning after `READY`.
2. The hostname is served by the environment group where the proxy is deployed.
3. The basepath spelling is exact (no extra segment).
4. The proxy is deployed to an environment in that group.
5. Discovery path: the proxy includes the `oauth-prm-endpoint` endpoints and some server on the hostname declares an OAuth 2.0 or OpenID Connect scheme.
6. No earlier non-MCP proxy claimed the same basepath on the hostname.

## Notes

- Source inconsistency: this page and the MCP overview give the `tools/list` response size limit per MCP server; the release notes entry of December 7, 2026 says per hostname (https://docs.cloud.google.com/apigee/docs/release-notes, retrieved 2026-12-23). This skill follows the product pages.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-mcp/multiple-mcp-servers (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [apigee-mcp-overview.md](./apigee-mcp-overview.md)
- [manage-mcp-tool-access.md](./manage-mcp-tool-access.md)
