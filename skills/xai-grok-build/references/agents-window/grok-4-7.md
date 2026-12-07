---
source: https://docs.grok.com/build/agents-window/models/grok-4-7
---

# Grok 4.7

Grok 4.7 is a frontier model from SpaceXSI for coding and knowledge work. It builds on Grok 4.6 with a larger base, longer training on harder multi-hour tasks, and stronger self-verification.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/subagents

```text
---
name: planner
description: Plans complex changes before implementation.
model: claude-opus-5[effort=high]
---
```

## Options / Props

| Property | Value |
| --- | --- |
| Model ID | grok-4.7 |
| Context window | 256k |
| Max context | 500k |
| Provider | SpaceXSI |
| Capabilities | agent, thinking |
| Speed | medium |
| Cost | medium |
| Intelligence | frontier |

### Pricing (per million tokens)

| Model | Input | Cache write | Cache read | Output |
| --- | --- | --- | --- | --- |
| Grok 4.7 (SpaceXSI) | $2/M | - | $0.5/M | $6/M |
| Grok 4.7 (Fast) (SpaceXSI) | $4/M | - | $1/M | $12/M |
| Grok 4.7 500k (SpaceXSI) | $4/M | - | $1/M | $12/M |
| Grok 4.7 500k (Fast) (SpaceXSI) | $6/M | - | $1.5/M | $18/M |

## Notes

- Strengths: stays with difficult, long-running work and checks its own results more carefully than Grok 4.6; manages longer context more reliably (256k standard window and 500k long context); stronger on complex coding and multi-hour knowledge work.
- Effort levels: xhigh, high (default), medium, and low; levels are more separated than in Grok 4.6. Fast is the default speed tier on Premium and higher and on the legacy Pro, Pro+, and Ultra plans. On Plus and on the legacy Start plan (India only), Grok 4.7 is fixed at medium effort at standard speed.
- Tools: all agent tools in the Agents Window (search files and folders, web, read files, edit files, run shell commands, browser, image generation, ask questions, fetch rules).
- Pricing: draws from the weekly pool of included models alongside Grok 4.6, Grok 4.5, and Composer 2.5; on legacy plans from the monthly included models pool. Standard: $2/M input, $0.50/M cached input, $6/M output; Fast: $4/M input, $1/M cached, $12/M output. Long-context billing: standard requests bill at 2x and Fast requests at 3x the standard rates, up to a 500k context window, based on input length only. The source text has the token threshold blank ("When input exceeds  tokens"), so the threshold is not reproduced here. The Grok API bills long context from 200k tokens instead.
- The snippet above is the subagent `model` field format and not specific to this model. Distinct from Claude Code, OpenAI Codex, and OpenCode models; this page describes a Grok Build model entry.
- Source: https://docs.grok.com/build/agents-window/models/grok-4-7 (retrieved 2026-12-07)

## Related

- [Models and pricing](https://docs.grok.com/build/agents-window/models-and-pricing)
- [Grok 4.6](./grok-4-6.md)
