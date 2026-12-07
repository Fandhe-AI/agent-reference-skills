---
source: https://geminicli.com/docs/tools/mcp-server
---

# MCP: stdio, HTTP and Tool Filtering Configurations

Configure MCP servers by transport in `settings.json` or with `gemini mcp add`.

## Signature / Usage

stdio (Python) with env expansion:

```json
{
  "mcpServers": {
    "pythonTools": {
      "command": "python",
      "args": ["-m", "my_mcp_server", "--port", "8080"],
      "cwd": "./mcp-servers/python",
      "env": {
        "DATABASE_URL": "$DB_CONNECTION_STRING",
        "API_KEY": "${EXTERNAL_API_KEY}"
      },
      "timeout": 15000
    }
  }
}
```

HTTP with custom headers:

```json
{
  "mcpServers": {
    "httpServerWithAuth": {
      "httpUrl": "http://localhost:3000/mcp",
      "headers": {
        "Authorization": "Bearer your-api-token",
        "X-Custom-Header": "custom-value",
        "Content-Type": "application/json"
      },
      "timeout": 5000
    }
  }
}
```

Allow only selected tools:

Adapted (not in the official docs): the fence is labelled `jsonc` instead of `json` because the block keeps the source's `//` comment; Gemini CLI reads `settings.json` with comments stripped, so the block is valid as written.

```jsonc
{
  "mcpServers": {
    "filteredServer": {
      "command": "python",
      "args": ["-m", "my_mcp_server"],
      "includeTools": ["safe_tool", "file_reader", "data_processor"],
      // "excludeTools": ["dangerous_tool", "file_deleter"],
      "timeout": 30000
    }
  }
}
```

Equivalent CLI management:

```bash
gemini mcp add -e API_KEY=123 -e DEBUG=true my-stdio-server /path/to/server arg1 arg2 arg3
```

```bash
gemini mcp add --transport http --header "Authorization: Bearer abc123" secure-http https://api.example.com/mcp/
```

```bash
gemini mcp list
```

## Notes

- Transport keys: `command` (stdio), `url` (SSE), `httpUrl` (streamable HTTP). `excludeTools` takes precedence over `includeTools`.
- Sensitive host variables (`*TOKEN*`, `*SECRET*`, `*KEY*`, ...) are redacted from the server environment unless explicitly listed in `env`.
- `gemini mcp add` defaults to project scope and stdio transport. `stdio` servers show as Connected only in trusted folders (`gemini trust`).
- Do not hardcode secrets like the `Bearer your-api-token` placeholder; use `$VAR` expansion.
- Adapted from the official docs: the tool filtering block is labelled `jsonc` because it keeps the source's `//` comment line; Gemini CLI v0.72.1 loads `settings.json` with `JSON.parse(stripJsonComments(content))` (`packages/cli/src/config/settings.ts`), so comments are accepted in that file. Remove the comment if another tool reads the file as strict JSON.
- Source: https://geminicli.com/docs/tools/mcp-server (v0.72.1)

## Related

- [MCP server configuration](../references/mcp-models-agents/mcp-server-configuration.md)
- [MCP CLI commands](../references/mcp-models-agents/mcp-cli-commands.md)
