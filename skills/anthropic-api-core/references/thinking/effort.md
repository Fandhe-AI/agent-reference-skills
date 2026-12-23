<!-- source: https://platform.claude.com/docs/en/build-with-claude/effort / last verified: 2026-12-23 -->

# Effort

Control how many tokens Claude spends when responding (text, tool calls, and thinking) via `output_config.effort`, trading off thoroughness against cost/latency.

## Signature / Usage

```python
response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=4096,
    messages=[{"role": "user", "content": "Analyze microservices vs monolith trade-offs"}],
    output_config={"effort": "medium"},
)
```

## Options / Props

| Level | Description | Typical use case |
|---|---|---|
| `max` | No constraints on token spending. | Deepest reasoning/analysis. |
| `xhigh` | Extended capability for long-horizon work. | 30+ min agentic/coding tasks, million-token budgets. |
| `high` (default on every supported model except Opus 5.6, Opus 5.5, Sonnet 5.6, and Haiku 5.5) | Spends as many tokens as the task needs; same as omitting the parameter on those models. | Complex reasoning, hard coding, agentic tasks. |
| `medium` (default on Opus 5.6, Opus 5.5, Sonnet 5.6, and Haiku 5.5) | Balanced, moderate token savings. | Agentic tasks needing speed/cost/perf balance. |
| `low` | Most efficient. | Simple tasks, subagents. |

Supported models: see the official Availability table (includes `claude-opus-5-6` and `claude-sonnet-5-6`). Claude 4.7 and later models support both `xhigh` and `max`; the only other models that support `max` are Claude Mythos Preview, Claude Opus 4.6, and Claude Sonnet 4.6, which don't support `xhigh`.

Most Claude models default to `high` effort; Opus 5.6, Opus 5.5, Sonnet 5.6, and Haiku 5.5 default to `medium`. Setting `effort` to the model's default produces exactly the same behavior as omitting the parameter. With Managed Agents, the default level for some models differs from the Messages API default.

## Notes

- Affects **all tokens** in the response: text, tool calls/arguments, and thinking (when active) — doesn't require thinking to be enabled.
- Lower effort with tool use: fewer/combined tool calls, less preamble, terser confirmations. Higher effort: more calls, more explanation, more detailed summaries.
- Per-model recommended starting points differ significantly (e.g. Opus 4.7/4.8 recommend starting at `xhigh` for coding/agentic work; Sonnet 4.6 recommends explicit `medium` to avoid unexpected latency at the `high` default). Consult the model-specific guidance sections on this page before shipping a default.
- On Claude Opus 5, thinking cannot be disabled at `xhigh`/`max` effort (400 error). On Claude Opus 5.6 and Claude Sonnet 5.6, thinking is always on: `thinking: {"type": "disabled"}` (and `between_tools`) returns 400 at every effort level; start with `medium` and test other levels.
- `output_config.effort` is a request-level setting; changing it between requests does not preserve cached prefixes.

- Source: https://platform.claude.com/docs/en/build-with-claude/effort (retrieved 2026-12-23)

## Related

- [thinking.md](./thinking.md)
- [thinking-steering-and-cost.md](./thinking-steering-and-cost.md)
- [mid-conversation-effort-example.md](./mid-conversation-effort-example.md)
