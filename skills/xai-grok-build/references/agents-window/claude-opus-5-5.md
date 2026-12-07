---
source: https://docs.grok.com/build/agents-window/models/claude-opus-5-5
---

# Claude Opus 5.5

Claude Opus 5.5 is Anthropic's latest Opus model and replaces Opus 5. It sets a new high score on CursorBench, ahead of Fable 5.1, and costs 20% less than Opus 5 per token. Grok Build recommends the high thinking variant.

## Signature / Usage

Fast mode model ID:

```text
claude-opus-5-5-fast
```

## Options / Props

| Property | Value |
| --- | --- |
| Model ID | claude-opus-5-5 |
| Context window | 300k |
| Max context | 1M |
| Provider | Anthropic |
| Capabilities | agent, thinking, images |
| Speed | medium |
| Cost | high |
| Intelligence | frontier |

### Pricing (per million tokens)

| Model | Input | Cache write | Cache read | Output |
| --- | --- | --- | --- | --- |
| Claude Opus 5.5 (Anthropic) | $4/M | $5/M | $0.2/M | $20/M |
| Claude Opus 5.5 (Fast Mode) (Anthropic) | $8/M | $10/M | $0.4/M | $40/M |

## Notes

- Strengths: highest CursorBench score of any model in Grok Build at launch at standard Opus pricing rather than Fable pricing; clearer communication than earlier Opus models; strong at front-end and UI work; works well as a coordinator for subagents; Zero Data Retention compatible (no data-retention requirements for general access, unlike Fable 5.1).
- Limitation: still an Opus-tier price; uses prepaid credit (or the Other Models pool on legacy plans) faster than Sonnet 5.5 or Composer.
- Tools: all agent tools in the Agents Window.
- Pricing: third-party model, billed from prepaid credit on The X Subscription; on legacy plans it draws from the Other Models pool. $4/M input and $20/M output, down from $5 and $25 for Opus 5; cache reads $0.20/M (0.05x the input rate, down from 0.10x on Opus 5). A **Fast mode** tier is available at launch (on legacy request-based plans it requires Max Mode). Regional and US-only endpoints are priced 10% higher ($4.40/M input and $22/M output). There is no separate long-context multiplier; context windows up to 1M tokens use the same rates.
- Distinct from Claude Code (the Anthropic CLI product); this page describes the model as offered in Grok Build. The source text still contains Cursor names (CursorBench).
- Source: https://docs.grok.com/build/agents-window/models/claude-opus-5-5 (retrieved 2026-12-07)

## Related

- [Models and pricing](https://docs.grok.com/build/agents-window/models-and-pricing)
- [Claude Sonnet 5.5](./claude-sonnet-5-5.md)
- [Subagents](https://docs.grok.com/build/agents-window/subagents)
