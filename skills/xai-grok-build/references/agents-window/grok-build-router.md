---
source: https://docs.grok.com/build/agents-window/cursor-router
---

# Grok Build Router

Grok Build Router is the model routing system behind **Auto**. It sends each request to the model that fits the task: simple requests go to fast, efficient models while complex work goes to the most capable ones. Currently only available on Teams and Enterprise plans.

## Signature / Usage

TypeScript SDK:

```typescript
import { Agent } from "@cursor/sdk";

await using agent = await Agent.create({
  apiKey: process.env.CURSOR_API_KEY!,
  model: {
    id: "auto-smart",
    params: [{ id: "optimize_for", value: "balanced" }],
  },
  local: { cwd: process.cwd() },
});
```

Python SDK:

```python
import os

from cursor_sdk import Agent, LocalAgentOptions, ModelParameterValue, ModelSelection

with Agent.create(
    model=ModelSelection(
        id="auto-smart",
        params=[ModelParameterValue(id="optimize_for", value="balanced")],
    ),
    local=LocalAgentOptions(cwd=os.getcwd()),
) as agent:
    ...
```

## Options / Props

### Optimization modes (model picker: Auto > **Optimize For**)

| Mode | Description |
| --- | --- |
| **Cost** | Uses the previous Auto routing logic. It optimizes token spend. |
| **Balance** | Optimizes for intelligence, speed, and cost. |
| **Intelligence** | Routes to the most capable models for harder tasks, at a lower cost than running a single frontier model. |

### Team settings (team dashboard)

| Setting | Description |
| --- | --- |
| **Enable Grok Build Router** | Turn routing on or off. Enterprise teams must enable it manually (off by default); on Enterprise plans it can also be configured per organization group. |
| **Routing preferences** | Choose which optimization modes members can select from Auto. You can disable up to 2 modes. |
| **Underlying model** | Display which model Auto routed to at the start of each response, or keep it hidden (default and recommended). Applies to Balance and Intelligence modes. |
| **Impose Auto** | Make Auto the default model for everyone. **Soft** defaults each new chat to Auto (members can switch); **Hard** locks the model picker to Auto. Both off by default. |

### SDK parameters

| Name | Type | Description |
| --- | --- | --- |
| `auto-smart` | model id | Grok Build Router as exposed by the TypeScript and Python SDKs |
| `optimize_for` | model parameter | `cost`, `balanced`, or `intelligence` |

## Notes

- With **Auto** and **Balance** or **Intelligence** selected, a classifier runs on each agent request and routes by task type and complexity. Routing is data-driven and managed by Grok Build; you cannot hand-pick the model, and the model pool changes over time.
- On Enterprise plans the router respects your team's model access controls. If a model is blocked for your team, the router routes to an allowed model instead. No single model is required, but blocking many models reduces routing quality, and blocking every model a mode routes to turns the router off.
- Pricing: Cost mode bills as a Grok Build-model request and draws from the weekly pool, with no Grok Build Token Rate. Balance and Intelligence bill at the list price of the model each request is routed to; a third-party route there also incurs the Grok Build Token Rate unless its cache-read price is strictly below $0.10 per million tokens across every pricing tier. Balance and Intelligence use usage limits faster than Cost.
- Call `Cursor.models.list()` to confirm Router is available for the API key's team before hard-coding a selection. The SDK runs Grok Build agent workflows; it is not a standalone chat-completions or raw inference API.
- The source text still contains Cursor names (`@cursor/sdk`, `cursor_sdk`, the page path `cursor-router`).
- Distinct from Claude Code, OpenAI Codex, and OpenCode model routing; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/cursor-router (retrieved 2026-12-24; product naming re-checked against the source 2026-12-10)

## Related

- [Models and pricing](./models-and-pricing.md)
- [Grok 4.6](./models-and-pricing.md#grok-46)
