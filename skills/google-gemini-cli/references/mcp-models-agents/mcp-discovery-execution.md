---
source: https://geminicli.com/docs/tools/mcp-server
---

# MCP discovery and execution

How Gemini CLI discovers MCP tools at startup (connection, filtering, naming, schema sanitization) and executes them (confirmation, call, response handling).

## Signature / Usage

### Discovery process

When Gemini CLI starts, it performs MCP server discovery for each configured server in `mcpServers`:

1. **Status tracking begins:** Server status is set to `CONNECTING`.
2. **Transport selection:** Based on configuration properties:
   - `httpUrl` → `StreamableHTTPClientTransport`
   - `url` → `SSEClientTransport`
   - `command` → `StdioClientTransport`
3. **Connection establishment:** The MCP client attempts to connect with the configured timeout.
4. **Error handling:** Connection failures are logged and the server status is set to `DISCONNECTED`.

Upon successful connection (tool discovery):

1. **Tool listing:** The client calls the MCP server's tool listing endpoint.
2. **Schema validation:** Each tool's function declaration is validated.
3. **Tool filtering:** Tools are filtered based on `includeTools` and `excludeTools` configuration.
4. **Name sanitization:** Tool names are cleaned to meet Gemini API requirements:
   - Characters other than letters, numbers, underscore (`_`), hyphen (`-`), dot (`.`), and colon (`:`) are replaced with underscores.
   - Names longer than 63 characters are truncated with middle replacement (`...`).

### Tool naming and namespaces

To prevent collisions across multiple servers or conflicting built-in tools, every discovered MCP tool is assigned a strict namespace.

1. **Automatic FQN:** All MCP tools are unconditionally assigned a fully qualified name (FQN) using the format `mcp_{serverName}_{toolName}`.
2. **Registry tracking:** The tool registry maintains metadata mappings between these FQNs and their original server identities.
3. **Overwrites:** If two servers share the exact same alias in your configuration and provide tools with the exact same name, the last registered tool overwrites the previous one.
4. **Policies:** To configure permissions (like auto-approval or denial) for MCP tools, see "Special syntax for MCP tools" in the Policy Engine documentation (https://geminicli.com/docs/reference/policy-engine#special-syntax-for-mcp-tools).

### Schema processing

Tool parameter schemas undergo sanitization for Gemini API compatibility:

- **`$schema` properties** are removed.
- **`additionalProperties`** are stripped.
- **`anyOf` with `default`** have their default values removed (Vertex AI compatibility).
- **Recursive processing** applies to nested schemas.

### Connection management

- **Persistent connections:** Servers that successfully register tools maintain their connections.
- **Cleanup:** Servers that provide no usable tools have their connections closed.
- **Status updates:** Final server statuses are set to `CONNECTED` or `DISCONNECTED`.

### Tool execution flow

When the Gemini model decides to use an MCP tool, the model generates a `FunctionCall` with the registered name (potentially prefixed) and a JSON object of arguments matching the tool's parameter schema.

Each `DiscoveredMCPTool` implements confirmation logic. Trust-based bypass:

```typescript
if (this.trust) {
  return false; // No confirmation needed
}
```

The system maintains internal allow-lists for:

- **Server-level:** `serverName` → All tools from this server are trusted
- **Tool-level:** `serverName.toolName` → This specific tool is trusted

When confirmation is required, users can choose:

- **Proceed once:** Execute this time only
- **Always allow this tool:** Add to tool-level allow-list
- **Always allow this server:** Add to server-level allow-list
- **Cancel:** Abort execution

Upon confirmation (or trust bypass), arguments are validated against the tool's schema, then the underlying `CallableTool` invokes the server with:

```typescript
const functionCalls = [
  {
    name: this.serverToolName, // Original server tool name
    args: params,
  },
];
```

The execution result contains:

- **`llmContent`:** Raw response parts for the language model's context
- **`returnDisplay`:** Formatted output for user display (often JSON in markdown code blocks)

## Notes

- Do not use underscores (`_`) in your MCP server names (for example, use `my-server` rather than `my_server`). The policy parser splits Fully Qualified Names (`mcp_server_tool`) on the first underscore following the `mcp_` prefix. If your server name contains an underscore, the parser will misinterpret the server identity, which can cause wildcard rules and security policies to fail silently.
- Schema compatibility: the system automatically removes certain schema properties (`$schema`, `additionalProperties`) for Gemini API compatibility, and tool names are automatically sanitized to meet API requirements.
- The official page also states that tool name conflicts between servers are resolved through automatic prefixing; the FQN `mcp_{serverName}_{toolName}` is the documented prefix format.
- Once discovered, MCP tools are available to the Gemini model like built-in tools; the model selects tools, presents confirmation dialogs (unless the server is trusted), executes them, and displays results.
- This describes Gemini CLI's MCP client; MCP tool naming and permission handling in Claude Code (anthropic-claude-code-extend), OpenAI Codex (openai-codex), and OpenCode (opencode-usage) are different.
- Source: https://geminicli.com/docs/tools/mcp-server (v0.72.1, retrieved 2026-12-07)

## Related

- [MCP servers overview](./mcp-overview.md)
- [MCP server configuration](./mcp-server-configuration.md)
- [MCP status and troubleshooting](./mcp-status-troubleshooting.md)
