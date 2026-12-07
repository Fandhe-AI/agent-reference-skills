---
source: https://antigravity.google/docs/mcp#mcp-configuration-structure
---

# MCP configuration structure, timeouts, and tool loading

The `mcp_config.json` schema, per-server properties, timeout behavior, and lazy vs. eager tool loading.

## Signature / Usage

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

Raising a server's timeout:

```json
{
  "mcpServers": {
    "sqlite-explorer": {
      "command": "node",
      "args": ["/usr/local/bin/sqlite-mcp-server.js"],
      "timeoutSeconds": 600
    }
  }
}
```

Eager tools:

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

## Options / Props

Each server entry under `mcpServers` must specify one transport property (`command` for a local `stdio` server, or `serverUrl` for a remote Streamable HTTP server):

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| **`command`** | `string` | _Required for `stdio`_ | Executable path or command name used to launch a local `stdio` MCP server process. |
| **`serverUrl`** | `string` | _Required for remote_ | Endpoint URL of a remote MCP server that uses the Streamable HTTP transport. You can also use `url`. |
| **`args`** | `string[]` | `[]` | Command-line arguments passed to the `command` executable (`stdio` transport only). |
| **`env`** | `object` | `{}` | Key-value map of environment variables injected into the local `stdio` server process. |
| **`cwd`** | `string` | — | Working directory used when spawning a local `stdio` server process. |
| **`headers`** | `object` | `{}` | Custom HTTP request headers sent with remote `serverUrl` connections (for example, `Authorization` or API key headers). |
| **`authProviderType`** | `string` | — | Built-in authentication provider. Set to `"google_credentials"` to attach Google Application Default Credentials (ADC). |
| **`oauth`** | `object` | — | Manual OAuth 2.0 client credentials (`clientId` and optional `clientSecret`) for remote servers that do not support Client ID Metadata Documents (CIMD) or Dynamic Client Registration (DCR). |
| **`disabled`** | `boolean` | `false` | When `true`, suspends the server connection without removing its configuration from `mcp_config.json`. |
| **`enabledTools`** | `string[]` | — | Allowlist of tool names exposed to the agent from this server. When set, all other tools on the server are hidden. |
| **`disabledTools`** | `string[]` | `[]` | Denylist of tool names withheld from the agent. |
| **`tools`** | `object` | — | Per-tool settings keyed by tool name (`tools.<toolName>`). `eager` (boolean) registers the tool upfront instead of lazily. `background` (`"off"` or `"always"`) controls background execution: `"always"` runs the tool's calls as background tasks, and `"off"` runs them in the foreground. |
| **`timeoutSeconds`** | `integer` | `180` per tool call, `300` to connect | Timeout, in seconds, for connecting to the server and listing its tools, and for each tool call. A negative value, such as `-1`, turns both off. |

## Notes

- Applies to the Antigravity App, CLI, IDE, and a plugin's `<plugin-root>/mcp_config.json`.
- Timeouts: by default Antigravity waits up to 5 minutes for a server to connect and list its tools and up to 3 minutes per tool call; a longer call fails with an error such as `MCP tool call to server "sqlite-explorer" timed out after 3m0s`. A positive `timeoutSeconds` replaces both limits (`600` = 10 minutes per call); a negative value such as `-1` turns off both; `0` or unset keeps the defaults. Because the same value limits how long the server has to connect, a small value can stop a slow-starting server from connecting.
- Lazy loading (default): when a server connects, Antigravity writes each tool's JSON schema (`name`, `description`, `parameters`) to `<app-data-dir>/mcp/<serverName>/<toolName>.json` (`~/.gemini/antigravity/mcp/<serverName>/` in the Antigravity App and Antigravity IDE, or `~/.gemini/antigravity-cli/mcp/<serverName>/` in the CLI), plus an optional `instructions.md` if the server provides instructions. The system prompt lists tool names grouped under `Eager` and `Lazy`; when the agent needs a lazy-loaded tool it reads the schema file and calls the built-in `call_mcp_tool` (passing `ServerName`, `ToolName`, `Arguments`).
- Eager loading: an enabled tool with `"eager": true` is registered with its full schema as `mcp_<serverName>_<toolName>` and called directly. This raises the per-turn token footprint, so reserve it for frequently used core tools. If Antigravity can't write schema files during initialization, it falls back to eagerly loading all enabled tools for that server.
- Eager vs. lazy is evaluated after `enabledTools` and `disabledTools`; a tool marked `"eager": true` that is also in `disabledTools`, or missing from a non-empty `enabledTools`, stays hidden.
- Dynamic updates: Antigravity listens for `notifications/tools/list_changed`, re-fetches `tools/list`, validates the schemas, and refreshes available tools without a restart.
- Access control: MCP tools default to Ask; allow with `mcp(server/tool)`, `mcp(server/*)`, or `mcp(*)`.
- This schema is Antigravity-specific; it is not the Claude Code `.mcp.json` format (anthropic-claude-code-extend) or the Codex / OpenCode / Gemini CLI formats (openai-codex, opencode-usage, google-gemini-cli).
- Source: https://antigravity.google/docs/mcp (retrieved 2026-12-07)

## Related

- [mcp.md](./mcp.md)
- [mcp-authentication.md](./mcp-authentication.md)
- [permissions.md](./permissions.md)
