---
source: https://geminicli.com/docs/tools/mcp-server
---

# MCP servers overview

An MCP server exposes tools and resources to Gemini CLI through the Model Context Protocol, letting the CLI interact with external systems and data sources.

## Signature / Usage

Gemini CLI reads the `mcpServers` object in `settings.json` to locate and connect to MCP servers.

Adapted (not in the official docs): the source opens this block with `{ ...file contains other config objects`, which is not valid JSON; the note moved out of the block, and the example shows only the `mcpServers` object (a `settings.json` normally contains other top-level objects as well).

```json
{
  "mcpServers": {
    "serverName": {
      "command": "path/to/server",
      "args": ["--arg1", "value1"],
      "env": {
        "API_KEY": "$MY_API_TOKEN"
      },
      "cwd": "./server-directory",
      "timeout": 30000,
      "trust": false
    }
  }
}
```

### What an MCP server enables

- **Discover tools:** List available tools, their descriptions, and parameters through standardized schema definitions.
- **Execute tools:** Call specific tools with defined arguments and receive structured responses.
- **Access resources:** Read data from specific resources that the server exposes (files, API payloads, reports, etc.).

### Core integration architecture

Gemini CLI integrates with MCP servers through a discovery and execution system built into the core package (`packages/core/src/tools/`).

Discovery layer (`mcp-client.ts`): the process is orchestrated by `discoverMcpTools()`, which:

1. Iterates through configured servers from your `settings.json` `mcpServers` configuration.
2. Establishes connections using appropriate transport mechanisms (Stdio, SSE, or Streamable HTTP).
3. Fetches tool definitions from each server using the MCP protocol.
4. Sanitizes and validates tool schemas for compatibility with the Gemini API.
5. Registers tools in the global tool registry with conflict resolution.
6. Fetches and registers resources if the server exposes any.

Execution layer (`mcp-tool.ts`): each discovered MCP tool is wrapped in a `DiscoveredMCPTool` instance that:

- Handles confirmation logic based on server trust settings and user preferences.
- Manages tool execution by calling the MCP server with proper parameters.
- Processes responses for both the LLM context and user display.
- Maintains connection state and handles timeouts.

## Options / Props

### Transport mechanisms

| Transport | Selected by | Description |
| --- | --- | --- |
| Stdio | `command` | Spawns a subprocess and communicates via stdin/stdout |
| SSE | `url` | Connects to Server-Sent Events endpoints |
| Streamable HTTP | `httpUrl` | Uses HTTP streaming for communication |

## Notes

- The transport column's "Selected by" mapping follows the discovery process: `httpUrl` selects `StreamableHTTPClientTransport`, `url` selects `SSEClientTransport`, `command` selects `StdioClientTransport`.
- MCP servers run as separate processes and consume system resources.
- This is the Gemini CLI MCP client; it is distinct from MCP configuration in Claude Code (anthropic-claude-code-extend), OpenAI Codex (openai-codex), and OpenCode (opencode-usage). The protocol itself is covered by the mcp-spec skill.
- Adapted from the official docs: the source's `mcpServers` example starts with `{ ...file contains other config objects`, which is not valid JSON; the remark is moved out of the block into the Adapted line, and the block contains only the `mcpServers` object.
- Source: https://geminicli.com/docs/tools/mcp-server (v0.72.1, retrieved 2026-12-07)

## Related

- [MCP server configuration](./mcp-server-configuration.md)
- [MCP discovery and execution](./mcp-discovery-execution.md)
- [MCP resources](./mcp-resources.md)
