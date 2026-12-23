---
source: https://developers.cloudflare.com/agents/model-context-protocol/cloudflare/servers-for-cloudflare/
---

# Cloudflare's own MCP servers

Managed remote MCP servers run by Cloudflare, reachable over Streamable HTTP at `/mcp` with OAuth.

## Signature / Usage

Add to an MCP client configuration:

```json
{
	"mcpServers": {
		"cloudflare-api": {
			"url": "https://mcp.cloudflare.com/mcp"
		}
	}
}
```

The client is redirected to Cloudflare to authorize via OAuth and choose permissions. For CI/CD, pass a Cloudflare API token (user or account token) as a bearer token in the `Authorization` header.

### Cloudflare API MCP server

`https://mcp.cloudflare.com/mcp` covers the whole Cloudflare API (over 2,500 endpoints) and the developer documentation through Code Mode: `search` and `execute` to discover and call API endpoints, `docs` to search documentation, and `whoami` to identify the connected user or account. To report a bug, feature request, or workaround to Cloudflare, use the `submit_feedback` tool (when enabled on the server; available in both modes). It uses the search-and-execute Code Mode pattern; generated code runs in an isolated Dynamic Worker sandbox.

| Approach | API tools | Token cost |
|----------|-----------|------------|
| Native MCP (full schemas) | 2,594 | ~1,170,000 |
| Native MCP (required params only) | 2,594 | ~244,000 |
| Code Mode | 2 | ~1,000 |

#### Available tools

`search` and `execute` are separate MCP tools, not methods on a shared `cloudflare` object. Each takes a JSON object with a `code` string containing a JavaScript async arrow function (for example, `async () => ...`). For multi-account sessions, `execute` also accepts an optional `account_id` argument that binds `accountId` inside the sandbox.

| Tool | Purpose | Example arguments |
|------|---------|-------------------|
| `search` | Discovers endpoints and schemas in the local OpenAPI `spec`. Makes no API calls. | `{"code":"async () => spec.paths['/accounts'].get.summary"}` |
| `execute` | Calls the Cloudflare API through `cloudflare.request()` using the connection credentials. | `{"code":"async () => (await cloudflare.request({ method: 'GET', path: '/accounts' })).result"}` |
| `docs` | Searches Cloudflare developer documentation. | `{"query":"List Cloudflare accounts"}` |
| `whoami` | Returns an opaque profile `id` and, if available, a display `email` or `name`. | `{}` |

If your MCP client runs its own Code Mode layer and needs a tool for each API operation, connect to `https://mcp.cloudflare.com/mcp?codemode=false`; `docs` and `whoami` stay available in that mode.

### Product-specific servers (optional)

| Server | Description | URL |
|--------|-------------|-----|
| Documentation | Up-to-date Cloudflare reference | `https://docs.mcp.cloudflare.com/mcp` |
| Container | Sandbox development environment | `https://containers.mcp.cloudflare.com/mcp` |
| Browser Run | Fetch pages, convert to markdown, screenshots | `https://browser.mcp.cloudflare.com/mcp` |
| Digital Experience Monitoring | Insight on critical applications | `https://dex.mcp.cloudflare.com/mcp` |
| Cloudflare One CASB | SaaS misconfiguration checks | `https://casb.mcp.cloudflare.com/mcp` |
| Agents SDK Documentation | Token-efficient Agents SDK docs search | `https://agents.cloudflare.com/mcp` |

### Cloudflare Skills plugin

The source also describes installing the `cloudflare/skills` GitHub plugin (bundles these MCP servers with contextual skills and slash commands). Claude Code installs it from the plugin marketplace:

```txt
/plugin marketplace add cloudflare/skills
```

Other agents use `npx skills add https://github.com/cloudflare/skills` or copy skill folders into the agent's skills directory.

## Notes

- Three different things are called "skills" nearby: (1) the `cloudflare/skills` GitHub plugin above, installed into coding agents; (2) the Agents SDK runtime feature documented in the Agent skills (agents SDK) category (`../agent-skills/overview.md`); (3) this repository's reference skills installed with its own CLI. They are independent.
- Troubleshooting `cloudflare is not defined` in `search`: `search` runs against the local OpenAPI `spec` in a sandbox without network access and does not expose `cloudflare`. Look up paths and schemas in `spec.paths`, then call the endpoint with `cloudflare.request()` inside `execute`; do not reconnect or add permissions.
- Troubleshooting HTTP `401` (`code 1000`) from token verification: `GET /user/tokens/verify` and `GET /accounts/{account_id}/tokens/verify` verify Cloudflare API tokens, not OAuth grants, so with OAuth either always returns `401` even when the MCP connection works (a wrong endpoint for the token type, or a mismatched `account_id`, returns the same error, and the tool error may suggest reconnecting even when the connection is healthy). Do not reconnect. Call `whoami` for the connected profile (`user:<USER_ID>` for OAuth and user API tokens, `account:<ACCOUNT_ID>` for account API tokens); do not pass this profile `id` in API paths (use `GET /accounts` in `execute` for raw account IDs, or the pre-bound `accountId` for single-account sessions); neither `whoami` nor token verification lists effective permissions. With OAuth skip verification: connections start with baseline `user:read` and `account:read` scopes, so `GET /accounts` lists visible accounts but does not confirm access to other operations. With API tokens match the verification endpoint to the token type `whoami` shows.
- If the server can identify a missing OAuth scope and the call is safe to retry, it can return an `insufficient_scope` challenge; approve the prompt if your client supports scope challenge handling, otherwise check the tool error or HTTP `403` (`insufficient_scope`) response for the required scope, then reconnect and grant it (or choose a broader access preset). If the operation does not support OAuth, use an API token with the required permission.
- Treat API tokens as secrets: use a token with only the permissions needed and keep it in a secret store, not in committed MCP config.
- The servers support the MCP 2026-07-28 specification and stateless requests from 2025 Streamable HTTP clients.
- Distance lines: the protocol spec is mcp-spec; connecting these servers from Claude Code is anthropic-claude-code-extend; Claude API MCP connector is anthropic-api-tools-mcp; OpenAI Agents SDK MCP is openai-agents; ChatGPT MCP apps are openai-apps-sdk.
- Telemetry: Cloudflare collects usage data about tool calls and the Cloudflare API requests they send, to find bugs and improve the Cloudflare API MCP server. Refer to the telemetry policy for what is and is not collected: https://github.com/cloudflare/mcp/blob/main/TELEMETRY.md
- Source: https://developers.cloudflare.com/agents/model-context-protocol/cloudflare/servers-for-cloudflare/ (cloudflare-docs commit 548ef49a0, retrieved 2026-12-23)

## Related

- [Build a Code Mode MCP server](./build-codemode-mcp-server.md)
- [Cloudflare Community MCP Server](./community-mcp-server.md)
- [Test a Remote MCP Server](./test-remote-mcp-server.md)
