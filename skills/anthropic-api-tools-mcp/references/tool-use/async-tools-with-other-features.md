<!-- source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/async-tools-with-other-features / last verified: 2026-12-10 -->

# Async tools with other features

How prompt caching, preserved thinking, compaction, message threads, fallbacks, server tools and other Messages API features interact with async tools.

## Signature / Usage

```json
{
  "role": "system",
  "content": [
    {
      "type": "tool_addition",
      "tool": { "type": "tool_reference", "name": "wait" }
    }
  ]
}
```

## Options / Props

| Feature | With async tools |
| --- | --- |
| Prompt caching | Supported; see Notes |
| Preserved thinking | Supported; some edits fail the prefix check (adding or editing the wait tool entry, editing a result before a response with a thinking block, dropping or editing a call still running at a compaction summary) |
| Forcing tool use | Supported where the model and thinking setting allow it; a forced choice can pick the wait tool |
| Structured outputs | Supported; Claude can end its turn while a call runs, so give the schema a field that says whether the work finished, or check your own running calls before treating the response as final |
| Token counting | Supported; a count includes the wait tool, the API's added text, and any call Claude still receives after a compaction summary |
| Context editing | Supported; `clear_tool_uses_20250919` leaves every async call and all its results in place even after the call ended |
| Compaction on demand (`compaction` parameter) | Not available; with a running or late result in `messages` the request returns 400, even after every call ended |
| Compaction at a token threshold (`compact_20260112` edit) | Supported; keep messages before a `compaction` block if a call was still running at the block |
| Message threads | Supported with limits |
| Mid-conversation tool changes | Supported |
| Server-side fallback | Supported with limits |
| Server tools, MCP connector, programmatic tool calling | Supported with limits; their calls cannot be async |
| Advisor tool | Supported; the advisor's `model` must support async tools if the request has the wait tool, a running result, or a late result, otherwise 400 |
| Inference hooks | Claude Enterprise organizations only |
| Batch processing | Not available; a request with the wait tool or `status` ends with an `errored` result |
| Tool runner (SDK) | Not available; call the Messages API directly |

## Notes

- Prompt caching: a late result goes at the end of `messages`, so it usually changes nothing already cached. These affect the cache: an empty or missing response (a late result can invalidate the cache from the previous result on); a response that ends at a `compaction` block; adding the wait tool (changes `tools`, so declare it on the first request); tool result clearing (each new ordinary result can make `clear_tool_uses_20250919` clear an older one, so set `clear_at_least`); a wait that outlasts the cache lifetime. To keep the cache during a long wait, send the previous request again with `max_tokens: 0` before the cache expires (the request Claude answered with the wait call).
- Message threads: a thread is short-lived, so a late result can return 404 `thread_not_found`; if that would affect most late results, send the conversation without `thread`. Declare the wait tool on the create request (a continue request cannot send `tools`). Put a late result in the request's first message, before any text. Plan for 404 each time you send a late result and replay the conversation from your own copy in a new create request to recover. Expect the error for results of a tool defined by a `tool_addition` block, a late result on a thread that starts at a `compaction` block, a result after an unfinished server tool / MCP connector / Claude-code call, and a late result after a response that ended the turn on a thread whose `tools` has a server tool. A call still running at a `compaction` block: send the conversation without `thread`.
- Mid-conversation tool changes: a custom tool defined by a `tool_addition` block can have async calls; a call still accepts late results after a `tool_removal` block withdraws its tool. The wait tool must be available after the last message whenever `messages` contain a running or late result (otherwise 400). To stop Claude calling a custom tool, keep its definition and withdraw it with a `tool_removal` block; on a model without the beta, answer further calls with a `failed` result saying the tool is no longer available.
- Fallback models: with the wait tool, a running result, or a late result, each model in `fallbacks` must support async tools (else 400); `fallbacks: "default"` skips unsupported models (if none is left the refusal stands); a client-side fallback model must support them too.
- With server tools in the request: a response can contain a `server_tool_use` / `mcp_tool_use` block with no result. For `pause_turn`, send the response back with no `user` message after it and send a late result after the next response that is not paused. For `tool_use`, answer the `tool_use` blocks in one `user` message (first results may be running; late results of earlier calls can go in the same message) and do not hold a wait call. For another stop reason such as `max_tokens`, leave the response out of `messages`. A `tool_use` whose `caller` names code execution cannot be async: answer it with a final result. While a server tool / MCP call / Claude-code run is unfinished, the `user` message can contain only `tool_result` blocks.
- Source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/async-tools-with-other-features (fetched 2026-12-10)

## Related

- [async-tools](./async-tools.md)
- [make-tool-calls-async](./make-tool-calls-async.md)
- [async-tool-errors](./async-tool-errors.md)
- [server-tools](./server-tools.md)
- [tool-use-with-prompt-caching](./tool-use-with-prompt-caching.md)
