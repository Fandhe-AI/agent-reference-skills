# py-advanced

Python SDK v2 (`mcp`). This is not the TypeScript SDK (`@modelcontextprotocol/*`), and the MCP specification itself is covered by a separate skill.

| Name | Description | Path |
| --- | --- | --- |
| The low-level Server | `Server`: handlers, schemas and results without `MCPServer` | [low-level-server.md](./low-level-server.md) |
| Middleware | Server middleware around every inbound message | [middleware.md](./middleware.md) |
| Pagination | Cursors in low-level list handlers and in the client | [pagination.md](./pagination.md) |
| Header parameters | `x-mcp-header`: tool arguments as `Mcp-Param-*` headers | [header-parameters.md](./header-parameters.md) |
| Using extensions | Enable an existing extension on the server and the client | [extensions.md](./extensions.md) |
| Writing an extension | Write an extension: methods, notifications, capabilities | [writing-extensions.md](./writing-extensions.md) |
| Extension points | Registration and middleware APIs for separate packages | [extension-points.md](./extension-points.md) |
| MCP Apps | MCP Apps: `ui://` HTML resources behind a tool, `ResourceCsp` | [apps.md](./apps.md) |
| Skills | Serve and load Agent Skills over MCP | [skills.md](./skills.md) |
