---
source: https://opencode.ai/docs/console/go/#privacy
---

# OpenCode Go privacy

Data retention terms for each model available through Go, and notes on training.

## Signature / Usage

Snippet taken from https://opencode.ai/docs/console/go/#endpoints (models endpoint, with per-model metadata):

```bash
curl https://opencode.ai/inference/go/v1/models
```

See whether each model [trains on your data](https://opencode.ai/console/go#privacy).

## Options / Props

| Model | Data retention |
| --- | --- |
| Grok 4.7 | 30 days |
| GPT 6 Luna | 30 days |
| GPT 5.6 Luna | 30 days |
| Claude Haiku 5.5 | 30 days |
| Gemini 4 Argon | 55 days |
| GLM-5.3-Flash | 0 days |
| GLM-5.4 | 0 days |
| GLM-5.3 | 0 days |
| Kimi K3.1 Pro | 0 days |
| Kimi K3 | 0 days |
| LongCat 2.5 | 0 days |
| MiMo-V2.6-Pro | 0 days |
| MiMo-V2.6-Flash | 0 days |
| Qwen4 Max | 0 days |
| Qwen3.8 Max | 0 days |
| Qwen3.8 Flash | 0 days |
| Qwen3.7 Plus | 0 days |
| MiniMax M4 | 0 days |
| MiniMax M3.1 Flash | 0 days |
| MiniMax M3 | 0 days |
| Muse Spark 1.3 Contributor | Not ZDR |
| Muse Spark 1.2 Contributor | Not ZDR |
| DeepSeek V4.1 Flash | 0 days\* |
| DeepSeek V4 Pro | 0 days\* |
| Hy4 | 0 days |
| Step 5 | 0 days |
| Beam Contributor | 30 days |
| Iceman Contributor Free | Not ZDR |
| SubQ Savant 1.4 Free | Not ZDR |
| Muse Ember 1.1 Free | 30 days |
| Hy4 flash | 0 days |

- **Grok 4.7:** ZDR disables important API features that depend on stored data, including the stateful Responses API, Files and Collections, and the Batch API. [Learn more](https://docs.x.ai/developers/faq/security#what-is-zero-data-retention-zdr).
- **GPT 6 Luna / GPT 5.6 Luna:** Abuse monitoring logs are generated for all API feature usage and retained for up to 30 days. [Learn more](https://developers.openai.com/api/docs/guides/your-data#data-retention-controls-for-abuse-monitoring).
- **Claude Haiku 5.5:** Requests are retained for 30 days in accordance with [Anthropic's Data Policies](https://docs.anthropic.com/en/docs/claude-code/data-usage).
- **Gemini 4 Argon:** Requests are retained for up to 55 days for abuse monitoring in accordance with [Google's Gemini API Terms](https://ai.google.dev/gemini-api/terms).
- **Muse Spark 1.3 Contributor:** Heavily discounted token pricing in exchange for permission to use your prompts and completions to train future Meta models. Availability is limited to regions permitted by Meta's [Geographic Use Policy](https://ai.developer.meta.com/legal/geographic-use-policy). [Learn more](https://dev.meta.ai/docs/pricing-rate-limits#contributor-tier).
- **Muse Spark 1.2 Contributor:** Heavily discounted token pricing in exchange for permission to use your prompts and completions to train future Meta models. Availability is limited to regions permitted by Meta's [Geographic Use Policy](https://ai.developer.meta.com/legal/geographic-use-policy). [Learn more](https://dev.meta.ai/docs/pricing-rate-limits#contributor-tier).
- **Iceman Contributor Free:** Free for a limited time in exchange for permission to use your prompts and completions to improve the model.
- **SubQ Savant 1.4 Free:** Free for a limited time. No data training: your prompts and completions are not used to train models, but requests are retained and may be reviewed by the provider to detect misuse.
- **Muse Ember 1.1 Free:** Free for a limited time. No data training: your prompts and completions are not used to train models. Data is retained for 30 days. Availability is limited to regions permitted by Meta's [Geographic Use Policy](https://ai.developer.meta.com/legal/geographic-use-policy).
- **Beam Contributor:** Free in exchange for permission to use your prompts and completions to train models. Data is retained for 30 days in accordance with [Reflection's Terms of Service](https://reflection.ai/legal/commercial-terms-of-service).
- **LongCat 2.5:** Hosted in China. Requires **Global** regions in your workspace privacy settings.
- **DeepSeek:** ZDR agreement is renewed monthly. The current agreement is valid through December 31, 2026.

## Notes

- Source: https://opencode.ai/docs/console/go/#privacy (anomalyco/opencode tag v2.5.1, commit d98c6c1, retrieved 2026-12-10)
- OpenCode Go is a Console subscription name, not the Go programming language (go-echo covers the Go web framework).
- ZDR = zero data retention. The table's `0 days\*` marker refers to the DeepSeek note above.
- Since v2.5.1 the table has no "Model training" column; it moved to the live Console Go page (https://opencode.ai/console/go#privacy). The models endpoint returns it per model as `go.training` and `go.zdr` (see [Model list API](../api/models.md)).
- To enable restricted models (DeepSeek, LongCat 2.5, Muse Spark Contributor, Beam Contributor) see "Enable restricted models" in [OpenCode Go](./go-overview.md).

## Related

- [OpenCode Go](./go-overview.md)
- [Model pricing and privacy](./models-pricing.md)
