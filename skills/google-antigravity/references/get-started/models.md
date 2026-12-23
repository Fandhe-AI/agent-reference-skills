---
source: https://antigravity.google/docs/models
---

# Choose a Model

Select a reasoning model and thinking level; availability depends on your plan.

## Signature / Usage

Pick a model on CLI launch, using the thinking-level suffix form from the page (`xhigh` in the CLI):

```text
--model gemini-4-neon-xhigh
```

You can switch models at any time and choose a thinking level (`Low`, `Medium`, `High`, or `Extra` on supported models) to balance response speed for quick edits against deeper multi-step reasoning for complex architecture and debugging tasks. To pair a top-tier planner model with a faster executor model in the same conversation, select Orchestrator. Select a model from the model selector menu under the conversation prompt box.

Most adjustable Gemini models offer `Low`, `Medium` (default), and `High` thinking levels. **Gemini Neon** and **Gemini Helium** (both defaulting to `High`), along with **Gemini Hydrogen**, add a fourth level labeled **`Extra`** in the model selector, which sets the **Extra High** reasoning budget (`xhigh` in the Antigravity CLI, such as `--model gemini-4-neon-xhigh`, `--model gemini-helium-xhigh`, or `--effort xhigh`) when a task needs maximum reasoning depth.

Your choice of reasoning model persists between messages within a conversation. If you change the reasoning model while the agent is running, it continues to use the previously selected reasoning model until it completes its steps for that turn (or until you cancel the current execution).

### Reasoning model availability

Availability depends on your plan. (The interactive model selector widget is not in the Markdown twin and is not reproduced.)

| Model | Free & Google AI Plus | Google AI Pro | Google AI Ultra | Enterprise |
| --- | --- | --- | --- | --- |
| Gemini Neon | ❌ | ✅† | ✅ | ✅ |
| Gemini Carbon | ❌ | ✅† | ✅ | ✅ |
| Gemini Helium | ✅ | ✅ | ✅ | ✅ |
| Gemini Hydrogen | ✅ | ✅ | ✅ | ✅ |
| Orchestrator | ❌ | ✅† | ✅ | ✅‡ |
| Gemini Argon | ❌ | ❌ | ❌ | ✅ |
| Gemini 3.8 Flash | ❌ | ❌ | ❌ | ✅ |
| Gemini 3.7 Flash | ❌ | ❌ | ❌ | ✅ |
| Gemini 3.6 Flash | ❌ | ❌ | ❌ | ✅ |
| Gemini 3.1 Pro | ❌ | ❌ | ❌ | ✅ |
| Claude Sonnet 5.5 (thinking)\*\* | ❌ | ✅\*\* | ✅ | ✅ |
| Claude Opus 5.5 (thinking)\*\* | ❌ | ✅\*\* | ✅ | ✅ |

\*\* Available on Google AI Pro for non-trial subscriptions only. To cancel your trial and switch to a paid Google AI Pro plan, submit a request (https://one.google.com/support).

† Available with paid Google AI Pro plans or on trial with eligible premium devices. To switch to a paid Google AI Pro plan, submit a request (https://one.google.com/support).

‡ In Gemini Enterprise (including Google Cloud project pay-as-you-go and ADC), Gemini Team plans, and Google Workspace pay-as-you-go, Orchestrator resolves planner and executor models dynamically from your administrator-enabled catalog and supports custom selection in local App and CLI sessions on App v2.40.0+ and CLI v1.5.28+. Earlier builds on Gemini Enterprise, Google Cloud project pay-as-you-go, and ADC fall back to Gemini Carbon (High) paired with Gemini Hydrogen (High).

Greyed-out models are shown for reference and require a paid Google AI Pro or Google AI Ultra plan.

**Gemini Helium** is available on all plans and is the default model for Free, Google AI Plus, and standard Google AI Pro trial accounts (**Gemini Hydrogen** also remains available on all plans). **Gemini Carbon** is included on paid Google AI Pro plans (and trials with eligible premium devices), Google AI Ultra, and Gemini Enterprise within the shared Gemini quota.

### Gemini Neon

**Gemini Neon** appears at the top of the model selector on every plan that includes it. It’s the default model for new conversations if you haven’t chosen a model; if you’ve already selected one, Antigravity keeps your selection.

- **Thinking levels**: `Low`, `Medium`, `High` (default), and `Extra`. In the Antigravity CLI, these are `low`, `medium`, `high`, and `xhigh` (for example, `--model gemini-4-neon-xhigh`).
- **Context window**: Up to 512K tokens.
- **Availability**: Google AI Ultra, Google AI Pro (paid plans, or trials with eligible premium devices), Gemini Team plans, Google Workspace pay-as-you-go, and Gemini Enterprise. Gemini Neon isn’t available on Free and Plus plans.
- **Orchestrator**: Select Orchestrator on Google AI Ultra, Google AI Pro, Gemini Team plans, Google Workspace pay-as-you-go, or Gemini Enterprise (where enabled) to plan with Gemini Neon by default and hand implementation steps to a faster executor, or choose Gemini Neon as the executor itself.

### Gemini Helium

**Gemini Helium** is Google’s fast, high-efficiency model built for focused execution, high-frequency coding workflows, and parallel subagent tasks. It’s the default model for Free, Google AI Plus, and standard Google AI Pro trial accounts, and is available on all plans.

- **Thinking levels**: `Low`, `Medium`, `High` (default), and `Extra`. In the Antigravity CLI, these are `low`, `medium`, `high`, and `xhigh` (for example, `--model gemini-helium-xhigh`).
- **Context window**: Up to 512K tokens.
- **Availability**: All plans, including Free, Google AI Plus, Google AI Pro (trials and paid plans), Google AI Ultra, Gemini Team plans, Google Workspace pay-as-you-go, and Gemini Enterprise.
- **Orchestrator**: **Gemini Helium** is the default executor model for Orchestrator whenever it’s available on your plan, region, and client version—pairing a larger planner model (such as Gemini Neon, Gemini Carbon, Gemini Argon, or Claude Opus 5.5) with Gemini Helium for fast implementation (falling back to Gemini Hydrogen when Gemini Helium isn’t available).

### Additional models

Antigravity uses other models for various parts of the stack that aren't customizable:

- **Nano Banana 2**: Used by the generative image tool when the agent produces a UI mockup, generates images to populate a web page or application, creates system or architecture diagrams, or performs other generative image tasks.

## Notes

- Footnote markers differ between pages and are kept with their own table: here † means paid Google AI Pro or eligible-device trial; on the Enterprise page † marks the Orchestrator row.
- The page shows the display names without the generation number (for example, Gemini Neon); model IDs such as `gemini-4-neon` are unchanged.
- Claude models are Anthropic partner models served in Antigravity; they are not the Claude Code product (anthropic-claude-code* skills).
- Source: https://antigravity.google/docs/models#reasoning-model (retrieved 2026-12-07; only the statements changed by later releases were re-checked on 2026-12-23)

## Related

- [Orchestrator](./orchestrator.md)
- [Bring your own Gemini API key](./bring-your-own-gemini-api-key.md)
- [Plans](./plans.md)
- [Enterprise supported models](./enterprise-models.md)
