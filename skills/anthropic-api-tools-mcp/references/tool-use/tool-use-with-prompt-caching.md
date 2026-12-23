<!-- source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-use-with-prompt-caching / last verified: 2026-11-14 -->

# Tool use with prompt caching

Cache tool definitions with `cache_control` and understand what invalidates the tools/system/messages cache prefix hierarchy.

## Signature / Usage

```json
{
  "tools": [
    {"name": "get_weather", "description": "...", "input_schema": {"...": "..."}},
    {"name": "get_time", "description": "...", "input_schema": {"...": "..."}, "cache_control": {"type": "ephemeral"}}
  ]
}
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| cache_control | object | Place `{"type": "ephemeral"}` on the last tool in `tools` to cache the whole tool-definitions prefix up to that point |

## Notes

- For `mcp_toolset`, place the breakpoint on the `mcp_toolset` entry itself (tool order within the set is not controllable); the API applies it to the final expanded tool.
- For the computer use and browser use toolset entries, place `cache_control` on the toolset entry itself; the breakpoint lands after the toolset's definition. It is not accepted inside a member's `configs` entry because the members load as one definition. Within a batch action, a `cache_control` marker on any of the turn's member `tool_use` or `tool_result` blocks is accepted and takes effect at the end of that batch, so several markers in one batch act as a single breakpoint; each marker still counts toward the four-breakpoint limit, so use one per turn.
- `defer_loading` tools are excluded from the system-prompt prefix; when discovered via tool search they're appended inline as `tool_reference` blocks, so dynamic tool discovery does not invalidate the cache. On Claude 5.5 and earlier models, it is also independent of strict-mode grammar construction, which builds from the full list of tools regardless of which are deferred.
- Cache invalidation follows the prefix hierarchy `tools → system → messages`; a change at one level invalidates that level and everything after: modifying tool definitions invalidates everything; toggling web search/citations invalidates system+messages; changing `tool_choice`, `disable_parallel_tool_use`, or image presence/absence invalidates messages only; changing thinking parameters invalidates messages always (and tools/system too on models that render thinking config ahead of them); changing `output_config.effort` can invalidate the messages cache, and on some models the tools and system caches too (sending the default explicitly equals omitting it). If you vary `tool_choice` mid-conversation, place cache breakpoints before the variation point.
- When a request with caching enabled uses a server tool (web search, web fetch, code execution), the API auto-places a cache breakpoint on the server tool result before the next agentic-loop iteration, always with the default 5-minute TTL (shown as `cache_creation.ephemeral_5m_input_tokens` in `usage`) regardless of your own markers' TTL. This only happens if the request already has at least one `cache_control` marker.
- Per-tool caching notes: web_search/web_fetch enable/disable invalidates system+messages; code_execution container state is independent of prompt cache; tool_search-discovered tools preserve prefix cache; computer_use and browser_use screenshot presence affects messages cache (`cache_control` goes on the toolset entry); text_editor/bash/memory have no special interaction.
- General prompt caching mechanics (TTLs, pricing): see anthropic-api-core skill.
- Source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-use-with-prompt-caching (fetched 2026-11-14; strict-mode grammar note updated 2026-12-23)

## Related

- [manage-tool-context](./manage-tool-context.md)
- [tool-search-tool](./tool-search-tool.md)
- [server-tools](./server-tools.md)
