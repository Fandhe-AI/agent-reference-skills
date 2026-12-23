<!-- source: https://platform.claude.com/docs/en/build-with-claude/thinking / last verified: 2026-12-23 -->

# Thinking

Overview of Claude's thinking (reasoning) feature: turning it on, reading output, and how it interacts with tools, caching, effort, and the context window. On current models thinking runs as `thinking: {type: "adaptive"}` (Claude decides whether/how deeply to think per request); some earlier models instead use the legacy manual `extended-thinking` mode (see `extended-thinking.md`).

## Signature / Usage

```python
client = anthropic.Anthropic()

prompt = (
    "A $120 jacket is 25% off, and I have a $15 coupon. Sales "
    "tax is 8%. Which should the store apply first for the "
    "lowest total, and what do I pay?"
)

response = client.messages.create(
    model="claude-opus-5-6",
    max_tokens=16000,
    thinking={"type": "adaptive", "display": "summarized"},
    messages=[{"role": "user", "content": prompt}],
)

for block in response.content:
    match block.type:
        case "thinking":
            print(f"Thinking: {block.thinking}\n")
        case "text":
            print(f"Answer: {block.text}")
```

Response shape:

```json
{
  "content": [
    {"type": "thinking", "thinking": "Let me break this down...", "signature": "WaUjzk..."},
    {"type": "text", "text": "Based on my analysis..."}
  ]
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `thinking.type` | `"adaptive"` \| `"disabled"` \| `"between_tools"` \| `"enabled"` (legacy) | Thinking is on by default on Opus 5.6, Sonnet 5.6, Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable 5.2 / 5.1 / 5, Mythos 5.2 / 5.1 / 5, Mythos Preview, Opus 5, and Sonnet 5. It is off unless set on Opus 4.8 / 4.7 / 4.6 and Sonnet 4.6. Opus 5.6 and Sonnet 5.6 are always on (`"disabled"` and `"enabled"` return 400). Only Sonnet 5.5 accepts `"between_tools"`. |
| `thinking.display` | `"summarized"` \| `"omitted"` \| `"updates"` (beta) \| `"titles"` (beta) | `"omitted"` (empty `thinking`, populated `signature`) is the default on Opus 5.6, Sonnet 5.6, Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable 5.2 / 5.1 / 5, Mythos 5.2 / 5.1 / 5, Mythos Preview, Opus 5, Sonnet 5, Opus 4.8, Opus 4.7; `"summarized"` is the default on Opus 4.6, Sonnet 4.6, Opus 4.5, Haiku 4.5. `"updates"` needs `thinking-display-updates-2026-08-18`; `"titles"` needs `thinking-display-titles-2026-12-01` and streaming (see thinking-titles.md). Billing is identical for every value. |
| `thinking.block_binding.prefix_mismatch_behavior` | `"error"` \| `"drop_block"` | Beta header `thinking-binding-controls-2026-08-01`. Chooses whether a thinking block whose earlier history changed is rejected or dropped; the response then carries an `input_transformations` array. See preserved-thinking.md. |
| `effort` (`output_config.effort`) | `low` \| `medium` \| `high` \| `xhigh` \| `max` | Controls how much Claude thinks in adaptive mode; see effort.md. |

## Notes

- Thinking tokens are billed as output tokens and count toward `max_tokens`, even when not returned to you.
- **Configuring thinking**: models differ in default and rejected `thinking.type` values — see thinking-troubleshooting.md's per-model configuration table for the authoritative list.
- **Summarized thinking**: the `thinking` text is always a *summary* of Claude's reasoning, never the raw chain of thought; writing the summary has no charge, and you are billed the full underlying thinking-token count. On Claude Opus 5.6 and Claude Sonnet 5.6 each summary arrives after the reasoning ends, and a `"summarized"` block can still come back empty.
- **Streaming**: thinking streams as `thinking_delta` events inside `content_block_delta`, followed by one `signature_delta` before `content_block_stop`. With `display: "omitted"`, no `thinking_delta` events are emitted.
- **Thinking and effort**: `thinking` controls *whether* Claude thinks; `effort` (`output_config.effort`, not inside `thinking`) controls how much work goes into the whole response, including thinking depth. Never pass `"adaptive"` as an effort value.
- **Thinking with tool use**: `tool_choice` `any` / `tool` works with adaptive thinking except on models that don't support forced tool use (Fable 5.2 / 5.1, Mythos 5.2 / 5.1, Opus 5.6 / 5.5, Sonnet 5.6 / 5.5 return 400 regardless of thinking settings); a forced call has no thinking block. Extended thinking only supports `auto` / `none`. A tool loop is one assistant turn; if the thinking setting changes between a tool call and its result, the API serves that request with thinking off without an error. When returning tool results, pass back every `thinking` / `redacted_thinking` block complete and unmodified.
- **Interleaved thinking**: changes where thinking blocks appear; adaptive thinking also reasons after tool results when the result calls for it. With server tools, one response can hold thinking blocks between its calls.
- **Progress updates between tool calls**: on models that write them, notes between tool calls come back as their own `thinking` blocks. `"omitted"` leaves them empty, `"updates"` (beta) returns update text only, `"summarized"` returns summary text for both. On Sonnet 5.5, `thinking: {"type": "between_tools"}` (effort `high` or below) turns off up-front thinking.
- **Thinking block preservation by model**: Opus 4.5 and later Opus models, Sonnet 4.6 and later Sonnet models, Haiku 5.5, Fable 5.2, Mythos 5.2, Fable 5.1, Mythos 5.1, Fable 5, Mythos 5, Mythos Preview keep all prior turns' thinking blocks in context (billed as input on later turns); earlier Opus/Sonnet and all Haiku models through Haiku 4.5 keep only the last turn and the API strips older blocks automatically when you pass them back. A block is readable only by the model that produced it and certain other models; the API drops (without error or billing) blocks the target model can't read.
- **Preserved thinking**: newer models check each `thinking` / `redacted_thinking` block's `signature` for the producing model and an unchanged prefix (`system`, `tools`, earlier messages). When the check fails and `prefix_mismatch_behavior` is unset, Fable 5.2, Mythos 5.2, Mythos 5.1, Opus 5.6, and Sonnet 5.6 return 400; Fable 5.1, Opus 5.5, Sonnet 5.5, and Haiku 5.5 can return 400. Keep history append-only. Blocks from Opus 5.6, Sonnet 5.6, Sonnet 5.5, Haiku 5.5, Fable 5.2, and Mythos 5.2 are also tied to the producing account. See preserved-thinking.md.
- **Prompt caching**: thinking config and resolved `effort` are rendered into the prompt, so changing either invalidates cache breakpoints (see caching-context/prompt-caching.md).
- **Redacted thinking blocks**: `redacted_thinking` blocks (safety-redacted reasoning) must also be passed back unmodified; filtering by `block.type == "thinking"` alone silently drops them and breaks the round trip.
- Non-default `temperature`/`top_p`/`top_k` return a 400 error on the newest models regardless of thinking; on older models this restriction applies only while thinking is on. Migration (2023-06-01 → 2026-10-21): on API version `2026-10-21` these three parameters are removed and any request that sends them returns 400 on every model (see api-basics/versioning.md).
- Claude Fable 5 / Claude Mythos 5 never return the raw chain of thought; both models can refuse (`stop_details.category: "reasoning_extraction"`) if a request tries to elicit internal reasoning as response text.

- Source: https://platform.claude.com/docs/en/build-with-claude/thinking, https://platform.claude.com/docs/en/build-with-claude/thinking/reference/configuration, https://platform.claude.com/docs/en/build-with-claude/thinking/reference/tool-use, https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools (retrieved 2026-12-23)

## Related

- [extended-thinking.md](./extended-thinking.md)
- [thinking-steering-and-cost.md](./thinking-steering-and-cost.md)
- [thinking-tool-workflows.md](./thinking-tool-workflows.md)
- [thinking-troubleshooting.md](./thinking-troubleshooting.md)
- [effort.md](./effort.md)
- [thinking-titles.md](./thinking-titles.md)
- [preserved-thinking.md](./preserved-thinking.md)
