---
source: https://docs.grok.com/developers/docs-mcp
---

# Docs MCP server

SpaceXSI hosts a Model Context Protocol (MCP) server that gives AI assistants and agents direct access to the SpaceXSI documentation.

## Signature / Usage

```text
https://docs.x.ai/api/mcp
```

Grok Build:

```bash
grok mcp add --transport http xai-docs https://docs.x.ai/api/mcp
```

```toml
[mcp_servers.xai-docs]
url = "https://docs.x.ai/api/mcp"
```

Zed:

```json
{
    "xai-docs": {
       "url": "https://docs.x.ai/api/mcp"
    }
}
```

OpenCode:

```json
{
    "$schema": "https://opencode.ai/config.json",
    "mcp": {
        "xai-docs": {
            "type": "remote",
            "url": "https://docs.x.ai/api/mcp",
            "enabled": true
        }
    }
}
```

Any MCP-compatible client (MCP TypeScript SDK):

```javascript
import { StreamableHTTPClientTransport } from '@modelcontextprotocol/sdk/client/streamableHttp.js';
import { Client } from '@modelcontextprotocol/sdk/client/index.js';

const client = new Client({ name: 'my-app', version: '1.0.0' });

const transport = new StreamableHTTPClientTransport(
  new URL('https://docs.x.ai/api/mcp'),
);

await client.connect(transport);

// List all available doc pages
const result = await client.callTool({ name: 'list_doc_pages' });

console.log(result);

// Get a specific page
const page = await client.callTool({
  name: 'get_doc_page',
  arguments: { slug: 'developers/quickstart' },
});

console.log(page);
```

Using curl (the server accepts JSON-RPC requests):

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

## Options / Props

| Item | Value |
| --- | --- |
| Endpoint | `https://docs.x.ai/api/mcp` |
| Transport | **Streamable HTTP**, stateless mode (no session management required) |
| Tools seen in the source examples | `list_doc_pages`, `get_doc_page` (argument `slug`), `search_docs` (arguments `query`, `max_results`) |

## Notes

- As of 2026-12-23 the official page gives the docs MCP server URL as `https://docs.grok.com/api/mcp`. This skill keeps `https://docs.x.ai/api/mcp`; no announcement of a change was found. Source: https://docs.grok.com/developers/docs-mcp.md
- This is a hosted docs server for the xAI documentation. It is a different thing from the MCP support of Claude Code (anthropic-claude-code-extend), OpenAI Codex (openai-codex) and OpenCode (opencode-usage); those skills cover each product's own MCP configuration. The `grok mcp add` command belongs to Grok Build (xai-grok-build skill).
- Run `grok mcp doctor xai-docs` to verify the connection in Grok Build. See MCP Servers (https://docs.grok.com/build/features/mcp-servers) for project-scoped configuration and troubleshooting.
- Cursor: go to **Settings → MCP** and add a new server with Type `url` (Streamable HTTP) and URL `https://docs.x.ai/api/mcp`. Windsurf: go to **Settings → MCP** and add a new server using the same endpoint URL. Zed: go to `agent: open settings` -> Model Context Protocol (MCP) Servers and add the configuration above to a new server.
- Any client that supports the **Streamable HTTP** transport can connect by pointing to the endpoint URL.
- Source: https://docs.grok.com/developers/docs-mcp (retrieved 2026-12-07)

## Related

- [Community integrations](./community-integrations.md)
- [Overview](./overview.md)
