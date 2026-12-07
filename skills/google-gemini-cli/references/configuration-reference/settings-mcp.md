---
source: https://geminicli.com/docs/reference/configuration
---

# mcp and useWriteTodos

The `mcp` category controls which MCP servers are started, allowed or excluded; `useWriteTodos` is a top-level boolean for the write_todos tool.

## Signature / Usage

Snippet taken from https://geminicli.com/docs/tools/mcp-server (the `mcp.allowed` / `mcp.excluded` example in the global MCP settings section).

```json
{
  "mcp": {
    "allowed": ["my-trusted-server"],
    "excluded": ["experimental-server"]
  }
}
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `mcp.serverCommand` | string | `undefined` | Command to start an MCP server. Requires restart: Yes |
| `mcp.allowed` | array | `undefined` | A list of MCP servers to allow. Requires restart: Yes |
| `mcp.excluded` | array | `undefined` | A list of MCP servers to exclude. Requires restart: Yes |
| `useWriteTodos` | boolean | `true` | Enable the write_todos tool. |

## Notes

- MCP servers themselves are defined under the `mcpServers` category. Gemini CLI's MCP configuration is separate from Claude Code MCP (anthropic-claude-code-extend skill), OpenAI Codex MCP (openai-codex skill) and OpenCode MCP (opencode-usage skill).
- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)
- Source: https://geminicli.com/docs/tools/mcp-server (v0.72.1, retrieved 2026-12-07)

## Related

- [mcpServers](./settings-mcp-servers.md)
- [command-line-arguments](./command-line-arguments.md)
