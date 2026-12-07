---
source: https://docs.grok.com/build/agents-window/models/gpt-6-2-astra
---

# GPT-6.2 Astra

GPT-6.2 Astra is OpenAI's most capable model in the GPT-6 family, built for the hardest end-to-end engineering work. It supports a 272k standard context window, up to 1M tokens in long context, image inputs, and configurable reasoning effort.

## Signature / Usage

Fast mode model ID:

```text
gpt-6.2-astra-fast
```

## Options / Props

| Property | Value |
| --- | --- |
| Model ID | gpt-6.2-astra |
| Context window | 272k |
| Max context | 1M |
| Provider | OpenAI |
| Capabilities | agent, thinking, images |
| Speed | medium |
| Cost | high |
| Intelligence | frontier |

### Reasoning effort levels

| Level | Note |
| --- | --- |
| `low` | |
| `medium` | default |
| `high` | |
| `xhigh` | |
| `max` | |

### Pricing (per million tokens)

| Model | Input | Cache write | Cache read | Output |
| --- | --- | --- | --- | --- |
| GPT-6.2 Astra (OpenAI) | $8/M | $10/M | $0.4/M | $40/M |
| GPT-6.2 Astra (Fast Mode, Long Context (>272k)) (OpenAI) | $32/M | $40/M | $1.6/M | $120/M |
| GPT-6.2 Astra (Fast Mode) (OpenAI) | $16/M | $20/M | $0.8/M | $80/M |
| GPT-6.2 Astra (Long Context (>272k)) (OpenAI) | $16/M | $20/M | $0.8/M | $60/M |

## Notes

- Tools: all agent tools in the Agents Window.
- Pricing: third-party model, billed from prepaid credit on The X Subscription; on legacy plans it draws from the Other Models pool. Fast mode is priority processing at 2x the standard rates in both 272k standard context and 1M long context. Requests over 272k input tokens use long-context pricing (up to 1M tokens) at 2x standard input, cache-write, and cache-read rates and 1.5x output rates; the same multipliers apply in Fast mode. Cache writes are billed at 1.25x the uncached input rate. Regional and US-only endpoints are priced 10% higher.
- Distinct from OpenAI Codex and the OpenAI API (openai-api-core skill); this page describes the model as offered in Grok Build.
- Source: https://docs.grok.com/build/agents-window/models/gpt-6-2-astra (retrieved 2026-12-07)

## Related

- [Models and pricing](https://docs.grok.com/build/agents-window/models-and-pricing)
- [GPT-6.2 Sol](./gpt-6-2-sol.md)
