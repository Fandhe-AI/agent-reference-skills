---
source: https://geminicli.com/docs/reference/configuration
---

# contextManagement

The `contextManagement` category tunes history windows, per-message token limits, tool output distillation and output masking.

## Signature / Usage

Snippet taken from https://geminicli.com/docs/reference/configuration (settings key names, inline code).

```text
contextManagement.historyWindow.maxTokens
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `contextManagement.historyWindow.maxTokens` | number | `150000` | The number of tokens to allow before triggering compression. Requires restart: Yes |
| `contextManagement.historyWindow.retainedTokens` | number | `40000` | The number of tokens to always retain. Requires restart: Yes |
| `contextManagement.messageLimits.normalMaxTokens` | number | `2500` | The target number of tokens to budget for a normal conversation turn. Requires restart: Yes |
| `contextManagement.messageLimits.retainedMaxTokens` | number | `12000` | The maximum number of tokens a single conversation turn can consume before truncation. Requires restart: Yes |
| `contextManagement.messageLimits.normalizationHeadRatio` | number | `0.25` | The ratio of tokens to retain from the beginning of a truncated message (0.0 to 1.0). Requires restart: Yes |
| `contextManagement.tools.distillation.maxOutputTokens` | number | `10000` | Maximum tokens to show to the model when truncating large tool outputs. Requires restart: Yes |
| `contextManagement.tools.distillation.summarizationThresholdTokens` | number | `20000` | Threshold above which truncated tool outputs will be summarized by an LLM. Requires restart: Yes |
| `contextManagement.tools.outputMasking.protectionThresholdTokens` | number | `50000` | Minimum number of tokens to protect from masking (most recent tool outputs). Requires restart: Yes |
| `contextManagement.tools.outputMasking.minPrunableThresholdTokens` | number | `30000` | Minimum prunable tokens required to trigger a masking pass. Requires restart: Yes |
| `contextManagement.tools.outputMasking.protectLatestTurn` | boolean | `true` | Ensures the absolute latest turn is never masked, regardless of token count. Requires restart: Yes |

## Notes

- The related `experimental.contextManagement` boolean ("Enable logic for context management.") defaults to `false`.
- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)

## Related

- [model](https://geminicli.com/docs/reference/configuration)
- [experimental](./settings-experimental.md)
