---
source: https://docs.grok.com/developers/docs-mcp
---

# Docs MCP Server

Connect to the hosted xAI documentation MCP server (Streamable HTTP, stateless).

## Signature / Usage

### Add the server in Grok Build

```bash
grok mcp add --transport http xai-docs https://docs.x.ai/api/mcp
```

### Call the server with curl

```bash
# Initialize (optional — the server is stateless)
curl -X POST https://docs.x.ai/api/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{
    "jsonrpc": "2.0",
    "method": "initialize",
    "params": {
      "capabilities": {},
      "clientInfo": { "name": "curl", "version": "1.0.0" },
      "protocolVersion": "2025-03-26"
    },
    "id": 1
  }'

# List available tools
curl -X POST https://docs.x.ai/api/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{
    "jsonrpc": "2.0",
    "method": "tools/list",
    "params": {},
    "id": 2
  }'

# Call a tool
curl -X POST https://docs.x.ai/api/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{
    "jsonrpc": "2.0",
    "method": "tools/call",
    "params": {
      "name": "search_docs",
      "arguments": { "query": "rate limits", "max_results": 3 }
    },
    "id": 3
  }'
```

## Notes

- `grok mcp add` is a Grok Build command (covered by the xai-grok-build skill); this MCP server is unrelated to Claude Code, OpenAI Codex, or OpenCode MCP configuration, which are separate products.
- Source: https://docs.grok.com/developers/docs-mcp (retrieved 2026-12-07)

## Related

- [install-and-auth](./install-and-auth.md)
