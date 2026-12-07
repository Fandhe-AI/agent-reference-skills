---
source: https://docs.grok.com/cookbook/examples/database-over-mcp
---

# Database over MCP

Cookbook recipe that connects Grok to a read-only SQLite database through a small MCP server you run yourself, exposed with a tunnel.

## Signature / Usage

Run the web app (Node.js 22.13 or later and `cloudflared`; `XAI_API_KEY` in `.env` at the repo root or exported):

```bash
cd examples/database-over-mcp/typescript
npm install
npm run web
```

Ask from the terminal instead:

```bash
npm start -- "Who are our best customers?"
```

The request attaches the server as one tool:

```javascript
mcp({
  server_url: store.url,
  server_label: "store",
  server_description: "The coffee store's SQLite database, with customers, products, orders, and order items. Read-only.",
  allowed_tools: ALLOWED_TOOLS,
  authorization: token,
})
```

## Notes

- Paths are relative to the root of the official cookbook repository, xai-cookbook (https://github.com/xai-org/xai-cookbook); `cd examples/database-over-mcp/typescript` assumes you start there.
- SpaceXSI connects to the MCP server and calls its tools itself, so there is no tool loop to write; the server must be publicly reachable, hence the tunnel.
- `authorization` reaches the server as `Authorization: Bearer <token>`; the app mints a random token per answer and forgets it afterwards. `allowed_tools` limits what Grok may call, shown to Grok as `store___run_query` and so on.
- Read-only is enforced by the server, not the model: a read-only connection, only SELECT or WITH, one statement, at most 100 rows, and a child process killed after 5 seconds. Refused queries return a tool result with `isError: true` so Grok can fix its SQL.
- The server is a hand-written JSON-RPC handler over Streamable HTTP with four methods (`initialize`, `ping`, `tools/list`, `tools/call`) and three tools (`list_tables`, `describe_table`, `run_query`).
- Remote MCP calls are not charged, only tokens. A question cost about a cent at low reasoning effort.
- This is the Grok API remote MCP tool, where xAI calls your server; it is not Claude Code `.mcp.json` (anthropic-claude-code-extend) or the MCP spec itself (mcp-spec).
- Source: https://docs.grok.com/cookbook/examples/database-over-mcp (retrieved 2026-12-07)

## Related

- [Remote MCP](../references/tools/remote-mcp.md)
- [Tool usage details](../references/tools/tool-usage-details.md)
