<!-- source: https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/claude-platform/overview (with https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/overview) / last verified: 2026-11-14 -->

# MCP tunnels

Securely connect Claude to MCP servers running in a private network without opening inbound ports: the tunnel's connections start inside your network. There are two separate products, and you set up a tunnel for each one where you want to use a server:

| Product | For | Status |
| --- | --- | --- |
| Claude Platform (this page) | Apps and agents built with the Messages API or Managed Agents | Research preview, request access |
| Claude Enterprise ([claude-enterprise-overview.md](./claude-enterprise-overview.md)) | Organization members who work in claude.ai | Available on the Enterprise plan, access through your Anthropic account team |

## Signature / Usage

```bash
curl https://api.anthropic.com/v1/messages \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: mcp-client-2025-11-20" \
  -d '{
    "model": "claude-opus-5-6",
    "max_tokens": 1000,
    "messages": [{"role": "user", "content": "Use the hello tool to greet tunnel."}],
    "mcp_servers": [
      {
        "type": "url",
        "url": "https://echo.YOUR_TUNNEL_DOMAIN_HERE/mcp",
        "name": "echo"
      }
    ],
    "tools": [{"type": "mcp_toolset", "mcp_server_name": "echo"}]
  }'
```

## Options / Props

| Network requirement | Destination | Port / protocol | Used during |
| --- | --- | --- | --- |
| Setup component | `api.anthropic.com` | 443 TCP | Provisioning and token rotation |
| cloudflared | Tunnel edge (`198.41.192.0/19`, `2606:4700:a0::/44`) | 7844 TCP and UDP | Runtime |
| Proxy | Your upstream MCP servers | As configured | Runtime |

| Security layer | Protects against |
| --- | --- |
| Outer mTLS + IP validation (Anthropic ↔ transport provider) | Unauthorized clients reaching the tunnel |
| Inner TLS (Anthropic backend ↔ your proxy) | Payload inspection by transport provider/intermediary |
| OAuth on each MCP server | Unauthorized use of MCP tools by authenticated tunnel traffic |

## Notes

- Source: https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/claude-platform/overview (fetched 2026-12-23; changed points updated, rest of page last verified 2026-11-14)
- Source: https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/overview (fetched 2026-12-23; product selection page)
- If the server is already reachable from the internet, connect to it directly instead of using a tunnel.
- Availability: research preview on Claude API only (Messages API and Managed Agents), every model; not eligible for zero data retention or HIPAA. Applicable endpoint: `/v1/tunnels`.
- Beta header for the Messages API: `mcp-client-2026-11-21`, `mcp-client-2026-09-15` or `mcp-client-2025-11-20` (the MCP connector header, separate from the `mcp-tunnels-2026-06-22` beta of the Tunnels API).
- Make the Messages API request in the tunnel's workspace, with one of: a CLI sign-in token for that workspace; a Workload Identity Federation token for it with the `workspace:inference` or `workspace:developer` scope; a Developer API key scoped to that workspace; or an organization-scoped Developer API key with the `anthropic-workspace-id` header set to it. The `workspace:manage_tunnels` scope does not grant access to the Messages API.
- URL path depends on the upstream server (FastMCP `streamable-http` serves `/mcp`; others may use `/`); the proxy forwards the path untouched.
- Setup authentication, choose one: programmatic (Workload Identity Federation; needs a registered OIDC issuer and a federation rule with the `workspace:manage_tunnels` scope; stack mints short-lived tokens, fetches the tunnel token, generates and registers the CA certificate) or manual (tunnel token from the Console plus a server certificate signed by a CA you register). Helm's setup hook can also create the tunnel.
- Anthropic does not connect to a tunnel until a CA certificate is registered. If an attacker gets your tunnel token and a TLS private key they could impersonate your proxy and read payloads. Cloudflare acts as a subprocessor and sees only connection metadata (egress IP, host fingerprint, timing/byte-volume, `*.tunnel.anthropic.com` subdomain).
- In the Console, tunnels with at least one active certificate appear at the top of the MCP server dropdown (Sessions page, Create new agent); supply Subdomain and Path.

- Tunnel stack = two containers you run in-network: `cloudflared` (outbound-only connector) + `mcp-proxy` (terminates inner TLS, validates upstream IPs, routes by hostname).
- Each MCP server gets a hostname under your tunnel domain (`<subdomain>.<your-tunnel-domain>`); attach it to a Managed Agent session in the Console or pass it to the Messages API `mcp_servers` array.
- Runs on Cloudflare's network as a third-party transport provider (no uptime/support commitment); Cloudflare cannot read payloads but can observe egress IP, host fingerprint, connection timing/byte-volume, and the tunnel subdomain.
- Tunnels created through the Console are not available as connectors in claude.ai.
- The tunnel carries encrypted traffic but does not itself authenticate to the upstream MCP server — configure the server's own OAuth/bearer auth independently.
- This is the Claude API's MCP-consumption transport layer. Claude Code's own MCP configuration is a separate topic — see `anthropic-claude-code-extend`.

## Related

- [concepts.md](./concepts.md)
- [quickstart.md](./quickstart.md)
- [console.md](./console.md)
- MCP connector (`mcp-connector` category)
