<!-- source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/async-tools / last verified: 2026-12-10 -->

# Async tools

Answer a slow custom-tool call on the Messages API right away with a running result, let Claude keep working, and send the tool's result later.

## Signature / Usage

```json
{
  "type": "tool_result",
  "tool_use_id": "toolu_01",
  "content": "Started job 12. The tests are still running.",
  "status": "running"
}
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `status` (on `tool_result`) | `"running"` \| `"completed"` \| `"failed"` | `running` leaves the call open for more results; `completed` / `failed` end it |
| Wait tool | `{"type": "wait_20261101", "name": "wait", "max_wait_seconds": 600}` | Client tool declared in `tools`; Claude calls it when it has nothing to do until a result arrives |
| `capabilities.async_tools.supported` | boolean (Models API) | Read it to check a model in code on the Claude API |

### Terms

| Term | Meaning |
| --- | --- |
| First result | The result in the `user` message right after the call |
| Late result | Any later result for the same call |
| Running result | `tool_result` with `status: "running"`; leaves the call open |
| Final result | Any other `tool_result`; ends the call |
| Async call | A call whose first result is a running result; running until its final result is in `messages` |
| Progress update | A late result that is a running result |

### Supported models (Claude API)

claude-fable-5-2, claude-mythos-5-2, claude-fable-5-1, claude-mythos-5-1, claude-fable-5, claude-mythos-5, claude-opus-5-5, claude-opus-5, claude-sonnet-5-5, claude-sonnet-5, claude-haiku-5-5, claude-opus-4-8. Amazon Bedrock, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic / Google managed) and Microsoft Foundry list subsets; Amazon Bedrock (bedrock-runtime) is InvokeModel only (not Converse) and unavailable in AWS GovCloud. The official page lists the per-platform model table.

## Notes

- Status: Available on the Messages API (stable). Zero data retention eligible (excludes Covered Models); not HIPAA eligible. Applicable endpoint: `/v1/messages` with the wait tool or `status: "running"` tool results.
- Use for custom tools that take minutes (test run, build, job on another system). For a tool that returns in seconds an ordinary result is simpler, because sending a result later usually costs another request and response.
- The API keeps no connection open during a wait, measures no timeout, and does not report which calls are running; it reads state only from the conversation. Your application runs the work, tracks running calls, does the waiting, and sends each result.
- The tool runner does not support async tools; write the loop yourself (see async-tool-loop.md). Batch processing does not support them either.
- Read handle-async-tool-output-safely.md before building, especially if a tool takes a risky step such as a deploy or payment.
- Reading path: make-tool-calls-async.md (changes every loop needs), async-tool-loop.md (complete program), handle-async-tool-output-safely.md, manage-async-tool-calls.md (progress updates, show Claude's text, end a call early), async-tools-with-other-features.md, async-tool-errors.md (400 errors).
- Distinct from Claude Managed Agents async tools (`async_tools: {"type": "enabled"}` on session creation, beta), which are covered by the anthropic-managed-agents skill.
- Source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/async-tools (fetched 2026-12-10)

## Related

- [make-tool-calls-async](./make-tool-calls-async.md)
- [async-tool-loop](./async-tool-loop.md)
- [handle-async-tool-output-safely](./handle-async-tool-output-safely.md)
- [manage-async-tool-calls](./manage-async-tool-calls.md)
- [async-tools-with-other-features](./async-tools-with-other-features.md)
- [async-tool-errors](./async-tool-errors.md)
- [handle-tool-calls](./handle-tool-calls.md)
