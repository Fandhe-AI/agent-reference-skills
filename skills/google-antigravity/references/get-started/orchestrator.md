---
source: https://antigravity.google/docs/models#orchestrator
---

# Orchestrator

A model selector option that pairs a larger planner model with a faster executor model in a single conversation.

## Signature / Usage

Select Orchestrator at startup in the CLI (or in headless mode):

```bash
agy --model "Orchestrator (Neon)"
agy -p "Add input validation to the signup form and run the tests." --model "Orchestrator (Carbon)"
```

**Orchestrator** is available on **Google AI Ultra**, **Google AI Pro** (paid plans, or trials with eligible premium devices), and **Gemini Enterprise**. A larger **orchestrator (planner) model** plans and reviews the work, while a faster **executor model** carries out searches, file edits, builds, and tests.

On **Google AI Ultra** and **Google AI Pro** in the **Antigravity App**, choose the orchestrator and executor models and their thinking levels under **Settings** > **Models** > **Orchestrator Settings**, or hover **Orchestrator** in the model selector to override the planner for a single conversation.

### How it works

Orchestrator isn't a router that classifies your prompt upfront and sends the whole request to a single model. Both models collaborate within the same task and hand control back and forth:

- **The orchestrator model plans.** Each message you send starts with a read-only planning phase in which the planner explores the codebase, resolves ambiguities, and writes a concrete implementation plan, including the conditions that should trigger re-planning. If your message is a question, review, or explanation that doesn't need changes, the planner answers it directly; for small follow-ups whose steps are already settled, it hands off a short plan right away.
- **The executor model does the work.** Once the plan is ready, the executor (such as **Gemini 4 Hydrogen**) takes over to search, apply file edits, write code, run builds and tests, and verify the results against the plan.
- **Control returns when something unexpected happens.** If the executor runs into friction, such as a verification step that fails twice, an interface that behaves differently than expected, or a design choice the plan didn't settle, it hands control back to the planner, which inspects the conversation state, repairs the plan, and hands execution back to the executor.
- **The orchestrator model reviews progress.** On longer tasks, and whenever you send a message while the executor is working, the executor reports its progress to the planner, which checks what was done against the plan and then wraps up the completed task, continues the remaining steps, or updates the plan.

### Select Orchestrator

- **App**: Click the model selector under the conversation prompt box and click **Orchestrator**. On Google AI Ultra and Google AI Pro, this uses your active **Orchestrator Model** from **Settings** > **Models** > **Orchestrator Settings**, or you can hover **Orchestrator** to pick a planner model and thinking level for the current conversation only. Orchestrator stays selected for the rest of the conversation until you choose a different model. Custom orchestrator and executor model selection in the App applies to local conversations.
- **CLI interactive picker**: Run `/model`, highlight **Orchestrator** (on Google AI Ultra and Google AI Pro, use left / right arrows to choose a **Planner**, and in `v1.5.14+`, press Tab to choose an **Executor** and their effort levels), and press Enter. Your choice persists across sessions.
- **CLI at startup**: Pass the model's name or identifier when you launch the CLI or run it in headless mode (use `--model gemini-pro-orchestrator` in Gemini Enterprise).

Run `agy models` to list every model identifier available to your account. Because Orchestrator planner and executor effort levels are configured inside `/model`, standalone `--effort` and `/effort` don't apply to it; running `/effort` while Orchestrator is selected reports that effort isn't adjustable for it, for example `Effort isn't adjustable for Orchestrator (Carbon).`

## Options / Props

| Role | Responsibilities | Supported models |
| --- | --- | --- |
| **Orchestrator Model** (planner) | Explores the codebase, writes the plan, and reviews progress | **Gemini 4 Neon** (default), **Gemini 4 Carbon**, **Claude Opus 5.5** |
| **Executor Model** | Searches, edits files, runs builds and tests | **Gemini 4 Hydrogen** (default), **Gemini 4 Neon**, **Claude Sonnet 5.5** |

Available models and thinking levels match your plan. If you select **Gemini 4 Neon** as both the orchestrator and executor at different thinking levels (for example, `High` for planning and `Low` for execution), Orchestrator hands off between them as usual; if you set both to the same thinking level, Antigravity runs that model directly without a separate hand-off.

### When to use Orchestrator

- **Orchestrator (recommended default)**: Most day-to-day development, such as feature work, bug fixes, refactoring, and multi-file debugging.
- **Gemini 4 Neon or Gemini 4 Carbon**: Work where every intermediate step needs maximum reasoning depth on a single model, such as designing complex distributed systems from scratch, untangling subtle concurrency race conditions, or running multi-repository migrations.
- **Gemini 4 Hydrogen**: Fast, everyday coding and maintenance tasks where you don't need a separate planning phase, such as package upgrades, code deduplication, scaffolding boilerplate, writing unit tests for well-defined functions, updating documentation, or generating quick scripts.

## Notes

- Gemini Enterprise: In Gemini Enterprise (and with Application Default Credentials), **Orchestrator** (`gemini-pro-orchestrator`) only runs **Gemini 4 Carbon** (`High`) as the planner paired with **Gemini 4 Hydrogen** (`High`) as the executor, and appears whenever both models are available to your account. The planner slide-out submenu, **Orchestrator Settings**, and `/model` **Planner** bar (including Gemini 4 Neon and Claude options) are available only on Google AI Ultra and Google AI Pro.
- Orchestrator keeps a single agent in your conversation and hands off between planning and execution within each turn. To have multiple agents work in parallel or check each other's work, use subagents, Swarm, Boost, or Teamwork.
- Source: https://antigravity.google/docs/models#orchestrator (retrieved 2026-12-07)

## Related

- [Choose a model](./models.md)
- [Enterprise supported models](./enterprise-models.md)
