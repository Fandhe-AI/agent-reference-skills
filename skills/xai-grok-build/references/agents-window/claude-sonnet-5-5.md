---
source: https://docs.grok.com/build/agents-window/models/claude-sonnet-5-5
---

# Claude Sonnet 5.5

Claude Sonnet 5.5 is Anthropic's latest medium-tier model and the successor to Sonnet 5. It scores 55.5% on CursorBench at max effort, second only to Opus 5.5, keeps Sonnet 5's input and output rates and halves the cache-read rate. Add it to the model picker from **Grok Build Settings > Models**.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/integrations/linear

```text
@cursor implement feature [model=claude-sonnet-5-5] [branch=feature-branch]
```

## Options / Props

| Property | Value |
| --- | --- |
| Model ID | claude-sonnet-5-5 |
| Context window | 200k |
| Max context | 1M |
| Provider | Anthropic |
| Capabilities | agent, thinking, images |
| Speed | medium |
| Cost | medium |
| Intelligence | frontier |

### Pricing (per million tokens)

| Model | Input | Cache write | Cache read | Output |
| --- | --- | --- | --- | --- |
| Claude Sonnet 5.5 (Anthropic) | $2/M | $2.5/M | $0.1/M | $10/M |

## Notes

- Strengths: frontier-level CursorBench results at Sonnet pricing; scales with effort (35.8% at low effort to 55.5% at max); supports thinking mode and context windows up to 1M tokens.
- Limitations: for peak quality on the hardest tasks Opus 5.5 remains stronger; max effort costs about 6x more per task than the default high effort on CursorBench.
- Tools: all agent tools in the Agents Window.
- Pricing: third-party model, billed from prepaid credit on The X Subscription; on legacy plans it draws from the Other Models pool. $2/M input and $10/M output (same as Sonnet 5); prompt-cache reads $0.10/M, half of Sonnet 5's $0.20. US-only endpoints are priced 10% higher ($2.20/M input and $11/M output). No separate long-context multiplier above 200k. A thinking variant is available.
- The snippet is the Linear integration's `[key=value]` syntax for choosing this model for a Cloud Agent from an issue description or comment; the source keeps the `@cursor` mention name.
- Distinct from Claude Code; this page describes the model as offered in Grok Build. The source text still contains Cursor names (CursorBench).
- Source: https://docs.grok.com/build/agents-window/models/claude-sonnet-5-5 (retrieved 2026-12-07)

## Related

- [Models and pricing](https://docs.grok.com/build/agents-window/models-and-pricing)
- [Claude Opus 5.5](./claude-opus-5-5.md)
