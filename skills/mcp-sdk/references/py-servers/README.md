# py-servers

Python SDK v2 (`mcp`). This is not the TypeScript SDK (`@modelcontextprotocol/*`), and the MCP specification itself is covered by a separate skill.

| Name | Description | Path |
| --- | --- | --- |
| Tools | `@mcp.tool()`, input schema from type hints, `Field`, `ToolAnnotations`, server `instructions` | [tools.md](./tools.md) |
| Structured Output | `structured_content` and output schemas from return types, `CallToolResult` | [structured-output.md](./structured-output.md) |
| Resources | `@mcp.resource()`, resource templates, MIME types | [resources.md](./resources.md) |
| URI templates and path safety | RFC 6570 URI template operators, `ResourceSecurity`, `safe_join`, low-level resources | [uri-templates.md](./uri-templates.md) |
| Prompts | `@mcp.prompt()`, arguments, user and assistant messages, images | [prompts.md](./prompts.md) |
| Completions | `@mcp.completion()` autocomplete for prompt and resource template arguments | [completions.md](./completions.md) |
| Media | `Image`, `Audio`, and `Icon` | [media.md](./media.md) |
| Handling errors | `ToolError`, `MCPError`, `ResourceNotFoundError`, what the model and the client see | [handling-errors.md](./handling-errors.md) |
