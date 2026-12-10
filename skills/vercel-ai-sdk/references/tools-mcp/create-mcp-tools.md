---
source: https://ai-sdk.dev/docs/reference/ai-sdk-core/create-mcp-tools
---

# createMCPTools

Converts an array of MCP tool definitions into AI SDK dynamic tools without `execute` functions. Use it when the model runs on your backend and tools execute elsewhere, such as in a browser using `Experimental_WebMCPTransport`.

## Signature / Usage

```ts
import { createMCPTools } from '@ai-sdk/mcp';
import { convertToModelMessages, streamText } from 'ai';

// In your API route, after applying application-specific request policies:
const { messages, tools: definitions } = await request.json();
const tools = createMCPTools(definitions);

const result = streamText({
  model,
  messages: await convertToModelMessages(messages, { tools }),
  tools,
});
```

The browser obtains the definitions using `const { tools } = await client.listTools()` and sends that array with the chat request. It handles returned calls through `useChat.onToolCall` and submits results with `addToolOutput`. The helper does not connect to a browser or create an MCP client.

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| definitions | `unknown` (required) | An array in the format of `listTools().tools`. Each item must contain `name` and `inputSchema` and can include MCP fields such as `description`, `title`, `annotations`, and `_meta`. Deserialized request data can be passed directly. |

### Returns

A record of tool names to AI SDK dynamic tools. The helper:

- Validates the MCP definition structure and rejects duplicate names.
- Converts input schemas using the same automatic schema conversion as `client.tools()`, including defaulting `properties` to `{}` and setting `additionalProperties: false`.
- Preserves titles, standard MCP annotations, MCP App metadata, and `_meta`.
- Adds `toModelOutput` to convert returned MCP text and image content into model content. Pass `{ tools }` to `convertToModelMessages` to use this conversion for browser tool results in chat history.
- Leaves `execute` unset. The application forwards calls and returns results.

As with `client.tools()` in automatic schema mode, declared MCP output schemas are not used to validate results.

### Errors

Throws `MCPClientError` for malformed definitions or duplicate names. API routes can catch it and return HTTP 400. Validation checks the MCP definition structure; it does not establish trust, enforce application limits, or fully validate JSON Schema documents. Apply your own authentication and tool policies to requests.

## Notes

- Source: https://ai-sdk.dev/docs/reference/ai-sdk-core/create-mcp-tools (ai@7.1.4, retrieved 2026-12-10). New page in 7.1.4.
- Signature checked against `@ai-sdk/mcp` 2.0.113 `dist/index.d.ts`: `createMCPTools(definitions: unknown): Record<string, DynamicTool & { _meta?: ToolMeta }>`; throws `MCPClientError` if definitions are invalid or tool names are duplicated.
- To execute tools over an MCP connection in the same runtime as the model, use `client.tools()` (see createMCPClient) instead. Distinct from `createMCPClient`, which connects to an MCP server.

## Related

- [createMCPClient](./create-mcp-client.md)
- [Model Context Protocol (MCP)](./mcp-tools.md)
- [dynamicTool](./dynamic-tool.md)
