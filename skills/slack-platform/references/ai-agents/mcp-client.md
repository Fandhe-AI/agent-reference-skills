---
source:
  - https://docs.slack.dev/ai/slackbot-mcp-client
  - https://docs.slack.dev/ai/slackbot-mcp-client/admin-approval
  - https://docs.slack.dev/ai/slackbot-mcp-client/distributing
---

# Slackbot MCP client

Declare a remote MCP server in a Slack app so Slackbot can discover and invoke its tools.

## Signature / Usage

```json
{
  "oauth_config": {
    "scopes": {
      "bot": ["mcp:connect"]
    }
  },
  "settings": {
    "org_deploy_enabled": true,
    "socket_mode_enabled": false,
    "token_rotation_enabled": false
  },
  "mcp_servers": {
    "dice": {
      "url": "https://1234-56-78-90-0.ngrok-free.app/mcp",
      "auth_type": "no_auth"
    }
  }
}
```

Alternatively use app settings > **Features** > **MCP Servers** (**Name**, HTTPS **URL**, optional **Description**, **Auth Type**); this adds `mcp:connect` automatically and writes the manifest.

## Options / Props

### `mcp_servers.<name>`

| Field | Required | Description |
| --- | --- | --- |
| `url` | Yes | HTTPS endpoint of the server |
| `auth_type` | Yes | `no_auth`, `slack_identity_auth`, `manual_auth`, `dynamic_client_registration` |
| `auth_provider_key` | When `manual_auth` | Entry under `external_auth_providers` |
| `description` | No | Up to 80 characters, shown to users in Slackbot |

### Authentication types

| Method | Use when | Per-user identity | Separate OAuth flow |
| --- | --- | --- | --- |
| No auth | Same responses for everyone | No | No |
| Slack identity | Server maps Slack user/team IDs to features | Yes | No |
| Dynamic Client Registration | Third-party server supports DCR | Yes | Yes |
| Manual OAuth | Server lacks DCR | Yes | Yes |

The sample Slack identity app adds `users:read` and `users:read.email` to fetch profiles, plus a `redirect_url` for its own install flow (see [server implementation](./mcp-client-server.md)). OAuth setups are in [MCP client OAuth](./mcp-client-oauth.md).

### Limits and runtime behavior

| Item | Value |
| --- | --- |
| Transport | Streamable HTTP required (SSE-formatted responses within it are fine); standalone HTTP+SSE and stdio unsupported |
| Tool timeout | 60 seconds, then Slackbot aborts with an error |
| Tools per server | First 1,000 kept in returned order; the rest are silently ignored |
| Active servers per user | 50 |
| Third-party tools | Each read and write call needs user approval: **Allow once**, **Always allow**, **Deny** |
| Unclassified tools | Treated as write; set descriptions and `readOnlyHint` |
| Logs | App settings > **MCP Servers** > **Logs** (collaborator activity only) |

### Description rules

| Rule | Detail |
| --- | --- |
| Content | State what Slackbot can do for the user; omit the app name |
| Length | 80 characters after trimming; whitespace-only counts as empty |
| Updates | Omitting `description` keeps the saved one; `""` (or clearing the field) removes it |
| Marketplace | Adding, changing or removing it requires resubmission |

### Admin approval

| Situation | Behavior |
| --- | --- |
| No approval required | Members install directly; consent screen lists external MCP servers |
| Approval required | Admin reviews scopes and can allow or deny each server |
| After install | **Integrations** > **Installed apps** shows each server as ALLOWED or INACTIVE |
| Adding a server on a different domain | Re-approval required |
| Access control | App-level user access also governs its MCP servers |

### Marketplace submission

| Topic | Requirement |
| --- | --- |
| Scope | Make `mcp:connect` optional when the app has other functionality |
| URL | Valid, passes TLS verification, domain you own or control |
| Tools | Human-readable title, accurate description, `readOnlyHint` on every tool, valid `inputSchema` when parameters exist |
| Tool fetch | **MCP Servers** > row menu > **Tools** > **Fetch Tools** |
| Submission notes | End-to-end example workflow: install, auth, tool call, response |
| MCP Apps | Screenshot in Slackbot; clean desktop iframe; working controls; content matching tool descriptions and limited to the call's output |
| After approval | Keep iframe content consistent; repeated tool failures can trigger auto-off |

## Notes

- Test: ask Slackbot which tools your app offers, or open **Manage** under the **Integrations** tab.
- Connector missing: confirm `mcp:connect` and the server config, then reinstall. Enterprise org-level install is optional (the Marketplace checklist asks for org-level on Enterprise).
- Tools fail to load: auth is probably rejected. Test the endpoint directly:

Adapted (not in the official docs): the `Accept` header required by the MCP Streamable HTTP transport is added.

```bash
curl -X POST \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "Authorization: Bearer TOKEN" \
  -d '{
    "jsonrpc": "2.0",
    "id": 1,
    "method": "initialize",
    "params": {
      "protocolVersion": "2024-11-05",
      "capabilities": {},
      "clientInfo": {"name": "test", "version": "1.0"}
    }
  }' \
  https://mcp.acme.com/mcp
```

- `mcp_server_description_not_allowed`: descriptions are not yet available for that workspace; remove it or retry later.
- Corrected from the official docs: the test request lacks an `Accept` header; the [MCP transport specification](https://modelcontextprotocol.io/specification/2025-06-18/basic/transports) requires one listing `application/json` and `text/event-stream`.
- The source names the settings section both **MCP Servers** and **External MCP Servers** (distribution checklist).

## Related

- [MCP client OAuth](./mcp-client-oauth.md)
- [MCP server implementation](./mcp-client-server.md)
- [Block Kit responses](./mcp-client-block-kit.md)
- [MCP Apps](./mcp-client-mcp-apps.md)
