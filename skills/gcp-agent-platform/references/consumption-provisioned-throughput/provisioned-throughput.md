---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput
---

# Provisioned Throughput: overview, GSUs and burndown rates

Provisioned Throughput is a fixed-cost, fixed-term subscription, available in several term lengths, that reserves throughput for supported generative AI models on Gemini Enterprise Agent Platform. You specify the model and the location in which it runs. Throughput is calculated and priced with generative AI scale units (GSUs) and burndown rates.

## Signature / Usage

### Throughput calculation

```text
inputs_per_query = inputs_across_modalities_converted_using_burndown_rates
outputs_per_query = outputs_across_modalities_converted_using_burndown_rates

throughput_per_second = (inputs_per_query + outputs_per_query) * queries_per_second
```

The throughput per second determines how many GSUs you need.

### Worked estimate (`gemini-3.8-flash`)

Requirement: 10 queries per second (QPS), each with 1,000 text input tokens and 500 audio input tokens, producing 300 text response tokens.

1. Input: 1,000 x 1 + 500 x 1 = 1,500 burndown adjusted input tokens per query.
2. Output: 300 x 5 = 1,500 burndown adjusted output tokens per query.
3. Total 3,000 tokens per query x 10 QPS = 30,000 tokens per second.
4. 30,000 / 675 (throughput per GSU) = 44.44 GSUs; the minimum purchase increment is 1, so 45 GSUs.

Adapted (not in the official docs): computed from the values on this page (the worked estimate above and the Gemini 3.8 Flash burndown rates and throughput per GSU); rounding up to the purchase increment of 1 uses `math.ceil`.

```python
import math

qps = 10
input_per_query = 1_000 * 1 + 500 * 1  # text input x 1, audio input x 1
output_per_query = 300 * 5  # text response x 5
throughput_per_second = (input_per_query + output_per_query) * qps
gsus = math.ceil(throughput_per_second / 675)  # throughput per GSU
print(throughput_per_second, gsus)  # 30000 45
```

## Options / Props

### Concepts

| Term | Meaning |
|---|---|
| Generative AI Scale Unit (GSU) | A measure of throughput for prompts and responses; how much throughput to provision a model with |
| Burndown rate | Ratio that converts each input and output unit (tokens, characters, images) to standard input units (tokens, characters or images) per request, the same unit across models; the converted amount per query times QPS is the throughput in tokens, characters or images per second (corrected, Notes) |

### Burndown rates for Gemini 3.8 Flash

| Model | Throughput per GSU | Units | Minimum GSU purchase increment | Burndown rates |
|---|---|---|---|---|
| Gemini 3.8 Flash | 675 | Tokens | 1 | 1 input text token = 1 token; 1 input image token = 1 token; 1 input video token = 1 token; 1 input audio token = 1 token; 1 input text cache read token = 0.1 tokens; 1 input image cache read token = 0.1 tokens; 1 input video cache read token = 0.1 tokens; 1 input audio cache read token = 0.1 tokens; 1 output text response token = 5 tokens |

### When to use Provisioned Throughput

| Consideration |
|---|
| Real-time generative AI production applications, such as chatbots and agents |
| Critical workloads that consistently require high throughput (measurement depends on the model) |
| A consistent and predictable user experience |
| Deterministic costs by paying a fixed monthly or weekly price with control of overages |

## Notes

- Requests are prioritized: Provisioned Throughput customers are serviced before on-demand requests.
- Throughput doesn't accumulate: unused throughput isn't carried over to the next month.
- It is measured in tokens, characters or images per second, not only QPM; it depends on query size, response size and QPM.
- Provisioned Throughput is specific to a project, region, model and version. The same model called from a different region doesn't count against it and isn't prioritized over on-demand requests.
- Context caching (GA since 2026-12-11): cached tokens count toward the same Provisioned Throughput quota as uncached tokens. Provisioned Throughput supports implicit and explicit caching. Burndown rates for cached tokens follow the caching discount or premium: for a model with a 95% discount on cached input text, a cached input text token burns down 0.05 tokens instead of 1. Tokens that aren't cached (for example, in a request under the minimum cache token count) burn down at the standard rate, so account for caching limits when you estimate throughput. From January 12, 2027, Gemini 4 Hydrogen and later models have cache control with TTL configuration: cache writes burn down at 1.25 tokens per token by default, and longer retention burns down at a higher rate.
- Gemini Live API: Provisioned Throughput supports Gemini 3.8 Live and Gemini 2.5 Flash with Gemini Live API (the model `gemini-live-2.5-flash` is in private GA; request access through the form linked in the source). Burndown for the Live API is on a separate page that is outside this category.
- Minimum GSU purchase and increments per model, and burndown rates for all models, are on the "Supported models and burndown rates" page (outside this category). The region isn't considered in estimation calculations. The estimation tool in the Google Cloud console can compute GSUs.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini/platform/models/consumption-options/provisioned-throughput/measure-provisioned-throughput (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0). This page merges the overview and measure twins.
- Corrected from the official docs: the source defines a burndown rate as converting units "to input tokens per second, input characters per second, or input images per second", but its equation and example apply the rates per query (`inputs_per_query`, "1,500 burndown adjusted input tokens per query") and get the per-second throughput only after multiplying by `queries_per_second`; the Concepts table follows the equation.
- Gemini Embedding models (GA for Provisioned Throughput since 2026-12-11): `gemini-embedding-2` has 5,040 tokens per second per GSU (burndown per input token: text 1, image and PDF 2.3, audio 32.5, video 60) and `gemini-embedding-001` has 6,850 (text 1). A request burns at least 256 tokens (for `batchEmbedContents`, per input item), and for `gemini-embedding-001` at most 2,048. For `gemini-embedding-2` with `autoTruncate` (the default), the full input is charged before truncation, so truncate on the client side. Embedding quota is enforced in 60-second, 10-second and 5-second windows. Spillover to pay-as-you-go is billed on raw input tokens, without the minimum, the cap or the burndown rates (https://docs.cloud.google.com/gemini/platform/models/consumption-options/provisioned-throughput/measure-provisioned-throughput, retrieved 2026-12-24). Endpoints: use-provisioned-throughput.md.
- Source: https://docs.cloud.google.com/gemini/platform/models/consumption-options/provisioned-throughput/supported-models (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0; context caching and embedding burndown)

## Related

- [purchase-provisioned-throughput.md](./purchase-provisioned-throughput.md)
- [use-provisioned-throughput.md](./use-provisioned-throughput.md)
- [consumption-options.md](./consumption-options.md)
