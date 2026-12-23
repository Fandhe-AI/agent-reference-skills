# Fast Mode

Opt-in service tier that can reduce latency for user-facing applications with steady traffic, at a higher per-token price than Standard processing. Speed gains vary by model, input length, and output length.

Priority processing was renamed Fast mode on July 30, 2026. On supported models, `service_tier: "priority"` and `service_tier: "fast"` have the same effect.

For faster speeds with GPT-6.2 Astra, GPT-6.2 Sol, GPT-6 Astra, or GPT-6.1 Sol, see [Ultrafast mode](./ultrafast-mode.md).

## Signature / Usage

```python
from openai import OpenAI

client = OpenAI()

response = client.responses.create(
    model="gpt-6.2-sol",
    input="What does 'fit check for my napalm era' mean?",
    service_tier="fast",
)
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `service_tier` | `"fast"` \| `"priority"` | Request-level opt-in to Fast mode (Responses API or Chat Completions API); `priority` behaves identically for supported models |
| Project **Service Tier** setting | `"Fast"` | Project-level default; requests without an explicit `service_tier` use Fast mode; existing project traffic transitions gradually |

## Rate limits and ramp rate

- Fast mode consumption counts toward the same rate limit as Standard processing for a given model.
- **Ramp rate limit**: if traffic ramps too fast, the system may downgrade some requests to standard speed/rate (`service_tier: "default"` in the response). As a rule of thumb, once traffic reaches 1M input TPM, increase it by no more than 50% every 15 minutes; the exact point varies by model and traffic conditions. Ramp gradually, use feature flags to shift traffic over hours, and avoid large ETL/batch jobs in Fast mode.

## Notes

- Updated 2026-12-23: the example model IDs follow the current official page https://developers.openai.com/api/docs/guides/fast-mode (`.md` twin retrieved 2026-12-23); the introduction, GPT-5.6 Sol prices, and data residency were also re-checked against it.
- Service tier restrictions (changelog 2026-10-21): project settings in Platform settings choose which service tiers a project can use, and organization settings can restrict service tiers for all projects (projects cannot enable tiers blocked by the organization). A request that selects or resolves to a disallowed tier fails with `400 invalid_request_error`, `error.param` = `service_tier`, message "Invalid `service_tier` argument: The requested service tier is not allowed for this project." Restrictions apply to the `default`, `flex` and `priority` tiers; the `fast` tier is evaluated as `priority`; requests that omit `service_tier` or set `auto` can also fail if they resolve to a disallowed tier; Scale Tier is outside this policy.
- Source: https://developers.openai.com/api/docs/guides/error-codes and https://developers.openai.com/api/docs/changelog (fetched 2026-11-14).
- The response's `service_tier` field reports the tier actually used; for GPT-5.6 and earlier it returns `priority` regardless of whether `priority` or `fast` was requested.
- Fast mode charges a per-token premium over Standard processing; cached-input discounts still apply.
- Fast mode doesn't support fine-tuned models or embeddings; GPT-5.6 models support long context under Fast mode.
- Fast mode is separate from Scale Tier — Fast mode billing/limits don't count against Scale Tier TPM bundles, and Scale Tier spillover doesn't auto-move to Fast mode.
- Compatible with data residency, Zero Data Retention, and a BAA (existing endpoint/tool/eligibility requirements still apply).
- Fast mode supports multimodal requests, including image inputs.
- In the usage dashboard, group by service tier to see Fast mode requests; for GPT-5.6 and earlier they appear as `priority` even when `fast` is specified.
- GPT-5.6 Sol Fast mode costs twice the Standard rate: $10 / $60 per 1M input/output tokens (short-context), $20 / $90 (long-context).
- Latency SLA: Fast mode for GPT-6 Astra has no latency SLA. For GPT-5.6 and earlier, Fast mode and Scale Tier receive the same SLA treatment.
- Data residency: GPT-6.3 Astra, GPT-6.2 Astra, and GPT-6.2 Sol support US and EU data residency with Fast mode; EU data residency is also supported for GPT-6.1 Sol, GPT-6.1 Terra, and GPT-6 Luna, and is not available for GPT-6 Astra or GPT-6 Sol.
- Ramp rate limits are shared across all of an organization's traffic; if they are hit routinely, consider Scale Tier quota.

## Related

- [Ultrafast mode](./ultrafast-mode.md)
- [Latency optimization](./latency-optimization.md)
- [Deployment checklist](./deployment-checklist.md)
