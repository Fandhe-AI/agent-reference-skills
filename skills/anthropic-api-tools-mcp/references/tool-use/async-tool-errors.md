<!-- source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/async-tool-errors / last verified: 2026-12-10 -->

# Async tool errors

Look up the 400 `invalid_request_error` messages that a request using async tools can return, with causes and fixes.

## Signature / Usage

```text
messages.2.content.0: a `tool_result` can set `status: "running"`, or follow an earlier result of the same call, only when the call's tool is a custom tool that the request defines.
```

## Options / Props

A request uses async tools if it has the wait tool, a running result, or a late result. Each error below is a 400 `invalid_request_error` returned before Claude is called; the message usually starts with the path of the block or field that caused it.

| Error (part of the message) | Cause | Fix |
| --- | --- | --- |
| `a request with a running or late result needs an entry for the wait tool` | `messages` contain a running or late result and `tools` has no wait tool entry | Add the wait tool to `tools`; rename a custom tool called `wait` (and its earlier calls) first; on a thread, replay in a new create request |
| `must leave the wait tool available after its last message` | A mid-conversation `tool_removal` withdrew the wait tool, or a `tool_addition` defined a custom tool named `wait` | Add it back with a `tool_addition` block `{"type": "tool_reference", "name": "wait"}` in a `system` message after the last `user` message; rename the custom `wait` tool |
| `Tool names must be unique` | Two tools share a name, for example the wait tool and a custom `wait` | Rename the custom tool and its earlier calls |
| `does not support async tools` | The model does not support async tools | Use a supported model, or turn async calls into ordinary calls and remove the wait tool |
| `not available for HIPAA-configured organizations` | Organization has HIPAA readiness enabled | Turn async calls into ordinary calls and remove the wait tool |
| `uses async tools, which that model does not support` | A model in `fallbacks` does not support async tools | Remove or replace it; leave `fallbacks` out if none is left |
| `cannot be used as an advisor in a request that uses async tools` | The advisor tool's `model` does not support async tools | Use a supported advisor model or remove the advisor tool |
| `` `compaction` cannot be used with a running or late `tool_result` `` | The `compaction` parameter (compaction on demand) is set while `messages` contain a running or late result | Leave `compaction` out; use compaction at a token threshold (`context_management` edit) unless `messages` already contain an on-demand compaction block |
| `only when the call's tool is a custom tool that the request defines` | The call's tool is not a custom tool (wait, bash, ...) or you removed its definition | Replace the call's results with one final result, or put the definition back and keep it in every later request |
| ``a `tool_result` for a call made by a program`` | A running result for a programmatic tool calling call | Send a final result (code waits about 4 minutes); set `allowed_callers` to `["direct"]` or omit it for slow tools |
| ``a `tool_result` that holds a `tool_reference` block`` | A running or late result has `tool_reference` blocks | Send one final result with only the `tool_reference` blocks once the tool finished; remove them from progress updates and late results |
| `cannot be mixed with other content` | `tool_reference` blocks beside text, image or document | Keep only `tool_reference` blocks in that result |
| `` `status` and `is_error` cannot be sent together `` | One block has both fields (`is_error: false` counts) | Keep `status` and remove `is_error`; use `status: "failed"` for failures; build the block yourself if an SDK helper sets `is_error` |
| ``content cannot be empty if `is_error` is true`` | A `failed` / `is_error` result has no `content` | Say what failed in `content` |
| ``all content must be type `text` if `is_error` is true`` | A `failed` / `is_error` result has a non-text block | Send only text |
| `Input should be 'running', 'completed' or 'failed'` | `status` has another value | Use one of the three values |
| `` `tool_use` ids were found without `tool_result` blocks immediately after `` | A call (possibly the wait call) has no result in the next message, or other content comes before it | Answer every call of the response ahead of any other content |
| `each tool_use must have a single result` | Two results for one call with no Claude response between them | If the older is a first running result, keep the newer final alone (or drop a newer running one); if a progress update, merge outputs with the newer `status`; if final, drop the newer |
| `was sent after the call ended` | A result followed the call's final result | Drop it; return the output via a later tool call if Claude still needs it |
| ``unexpected `tool_use_id` found in `tool_result` blocks`` | The result is not a first result and no async call has that `tool_use_id` | If the first result had no `status` the call was never async: drop the late result; fix a wrong ID; on a thread put the late result first in the first message; restore trimmed messages from your copy |
| `` `tool_result` blocks must come before other content `` | Text or image comes before a late result (consecutive `user` messages are merged) | Move results ahead of other content or drop it |

## Notes

- A request on a message thread that sends a result can also get 404 `thread_not_found`. In a batch, a request with the wait tool or `status` ends with an `errored` result instead of a 400.
- Turning async calls into ordinary calls: (1) end each running call (wait for the final result or end it yourself); (2) replace each async call's first result with one final result holding the output Claude should keep, leaving out "still running" text; (3) remove the call's late results and drop `user` messages left empty, adding a `user` message if `messages` would end with a Claude response; (4) if the fix says so, remove the wait tool and any `tool_addition` / `tool_removal` block that refers to it. These edits invalidate the prompt cache from the first edited message (from the start if the wait tool is removed) and can fail the preserved-thinking prefix check.
- Source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/async-tool-errors (fetched 2026-12-10)

## Related

- [async-tools](./async-tools.md)
- [make-tool-calls-async](./make-tool-calls-async.md)
- [manage-async-tool-calls](./manage-async-tool-calls.md)
- [async-tools-with-other-features](./async-tools-with-other-features.md)
- [troubleshooting-tool-use](./troubleshooting-tool-use.md)
