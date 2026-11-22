---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options
---

# Consumption options for generative models

Gemini Enterprise Agent Platform (formerly Vertex AI) offers five consumption options for getting and using compute resources with generative models: Provisioned Throughput, three PayGo tiers (Standard, Priority, Flex) and Batch inference. This page maps them to workload types and lists strategies for optimizing latency, availability and cost.

## Signature / Usage

### Select Flex PayGo from the Gen AI SDK

Snippet taken from the retry-strategy page (see Notes); it shows how a request is routed to a PayGo tier with HTTP headers.

Adapted (not in the official docs): `project=PROJECT_ID` (undefined in the source) is written `project="PROJECT_ID"`; replace it with your project ID, and keep `global` only if data residency allows worldwide routing (Notes).

```python
from google import genai
from google.genai import types

client = genai.Client(
  vertexai=True, project="PROJECT_ID", location='global',
  http_options=types.HttpOptions(
    api_version="v1",
      headers={
        "X-Vertex-AI-LLM-Request-Type": "shared",
        "X-Vertex-AI-LLM-Shared-Request-Type": "flex" # Use Flex PayGo
      },
      timeout = 30 * 60 * 1000 # Increase to 30 minutes
  )
)
```

### Combine options for latency-sensitive workloads

1. Cover baseline traffic with Provisioned Throughput: analyze minute- or second-level traffic patterns and cover the highest priority traffic.
2. Manage spillover traffic with Standard PayGo (the default for traffic above the Provisioned Throughput baseline) or Priority PayGo (reliable performance at a premium price; Adapted, see Notes).

## Options / Props

### Consumption options

| Consumption option | Description | Ideal for | Pricing |
|---|---|---|---|
| Provisioned Throughput | Provides guaranteed throughput for a commitment period | Critical, steady-state, always-on workloads where an SLA is needed | Commitment-based (available in 1-week, 1-month, 3-month, and 1-year plans; 1 week only for Google models) |
| PayGo: Standard PayGo | Flexible, pay-per-use option with no upfront commitment | Default option for everyday use cases with flexibility for variable traffic demand | Per-token (standard rate) |
| PayGo: Priority | Delivers higher reliability through priority processing while maintaining PayGo flexibility | Important workloads that require higher reliability and limits than Standard PayGo | Per-token (premium rate) |
| PayGo: Flex | Cost-effective option for latency-tolerant workloads | Tasks that can tolerate slower response times and higher throttling in exchange for lower pricing | Per-token (discounted rate) |
| Batch inference | Cost-optimized for high-volume, asynchronous processing | Large-scale jobs where results are needed within a longer timeframe | Per-token (discounted rate) |

## Notes

- Optimization strategies, latency: select the right model for your use case; reduce prompt size (shorter prompts reduce TTFT); limit output tokens with system instructions and the `max_output_tokens` parameter; use Provisioned Throughput for the most consistent performance; limit the thinking budget for models that support Thinking; use streaming (`streamGenerateContent`).
- Optimization strategies, availability: implement exponential backoff for 429 errors, particularly when using Standard PayGo; combine Provisioned Throughput and PayGo (hybrid implementation); monitor TPM consumption and increase PT GSUs before anticipated traffic events (an alert policy can automate monitoring); use the global endpoint (select `global` only if your data-residency requirements allow worldwide routing, because `global` routes requests worldwide; otherwise use or fail over only to endpoints that meet them (not in the official docs for this page)); smooth your traffic to reduce spikes; shift traffic to off-peak hours or weekends.
- Optimization strategies, cost: right-size Provisioned Throughput (cover a specific percentile of your traffic rather than peak demand); "A 1-year PT commitment is priced at a 26% discount compared to 1-month PT"; move latency-tolerant work to Flex PayGo "to cut costs by ~50%"; batch processing is "significantly cheaper (50%) than processing requests sequentially using Standard PayGo"; use context caching (place large and common content at the beginning of your prompt); use a smaller model such as Gemini Flash-Lite.
- Latency metrics: time to first token (TTFT) is relevant for streaming; time to last token (TTLT) is the overall processing time. Latency is directly proportional to the number of tokens generated; `max_output_tokens` can cut responses mid-sentence.
- Asynchronous, high-volume work (for example millions of documents to summarize) belongs in a batch job; it is the most cost-effective option for high-volume inference. Latency-tolerant work (offline analysis, data annotation, product catalog building, translation) fits Flex PayGo.
- You can change the model associated with your purchased Provisioned Throughput GSUs to take advantage of newer models, subject to the conditions in [purchase-provisioned-throughput.md](./purchase-provisioned-throughput.md).
- Prices are not copied here; see the Agent Platform generative AI pricing page (https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing).
- Source also links the Flex PayGo and Batch inference pages, which are outside this category.
- `vertexai=True` is documented in google-genai 3.6.1 (`client.py`) as the legacy flag for `enterprise`; both forms are accepted.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/retry-strategy
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's Python example passes `project=PROJECT_ID` without defining `PROJECT_ID` (a `NameError`); the example uses the string placeholder `"PROJECT_ID"`.
- Source inconsistency: the consumption options page says Priority PayGo gives "reliable performance at a premium price, subject to the ramp limit", while the Priority PayGo page says "These limits are available to your organization immediately. There's no ramp-up period" (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo).
- Adapted from the official docs: the procedure step drops the source's "subject to the ramp limit" because the Priority PayGo page says its limits apply immediately with no ramp-up (see the Source inconsistency line above and [priority-paygo.md](./priority-paygo.md)).

## Related

- [standard-paygo.md](./standard-paygo.md)
- [priority-paygo.md](./priority-paygo.md)
- [provisioned-throughput.md](./provisioned-throughput.md)
- [retry-strategy.md](./retry-strategy.md)
- [error-code-429.md](./error-code-429.md)
