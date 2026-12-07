---
source: https://dev.meta.ai/docs/muse-code/agents
---

# Ask the lead for a model

By default, a subagent runs on the same model as your main session, the lead. For a one-off request, name the model in your prompt.

## Signature / Usage

```text
Split the test suite into four parts and run each part in a subagent using muse-ember-1.0. If that model isn't available, stop and tell me.
```

## Notes

- The lead doesn't switch its subagents to a lower-cost model on its own: Muse Code tells it to keep them on its own model unless a task clearly needs a different capability or cost. The lead starts those subagents as a [workflow](https://dev.meta.ai/docs/muse-code/workflows) and sets the model on each one, so this works when workflows are available in your build.
- Use the exact model ID, such as `muse-ember-1.0`. With only the model's name, the lead guesses an ID, and Muse Code rejects a wrong one.
- The model must be in your [`/models`](https://dev.meta.ai/docs/muse-code/configuration#model) list. Muse Code rejects a subagent on a model your account doesn't offer.
- Say what to do when the model isn't available; otherwise the lead can rerun the work on its own model, which costs more.
- Check which model ran in the session record: the lead's reply relies on what the subagents say about themselves. [`muse export`](https://dev.meta.ai/docs/muse-code/extending#headless) records the model ID each subagent ran on.
- Asking works for a single request. For repeated runs, or when the cost split matters, [define agents](./agent-definitions.md) instead.
- Muse Code subagents are separate from Claude Code, OpenAI Codex and OpenCode subagents.
- Source: https://dev.meta.ai/docs/muse-code/agents (retrieved 2026-12-07)

## Related

- [agent-definitions.md](./agent-definitions.md)
- [subagents.md](./subagents.md)
