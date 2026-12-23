<!-- source: https://platform.claude.com/docs/en/build-with-claude/thinking/adaptive / last verified: 2026-12-23 -->

# Steering thinking

Steer how often and how deeply Claude thinks with effort levels, system-prompt guidance, and per-message steering; how thinking is priced.

## Signature / Usage

```python
client = anthropic.Anthropic()

prompt = (
    "Our nightly job fails on the last day of some months, but "
    "not all. It adds one month to the current date. What is the "
    "likely bug?"
)

response = client.messages.create(
    model="claude-opus-5-6",
    max_tokens=16000,
    thinking={"type": "adaptive"},
    messages=[{"role": "user", "content": prompt}],
)

for block in response.content:
    if block.type == "text":
        print(block.text)
```

System-prompt steering (more thinking):

```text
This task involves multistep reasoning. Think carefully before responding.
```

System-prompt steering (less thinking):

```text
Thinking adds latency and should only be used when it will meaningfully improve answer quality, typically for problems that require multistep reasoning. When in doubt, respond directly.
```

## Options / Props

| Effort level | Thinking behavior |
|---|---|
| `max` | The most readily and the most deeply, with no limit on length apart from `max_tokens`. |
| `xhigh` | More readily and more deeply than at `high`, for long exploration. |
| `high` (default on every model except Opus 5.6, Opus 5.5, Sonnet 5.6, and Haiku 5.5) | On most requests that gain from it, and deeply on complex ones. |
| `medium` (default on Opus 5.6, Opus 5.5, Sonnet 5.6, and Haiku 5.5) | A moderate amount; can skip thinking on routine questions. |
| `low` | As little as possible. |

## Notes

- Effort (`output_config.effort`) is the primary lever for how often Claude thinks; lower effort before reaching for prompt-based steering.
- Two steering levers beyond effort: system-prompt guidance (shifts the threshold for the whole conversation) and per-message steering (appended to a single user turn, e.g. "Please think hard before responding." / "Answer directly without deliberating.").
- On Haiku 5.5, a discouraging system-prompt phrase doesn't reliably reduce thinking. On the Claude API and Google Cloud, run routine turns on that model with less thinking via a per-message effort change (beta), which also keeps the prompt cache.
- Assistant turns don't need to start with a thinking block in adaptive mode; history assembled from mixed sources (with/without thinking) is valid without reinserting blocks.
- Consecutive requests that keep the same thinking config and effort level preserve prompt caching; changing either invalidates cache breakpoints. Setting effort explicitly to the model default is equivalent to omitting it (no cache break).
- Cost control: `max_tokens` is a hard cap on total output (thinking + text); `effort` is soft guidance on how much of that goes to thinking. If you see `stop_reason: "max_tokens"`, either raise `max_tokens` or lower `effort`.
- Pricing: thinking has no separate price; thinking tokens are billed as output (`usage.output_tokens_details.thinking_tokens`, the full reasoning count) for every `display` value, and earlier-turn thinking blocks kept in context are billed as input. When streaming, the breakdown appears only on the final `message_delta` event.
- No effort level guarantees a thinking block. On Opus 5.6, asking for only a number at `low` / `medium` effort can occasionally skip steps and miscalculate; on Sonnet 5.6, asking for a direct answer can cause mistakes in multistep calculations.
- `build-with-claude/thinking-steering-and-cost` now redirects to `thinking/adaptive`; cost moved to `thinking/pricing`.
- Source: https://platform.claude.com/docs/en/build-with-claude/thinking/adaptive, https://platform.claude.com/docs/en/build-with-claude/thinking/pricing (retrieved 2026-12-23)

## Related

- [thinking.md](./thinking.md)
- [effort.md](./effort.md)
- [thinking-tool-workflows.md](./thinking-tool-workflows.md)
