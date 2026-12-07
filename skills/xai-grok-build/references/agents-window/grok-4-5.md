---
source: https://docs.grok.com/build/agents-window/models/grok-4-5
---

# Grok 4.5

Grok 4.5 is a joint model from SpaceXSI for long-running tasks across software engineering and knowledge work. It combines the Grok base with continued training on trillions of tokens of Grok Build data and reinforcement learning on difficult, realistic problems.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/subagents

```text
---
name: code-reviewer
description: Reviews code for correctness and style.
model: inherit
---
```

## Options / Props

| Property | Value |
| --- | --- |
| Model ID | grok-4.5 |
| Context window | 256k |
| Max context | - |
| Provider | SpaceXSI |
| Capabilities | agent, thinking |
| Speed | medium |
| Cost | medium |
| Intelligence | frontier |

### Pricing (per million tokens)

| Model | Input | Cache write | Cache read | Output |
| --- | --- | --- | --- | --- |
| Grok 4.5 (SpaceXSI) | $2/M | - | $0.5/M | $6/M |
| Grok 4.5 (Fast) (SpaceXSI) | $4/M | - | $1/M | $18/M |

## Notes

- Grok Build recommends Grok 4.7 for stronger self-verification and longer-running work; Grok 4.5 remains available.
- Strengths: long-running tasks that require using tools, checking results, recovering from mistakes, and adjusting its approach; broad knowledge across software engineering, data science, finance, research, legal work, and other computer-based tasks; solves multistep tasks in under half the steps of comparable frontier models.
- Effort levels: high (the default), medium, and low. On Plus and on the legacy Start plan (India only), Grok 4.5 is fixed at medium effort in non-fast mode; effort switching and Fast mode are available on Premium and higher and on the legacy Pro, Pro+, and Ultra plans.
- Tools: all agent tools in the Agents Window (search files and folders, web, read files, edit files, run shell commands, browser, image generation, ask questions, fetch rules).
- Pricing: draws from the weekly pool of included models alongside Grok 4.7, Grok 4.6, and Composer 2.5; on legacy plans from the monthly included models pool.
- The snippet shows the custom subagent `model` field. The subagents page accepts `inherit` (the default, which uses the parent agent's model) or a specific model ID, so to run a custom subagent on this model set `model` to the Model ID in the table below; Grok Build falls back to a compatible model when a team admin blocks the model or it is not on your plan.
- Distinct from Claude Code, OpenAI Codex, and OpenCode models; this page describes a Grok Build model entry. The source text still contains Cursor names in the wider docs.
- Source: https://docs.grok.com/build/agents-window/models/grok-4-5 (retrieved 2026-12-07)

## Related

- [Models and pricing](https://docs.grok.com/build/agents-window/models-and-pricing)
- [Grok 4.6](./grok-4-6.md)
- [Grok 4.7](./grok-4-7.md)
