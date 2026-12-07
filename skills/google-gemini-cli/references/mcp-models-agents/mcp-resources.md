---
source: https://geminicli.com/docs/tools/mcp-resources
---

# MCP resource tools

MCP resource tools let Gemini CLI discover and retrieve data from contextual resources exposed by MCP servers; users can reference resources with the `@` syntax.

## Signature / Usage

Snippet taken from https://geminicli.com/docs/tools/mcp-server (section "Working with MCP resources"). You can use the same `@` syntax already known for referencing local files:

```text
@server://resource/path
```

Resource URIs appear in the completion menu together with filesystem paths. When you submit the message, the CLI calls `resources/read` and injects the content in the conversation.

### `list_mcp_resources` (ListMcpResources)

Retrieves a list of all available resources from connected MCP servers. This is primarily a discovery tool that helps the model understand what external data sources are available for reference.

- **Tool name:** `list_mcp_resources`
- **Display name:** List MCP Resources
- **Kind:** `Search`
- **File:** `list-mcp-resources.ts`
- **Behavior:** Iterates through all connected MCP servers, fetches the list of resources each server exposes, and formats the results into a plain-text list of URIs and descriptions.
- **Output (`llmContent`):** A formatted list of available resources, including their URI, server name, and optional description.
- **Confirmation:** No. This is a read-only discovery tool.

### `read_mcp_resource` (ReadMcpResource)

Retrieves the content of a specific resource identified by its URI.

- **Tool name:** `read_mcp_resource`
- **Display name:** Read MCP Resource
- **Kind:** `Read`
- **File:** `read-mcp-resource.ts`
- **Behavior:** Locates the resource and its associated server by URI, calls the server's `resources/read` method, and processes the response, extracting text or binary data.
- **Output (`llmContent`):** The content of the resource. For binary data, it returns a placeholder indicating the data type.
- **Confirmation:** No. This is a read-only retrieval tool.

## Options / Props

| Tool | Parameter | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `list_mcp_resources` | `serverName` | string | No | An optional filter to list resources from a specific server. |
| `read_mcp_resource` | `uri` | string | Yes | The URI of the MCP resource to read. |

## Notes

- Discovery and listing: when discovery runs, the CLI fetches each server's `resources/list` results. The `/mcp` command displays a Resources section alongside Tools and Prompts for every connected server.
- In Plan Mode, the core MCP resource tools (`list_mcp_resources`, `read_mcp_resource`) are allowed.
- Gemini CLI's MCP resource handling is distinct from Claude Code (anthropic-claude-code-extend), OpenAI Codex (openai-codex), and OpenCode (opencode-usage).
- Source: https://geminicli.com/docs/tools/mcp-resources (v0.72.1, retrieved 2026-12-07)

## Related

- [MCP servers overview](./mcp-overview.md)
- [Plan Mode](./plan-mode.md)
