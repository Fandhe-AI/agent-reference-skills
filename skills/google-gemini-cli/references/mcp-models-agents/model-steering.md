---
source: https://geminicli.com/docs/cli/model-steering
---

# Model steering (experimental)

Model steering lets you give real-time guidance to Gemini CLI while it is executing a task, to correct course, add context, or skip steps without restarting the agent.

## Signature / Usage

Model steering is experimental and disabled by default. Enable it with `/settings` (search for **Model Steering** and set it to **true**) or add the following to your `settings.json`:

```json
{
  "experimental": {
    "modelSteering": true
  }
}
```

When model steering is enabled, Gemini CLI treats any text you type while the agent is working as a steering hint:

1. Start a task (for example, "Refactor the database service").
2. While the agent is working (the spinner is visible), type your feedback in the input box.
3. Press **Enter**.

Gemini CLI acknowledges your hint with a brief message and injects it directly into the model's context for the very next turn.

## Options / Props

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `experimental.modelSteering` | boolean | `false` (disabled by default) | Enables model steering. |

## Notes

- Common use cases:
  - Correcting a path: "Actually, the utilities are in `src/common/utils`."
  - Skipping a step: "Skip the unit tests for now and just focus on the implementation."
  - Adding context: "The `User` type is defined in `packages/core/types.ts`."
  - Redirecting the effort: "Stop searching the codebase and start drafting the plan now."
  - Handling ambiguity: "Use the existing `Logger` class instead of creating a new one."
- How it works: it uses a small, fast model to generate a one-sentence acknowledgment; it prepends an internal instruction telling the main agent to re-evaluate the active plan, classify the update (for example, as a new task or extra context), and apply minimal-diff changes to affected tasks; the hint is delivered at the beginning of the agent's next turn.
- Particularly useful during complex Plan Mode workflows or long-running subagent executions.
- Gemini API / Google GenAI SDK are covered by the google-gemini-api skill; this is a Gemini CLI feature.
- Source: https://geminicli.com/docs/cli/model-steering (v0.72.1, retrieved 2026-12-07)
- See also: Subagents (https://geminicli.com/docs/core/subagents)

## Related

- [Plan Mode](./plan-mode.md)
- [Model selection](./model-selection.md)
