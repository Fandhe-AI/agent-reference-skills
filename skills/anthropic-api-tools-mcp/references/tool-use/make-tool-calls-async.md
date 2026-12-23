<!-- source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/make-tool-calls-async / last verified: 2026-12-10 -->

# Make tool calls async

Declare the wait tool, answer a slow tool call with a running result, answer wait calls, and send late results.

## Signature / Usage

```json
{ "type": "wait_20261101", "name": "wait", "max_wait_seconds": 600 }
```

```json
{
  "type": "tool_result",
  "tool_use_id": "toolu_01",
  "content": "Started job 12. The tests are still running.",
  "status": "running"
}
```

```json
{ "type": "tool_use", "id": "toolu_02", "name": "wait", "input": { "timeout_seconds": 120 } }
```

```json
{
  "role": "user",
  "content": [
    { "type": "tool_result", "tool_use_id": "toolu_02", "content": "A result arrived." },
    {
      "type": "tool_result",
      "tool_use_id": "toolu_01",
      "content": "227 passed, 1 failed: test_login"
    }
  ]
}
```

## Options / Props

### The wait tool's fields

| Field | Description |
| --- | --- |
| `type` | Always `wait_20261101` |
| `name` | Always `wait` |
| `max_wait_seconds` | Optional. Longest one wait can last, integer `1` to `86400`. The API tells Claude the value and does not enforce it |
| `cache_control` | Optional, as on any tool |

### The values of `status`

| Value | Meaning |
| --- | --- |
| `running` | The call is still running and accepts more results |
| `completed` | The call has ended. A block with neither `status` nor `is_error` means the same |
| `failed` | The call has ended with an error; same as `is_error: true` |

A block cannot have both `status` and `is_error`. The `content` of a `failed` result must be text and non-empty. A first result with no `status` is final, so the call accepts no late results.

### Recommended wait-call answers

| The message with the answer | `content` |
| --- | --- |
| Has a late result, running or final | `A result arrived.` |
| Has none, and leaves a call running | `No news. The wait ended after {seconds} seconds.` |
| Has none, and leaves no call running | `No call is running.` |

`{seconds}` is the whole seconds you held the wait call (`0` if not held). The API does not check the wording.

### Which calls can be async

Only a custom tool defined in the request. Not async: server tool or MCP connector tool calls, Anthropic-schema client tools (bash, text editor, memory, computer use), the wait tool, calls made by Claude's code (programmatic tool calling), calls whose tool the request no longer defines, calls whose result has `tool_reference` blocks.

## Notes

- Declare the wait tool on the first request and keep it on every later request that sends `tools`. A request whose `messages` contain a running or late result must have the entry, even after every call has ended. Adding it later changes `tools` (affects prompt caching and preserved thinking). A custom tool named `wait` does not count; `tools` cannot have both.
- The wait tool counts as one of the request's tools: a `tool_choice` of `any` can pick it and `tool` can name it.
- Keep the first running result short, say the work is still running, and include what identifies the work (job ID). Leave text from outside sources out of it. Nothing in a tool definition marks it async; choose per call (always, only if unfinished after a few seconds, or via a tool input such as `run_in_background`).
- Holding a wait call (leaving it unanswered): do not hold if no call is running, or if the response also calls another tool (including an unresolved server tool or MCP connector call). Otherwise hold until a running call has a result, the user sends a message, or the time limit (smaller of `timeout_seconds` and `max_wait_seconds`; none set means no limit, so set your own) passes. The answer to a wait call is an ordinary `tool_result` and cannot be a running result.
- If the user sends a message while you hold a wait call, answer it and put the user's text last, after late results. If a call stays running, Anthropic recommends appending a space and this text to the answer: `If a message from the user follows that you have not answered and it needs a tool call, make that call now. Otherwise write your reply in a response with no call, even if you can only say that the work is still running. Do not call wait in that response.`
- Late-result rules: wait for a response from Claude between two results of one call (the API merges consecutive `user` messages); one result per call per message (join several outputs with a line break and the newest `status`); same `content` rules as any tool result except no `tool_reference` blocks; `tool_result` blocks before text; send nothing after the final result; keep the call and its results in `messages` while running, and the call plus first result as long as `messages` contain a later result of it; keep the tool defined in every later request or the request returns a 400 error.
- After Claude ends its turn (`stop_reason: end_turn`, no tool call) while a call runs, keep going: wait until a call has a result, then send a `user` message with the late results. Do not count that message as the user's approval of a risky call. Set your own wait limit longer than your slowest tool, then end the calls. Claude may rarely call the same tool again and ignore the late result, so make repeat calls safe (return the running job or stored result). On Claude Haiku 5.5, send a ready result in a request of its own and the user's text after Claude's response.
- Empty response (`content` has no blocks): leave it out of `messages`. The API accepts it with the late result after it, but Claude might call `wait` and not report the result.
- Text the API adds: short text in running and late results counts toward input tokens (one or two tokens per output line in a late result); the wait tool can add a short paragraph to the system prompt (uses context window, not counted as input tokens). Claude's per-call reference text is not the call `id`; do not send or parse it.
- Worked example (3 requests): user task -> Claude calls `run_tests`; running result -> Claude says tests are running and calls `wait`; after 4 minutes, `wait` answer plus late result -> Claude reports the failure. Official example request uses model `claude-opus-5-6` with `anthropic-version: 2026-10-21`.
- Source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/make-tool-calls-async (fetched 2026-12-10) (model, platform or error-code details updated 2026-12-23)

## Related

- [async-tools](./async-tools.md)
- [async-tool-loop](./async-tool-loop.md)
- [manage-async-tool-calls](./manage-async-tool-calls.md)
- [handle-async-tool-output-safely](./handle-async-tool-output-safely.md)
- [async-tool-errors](./async-tool-errors.md)
- [handle-tool-calls](./handle-tool-calls.md)
