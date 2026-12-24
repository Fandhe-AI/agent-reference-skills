---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo
---

# Standard pay-as-you-go (Standard PayGo)

Standard PayGo is the default consumption option for Gemini models on Gemini Enterprise Agent Platform: you pay only for what you consume, on shared capacity with no reserved throughput. A usage tier system sets an organization-level prioritized throughput threshold from rolling 30-day spend.

## Signature / Usage

### Handle `429` with the Gen AI SDK retry options

Snippet taken from the retry-strategy page (see Notes). A `429` alone doesn't identify its cause; see `429` errors in Notes (not in the official docs). Select `global` only if your data-residency requirements allow worldwide routing (Endpoint types in Notes; not in the official docs for this page). Use this retrying client only for calls safe to resend, and another client for creates such as `client.batches.create()` ([retry-strategy.md](./retry-strategy.md)).

Adapted (not in the official docs): `project=PROJECT_ID` (undefined in the source) is written `project="PROJECT_ID"`; replace it with your project ID (Notes). `location="global"` is written `location="LOCATION"`: use your client's existing location, or one that fits your data-residency requirements (`global` only if they allow it). The `shared` header bypasses any active order and uses pay-as-you-go.

```python
from google import genai
from google.genai import types

client = genai.Client(
    vertexai=True,
    project="PROJECT_ID",
    location="LOCATION",
    http_options=types.HttpOptions(
        headers={"X-Vertex-AI-LLM-Request-Type": "shared"},
        retry_options=types.HttpRetryOptions(
            initial_delay=1.0,
            attempts=5,
            http_status_codes=[408, 429, 500, 502, 503, 504],
        ),
        timeout=120 * 1000,
    ),
)
```

## Options / Props

### Usage tiers (thresholds apply to the `global`, `us` and `eu` endpoints combined)

| Model family | Tier | Customer spend (30 days) | Traffic TPM (org-level) |
|---|---|---|---|
| Gemini Pro, Neon, Carbon, and Argon models | Tier 1 | $10 - $250 | 500,000 |
| | Tier 2 | $250 - $2,000 | 1,000,000 |
| | Tier 3 | $2,000 - $50,000 | 2,000,000 |
| | Tier 4 | > $50,000 | 10,000,000 |
| | Custom Tier | Contact your sales team for more information | |
| Gemini Flash, Flash-Lite, and Hydrogen models | Tier 1 | $10 - $250 | 2,000,000 |
| | Tier 2 | $250 - $2,000 | 4,000,000 |
| | Tier 3 | $2,000 - $50,000 | 10,000,000 |
| | Tier 4 | > $50,000 | 50,000,000 |
| | Custom Tier | Contact your sales team for more information | |

### SKU categories counted in spend

| Category | Description of included SKUs |
|---|---|
| Gemini Models | All Gemini model families (such as Gemini 2.5, Gemini 3, and the latest Gemini models, including Pro, Flash, Flash-Lite, Helium, Neon, Hydrogen, Carbon, and Argon variants) for predictions across all modalities (Text, Image, Audio, Video), including batch, long-context, tuned, and thinking variations |
| Gemini Model Features | All related Gemini SKUs for features like Caching, Caching Storage, and Priority Tiers, across all modalities and model versions |
| Gemini CPU | Online and Batch Predictions on all CPU-based instance families (such as C2, C3, E2, N1, N2, and their variants) |
| Gemini GPU | Online and Batch Predictions on all NVIDIA GPU-accelerated instances (such as A100, H100, H200, B200, L4, T4, V100, and RTX series) |
| Gemini TPU | Online and Batch Predictions on all TPU-based instances (such as TPU-v5e and v6e) |
| Management & Fees | All "Management fee" SKUs associated with various Gemini prediction instances |
| Provisioned Throughput | All commitment-based SKUs for Provisioned Throughput |
| Other Services | Specialized services such as "LLM Grounding for Gemini... with Google Search tool" |

### Supported models

| Group | Models |
|---|---|
| GA models and their supervised fine-tuned models, with usage tiers | Gemini 4 Neon for cyber, Gemini 4 Neon, Gemini 4 Hydrogen, Gemini Helium for cyber, Gemini Helium, Gemini 4 Carbon for cyber, Gemini 4 Carbon, Gemini 4 Argon Cyber Permissive, Gemini 4 Argon, Gemini 3.8 Flash Cyber, Gemini 3.8 Flash, Gemini 3.7 Flash, Gemini 3.6 Flash, Gemini 3.5 Flash-Lite, Gemini 3.5 Flash, Gemini 3.1 Flash-Lite, Gemini 2.5 Pro, Gemini 2.5 Flash-Lite, Gemini 2.5 Flash |
| GA models that support Standard PayGo but the usage tiers don't apply | Gemini Nano Banana 3 (`global` endpoint only), Gemini Nano Banana 2.1, Gemini Omni 1.2 Flash, Gemini 3.1 Flash Image, Gemini 3.1 Flash-Lite Image, Gemini 3 Pro Image, Gemini 2.5 Flash Image, Gemini Transcribe 1, Gemini 3.5 Transcribe |

## Notes

- Endpoint types: the tier threshold applies to requests sent to the `global`, `us` multi-region and `eu` multi-region endpoints combined. `global` uses a worldwide capacity pool and routes to the location with the most availability (best practice). The `us` and `eu` endpoints (`aiplatform.us.rep.googleapis.com`, `aiplatform.eu.rep.googleapis.com`) keep ML processing in that geography and use only its capacity pool. Single-region endpoints (for example `us-central1`) are excluded from usage tiers and have no spend-based threshold.
- Standard PayGo runs on shared resources and doesn't reserve dedicated capacity or provide assured throughput during high contention. For more consistent performance see Priority PayGo; for dedicated, assured capacity see Provisioned Throughput (mission-critical workloads that need a strict SLA).
- Requests up to the tier's TPM threshold get prioritized access to shared capacity ahead of excess burst traffic. Traffic isn't strictly capped at the threshold: excess traffic is served opportunistically when spare capacity exists, and is throttled before in-tier traffic under high demand.
- Thresholds count burndown-adjusted tokens, not raw tokens, with the same per-model rates as Provisioned Throughput: with a 90% caching discount, a cached input token counts as 0.1 tokens; output (including thinking) and non-text input tokens use the model's multipliers.
- The threshold for a model family applies independently to each model in the family (for example, Tier 3 gives 10,000,000 TPM for Gemini 3.5 Flash; usage on one model doesn't affect others). The source's tier table has no row for Gemini Helium models, although it lists them as supporting usage tiers (checked 2026-12-24). There is no separate RPM limit per tier. Multimodal inputs are subject to the system rate limits in the quotas page.
- Tiers don't apply to preview models; check each model's page.
- `429` errors: the source says "If you receive a `429` error, it doesn't indicate that you've hit a fixed quota. It indicates temporary high contention for a specific shared resource.", and also "Gemini requests with multimodal inputs are subject to the corresponding system rate limits." and "High instantaneous traffic can lead to throttling even if your average per-minute usage is within your tier's TPM threshold." A `429` alone doesn't identify which applies (not in the official docs): for contention, retry with exponential backoff; for the multimodal system rate limits (quotas page), review request frequency and input composition instead of only retrying. Avoid pinning high-throughput workloads to single-region endpoints unless needed for colocation; for multi-region endpoints with peak-time `429`s, consider the `global` endpoint (if data governance allows), Priority PayGo or Provisioned Throughput.
- Tier boundaries (not in the official docs): adjacent ranges share an endpoint (for example $250 and $2,000), and the source doesn't say which tier an exact boundary amount falls in; check that on the dashboard.
- Verify your tier on the Gemini Dashboard: you need `roles/aiplatform.viewer` on the project and `roles/billing.viewer` on the billing account. Spend is aggregated at the organization level in Cloud Billing. Monitor token consumption in Cloud Monitoring Metrics Explorer (Preview metrics on the `aiplatform.googleapis.com/PublisherModel` resource: `paygo_limit`, `paygo_token_count` and `paygo_request_count` under `aiplatform.googleapis.com/publisher/online_serving/`, with `location="global"`; the source describes `paygo_limit` as the "Throughput threshold in tokens per second (`limit_unit="TPS"`)" and says to "multiply by 60 to compare with the TPM thresholds"); tiers apply at organization level, so use observability scopes for multi-project charts. Across projects, sum `paygo_token_count` or `paygo_request_count`, but don't sum `paygo_limit`: use `max` or filter to one project.
- The source shows Console links only for the dashboard, billing and Metrics Explorer; no code of its own, hence the borrowed snippet from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/retry-strategy
- Source: https://docs.cloud.google.com/gemini/platform/models/consumption-options/paygo/standard (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Role scope (not in the official docs): `roles/aiplatform.viewer` is granted on the project (applying to all its resources), `roles/billing.viewer` on the billing account.
- Adapted from the official docs: the source's Python example passes `project=PROJECT_ID` without defining `PROJECT_ID` (a `NameError`); the example uses the string placeholder `"PROJECT_ID"`. Its `location="global"` is written `"LOCATION"`, so a regional client keeps its processing location; `X-Vertex-AI-LLM-Request-Type: shared` (from the Provisioned Throughput example) is added.

## Related

- [priority-paygo.md](./priority-paygo.md)
- [provisioned-throughput.md](./provisioned-throughput.md)
- [error-code-429.md](./error-code-429.md)
- [retry-strategy.md](./retry-strategy.md)
- [consumption-options.md](./consumption-options.md)
