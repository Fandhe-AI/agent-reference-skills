---
source: https://docs.grok.com/build/agents-window/models/gpt-6-2-sol
---

# GPT-6.2 Sol

GPT-6.2 Sol is an OpenAI model in the GPT-6 family, built for complex coding, computer use, and professional work. It supports a 272k standard context window, up to 1M tokens in long context, image inputs, and configurable reasoning effort.

## Signature / Usage

Fast mode model ID:

```text
gpt-6.2-sol-fast
```

## Options / Props

| Property | Value |
| --- | --- |
| Model ID | gpt-6.2-sol |
| Context window | 272k |
| Max context | 1M |
| Provider | OpenAI |
| Capabilities | agent, thinking, images |
| Speed | medium |
| Cost | medium |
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
| GPT-6.2 Sol (OpenAI) | $2/M | $2.5/M | $0.1/M | $10/M |
| GPT-6.2 Sol (Fast Mode, Long Context (>272k)) (OpenAI) | $8/M | $10/M | $0.4/M | $30/M |
| GPT-6.2 Sol (Fast Mode) (OpenAI) | $4/M | $5/M | $0.2/M | $20/M |
| GPT-6.2 Sol (Long Context (>272k)) (OpenAI) | $4/M | $5/M | $0.2/M | $15/M |

## Notes

- Tools: all agent tools in the Agents Window.
- Pricing: third-party model, billed from prepaid credit on The X Subscription; on legacy plans it draws from the Other Models pool. Fast mode is priority processing at 2x the standard rates in both 272k standard context and 1M long context. Requests over 272k input tokens use long-context pricing (up to 1M tokens) at 2x standard input, cache-write, and cache-read rates and 1.5x output rates; the same multipliers apply in Fast mode. Cache writes are billed at 1.25x the uncached input rate. Regional and US-only endpoints are priced 10% higher.
- Distinct from OpenAI Codex and the OpenAI API (openai-api-core skill); this page describes the model as offered in Grok Build.
- Source: https://docs.grok.com/build/agents-window/models/gpt-6-2-sol (retrieved 2026-12-07)

## Related

- [Models and pricing](https://docs.grok.com/build/agents-window/models-and-pricing)
- [GPT-6.2 Astra](./gpt-6-2-astra.md)
