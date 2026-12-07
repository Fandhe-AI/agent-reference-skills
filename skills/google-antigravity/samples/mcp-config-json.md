---
source: https://antigravity.google/docs/mcp
---

# MCP Servers with mcp_config.json and agy mcp

Register local stdio and remote Streamable HTTP MCP servers for the App, CLI, and IDE, with timeouts and eager tool loading.

## Signature / Usage

Add servers from the terminal:

```bash
# Add a local stdio server (use -- before server arguments that start with -)
agy mcp add -e GITHUB_PERSONAL_ACCESS_TOKEN=ghp_xxx github -- npx -y @modelcontextprotocol/server-github

# Add a remote Streamable HTTP server with a custom header
agy mcp add --type http -H "Authorization: Bearer YOUR_API_TOKEN" my-remote-server https://api.example.com/mcp/
```

Remote server with a raised timeout:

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

Standard structure with one stdio and one remote entry:

```json
{
  "mcpServers": {
    "sqlite-explorer": {
      "command": "node",
      "args": ["/usr/local/bin/sqlite-mcp-server.js"],
      "env": {
        "SQLITE_DB_PATH": "/var/data/app.db"
      }
    },
    "my-remote-server": {
      "serverUrl": "https://api.example.com/mcp/",
      "headers": {
        "Authorization": "Bearer YOUR_API_TOKEN"
      }
    }
  }
}
```

Eager loading for selected tools:

```json
{
  "mcpServers": {
    "sqlite-explorer": {
      "command": "node",
      "args": ["/usr/local/bin/sqlite-mcp-server.js"],
      "env": {
        "SQLITE_DB_PATH": "/var/data/app.db"
      },
      "tools": {
        "read_query": {
          "eager": true
        },
        "list_tables": {
          "eager": true
        }
      }
    }
  }
}
```

## Notes

- Global config is `~/.gemini/config/mcp_config.json`; workspace config is `<workspace>/.agents/mcp_config.json`.
- Remote servers must use Streamable HTTP via `serverUrl` (`url` also works); the legacy HTTP+SSE transport and the `httpUrl` / `sseUrl` fields are not supported.
- Tools are lazy-loaded by default and invoked through `call_mcp_tool`; `"eager": true` registers `mcp_<server>_<tool>` upfront.
- The placeholder token values (`ghp_xxx`, `YOUR_API_TOKEN`) come from the docs; use your own credentials and never commit them.
- MCP configuration for the Python SDK is separate (see the SDK MCP sample). MCP here is configured in Antigravity, not in Claude Code, Codex, or OpenCode (see the anthropic-claude-code-extend, openai-codex, and opencode-usage skills); the protocol is covered by the mcp-spec skill.
- Source: https://antigravity.google/docs/mcp (retrieved 2026-12-07)

## Related

- [MCP](../references/customize/mcp.md)
- [MCP config](../references/customize/mcp-config.md)
- [MCP authentication](../references/customize/mcp-authentication.md)
