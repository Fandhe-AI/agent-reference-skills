<!-- source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use / last verified: 2026-12-10 -->

# Parallel tool use

By default, Claude may return several `tool_use` blocks in one assistant turn; this page covers execution strategy, message formatting, and how to disable it.

## Signature / Usage

```json
{"tool_choice": {"type": "auto", "disable_parallel_tool_use": true}}
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| tool_choice.disable_parallel_tool_use | boolean | Not a top-level param; lives inside `tool_choice`. With `auto`: at most one tool call per response (or plain text). With `any`/`tool`: exactly one tool call. |

## Notes

- The API doesn't prescribe execution order for multiple `tool_use` blocks — run concurrently, sequentially, or mixed, based on whether tools are independent/read-only vs. side-effecting/ordered.
- Always return one `tool_result` per `tool_use` block, all together in the next user message, matched by `tool_use_id`, with every `tool_result` block before any text. If a call wasn't executed (e.g. sequential batch stopped after an earlier failure), still return its `tool_result` with `is_error: true` and a brief explanation.
- Computer use and browser use are stricter: when Claude returns several of their member calls in one turn (a batch action), run them sequentially in the order they appear and stop at the first failure; each tool defines the exact text to return for the skipped calls (see computer-use-tool.md).
- Claude Fable 5.1 may issue fewer parallel tool calls than earlier models, most noticeably in long agent loops where the next reads are only implied (custom coding agents, bash and text editor harnesses, computer use). Standard function calling is unaffected; for the batching instruction, see the Claude Fable 5.1 prompting guide (anthropic-prompt-eval skill, by name).
- `disable_parallel_tool_use: true` with `tool_choice` type `any` or `tool` makes Claude call exactly one tool, but Claude Fable 5.2 and 5.1, Mythos 5.2 and 5.1, Opus 5.6 and 5.5, and Sonnet 5.6 and 5.5 do not support those `tool_choice` types (400 error) (see define-tools.md, Forcing tool use).
- Claude 4+ models call tools in parallel by default when beneficial. To increase the rate further, add to the system prompt: `"For maximum efficiency, whenever you need to perform multiple independent operations, invoke all relevant tools simultaneously rather than sequentially."` — or the stronger `<use_parallel_tool_calls>` block variant for more aggressive parallelism.
- User-message phrasing also nudges parallelism: "Check the weather in Paris and London simultaneously" outperforms "What's the weather in Paris? Also check London."
- Troubleshooting: the most common cause of Claude avoiding parallel calls is sending each `tool_result` in a separate user message instead of all together in one — this "teaches" Claude away from parallelism. Measure success via average tool_use blocks per tool-calling message (should be > 1.0).
- To reduce accidental batching of dependent calls, add: `"Only batch tool calls that are independent of each other."`
- Availability: on by default in the Messages API on all supported platforms (Claude API, Bedrock incl. bedrock-runtime, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed and Google managed), Microsoft Foundry); in Managed Agents it is always on (beta).
- Async tools (optional, for slow custom tools): a call's `tool_result` block in the next user message can have `status: "running"`; send the tool's output in later messages. With async tools the rule that every `tool_result` follows its `tool_use` immediately applies to each call's first result only.
- Source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use (fetched 2026-11-14; async-tools note added 2026-12-10; `tool_choice` model list checked 2026-12-23)
- The SDK Tool Runner handles multi-call responses and result formatting automatically — use the manual pattern on this page only when you need custom batching, ordering, or error handling.

## Related

- [handle-tool-calls](./handle-tool-calls.md)
- [tool-runner](./tool-runner.md)
- [define-tools](./define-tools.md)
- [async-tools](./async-tools.md)
