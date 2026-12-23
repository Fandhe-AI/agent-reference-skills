<!-- source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls / last verified: 2026-12-10 -->

# Handle tool calls

Parse `tool_use` blocks, format `tool_result` responses, and signal errors with `is_error`.

## Signature / Usage

```json
{
  "role": "user",
  "content": [
    {"type": "tool_result", "tool_use_id": "toolu_01A09q90qw90lq917835lq9", "content": "15 degrees"}
  ]
}
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| tool_use_id | string | Matches the `id` of the corresponding `tool_use` block |
| content | string \| array (optional) | Result as string, or list of `text`/`image`/`document`/`search_result` blocks |
| is_error | boolean (optional) | Set `true` if the tool execution failed |
| status | `running` \| `completed` \| `failed` (optional) | Async tools: `running` answers a slow custom tool's call before it finishes and leaves the call open for later results; cannot be combined with `is_error` |

## Notes

- `tool_use` blocks in Claude's response carry `id`, `name`, and `input` (conforming to `input_schema`).
- A `tool_use` block for a member of the computer use or browser use toolset also carries `toolset_name` (`"computer"` or `"browser"`); its `name` is the member tool (such as `screenshot` or `navigate`), so dispatch on both fields. A `tool_result` that answers a member block must echo the same `toolset_name`, or it is rejected. Its `content` may contain only `text` and `image` blocks; a browser use result may add one `browser_state` block (the tab-management members return only that block).
- `tool_result` blocks must immediately follow their corresponding `tool_use` blocks with no messages in between; within the user message, `tool_result` blocks must come first in the content array, with any text after them.
- If the assistant turn also called a server tool with no result yet, the following user message must contain only `tool_result` blocks — text after the results ends the turn early; for a server tool Claude called directly, the request then fails with a 400 error that names the unresolved server tool (see handling-stop-reasons in anthropic-api-core skill).
- Treat tool_result content from external sources (web pages, email, uploads) as untrusted — keep it in `tool_result` blocks, not `system` or plain `text`, to reduce indirect prompt-injection risk.
- Server tools (`web_search`, `web_fetch`, `code_execution`, `tool_search`) execute internally; no `tool_result` block needed. A response can contain a client `tool_use` block plus an unresolved `server_tool_use` block in the same turn — reply with only the client `tool_result` blocks and the API resolves the server tool on that request.
- Error handling: tool execution errors return `content` + `is_error: true` with an instructive message (e.g. "Rate limit exceeded. Retry after 60 seconds."); invalid/missing-parameter calls can also be reported via `is_error: true` and Claude retries 2-3 times with corrections before apologizing (use `strict: true` so that tool inputs follow your schema; on models later than Claude 5.5 a strict call can still fail to match, so run tool calls only when `stop_reason` is `tool_use`); server tool errors are handled transparently by Claude (no `is_error` needed), with web-search-specific codes `too_many_requests`, `invalid_tool_input`, `max_uses_exceeded`, `query_too_long`, `request_too_large`, `unavailable`.
- Unlike APIs with a separate `tool`/`function` role, Claude API tools are integrated into `user`/`assistant` message content arrays.
- `content` may be omitted entirely for an empty tool result.
- Messages API streaming/caching/thinking general mechanics: see anthropic-api-core skill.
- Async tools: with `status`, a call's first `tool_result` must still immediately follow its `tool_use`; later blocks for that call go in later messages. See make-tool-calls-async.md for the field's values and what the request and loop need.
- Source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls (fetched 2026-11-14; async-tools additions re-checked 2026-12-10) (model, platform or error-code details updated 2026-12-23)

## Related

- [how-tool-use-works](./how-tool-use-works.md)
- [tool-runner](./tool-runner.md)
- [parallel-tool-use](./parallel-tool-use.md)
- [async-tools](./async-tools.md)
- [make-tool-calls-async](./make-tool-calls-async.md)
- [server-tools](./server-tools.md)
