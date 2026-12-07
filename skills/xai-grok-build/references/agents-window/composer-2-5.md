---
source: https://docs.grok.com/build/agents-window/models/cursor-composer-2-5
---

# Composer 2.5

Composer 2.5 is Grok Build's own agentic model. It builds on Composer 2 with stronger intelligence on long agentic tasks, better effort calibration, tool selection, intent understanding, and reliability.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/subagents

```text
composer-2.5[fast=false]
```

## Options / Props

| Property | Value |
| --- | --- |
| Model ID | composer-2.5 |
| Context window | 200k |
| Max context | - |
| Provider | SpaceXSI |
| Capabilities | agent, thinking, images |
| Speed | fast |
| Cost | low |
| Intelligence | frontier |

### Pricing (per million tokens)

| Model | Input | Cache write | Cache read | Output |
| --- | --- | --- | --- | --- |
| Composer 2.5 (SpaceXSI) | $0.5/M | - | $0.2/M | $2.5/M |
| Composer 2.5 (Fast) (SpaceXSI) | $3/M | - | $0.5/M | $15/M |

## Notes

- Strengths: strong on long-horizon tasks via reinforcement learning on long-horizon coding tasks; default fast variant for interactive sessions with the standard tier further optimized for cost per token; tuned for tool use, file edits, and terminal operations inside Grok Build.
- Tools: all agent tools in the Agents Window.
- Pricing: a faster variant with the same intelligence is $3/M input and $15/M output; Fast is the default in the product. Draws from the weekly pool of included models alongside Grok 4.7, Grok 4.6, and Grok 4.5; on legacy plans from the monthly included models pool.
- The source file name and text still contain Cursor names (`cursor-composer-2-5`, cursor.com blog links); the source does not state how Composer relates to other products.
- Distinct from Claude Code, OpenAI Codex, and OpenCode models; this page describes a Grok Build model entry.
- Source: https://docs.grok.com/build/agents-window/models/cursor-composer-2-5 (retrieved 2026-12-07)

## Related

- [Models and pricing](https://docs.grok.com/build/agents-window/models-and-pricing)
- [Subagents](https://docs.grok.com/build/agents-window/subagents)
