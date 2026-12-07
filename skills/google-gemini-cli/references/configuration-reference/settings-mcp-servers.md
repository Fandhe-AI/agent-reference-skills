---
source: https://geminicli.com/docs/reference/configuration
---

# mcpServers

Configures connections to one or more Model-Context Protocol (MCP) servers for discovering and using custom tools. Gemini CLI attempts to connect to each configured MCP server to discover available tools.

## Signature / Usage

Snippet taken from https://geminicli.com/docs/reference/configuration (Example `settings.json`).

```json
  "mcpServers": {
    "mainServer": {
      "command": "bin/mcp_server.py"
    },
    "anotherServer": {
      "command": "node",
      "args": ["mcp_server.js", "--verbose"]
    }
  },
```

Every discovered tool is prepended with the `mcp_` prefix and its server alias to form a fully qualified name (FQN) (for example, `mcp_serverAlias_actualToolName`) to avoid conflicts. Note that the system might strip certain schema properties from MCP tool definitions for compatibility. At least one of `command`, `url`, or `httpUrl` must be provided. If multiple are specified, the order of precedence is `httpUrl`, then `url`, then `command`.

Warning: Avoid using underscores (`_`) in your server aliases (for example, use `my-server` instead of `my_server`). The underlying policy engine parses Fully Qualified Names (`mcp_server_tool`) using the first underscore after the `mcp_` prefix. An underscore in your server alias will cause the parser to misidentify the server name, which can cause security policies to fail silently.

## Options / Props

Properties of `mcpServers.<SERVER_NAME>` (object): the server parameters for the named server.

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `command` | string, optional | — | The command to execute to start the MCP server via standard I/O. |
| `args` | array of strings, optional | — | Arguments to pass to the command. |
| `env` | object, optional | — | Environment variables to set for the server process. |
| `cwd` | string, optional | — | The working directory in which to start the server. |
| `url` | string, optional | — | The URL of an MCP server that uses Server-Sent Events (SSE) for communication. |
| `httpUrl` | string, optional | — | The URL of an MCP server that uses streamable HTTP for communication. |
| `headers` | object, optional | — | A map of HTTP headers to send with requests to `url` or `httpUrl`. |
| `timeout` | number, optional | — | Timeout in milliseconds for requests to this MCP server. |
| `trust` | boolean, optional | — | Trust this server and bypass all tool call confirmations. |
| `description` | string, optional | — | A brief description of the server, which may be used for display purposes. |
| `includeTools` | array of strings, optional | — | List of tool names to include from this MCP server. When specified, only the tools listed here will be available from this server (allowlist behavior). If not specified, all tools from the server are enabled by default. |
| `excludeTools` | array of strings, optional | — | List of tool names to exclude from this MCP server. Tools listed here will not be available to the model, even if they are exposed by the server. **Note:** `excludeTools` takes precedence over `includeTools` - if a tool is in both lists, it will be excluded. |

## Notes

- Gemini CLI `mcpServers` configuration is a separate format from Claude Code `.mcp.json` / `mcp add` (anthropic-claude-code-extend skill), OpenAI Codex MCP configuration (openai-codex skill) and OpenCode MCP configuration (opencode-usage skill); the MCP protocol itself is covered by the mcp-spec skill.
- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)

## Related

- [mcp](./settings-mcp.md)
- [admin](./settings-admin.md)
