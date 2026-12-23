<!-- source: https://platform.claude.com/docs/en/agents-and-tools/mcp-connector / last verified: 2026-11-14 -->

# MCP connector

Connect to remote Model Context Protocol (MCP) servers directly from the Messages API, without a separate MCP client. Beta feature; choose one `mcp-client-*` beta header (see Notes).

## Signature / Usage

```json
{
  "model": "claude-opus-5-6",
  "max_tokens": 1000,
  "messages": [{"role": "user", "content": "What tools do you have available?"}],
  "mcp_servers": [
    {
      "type": "url",
      "url": "https://example-server.modelcontextprotocol.io/sse",
      "name": "example-mcp",
      "authorization_token": "YOUR_TOKEN"
    }
  ],
  "tools": [
    {"type": "mcp_toolset", "mcp_server_name": "example-mcp"}
  ]
}
```

## Options / Props

| Property (MCP server def) | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Yes | Currently only `"url"` |
| `url` | string | Yes | Must start with `https://` |
| `name` | string | Yes | Unique identifier referenced by exactly one MCPToolset; Claude Opus 5.6 and Claude Sonnet 5.6 also restrict its length and characters (see Notes) |
| `authorization_token` | string | No | OAuth Bearer token if required |

| Property (MCPToolset) | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Yes | Must be `"mcp_toolset"` |
| `mcp_server_name` | string | Yes | Must match a server in `mcp_servers` |
| `default_config` | object | No | Default `{enabled, defer_loading}` for all tools in the set |
| `configs` | object | No | Per-tool overrides, keyed by tool name |
| `cache_control` | object | No | Prompt caching breakpoint for this toolset |
| `tools` | array | No | Pinned copy of the server's tool list; each entry has `name` (as the server lists it, without the server name), `description`, `input_schema`. Requires beta header `mcp-client-2026-11-21` or `mcp-client-2026-09-15` |

## Notes

- Platforms: beta on the Claude API, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed) and Microsoft Foundry; in beta on every model. Managed Agents: declare MCP servers on the agent; each session supplies credentials by referencing a vault.
- Not eligible for ZDR or HIPAA. `mcp_servers` is also accepted in Message Batches requests, with MCP tool calls priced the same as regular Messages requests.
- An organization admin can turn off the MCP connector (Claude API, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed)). A Messages request with `mcp_servers` then fails with error code `organization_mcp_servers_disabled`, and each such request in a message batch gets an `errored` result.
- Validation: `mcp_server_name` must match a server in `mcp_servers`; every server needs exactly one MCPToolset; a tool name in `configs` that the server does not have is accepted, because a server's tools can change. Tool config fields: `enabled` (default `true`), `defer_loading` (default `false`, use with the tool search tool).
- Server names on Claude Opus 5.6 and Claude Sonnet 5.6: the API also checks them, including names in `mcp_tool_use` blocks you send back. An empty or too long name, or one with an unsupported character (such as the colon in `localhost:8080`), returns 400 with error code `mcp_server_name_invalid`. Use a short name of ASCII letters, digits, hyphens and underscores.
- Response blocks: `mcp_tool_use` (`id` like `mcptoolu_...`, `name`, `server_name`, `input`) and `mcp_tool_result` (`tool_use_id`, `is_error`, `content`). `content` holds `text` blocks and, when you get images from MCP tools, `image` blocks.
- OAuth: you obtain and refresh the access token yourself and pass it as `authorization_token` (MCP inspector `npx @modelcontextprotocol/inspector` can obtain one for testing).
- Source: https://platform.claude.com/docs/en/agents-and-tools/mcp-connector (fetched 2026-12-23; changed points updated, rest of page last verified 2026-11-14)
- Only `tools` calls from the MCP spec are supported (no prompts/resources); server must be publicly exposed via Streamable HTTP or SSE (no local STDIO).
- Config precedence: tool-specific `configs` > set-level `default_config` > system defaults. Every server in `mcp_servers` must be referenced by exactly one MCPToolset.
- Claude does not call an MCP tool for general knowledge questions about a connected service (for example "how do Notion databases work?" is answered directly; "what's in my Projects database?" triggers the tool). Steer this through the system prompt.
- Pin an MCP server's tool list (beta): send `mcp-client-2026-11-21` or `mcp-client-2026-09-15`. When the API asks a server for its tools, the response starts with an `mcp_tool_listing` block (`mcp_server_name`, `tools`) for each server asked. Skip these blocks if your code reads `content[0]`. Send the assistant message back unchanged, `mcp_tool_listing` blocks included, and keep sending the header on every request that carries one; later requests then reuse the recorded list instead of asking the server again. To pin a list yourself, copy a block's `tools` into the MCPToolset `tools` field: the API then does not ask the server, and the toolset's tools are exactly those entries, with `default_config` and `configs` applied. If an unpinned list changes, the next request can fail the prefix check on thinking blocks with a 400 error.
- With the `inline-tools-2026-09-15` beta header as well, an MCP server can be added partway through a conversation; see the mid-conversation system messages page of anthropic-api-core (by name).
- Client-side MCP helpers (`mcpTools`, `mcpMessages`, `mcpResourceToContent`, `mcpResourceToFile`) exist for local/stdio servers, prompts, and resources when the `mcp_servers` API parameter is insufficient.
- The deprecated `mcp-client-2025-04-04` header used `tool_configuration` on the server definition instead of a separate MCPToolset; migrate per the in-page migration guide.
- This is the Claude API's consumption-side MCP connector (Claude connects out to remote MCP servers). Claude Code's own MCP server configuration is a separate topic — see `anthropic-claude-code-extend`.

### Choose an MCP beta header

| Beta header | Pinned tool lists | Images from tools | Platforms |
| --- | --- | --- | --- |
| `mcp-client-2026-11-21` | Yes | Yes, except images the API leaves out | Claude API, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed), Microsoft Foundry |
| `mcp-client-2026-09-15` | Yes | No | Claude API, Claude Models on Google Cloud (Anthropic managed) |
| `mcp-client-2025-11-20` | No | No | Claude API, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed), Microsoft Foundry |

Send one MCP beta header that your platform accepts, plus any beta headers for other features. Combining `mcp-client-2026-11-21` with another `mcp-client` header returns a 400 error.

### Get images from MCP tools (beta)

Some MCP tools return images, such as charts or screenshots. To get them, send `mcp-client-2026-11-21` as your only MCP beta header.

**Warning (official):** an image from an MCP server reaches Claude before your code can inspect it, and it can contain text meant to steer Claude. Connect only servers you trust (see indirect prompt injection in the official docs).

```bash
curl https://api.anthropic.com/v1/messages \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: mcp-client-2026-11-21" \
  -d @- <<'JSON'
{
  "model": "claude-opus-5-6",
  "max_tokens": 4096,
  "messages": [{"role": "user", "content": "Chart our revenue by quarter."}],
  "mcp_servers": [
    {
      "type": "url",
      "url": "https://example-server.modelcontextprotocol.io/sse",
      "name": "example-mcp",
      "authorization_token": "YOUR_TOKEN"
    }
  ],
  "tools": [
    {
      "type": "mcp_toolset",
      "mcp_server_name": "example-mcp"
    }
  ]
}
JSON
```

The response can start with `mcp_tool_listing` blocks, so find the `mcp_tool_result` block by its `type`. Each image in its `content` is a base64 `image` block:

```json
{
  "type": "mcp_tool_result",
  "tool_use_id": "mcptoolu_014Q35RayjACSWkSj4X2yov1",
  "is_error": false,
  "content": [
    {
      "type": "text",
      "text": "Revenue by quarter"
    },
    {
      "type": "image",
      "source": {
        "type": "base64",
        "media_type": "image/png",
        "data": "iVBORw0KGgoAAAANSUhEUgAA..."
      }
    }
  ]
}
```

- To continue the conversation, send the assistant message back unchanged and keep sending `mcp-client-2026-11-21`. With any other `mcp-client` header, a request that has an image in an `mcp_tool_result` block returns a 400 error. Images you send back count toward the request's image limits.
- When the API leaves an image out, you and Claude get a `text` block in its place and the response continues; the wording can change, so check each block's `type` before reading it as an image.
- Images are always left out when: the request does not send `mcp-client-2026-11-21`; the tool reports an error; you use Claude Mythos Preview or a Claude 4.7 or earlier model; or you use a Microsoft Foundry deployment hosted on Azure.
- They can also be left out, for example, when: the image is animated, very small, or not JPEG, PNG, GIF or WebP; the images are too large or too many; the tool returns the image after a fallback model takes over; the request turns on tool result clearing; the request includes a tool or MCP server the API recognizes as a health or finance service; or the organization or workspace uses customer-managed encryption keys, Access Transparency or zero data retention.

## Related

- [remote-mcp-servers.md](./remote-mcp-servers.md)
