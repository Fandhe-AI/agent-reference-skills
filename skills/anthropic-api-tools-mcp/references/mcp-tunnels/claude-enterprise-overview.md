<!-- source: https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/claude-enterprise/overview, https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/claude-enterprise/limits, https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/claude-enterprise/releases / last verified: 2026-12-23 -->

# MCP tunnels in Claude Enterprise

Lets your organization's members use a private MCP server from claude.ai as a custom connector. This is a separate tunnel from the one for the Messages API and Managed Agents (see [overview.md](./overview.md)).

## Signature / Usage

```mermaid
sequenceDiagram
  accTitle: How a request from Claude reaches an MCP server through a tunnel
  accDescr: The tunnel client connects out from your network to Anthropic. Claude's request then passes through the tunnel client and the proxy to the MCP server. The response returns along the same path.
  participant A as Claude<br/>(at Anthropic)
  participant C as Tunnel client
  participant P as Proxy
  participant M as MCP server

  note over C,M: Inside your network
  C->>A: Connects out and<br/>stays connected
  note over A: A member uses<br/>the connector
  A->>C: Encrypted request
  C->>P: Encrypted request
  note over P: Decrypts the request,<br/>finds the docs route
  P->>M: Request
  M-->>P: Response
  P-->>C: Encrypted response
  C-->>A: Encrypted response
```

An Owner (Owner or Primary Owner) creates a tunnel and its tokens under **Organization settings > Tunnels** in claude.ai, your infrastructure team runs the tunnel stack from Anthropic's published images, and the Owner adds a connector under **Organization settings > Connectors**. With the route name `docs` and the server path `/mcp`, the connector URL is `https://docs.abc123.tunnel.anthropic.com/mcp`.

## Options / Props

| Component | Role |
| --- | --- |
| `tunnel-client` | Opens outbound connections to Anthropic with a connect token |
| `mcp-proxy` | Matches each request's hostname to a route |
| `setup` | Creates the proxy's server certificate and the CA that signs it, adds the CA to the tunnel with a setup token; scheduled runs renew the certificate |

| Credential | Lifetime | Upkeep |
| --- | --- | --- |
| Connect token | 90, 180, or 365 days | An Owner creates a new one, and you replace it |
| Server certificate | 90 days | Helm: the chart schedules renewal. Docker Compose: you schedule renewal |
| Certificate authority (CA) | 5 years | You replace the CA, with a new setup token from an Owner |
| Setup token | 1 or 7 days | An Owner revokes it after setup |

| Maximum | Value |
| --- | --- |
| Tunnels in an organization (not archived) | 10 |
| Routes on a tunnel | 100 (above it, the tunnel client cannot connect and no route works) |
| Tunnel clients on a tunnel | 4 at a time (run 3 at most) |
| CAs on a tunnel (not revoked, including expired) | 2 |
| Connect tokens / setup tokens per tunnel | 20 / 20 (each counts until revoked) |

| Limit for MCP servers | Details |
| --- | --- |
| IP version | The proxy connects over IPv4 only |
| Address ranges | RFC 1918 private ranges by default; another range can be allowed |
| Call length | Up to 240 seconds |
| Interrupted calls | Any call in progress can fail when the tunnel client's connections close; make long-running tools safe to call more than once |
| OAuth sign-in | Each member signs in to the MCP server; auto-connect with Enterprise Managed Auth does not work through a tunnel |

## Notes

- Access: Enterprise plan only, turned on per organization by your Anthropic account team (include your organization ID). Not available under some compliance configurations, such as the HIPAA configuration.
- The tunnel does not authenticate callers, so require authentication (OAuth) on each MCP server. TLS encrypts each request from Anthropic to the proxy; an `http://` route is unencrypted from the proxy to the MCP server.
- Failing to renew the connect token, server certificate or CA before expiry makes requests fail. A token stays valid after the person who created or deployed it leaves, so replace it then.
- Only Claude can send requests to the tunnel domain, so test from Claude, not from a browser or `curl`. The stack can reach Anthropic through an HTTP forward proxy.
- The setup component uses the tunnel certificate API (beta, `anthropic-beta: mcp-tunnels-2026-06-22`) unless you use your own certificates.
- Releases: Anthropic supports Helm chart 3.0.0 and later. 3.0.0 (released December 15, 2026) is chart `tunnel` 3.0.0 with the `tunnel-gateway` v1.0.0 and `tunnel-client` v0.4.9 images (`linux/amd64`, `linux/arm64`).
- Do not mix these pages' instructions with the Claude Platform deployment pages in this category ([deploy-helm.md](./deploy-helm.md), [deploy-compose.md](./deploy-compose.md)); they describe a different stack. An existing claude.ai research preview tunnel needs the official "Upgrading from research preview" steps.
- The other Claude Enterprise tunnel pages (setup, configuration, security, troubleshooting and others) are not included in this skill; see https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/claude-enterprise/overview.
- Source: https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/claude-enterprise/overview (fetched 2026-12-23)
- Source: https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/claude-enterprise/limits (fetched 2026-12-23)
- Source: https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/claude-enterprise/releases (fetched 2026-12-23)

## Related

- [overview.md](./overview.md)
- [security.md](./security.md) (Claude Platform tunnels only; do not apply its steps to a Claude Enterprise tunnel)
