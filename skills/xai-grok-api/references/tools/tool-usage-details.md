---
source: https://docs.grok.com/developers/tools/tool-usage-details
---

# Tool Usage Details

How server-side tool calls are tracked and billed, how token usage is counted in agentic requests, how `max_turns` works, and how to identify tool call types.

## Signature / Usage

```python
response.tool_calls
```

```python
response.server_side_tool_usage
```

```output
{'SERVER_SIDE_TOOL_X_SEARCH': 3, 'SERVER_SIDE_TOOL_WEB_SEARCH': 2}
```

```python
chat = client.chat.create(
    model="grok-4.7",
    tools=[
        web_search(),
        x_search(),
    ],
    max_turns=3,  # Limit to 3 assistant/tool-call turns
)
```

```python
from xai_sdk.tools import get_tool_call_type

for tool_call in response.tool_calls:
    print(get_tool_call_type(tool_call))
```

## Options / Props

### Usage category to function names

| Usage Category | Function Name(s) |
| --- | --- |
| `SERVER_SIDE_TOOL_WEB_SEARCH` | `web_search`, `web_search_with_snippets`, `browse_page`, `open_page`, `open_page_with_find` |
| `SERVER_SIDE_TOOL_IMAGE_SEARCH` | `search_images` |
| `SERVER_SIDE_TOOL_X_SEARCH` | `x_user_search`, `x_keyword_search`, `x_semantic_search`, `x_thread_fetch` |
| `SERVER_SIDE_TOOL_CODE_EXECUTION` | `code_execution` |
| `SERVER_SIDE_TOOL_VIEW_X_VIDEO` | `view_x_video` |
| `SERVER_SIDE_TOOL_VIEW_IMAGE` | `view_image` |
| `SERVER_SIDE_TOOL_COLLECTIONS_SEARCH` | `collections_search` |
| `SERVER_SIDE_TOOL_MCP` | `{server_label}.{tool_name}` if `server_label` provided, otherwise `{tool_name}` |
| `SERVER_SIDE_TOOL_ATTACHMENT_SEARCH` | `pdf_search`, `pdf_browse` |
| `SERVER_SIDE_TOOL_IMAGE_GENERATION` | `imagine_text_to_image`, `imagine_image_to_image` |

### `get_tool_call_type` values (xAI SDK)

| Tool call types | Description |
| --- | --- |
| `"client_side_tool"` | Client-side tool call - requires local execution |
| `"web_search_tool"` | Web-search tool - handled by SpaceXSI server |
| `"x_search_tool"` | X-search tool - handled by SpaceXSI server |
| `"code_execution_tool"` | Code-execution tool - handled by SpaceXSI server |
| `"collections_search_tool"` | Collections-search tool - handled by SpaceXSI server |
| `"mcp_tool"` | MCP tool - handled by SpaceXSI server |
| `"attachment_search_tool"` | Attachment-search tool - handled by SpaceXSI server |
| `"image_generation_tool"` | Image-generation tool - handled by SpaceXSI server |

### Output item types (Responses API)

| Types | Description |
| --- | --- |
| `"function_call"` | Client-side tool - requires local execution |
| `"web_search_call"` | Web-search tool - handled by SpaceXSI server |
| `"custom_tool_call"` | X-search tool when `call_id` starts with `xs_` (attachment search uses `as_`) - handled by SpaceXSI server |
| `"code_interpreter_call"` | Code-execution tool - handled by SpaceXSI server |
| `"file_search_call"` | Collections-search tool - handled by SpaceXSI server |
| `"mcp_call"` | MCP tool - handled by SpaceXSI server |
| `"image_generation_call"` | Image-generation tool - handled by SpaceXSI server |

### Recommended `max_turns`

| Use Case | Recommended `max_turns` | Tradeoff |
| --- | --- | --- |
| **Quick lookups** | 1-2 | Fastest response, may miss deeper insights |
| **Balanced research** | 3-5 | Good balance of speed and thoroughness |
| **Deep research** | 10+ or unset | Most comprehensive, longer latency and higher cost |

## Notes

- Server-side tool call outputs are not returned in the API response; only invocations are visible via `chunk.tool_calls`.
- `tool_calls` lists all attempted calls (id, `function.name`, `function.arguments`), including failures. `server_side_tool_usage` counts only successful executions and determines billing for per-call tools; failed attempts are not charged.
- X Search is billed per post and per user profile fetched (as of September 21, 2026), reported as `usage.server_side_tool_usage_details.x_posts_fetched` and `x_users_fetched`.
- In the Responses API, Web Search activity is represented as `web_search_call` output items.
- Token usage: `completion_tokens` is only the final text output; `prompt_tokens` is cumulative input across all inference requests in the agentic process (prompt caching applies); `reasoning_tokens` covers internal reasoning excluding final output; `cached_prompt_text_tokens` counts prompt tokens served from cache; `prompt_image_tokens` counts visual content tokens (zero if none).
- `max_turns` limits assistant turns in the agentic loop, not individual tool calls; a turn may invoke multiple tools in parallel. If unspecified, the server applies a global default cap; at the limit the agent stops calling tools and answers with what it has gathered.
- Source: https://docs.grok.com/developers/tools/tool-usage-details (retrieved 2026-12-07)

## Related

- [X search](./x-search.md)
- [Streaming and sync](./streaming-and-sync.md)
- [Mixing client-side and server-side tools](./mixing-client-and-server-tools.md)
