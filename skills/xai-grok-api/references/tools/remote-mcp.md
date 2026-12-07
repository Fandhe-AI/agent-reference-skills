---
source: https://docs.grok.com/developers/tools/remote-mcp
---

# Remote MCP Tools

Remote MCP tools let Grok connect to external MCP servers; SpaceXSI manages the server connection and interaction on your behalf.

## Signature / Usage

```python
import os
from openai import OpenAI

api_key = os.getenv("XAI_API_KEY")
client = OpenAI(
    api_key=api_key,
    base_url="https://api.x.ai/v1",
)

response = client.responses.create(
    model="grok-4.7",
    input=[
        {
            "role": "user",
            "content": "What can you do with https://github.com/xai-org/xai-sdk-python?",
        },
    ],
    tools=[
        {
            "type": "mcp",
            "server_url": "https://mcp.deepwiki.com/mcp",
            "server_label": "deepwiki",
        }
    ],
)

print(response)
```

xAI SDK, multiple servers:

```python
chat = client.chat.create(
    model="grok-4.7",
    tools=[
        mcp(server_url="https://mcp.deepwiki.com/mcp", server_label="deepwiki"),
        mcp(server_url="https://your-custom-tools.com/mcp", server_label="custom"),
        mcp(server_url="https://api.example.com/tools", server_label="api-tools"),
    ],
)
```

Restricting tools:

```python
# Enable only specific tools from a server with many available tools
mcp(
    server_url="https://comprehensive-tools.example.com/mcp",
    allowed_tool_names=["search_database", "format_data"]
)
```

## Options / Props

| Parameter | Required | Description |
| --- | --- | --- |
| `server_url` | Yes | The URL of the MCP server to connect to. Only Streaming HTTP and SSE transports are supported. |
| `server_label` | Yes | A label to identify the server (used for tool call prefixing) |
| `server_description` | No | A description of what the server provides |
| `allowed_tools` | No | List of specific tool names to allow (empty allows all). The xAI native SDK uses the parameter name `allowed_tool_names`. |
| `authorization` | No | A token that will be set in the Authorization header on requests to the MCP server |
| `headers` | No | Additional headers to include in requests. The xAI native SDK uses the parameter name `extra_headers`. |

## Notes

- This page covers Grok API server-side MCP connections (xAI native SDK `mcp()`, Responses API `"type": "mcp"`). The MCP specification itself is covered by the mcp-spec skill, and MCP in the OpenAI and Anthropic APIs is covered by the openai-agents and anthropic-api-tools-mcp skills; those are separate products.
- Supported in the xAI native SDK, the OpenAI compatible Responses API, the Vercel AI SDK (`xai.tools.mcpServer()`), and the Speech to Speech API.
- The `require_approval` and `connector_id` parameters in the OpenAI Responses API are not currently supported.
- The Vercel AI SDK takes the same parameters in camelCase: `serverUrl`, `serverLabel`, `serverDescription`, `allowedTools`, `authorization` and `headers`.
- Without `allowed_tools`, all tool definitions exposed by the MCP server are injected into the model's context. Use `allowed_tools` for better performance (less context) and reduced risk (for example, read-only tools only).
- Best practices: provide clear `server_label` / `server_description`; filter tools; use HTTPS URLs and authentication on your MCP server; provide examples in the prompt if needed.
- To receive MCP call outputs, xAI SDK `include=["mcp_call_output"]`; in the Responses API `mcp` outputs are always returned.
- Source: https://docs.grok.com/developers/tools/remote-mcp (retrieved 2026-12-07)

## Related

- [Streaming and sync](./streaming-and-sync.md)
- [Tool usage details](https://docs.grok.com/developers/tools/tool-usage-details)
