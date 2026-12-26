---
source: https://antigravity.google/docs/mcp
---

# Model Context Protocol (MCP) in Antigravity

Connect Antigravity to local `stdio` and remote Streamable HTTP MCP servers; manage them from the App, the CLI (`/mcp`, `agy mcp`), the IDE MCP Store, or `mcp_config.json`.

## Signature / Usage

```bash
# Add a local stdio server (use -- before server arguments that start with -)
agy mcp add -e GITHUB_PERSONAL_ACCESS_TOKEN=ghp_xxx github -- npx -y @modelcontextprotocol/server-github

# Add a remote Streamable HTTP server with a custom header
agy mcp add --type http -H "Authorization: Bearer YOUR_API_TOKEN" my-remote-server https://api.example.com/mcp/
```

```json
{
  "mcpServers": {
    "my-remote-server": {
      "serverUrl": "https://api.example.com/mcp/",
      "headers": {
        "Authorization": "Bearer YOUR_API_TOKEN"
      },
      "timeoutSeconds": 600
    }
  }
}
```

## Options / Props

`agy mcp` subcommands (manage `~/.gemini/config/mcp_config.json` from your shell):

| Subcommand | Description |
| --- | --- |
| **`agy mcp add [flags] <name> <commandOrUrl> [args...]`** | Add or update an MCP server in `~/.gemini/config/mcp_config.json`. |
| **`agy mcp remove <name>`** | Remove a configured MCP server. |
| **`agy mcp list`** | List all configured MCP servers with their transport type, status, and command or URL. |
| **`agy mcp enable <name>`** | Enable a disabled MCP server. |
| **`agy mcp disable <name>`** | Disable an MCP server (including plugin-provided servers) without deleting its entry. |

`agy mcp add` flags (before `<name>`):

| Flag | Description |
| --- | --- |
| **`-t`, `--type <stdio\|http>`** | Transport type (`stdio` by default). Targets starting with `http://` or `https://` are detected as `http` automatically. |
| **`-e`, `--env <KEY=value>`** | Set an environment variable for a local `stdio` server (repeatable). |
| **`-H`, `--header <Key: Value>`** | Attach an HTTP request header to a remote `http` server (repeatable; accepts `Key: Value` or `Key=Value`). |
| **`--`** | Stop flag parsing so commands or arguments starting with `-` are passed to the `stdio` server executable. |

`/mcp` keyboard controls (CLI MCP Manager panel):

| Key | Action |
| --- | --- |
| ↑ / ↓ | Select a configured or plugin MCP server. |
| Enter | Open the inline action menu for the selected server, or confirm the highlighted action. |
| ← / → | Cycle through actions: **Restart** (reconnect and reload, or enable and start a disabled server); **Disable** / **Enable** (toggle the `disabled` state in `mcp_config.json`); **Authenticate** (start the interactive OAuth sign-in in your browser, or copy the authorization URL in remote terminals, and paste the authorization code in the CLI); **Sign Out** (clear the stored OAuth token; confirm with y or cancel with n). |
| Esc | Close the inline action menu or exit the `/mcp` panel. |

## Notes

- Available on: Antigravity App, Antigravity CLI, IDE extensions (VS Code, Visual Studio, Eclipse, JetBrains, Android Studio, Zed, Xcode), Antigravity IDE.
- Antigravity App: **Plugins** (left sidebar) > **Installed** > **MCP Servers** section (hidden in the **Knowledge Work** interface layout); **Add MCP Server** (**+**) opens a searchable list (click **Add**). For a custom remote server, click **+ Custom** next to the search field, enter the `https://` **Server URL**, click **Continue**, confirm or edit the **Name**, leave **OAuth client** on **Automatic** (Dynamic Client Registration, CIMD, and servers without OAuth) or choose **Your own OAuth client** for a **Client ID** and optional **Client secret** (redirect URI `https://antigravity.google/oauth-callback`), optionally **+ Add extra header**, and click **Add**; if it appears unauthenticated, click **Authenticate**; manage a server via **More actions** (**⋮**) > **Restart**, **Disable**, or **Delete**; **Copy Config File Path** in the section header finds the configuration file.
- Antigravity CLI: supports local `stdio` processes and remote Streamable HTTP MCP servers. Open the interactive manager with `/mcp`; it lists servers grouped under **Configured** (`~/.gemini/config/mcp_config.json`) and **Plugins** (`~/.gemini/config/plugins`), showing connection status (`✓` connected, `initializing...`, `✗` error, or `-` disabled), authentication badge (`[Authed]` or `[Auth Needed]`), and enabled tools.
- Configuration files: global `~/.gemini/config/mcp_config.json` (all projects) and workspace `<workspace>/.agents/mcp_config.json`. Enabled plugins can add servers via `<plugin-root>/mcp_config.json`.
- Remote MCP servers must use the Streamable HTTP transport; set the endpoint in `serverUrl` (`url` also works). The legacy HTTP+SSE transport and the `httpUrl` and `sseUrl` fields aren't supported.
- Antigravity IDE: use the built-in MCP Store (**…** at the top of the agent side panel > **MCP Servers**; hover a server and click **Install**). For custom servers: **MCP Servers** > **Manage MCP Servers** > **View raw config**, then edit `mcp_config.json` (global `~/.gemini/config/mcp_config.json` or workspace `.agents/mcp_config.json`).
- Antigravity SDK (Python): configure servers programmatically with `mcp_servers=[...]` on `LocalAgentConfig` (`McpStdioServer`, `McpStreamableHttpServer`); the SDK does not automatically load user (`~/.gemini/config/mcp_config.json`) or workspace (`.agents/mcp_config.json`) files.
- Default permission for MCP tools is Ask; allow rules are `mcp(server/tool)`, `mcp(server/*)`, and `mcp(*)` (see permissions.md).
- MCP Apps: an MCP tool can point to a `ui://` HTML resource so the Antigravity App renders an interactive view; other surfaces use the plain-text `content` results (see mcp-apps.md).
- Google Developer Knowledge MCP server example: it searches and reads official Google developer documentation and exposes three tools: `search_documents`, `get_documents`, and `answer_query` (see https://developers.google.com/knowledge/mcp). Install the **Google Developer Knowledge** Marketplace plugin, which bundles the server with a retrieval skill and requires Google Cloud credentials (ADC) or an API key.
- Antigravity's MCP configuration (`mcp_config.json`, `mcpServers`, `serverUrl`) differs from Claude Code (`.mcp.json`; anthropic-claude-code-extend), OpenAI Codex (`config.toml`; openai-codex), OpenCode (opencode-usage), and Gemini CLI (`settings.json`; google-gemini-cli). The protocol itself is specified in mcp-spec.
- Source: https://antigravity.google/docs/mcp (retrieved 2026-12-26)

## Related

- [mcp-config.md](./mcp-config.md)
- [mcp-authentication.md](./mcp-authentication.md)
- [mcp-oauth.md](./mcp-oauth.md)
- [mcp-apps.md](./mcp-apps.md)
- [permissions.md](./permissions.md)
