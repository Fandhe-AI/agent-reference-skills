# MCP Server Setup

Connect external MCP servers (filesystem, GitHub, internal APIs) and control which tools are exposed.

```yaml
# ~/.hermes/config.yaml

mcp_servers:
  # Stdio server — local filesystem access
  project_fs:
    command: "npx"
    args: ["-y", "@modelcontextprotocol/server-filesystem", "/home/user/my-project"]

  # Stdio server — GitHub with tool whitelist
  github:
    command: "npx"
    args: ["-y", "@modelcontextprotocol/server-github"]
    env:
      GITHUB_PERSONAL_ACCESS_TOKEN: "ghp_..."
    tools:
      include: [list_issues, create_issue, search_code]
      prompts: false
      resources: false

  # HTTP server — remote API with token blacklist
  stripe:
    url: "https://mcp.stripe.com"
    headers:
      Authorization: "Bearer sk_..."
    tools:
      exclude: [delete_customer, refund_payment]
```

```bash
# Reload after config changes (inside a session)
/reload mcp

# Expose Hermes itself as an MCP server (official mcp-serve plugin)
hermes plugins install mcp-serve
```

```json
{
  "mcpServers": {
    "hermes": {
      "command": "hermes",
      "args": ["mcp-serve"]
    }
  }
}
```

## Notes

- MCP tools are prefixed to prevent name collisions: `mcp__<server>__<tool>`, e.g. `mcp__github__create_issue` (MCP config reference and source at v1.0.8; the MCP feature page still prints the single-underscore form `mcp_<server_name>_<tool_name>`).
- Prefer whitelists (`tools.include`) for financial or destructive operations.
- `/reload mcp` asks first, because reloading invalidates the provider's prompt cache. `/reload mcp now` reloads without asking, `/reload mcp always` also turns the question off (`approvals.mcp_reload_confirm: false`), and `/reload mcp cancel` reloads nothing.
- Set `enabled: false` to preserve a config block without connecting.
- Ensure `npx` (JS servers) and `uvx` (Python servers) are available in `$PATH`.
- Migration (v0.22 -> v0.23): running Hermes as an MCP server moved from the built-in `hermes mcp serve` to the `mcp-serve` plugin (`hermes plugins install mcp-serve`, then `hermes mcp-serve`). An MCP client configured with `"args": ["mcp", "serve"]` changes them to `["mcp-serve"]`; tool names and parameters are unchanged, and `hermes mcp serve` now prints the new spelling and the install line.
- v1.0.0: the MCP catalog was removed. `hermes mcp install`, `catalog` and `picker` only print the `hermes mcp add` command to use (`install` exits 1); servers installed from the catalog earlier are ordinary `mcp_servers` entries and keep working. The session reload command is `/reload mcp` (v0.23: `/reload-mcp`). `hermes mcp reauth <name>` or `reauth --all` re-authenticates OAuth servers. A scheme-less proxy value such as `proxy.corp:3128` is read as `http://proxy.corp:3128`.
- v1.0.2: a configured OAuth `client_id`/`client_secret` is tied to the authorization server it first signs in with; if the MCP server later points at a different authorization server, Hermes never sends the secret there (it registers a new client, or fails the sign-in if registration is not offered). `hermes mcp remove` clears the tie.
- Source: https://hermesagent.com/docs/user-guide/features/mcp (pinned to v1.0.3, retrieved 2026-12-13; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)
