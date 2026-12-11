# Models

Overview of the OpenAI API model catalog and guidance for choosing a model. All latest OpenAI models support text and image input, text output, multilingual capabilities, and vision, and are available via the Responses API and the official client SDKs.

## Signature / Usage

```python
from openai import OpenAI

client = OpenAI()
response = client.responses.create(
    model="gpt-6.2-astra",
    input="Write a one-sentence bedtime story about a unicorn.",
)
```

## Notes

### Recommended models

| Name | Description |
| --- | --- |
| GPT-6.2 Astra | Flagship model for your hardest projects, from start to finish. Start here if unsure. |
| GPT-6.2 Sol | Go-to model for everyday work, from coding to powering agents at scale; balances intelligence and cost. |
| GPT-6.1 Terra | Fast, efficient model for visual reasoning, precise computer use, and clear, natural writing. |
| GPT-6 Luna | Optimized for cost-sensitive, high-volume workloads. |

### Details

- The full model catalog (100+ models spanning GPT, o-series reasoning, embeddings, moderation, audio/realtime, image, and more) is listed at `models/all` — see [All models](./models-all.md). Sora 2 video generation models and the Videos API were shut down on 2026-09-24 and are no longer in the catalog.
- GPT-6.2 (`gpt-6.2-astra`, `gpt-6.2-sol`; changelog 2026-11-17): both support Chat Completions and Responses (tool calling requires Responses), 1,050,000 context window, 128,000 max output tokens. The API rejects `reasoning.effort: none` (start with `medium`; use `low` instead of `none` / `minimal`). Knowledge cutoff: Astra May 18, 2026, Sol Jun 01, 2026. Neither supports Flex processing (`service_tier: flex`). Migration points from the "Using GPT-6.2" guide:
  - Prefix edits: the Responses API drops reasoning items after mid-conversation edits to the conversation history, certain model changes (including downgrades), or changes to the end user or organization; keep the prefix unchanged between responses to preserve reasoning and prompt-cache eligibility.
  - Top-level `instructions` is appended after `input`; put reusable instructions in a `developer` message as the first `input` item so they are eligible for prompt caching.
  - Background mode public beta: two-hour or eight-hour completion windows with Standard processing (see [Background mode](../responses/background.md)).
  - Omit `temperature`, `top_p`, `logprobs` (Chat Completions) / `top_logprobs`; for Responses also remove `message.output_text.logprobs` from `include`.
  - Sources: https://developers.openai.com/api/docs/guides/latest-model, https://developers.openai.com/api/docs/models/gpt-6.2-astra, https://developers.openai.com/api/docs/models/gpt-6.2-sol (retrieved 2026-12-10).
- GPT-6 migration points (from the "Using GPT-6" guide, `/api/docs/guides/latest-model`):
  - GPT-6 Astra and GPT-6.1 Sol (like GPT-6.2 Astra / Sol, per the list above) do not support `reasoning.effort: none` (HTTP 400); GPT-6.1 Sol also does not support `minimal` and defaults to `medium`. GPT-6.1 Terra, GPT-6 Sol, and GPT-6 Luna support `none`.
  - When reasoning effort is not `none`, remove `temperature`, `top_p`, and `top_logprobs`; for Responses, also remove `message.output_text.logprobs` from `include` (for Chat Completions, remove `logprobs`).
  - Tool calling on GPT-6 Astra, GPT-6.1 Sol, and GPT-6.1 Terra requires the Responses API; Chat Completions is accepted only for requests without tools.
  - When migrating from GPT-5.5 or earlier, replace `prompt_cache_retention` with `prompt_cache_options.ttl` set to `"30m"`.
- Source for the GPT-6 notes: https://developers.openai.com/api/docs/guides/latest-model (retrieved 2026-11-14).
- GPT-6.1 Terra (`gpt-6.1-terra`, released 2026-10-26): `reasoning.effort` supports `none`, `low`, `medium` (default), `high`, `xhigh`, and `max`; 1,050,000 context window, 128,000 max output tokens; cached input is priced at 5% of the uncached rate. When moving from GPT-5.6 Terra, compare both models on representative images and workflows at the same reasoning effort. Source: https://developers.openai.com/api/docs/models/gpt-6.1-terra (retrieved 2026-11-14).
- Healthcare model configurations (changelog 2026-11-24): `gpt-6.2-astra-healthcare`, `gpt-6.2-sol-healthcare`, `gpt-6-astra-healthcare` and `gpt-6.1-sol-healthcare` pair select models with a harness tailored to clinical questions in the Responses API; when the model uses web search it searches a dedicated index of medical sources. Pricing: https://developers.openai.com/api/docs/pricing#healthcare-model-configurations.
- For context window / max output / supported-endpoint comparisons, see [Compare models](./models-compare.md).
- Deprecated models are tracked separately on the deprecations page (out of scope here).

## Related

- [All models](./models-all.md)
- [Compare models](./models-compare.md)
- [Key concepts](./concepts.md)
