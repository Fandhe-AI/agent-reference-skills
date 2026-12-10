# Tool Use

| Name | Description | Path |
|------|-------------|------|
| Advisor tool | Beta server tool: faster executor paired with a stronger advisor model | [advisor-tool.md](./advisor-tool.md) |
| Async tool errors | 400 errors for async tools: causes and fixes (wait tool, `status`, late results) | [async-tool-errors.md](./async-tool-errors.md) |
| Build an async tool loop | Tutorial: complete Messages API loop for running results, wait calls, late results | [async-tool-loop.md](./async-tool-loop.md) |
| Async tools with other features | How caching, thinking, compaction, threads, fallbacks and server tools interact with async tools | [async-tools-with-other-features.md](./async-tools-with-other-features.md) |
| Async tools | Answer a slow custom-tool call with `status: "running"` and send the result later | [async-tools.md](./async-tools.md) |
| Bash tool | Client tool: shell commands run in a persistent bash session you own | [bash-tool.md](./bash-tool.md) |
| Browser and computer use (SDK toolsets) | Beta SDK toolsets for browser and computer use with your driver | [browser-use-sdk.md](./browser-use-sdk.md) |
| Browser use tool | GA client toolset for navigating and interacting with webpages | [browser-use-tool.md](./browser-use-tool.md) |
| Tutorial: Build a tool-using agent | Calendar-management agent built in rings, ending with Tool Runner | [build-a-tool-using-agent.md](./build-a-tool-using-agent.md) |
| Code execution tool | Server tool: Python/Bash and file editing in a sandboxed container | [code-execution-tool.md](./code-execution-tool.md) |
| Computer use tool | GA client toolset (`computer_toolset_20260801`) with 17 member tools | [computer-use-tool.md](./computer-use-tool.md) |
| Define tools | Tool schemas, effective descriptions, `tool_choice` control | [define-tools.md](./define-tools.md) |
| Fine-grained tool streaming | `eager_input_streaming: true` streams tool input as generated | [fine-grained-tool-streaming.md](./fine-grained-tool-streaming.md) |
| Handle async tool output safely | Enforce risky steps in code; treat late tool output as untrusted | [handle-async-tool-output-safely.md](./handle-async-tool-output-safely.md) |
| Handle tool calls | Parse `tool_use`, format `tool_result`, signal errors with `is_error` | [handle-tool-calls.md](./handle-tool-calls.md) |
| How tool use works | Tool use as a contract: operations and shapes specified up front | [how-tool-use-works.md](./how-tool-use-works.md) |
| Make tool calls async | Declare the wait tool, running results, answer wait calls, send late results | [make-tool-calls-async.md](./make-tool-calls-async.md) |
| Manage async tool calls | Progress updates, show Claude's text, end a call early | [manage-async-tool-calls.md](./manage-async-tool-calls.md) |
| Manage tool context | Tool search, programmatic calling, caching, context editing | [manage-tool-context.md](./manage-tool-context.md) |
| Memory tool | Client tool: file-based memory under `/memories` across conversations | [memory-tool.md](./memory-tool.md) |
| Tool use with Claude | Overview of client tools and server tools for external APIs | [overview.md](./overview.md) |
| Parallel tool use | Several `tool_use` blocks per turn: execution and formatting | [parallel-tool-use.md](./parallel-tool-use.md) |
| Programmatic tool calling | Claude calls your tools from code inside a sandbox | [programmatic-tool-calling.md](./programmatic-tool-calling.md) |
| Server tools | Shared mechanics for Anthropic-executed tools (`server_tool_use`) | [server-tools.md](./server-tools.md) |
| Strict tool use | `strict: true` for schema-conforming tool inputs | [strict-tool-use.md](./strict-tool-use.md) |
| Text editor tool | Client tool `str_replace_based_edit_tool` for viewing and editing files | [text-editor-tool.md](./text-editor-tool.md) |
| Tool combinations | Common tool pairings for research, coding, and long-running agents | [tool-combinations.md](./tool-combinations.md) |
| Tool reference | Directory of Anthropic-provided tools and tool definition properties | [tool-reference.md](./tool-reference.md) |
| Tool runner (SDK) | Beta SDK helper that drives the agentic loop automatically | [tool-runner.md](./tool-runner.md) |
| Tool search tool | Server tool: discovers and loads tools on demand from a catalog | [tool-search-tool.md](./tool-search-tool.md) |
| Tool use with prompt caching | `cache_control` on tool definitions and cache invalidation rules | [tool-use-with-prompt-caching.md](./tool-use-with-prompt-caching.md) |
| Troubleshooting tool use | Symptom-to-fix tables for common tool-use errors | [troubleshooting-tool-use.md](./troubleshooting-tool-use.md) |
| Web fetch tool | Server tool: full content (text/HTML/PDF) from URLs in context | [web-fetch-tool.md](./web-fetch-tool.md) |
| Web search tool | Server tool: real-time web search with cited sources | [web-search-tool.md](./web-search-tool.md) |
