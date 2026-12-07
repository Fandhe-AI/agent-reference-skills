---
source: https://docs.grok.com/build/agents-window/models/grok-4-6
---

# Grok 4.6

Grok 4.6 is a frontier model from SpaceXSI for complex coding and knowledge work. It builds on Grok 4.5 with improved instruction following and long-horizon agentic work.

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
| Model ID | grok-4.6 |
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
| Grok 4.6 (SpaceXSI) | $2/M | - | $0.5/M | $6/M |
| Grok 4.6 (Fast) (SpaceXSI) | $4/M | - | $1/M | $12/M |

## Notes

- Grok Build recommends Grok 4.7 for stronger self-verification and longer-running work; Grok 4.6 remains available.
- Strengths: long-running tasks that require using tools, checking results, and adjusting its approach; works across code, documents, spreadsheets, and PDFs; follows detailed instructions more reliably than Grok 4.5.
- Effort levels: xhigh, high (default), medium, and low. Fast is the default speed tier on Premium and higher and on the legacy Pro, Pro+, and Ultra plans. On Plus and on the legacy Start plan (India only), Grok 4.6 is fixed at medium effort at standard speed.
- Tools: all agent tools in the Agents Window (search files and folders, web, read files, edit files, run shell commands, browser, image generation, ask questions, fetch rules).
- Pricing: draws from the weekly pool of included models alongside Grok 4.7, Grok 4.5, and Composer 2.5; on legacy plans from the monthly included models pool. Standard speed: $2/M input, $0.50/M cached input, $6/M output; Fast: $4/M input, $1/M cached input, $12/M output. Enabling Grok 4.6 is a requirement for Grok Build Router to work on Enterprise plans.
- The snippet shows the custom subagent `model` field. The subagents page accepts `inherit` (the default, which uses the parent agent's model) or a specific model ID, so to run a custom subagent on this model set `model` to the Model ID in the table below; Grok Build falls back to a compatible model when a team admin blocks the model or it is not on your plan.
- Distinct from Claude Code, OpenAI Codex, and OpenCode models; this page describes a Grok Build model entry.
- Source: https://docs.grok.com/build/agents-window/models/grok-4-6 (retrieved 2026-12-07)

## Related

- [Models and pricing](https://docs.grok.com/build/agents-window/models-and-pricing)
- [Grok Build Router](./grok-build-router.md)
- [Grok 4.5](./grok-4-5.md)
- [Grok 4.7](./grok-4-7.md)
