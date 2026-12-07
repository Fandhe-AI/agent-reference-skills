---
source: https://docs.grok.com/build/agents-window/models/gemini-4-carbon
---

# Gemini 4 Carbon

Gemini 4 Carbon is Google's most capable Gemini model. Use it for complex software engineering, long agentic coding tasks, and document-heavy work. For faster, lower-cost everyday work the source points to Gemini 4 Hydrogen.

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
| Model ID | gemini-4-carbon |
| Context window | 200k |
| Max context | 1M |
| Provider | Google |
| Capabilities | agent, thinking, images |
| Speed | medium |
| Cost | high |
| Intelligence | frontier |

### Pricing (per million tokens)

| Model | Input | Cache write | Cache read | Output |
| --- | --- | --- | --- | --- |
| Gemini 4 Carbon (Google) | $4/M | - | $0.2/M | $20/M |

## Notes

- Strength: clear, plain explanations; it describes its changes and reasoning directly, without padding.
- Effort levels: high, medium (the default), and low.
- Tools: all agent tools in the Agents Window.
- Pricing: third-party model, billed from prepaid credit on The X Subscription; on legacy plans it draws from the Other Models pool.
- The snippet shows the custom subagent `model` field. The subagents page accepts `inherit` (the default, which uses the parent agent's model) or a specific model ID, so to run a custom subagent on this model set `model` to the Model ID in the table below; Grok Build falls back to a compatible model when a team admin blocks the model or it is not on your plan.
- This is a model offered in Grok Build, distinct from the Gemini API (google-gemini-api skill) and Gemini CLI.
- Source: https://docs.grok.com/build/agents-window/models/gemini-4-carbon (retrieved 2026-12-07)

## Related

- [Models and pricing](https://docs.grok.com/build/agents-window/models-and-pricing)
