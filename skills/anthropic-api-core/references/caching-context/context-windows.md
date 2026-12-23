<!-- source: https://platform.claude.com/docs/en/build-with-claude/context-windows / last verified: 2026-12-23 -->

# Context windows

How the context window works, how thinking and tool use count toward it, per-model sizes, context awareness, and overflow behavior.

## Signature / Usage

Context-awareness tags the API injects automatically (only Sonnet 4.5 and Haiku 4.5 have context awareness; you never send them):

```xml
<budget:token_budget>200000</budget:token_budget>
...
<system_warning>Token usage: 35000/200000; 165000 remaining</system_warning>
```

## Options / Props

| Models | Context window | Max output |
|---|---|---|
| Fable 5.2, Mythos 5.2, Fable 5.1, Mythos 5.1, Fable 5, Mythos 5, Opus 5.6, Opus 5.5, Opus 5, Opus 4.8, Opus 4.7, Opus 4.6, Sonnet 5.6, Sonnet 5.5, Sonnet 5, Sonnet 4.6, Haiku 5.5 | 1M tokens (default, no beta header, standard pricing; on Haiku 5.5 only, prompts over 100,000 tokens cost more) | 128k tokens |
| Opus 4.5, Sonnet 4.5, Sonnet 4, Haiku 4.5 | 200k tokens | 64k tokens |
| Opus 4.1, Opus 4 | 200k tokens | 32k tokens |

Some of these models are retired or limited-availability on some platforms; see the [All models](https://platform.claude.com/docs/en/models/overview#all-models) table. Max output is the synchronous Messages API limit. Max images/PDF pages per request: 600 (100 for models with a 200k-token context window).

## Notes

- Source: https://platform.claude.com/docs/en/build-with-claude/context-windows (retrieved 2026-12-23)
- Everything in the request counts: system prompt, all of `messages` (tool results, images, documents), tool definitions, plus the output Claude generates (including thinking).
- Cached prompt prefixes still occupy the context window — caching changes what you pay, not whether tokens count.
- Thinking and the window: current-turn thinking always counts toward `max_tokens`/output tokens. Prior-turn thinking counts only on "keep-all" models (Opus 4.5 and later, Sonnet 4.6 and later, Haiku 5.5, Fable 5.1, Mythos 5.1, Fable 5, Mythos 5, Mythos Preview); on earlier Opus/Sonnet and all Haiku models through Haiku 4.5 the API strips prior thinking blocks automatically when you pass them back.
- Tool result handling with thinking: when returning a `tool_result`, the accompanying thinking block from that turn must be sent back unmodified — the only case where you're required to return thinking blocks.
- Other models (including the 5.6 models) don't receive the injected budget tags; give an explicit budget with [task budgets](../messages/task-budgets.md) (beta) on a model that supports them.
- Overflow: if input alone exceeds the context window, the API returns a 400 `invalid_request_error` ("prompt is too long"). If input + `max_tokens` exceeds the window, Claude 4.5+ models accept the request and may stop with `stop_reason: "model_context_window_exceeded"` instead of erroring (earlier models need the `model-context-window-exceeded-2025-08-26` beta header to opt into this behavior).
- For long-running conversations, prefer server-side [compaction](./compaction.md) over manual context management.

## Related

- [compaction.md](./compaction.md)
- [context-editing.md](./context-editing.md)
