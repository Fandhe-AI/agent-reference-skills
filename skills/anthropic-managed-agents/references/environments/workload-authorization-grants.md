<!-- source: https://platform.claude.com/docs/en/managed-agents/workload-authorization-grants / last verified: 2026-12-10 -->

# Workload authorization grants

Workload authorization grants (WAG) let an agent call an OAuth-protected MCP server under its own identity, not as a user, with no token or secret for you to create, store, or rotate. This is the hosted (Claude API) variant, in beta.

## Signature / Usage

Create a vault, then add a `wag` credential to it. The response's `auth.issuer` is the URL you register with the MCP server's authorization server.

```bash
curl --fail-with-body -sS https://api.anthropic.com/v1/vaults \
  -H "Authorization: Bearer $(ant auth print-credentials --access-token)" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: managed-agents-2026-04-01" \
  -H "content-type: application/json" \
  -d '{"display_name": "Service accounts"}'
```

Add the credential (replace the vault ID, MCP server URL, and scope):

```bash
curl --fail-with-body -sS \
  https://api.anthropic.com/v1/vaults/vlt_011CZkZDLs7fYzm1hXNPeRjv/credentials \
  -H "Authorization: Bearer $(ant auth print-credentials --access-token)" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: managed-agents-2026-04-01" \
  -H "content-type: application/json" \
  -d '{
    "display_name": "Tickets",
    "auth": {
      "type": "wag",
      "mcp_server_url": "https://mcp.example.com/mcp",
      "scope": "tickets:read"
    }
  }'
```

CLI equivalent (pass `auth` with `--auth`; some `ant` releases silently drop `scope` when it comes through standard input):

```bash
ant beta:vaults:credentials create \
  --vault-id vlt_011CZkZDLs7fYzm1hXNPeRjv \
  --display-name Tickets \
  --auth '{type: wag, mcp_server_url: "https://mcp.example.com/mcp", scope: "tickets:read"}'
```

Response `auth` object (copy `issuer`; it identifies your organization in every grant, does not open in a browser, and is shared by all your `wag` credentials):

```json
{
  "type": "wag",
  "mcp_server_url": "https://mcp.example.com/mcp",
  "aud_tenant": null,
  "scope": "tickets:read",
  "issuer": "https://identity.anthropic.com/issuers/iss_abcdefghijklmnopqrstuv"
}
```

## Options / Props

`wag` credential fields (all immutable; to change one, replace the credential):

| Field | Required | Description |
|-------|----------|-------------|
| `type` | yes | `wag` |
| `mcp_server_url` | yes | The server's `https` URL, as declared on the agent |
| `scope` | no | OAuth scopes to request, space-separated. The authorization server decides what to grant; if omitted it applies its default scope or refuses |
| `aud_tenant` | no | Your account identifier on the authorization server (e.g. `acme-prod`); set it if the server requires one, typically with several accounts on one server |

Field limits:

| Field | Maximum | Format |
|-------|---------|--------|
| `mcp_server_url` | 2,047 characters | Default port, public ASCII hostname with no trailing dot, no username or password |
| `scope` | 512 characters, 16 values | OAuth scope values, excluding scopes that Anthropic reserves |
| `aud_tenant` | 256 characters | Printable ASCII with no spaces |

The MCP server URL cannot point to an MCP tunnel. SDK property names follow each language's casing (for example `mcpServerUrl` in Java, `mcpServerURL` in PHP, `MCPServerURL` in Go).

## How it works

1. You add a `wag` credential to a vault; the response includes your issuer URL, which you register with the MCP server's authorization server.
2. When a session calls the MCP server, Anthropic signs a grant: a short-lived JWT identifying the agent and your organization (claims are in the accept page).
3. Anthropic exchanges the grant at the MCP server's authorization server for an access token and calls the MCP server with it.

Use WAG when an agent does not act for any one user (for example, triaging all new support tickets). If an agent acts for a specific user, store that user's token in a vault instead.

## Before you begin

- Access for your organization (beta, by request).
- An MCP server that supports WAG; if you run it yourself, see `./accept-workload-authorization-grants.md`.
- An agent that declares the server (see `../sessions/mcp-connector.md`).
- Permission to create vaults and credentials in the workspace: the `developer` organization role in the Default Workspace, or the Workspace Developer role elsewhere. Authenticate with CLI sign-in, Workload Identity Federation, or a Developer API key; Admin API keys are not supported.

## Set up the credential

1. Create a vault (see `./vaults.md`). A `wag` credential names which server to call, not which agent calls. Agents sharing a vault do not share an identity: each grant carries its own agent ID and each agent gets its own access token.
2. Add the `wag` credential (above). The MCP server's documentation says which optional fields to set.
3. Copy the `issuer` URL from the response.
4. Register the issuer with the authorization server (location depends on the MCP server; look for how it accepts workload authorization grants). You might also need the agent IDs of every agent that calls the server in a multiagent session (an inline agent uses the identity of the session's agent), or a workspace ID (covers every current and future agent in that workspace).
5. Reference the vault at session creation, as with any other vault.

## Check the result

Creating a credential does not contact the server, so test with a session:

1. Send a message that requires one of the server's tools; confirm the tool call if it needs approval.
2. In the session's events, look for an `agent.mcp_tool_result` event with the tool's output. An error means see "If a call fails" below.
3. If the MCP server has logs or a dashboard, check that the call appears under the expected agent.

The validation endpoint for OAuth credentials does not support `wag` credentials.

## Notes

- Beta, available by request; request access for your organization. Beta header `managed-agents-2026-04-01`. Availability: Claude API (beta) on every model. Not eligible for ZDR (except self-hosted Managed Agents under Legacy ZDR) or HIPAA.
- Based on the Workload Authorization Grant draft specification (draft-carleton-workload-authz-grant). For self-hosted Claude Managed Agents servers, see `../self-hosted/workload-authorization-grants.md`.
- How tokens are shared and renewed: Anthropic requests a token the first time a call needs one, and a new one when it nears expiry or the server returns 401. Each agent gets its own token per credential; all sessions of one agent share it. An inline agent or an outcome evaluation uses the token of the session's agent.
- If a call fails: while connecting, the session emits a `session.error` event and the turn continues without the server's tools (`mcp_authentication_failed_error` for a refused grant or token, `mcp_connection_failed_error` when the token endpoint is unavailable). During a tool call, `agent.mcp_tool_result` is emitted with `is_error` set. Send another message to retry. After the authorization server refuses a grant, Anthropic backs off before sending another, even for new sessions; to get a new token immediately, replace the credential. Anthropic limits the grants it signs per organization per minute; beyond the limit, calls needing a new token fail until the next minute.
- Several accounts on one server: your issuer is the same for all accounts. Create one credential per account in separate vaults, each with its own `aud_tenant`; a session uses one credential per server URL, so reference only the vault for the account you want.
- Identity provider control over which agents get access is in beta; mention your provider when you request access.
- Changing a credential: you can update `display_name` and `metadata`, not the `auth` fields. Record the current values, archive or delete the credential, and create a new one. An archived `wag` credential has no `scope`, `aud_tenant`, or `issuer` value.
- Another credential matching the same server follows the normal MCP credential rules (duplicates in one vault, matches across vaults); see `./vaults.md`.
- Source: https://platform.claude.com/docs/en/managed-agents/workload-authorization-grants.md (fetched 2026-12-10)

## Related

- [Accept workload authorization grants](./accept-workload-authorization-grants.md)
- [Vaults](./vaults.md)
- [MCP connector](../sessions/mcp-connector.md)
- [Permission policies](../sessions/permission-policies.md)
- [Self-hosted workload authorization grants](../self-hosted/workload-authorization-grants.md)
- [Self-hosted agent identity](../self-hosted/agent-identity.md)
