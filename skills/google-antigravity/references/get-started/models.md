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

Most adjustable Gemini models offer `Low`, `Medium` (default), and `High` thinking levels. **Gemini 4 Neon** and **Gemini 4 Hydrogen** add a fourth level labeled **`Extra`** in the model selector, which sets the **Extra High** reasoning budget (`xhigh` in the Antigravity CLI, such as `--model gemini-4-neon-xhigh` or `--effort xhigh`) when a task needs maximum reasoning depth.

Your choice of reasoning model persists between messages within a conversation. If you change the reasoning model while the agent is running, it continues to use the previously selected reasoning model until it completes its steps for that turn (or until you cancel the current execution).

### Reasoning model availability

Availability depends on your plan. (The interactive model selector widget is not in the Markdown twin and is not reproduced.)

| Model | Free & Google AI Plus | Google AI Pro | Google AI Ultra | Enterprise |
| --- | --- | --- | --- | --- |
| Gemini 4 Neon | ❌ | ✅† | ✅ | ✅ |
| Gemini 4 Carbon | ❌ | ✅† | ✅ | ✅ |
| Gemini 4 Hydrogen | ✅ | ✅ | ✅ | ✅ |
| Orchestrator | ❌ | ✅† | ✅ | ✅‡ |
| Gemini 4 Argon | ❌ | ❌ | ❌ | ✅ |
| Gemini 3.8 Flash | ❌ | ❌ | ❌ | ✅ |
| Gemini 3.7 Flash | ❌ | ❌ | ❌ | ✅ |
| Gemini 3.6 Flash | ❌ | ❌ | ❌ | ✅ |
| Gemini 3.1 Pro | ❌ | ❌ | ❌ | ✅ |
| Claude Sonnet 5.5 (thinking)\*\* | ❌ | ✅\*\* | ✅ | ✅ |
| Claude Opus 5.5 (thinking)\*\* | ❌ | ✅\*\* | ✅ | ✅ |

\*\* Available on Google AI Pro for non-trial subscriptions only. To cancel your trial and switch to a paid Google AI Pro plan, submit a request (https://one.google.com/support).

† Available with paid Google AI Pro plans or on trial with eligible premium devices. To switch to a paid Google AI Pro plan, submit a request (https://one.google.com/support).

‡ In Gemini Enterprise, Orchestrator only runs Gemini 4 Carbon (High) as the planner paired with Gemini 4 Hydrogen (High) as the executor; custom planner and executor selection is available on Google AI Pro and Google AI Ultra only.

Greyed-out models are shown for reference and require a paid Google AI Pro or Google AI Ultra plan.

**Gemini 4 Hydrogen** is available on all plans and is the default model for Free, Google AI Plus, and standard Google AI Pro trial accounts. **Gemini 4 Carbon** is included on paid Google AI Pro plans (and trials with eligible premium devices), Google AI Ultra, and Gemini Enterprise within the shared Gemini quota.

### Gemini 4 Neon

**Gemini 4 Neon** appears at the top of the model selector on every plan that includes it. It's the default model for new conversations if you haven't chosen a model; if you've already selected one, Antigravity keeps your selection.

- **Thinking levels**: `Low`, `Medium` (default), `High`, and `Extra`. In the Antigravity CLI, these are `low`, `medium`, `high`, and `xhigh` (for example, `--model gemini-4-neon-xhigh`).
- **Context window**: Up to 512K tokens.
- **Availability**: Google AI Ultra, Google AI Pro (paid plans, or trials with eligible premium devices), and Gemini Enterprise. Gemini 4 Neon isn't available on Free and Plus plans.
- **Orchestrator**: On Google AI Ultra and Google AI Pro, select Orchestrator to plan with Gemini 4 Neon and hand implementation steps to a faster executor, or choose Gemini 4 Neon as the executor itself (in Gemini Enterprise, Orchestrator only pairs Gemini 4 Carbon with Gemini 4 Hydrogen).

### Additional models

Antigravity uses other models for various parts of the stack that aren't customizable:

- **Nano Banana 2**: Used by the generative image tool when the agent produces a UI mockup, generates images to populate a web page or application, creates system or architecture diagrams, or performs other generative image tasks.

## Notes

- Footnote markers differ between pages and are kept with their own table: here † means paid Google AI Pro or eligible-device trial; on the Enterprise page † marks the Orchestrator row.
- Claude models are Anthropic partner models served in Antigravity; they are not the Claude Code product (anthropic-claude-code* skills).
- Source: https://antigravity.google/docs/models#reasoning-model (retrieved 2026-12-07)

## Related

- [Orchestrator](./orchestrator.md)
- [Bring your own Gemini API key](./bring-your-own-gemini-api-key.md)
- [Plans](./plans.md)
- [Enterprise supported models](./enterprise-models.md)
