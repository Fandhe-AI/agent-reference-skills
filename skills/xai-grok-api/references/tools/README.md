# tools

| Name | Description | Path |
| --- | --- | --- |
| Tools Overview | Overview of built-in server-side tools (web search, X search, code execution, image generation, collections search, remote MCP) and custom function calling. | [overview.md](./overview.md) |
| Function Calling | Define custom tools the model can invoke; you execute the call locally and return the result. | [function-calling.md](./function-calling.md) |
| Function Tool Schema, Tool Choice and Parallel Calls | Tool schema fields, `tool_choice` values, parallel function calling and the parameters-root constraint. | [function-tool-schema.md](./function-tool-schema.md) |
| Web Search | Real-time web search and web page browsing for up-to-date answers. | [web-search.md](./web-search.md) |
| X Search | Keyword search, semantic search, user search and thread fetch on X (formerly Twitter). | [x-search.md](./x-search.md) |
| Code Execution | Lets Grok write and run Python code in a sandbox for calculations and data analysis. | [code-execution.md](./code-execution.md) |
| Collections Search | Searches uploaded collections (knowledge bases) and synthesizes answers across documents. | [collections-search.md](./collections-search.md) |
| Remote MCP Tools | Connect Grok to external MCP servers; the connection and interaction are managed on your behalf. | [remote-mcp.md](./remote-mcp.md) |
| Image Generation Tool | Creates and edits images within a conversation using `grok-imagine-image-2.0`. | [image-generation.md](./image-generation.md) |
| Citations | All citations and inline citations, with the annotations structure of agentic tool responses. | [citations.md](./citations.md) |
| Streaming and Synchronous Requests | Streaming (recommended) or synchronous mode for agentic requests, and opting in to server-side tool outputs. | [streaming-and-sync.md](./streaming-and-sync.md) |
| Tool Usage Details | How server-side tool calls are tracked and billed, token usage in agentic requests, `max_turns`, and identifying tool call types. | [tool-usage-details.md](./tool-usage-details.md) |
| Mixing Server-Side and Client-Side Tools | Combine server-side agentic tools with your own client-side function tools in one request loop. | [mixing-client-and-server-tools.md](./mixing-client-and-server-tools.md) |
| Multi-turn Conversations with Agentic State | Keep reasoning, tool calls and tool responses across turns, stored remotely or returned as encrypted content. | [multi-turn-agentic-state.md](./multi-turn-agentic-state.md) |
| Tool Combinations and Images in Context | Send several server-side tools in one request and include images in the conversation context. | [tool-combinations.md](./tool-combinations.md) |
