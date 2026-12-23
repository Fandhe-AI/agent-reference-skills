---
source: https://antigravity.google/docs/models#orchestrator
---

# Orchestrator

A model selector option that pairs a larger planner model with a faster executor model in a single conversation.

## Signature / Usage

Select Orchestrator at startup in the CLI (or in headless mode):

```bash
agy --model gemini-pro-orchestrator
agy -p "Add input validation to the signup form and run the tests." --model gemini-pro-orchestrator
```

**Orchestrator** is available on **Google AI Ultra**, **Google AI Pro** (paid plans, or trials with eligible premium devices), **Gemini Team plans**, **Google Workspace pay-as-you-go**, and **Gemini Enterprise** (including Google Cloud project pay-as-you-go and Application Default Credentials). A larger **orchestrator (planner) model** plans and reviews the work, while a faster **executor model** carries out searches, file edits, builds, and tests.

In the **Antigravity App**, choose your default orchestrator and executor models and thinking levels under **Settings** > **Models** _(labeled **Models & Usage** in `v2.42`)_ > **Orchestrator Settings**, or hover **Orchestrator** in the model selector to override the planner for a single conversation.

### How it works

Orchestrator isn't a router that classifies your prompt upfront and sends the whole request to a single model. Both models collaborate within the same task and hand control back and forth:

- **The orchestrator model plans.** Each message you send starts with a read-only planning phase in which the planner explores the codebase, resolves ambiguities, and writes a concrete implementation plan, including the conditions that should trigger re-planning. If your message is a question, review, or explanation that doesn't need changes, the planner answers it directly; for small follow-ups whose steps are already settled, it hands off a short plan right away.
- **The executor model does the work.** Once the plan is ready, the executor (such as **Gemini Helium**) takes over to search, apply file edits, write code, run builds and tests, and verify the results against the plan.
- **Control returns when something unexpected happens.** If the executor runs into friction, such as a verification step that fails twice, an interface that behaves differently than expected, or a design choice the plan didn't settle, it hands control back to the planner, which inspects the conversation state, repairs the plan, and hands execution back to the executor.
- **The orchestrator model reviews progress.** On longer tasks, and whenever you send a message while the executor is working, the executor reports its progress to the planner, which checks what was done against the plan and then wraps up the completed task, continues the remaining steps, or updates the plan.

### Select Orchestrator

- **App**: Click the model selector under the conversation prompt box, then click **Orchestrator** to use your active **Orchestrator Model** from **Settings** > **Models** > **Orchestrator Settings**, or hover **Orchestrator** to pick a planner model and thinking level for the current conversation only. Orchestrator stays selected for the rest of the conversation until you choose a different model. Custom orchestrator and executor model selection applies to local conversations and to personal Google Accounts on hosted Remote Agents; business and enterprise hosted remote sessions don’t support custom selection.
- **CLI interactive picker**: Run `/model`, highlight **Orchestrator**, use ← / → to change a role or effort level, press Tab to move between **Planner**, **Executor**, and their effort controls, and press Enter. Your choice persists across sessions (requires `v1.5.14+` on personal plans, or `v1.5.28+` on business and enterprise plans).
- **CLI at startup**: Pass `gemini-pro-orchestrator` (or another Orchestrator identifier from `agy models`) when you launch the CLI or run it in headless mode. In local sessions on supported builds, Orchestrator uses your saved `/model` planner and executor roles (or your plan’s defaults).

Run `agy models` to list every model identifier available to your account. Because Orchestrator planner and executor effort levels are configured inside `/model`, standalone `--effort` and `/effort` don't apply to it; running `/effort` while Orchestrator is selected reports that effort isn't adjustable for it, for example `Effort isn't adjustable for Orchestrator (Carbon).`

## Options / Props

| Role | Responsibilities | Supported models |
| --- | --- | --- |
| **Orchestrator Model** (planner) | Explores the codebase, writes the plan, and reviews progress | **Gemini Neon** (default), **Gemini Carbon**, **Gemini Argon** _(Gemini Enterprise via Google Cloud console or Gemini Platform API only)_, **Claude Opus 5.5** |
| **Executor Model** | Searches, edits files, runs builds and tests | **Gemini Helium** (default), **Gemini Hydrogen** _(fallback when Gemini Helium isn’t available)_, **Gemini Neon**, **Claude Sonnet 5.5** |

Models and thinking levels match your plan and admin catalog, defaulting to the first enabled model at `High` effort (or highest enabled). Pairing **Gemini Neon** at different effort levels (for example, `High` planner, `Low` executor) hands off normally; setting both to the same effort (`v2.36.0+` App / `v1.5.17+` CLI) runs that model directly without a hand-off.

| Surface or plan | Orchestrator support |
| --- | --- |
| **Business and Enterprise** | Custom planner and executor selection in local App (`v2.40.0+`) and CLI (`v1.5.28+`) across Gemini Enterprise, GCP pay-as-you-go, ADC, Gemini Team plans, and Google Workspace pay-as-you-go (not hosted Remote Agents). **Gemini Helium** is supported in the `global` and `us` regions on `v2.41.1+` App / `v1.5.32+` CLI. |
| **Enterprise Gateway** | With Antigravity Enterprise Gateway and App `v2.42.0+`, select enabled non-image gateway models with a resolved provider (built-in IDs, `google/`/`anthropic/`/`openai/` prefixes, or custom aliases with `provider` set). |
| **Antigravity Mobile** | Frontier models, thinking levels (`Low`, `Medium`, `High`, `Extra`, `Max`), and preset **Orchestrator** variants (**Orchestrator (Neon)**, **Orchestrator (Carbon)**) work on Remote Agents; paired Remote Control sessions also support custom planner and effort selection. |

### When to use Orchestrator

- **Orchestrator (recommended default)**: Most day-to-day development, such as feature work, bug fixes, refactoring, and multi-file debugging.
- **Gemini Neon or Gemini Carbon**: Work where every intermediate step needs maximum reasoning depth on a single model, such as designing complex distributed systems from scratch, untangling subtle concurrency race conditions, or running multi-repository migrations.
- **Gemini Helium or Gemini Hydrogen**: Fast, everyday coding and maintenance tasks where you don't need a separate planning phase, such as package upgrades, code deduplication, scaffolding boilerplate, writing unit tests for well-defined functions, updating documentation, or generating quick scripts.

## Notes

- Business and enterprise plans: Orchestrator resolves planner and executor models dynamically from the administrator-enabled catalog, with custom selection on App v2.40.0+ and CLI v1.5.28+. Earlier builds on Gemini Enterprise, Google Cloud project pay-as-you-go, and ADC fall back to Gemini Carbon (High) paired with Gemini Hydrogen (High).
- Orchestrator keeps a single agent in your conversation and hands off between planning and execution within each turn. To have multiple agents work in parallel or check each other's work, use subagents, Swarm, Boost, or Teamwork.
- Source: https://antigravity.google/docs/models#orchestrator (retrieved 2026-12-23)

## Related

- [Choose a model](./models.md)
- [Enterprise supported models](./enterprise-models.md)
