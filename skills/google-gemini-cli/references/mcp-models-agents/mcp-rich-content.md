---
source: https://geminicli.com/docs/tools/mcp-server
---

# MCP rich content and server instructions

MCP tools can return multi-part content (text, images, audio, resources), and server instructions are appended to the system instructions.

## Signature / Usage

To return rich content, your tool's response must adhere to the MCP specification for a [`CallToolResult`](https://modelcontextprotocol.io/specification/2025-06-18/server/tools#tool-result). The `content` field of the result should be an array of `ContentBlock` objects. Gemini CLI will correctly process this array, separating text from binary data and packaging it for the model.

Example of a valid JSON response from an MCP tool that returns both a text description and an image:

```json
{
  "content": [
    {
      "type": "text",
      "text": "Here is the logo you requested."
    },
    {
      "type": "image",
      "data": "BASE64_ENCODED_IMAGE_DATA_HERE",
      "mimeType": "image/png"
    },
    {
      "type": "text",
      "text": "The logo was created in 2025."
    }
  ]
}
```

When Gemini CLI receives this response, it will:

1. Extract all the text and combine it into a single `functionResponse` part for the model.
2. Present the image data as a separate `inlineData` part.
3. Provide a clean, user-friendly summary in the CLI, indicating that both text and an image were received.

## Options / Props

Supported `content` block types:

| Type | Description |
| --- | --- |
| `text` | Text content |
| `image` | Image data |
| `audio` | Audio data |
| `resource` | Embedded content |
| `resource_link` | Link to a resource |

## Notes

- You can mix and match different content block types in the `content` array. All data returned from the tool is processed and sent to the model as context for its next generation.
- Server instructions: Gemini CLI supports [MCP server instructions](https://modelcontextprotocol.io/specification/2025-06-18/schema#initializeresult), which will be appended to the system instructions.
- Distinct from tool result handling in Claude Code (anthropic-claude-code-extend), OpenAI Codex (openai-codex), and OpenCode (opencode-usage).
- Source: https://geminicli.com/docs/tools/mcp-server (v0.72.1, retrieved 2026-12-07)

## Related

- [MCP discovery and execution](./mcp-discovery-execution.md)
- [MCP prompts as slash commands](./mcp-prompts.md)
