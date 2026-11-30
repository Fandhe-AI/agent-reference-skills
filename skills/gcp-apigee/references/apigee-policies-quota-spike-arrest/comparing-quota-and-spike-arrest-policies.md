---
source: https://docs.cloud.google.com/apigee/docs/api-platform/develop/comparing-quota-and-spike-arrest-policies
---

# Comparing Quota and SpikeArrest policies

The Quota, SpikeArrest, PromptTokenLimit, and LLMTokenQuota policies are all used for rate limiting but serve different purposes and operate on different metrics: Quota and SpikeArrest count requests, while PromptTokenLimit and LLMTokenQuota manage consumption in tokens, which matters for AI and LLM workloads. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately).

## Signature / Usage

Example SpikeArrest policy (attach it before any Quota policy in the ProxyEndpoint Request PreFlow):

```xml
<SpikeArrest name="SA-Static-12pm">
  <Rate>12pm</Rate>
  <UseEffectiveCount>true</UseEffectiveCount>
</SpikeArrest>
```

## Options / Props

| | Quota | SpikeArrest | LLMTokenQuota | PromptTokenLimit |
|---|---|---|---|---|
| Use it to | Limit the number of API proxy calls a developer app or developer can make over a specific period; best for longer intervals (days, weeks, months), especially when accurate counting is required. | Limit the number of API calls against an API proxy across all consumers over a short period (seconds or minutes). | Manage and limit total token consumption for LLM API calls over a period (minute, hour, day, week, or month); control LLM expenditure and apply quota management based on API products. | Protect the target backend against token abuse, massive prompts, and denial-of-service attempts by throttling requests by the number of tokens in the user's prompt; the token analogue of Spike Arrest. |
| Don't use it to | Protect the target backend against traffic spikes (use SpikeArrest or PromptTokenLimit). | Count and limit connections apps make to the target backend over a period when accurate counting is required. | Protect the target backend against token abuse (use PromptTokenLimit). | Accurately count and limit total tokens consumed for billing or long-term quota management (use LLMTokenQuota). |
| Stores a count? | Yes | No | Yes, counters track tokens consumed by LLM responses. | Counts tokens to enforce a rate limit but does not store a persistent, long-term count. |
| Where to attach | **ProxyEndpoint Request PreFlow**, generally after user authentication. | **ProxyEndpoint Request PreFlow**, generally at the very beginning. When used with Quota in the same proxy, attach SpikeArrest before Quota so spikes do not prematurely exhaust quota. | `EnforceOnly` policy in the **request flow** and `CountOnly` policy in the **response flow**; for streaming responses attach the counting policy to an **EventFlow**. | **ProxyEndpoint Request PreFlow**, at the beginning. When used with LLMTokenQuota, attach PromptTokenLimit before it. |
| HTTP status when limit reached | `429` (Too Many Requests) | `429` (Too Many Requests) | `429` (Too Many Requests) | `429` (Too Many Requests) |
| Good to know | The Quota counter is stored in Cassandra. The policy can synchronize the counter asynchronously to save resources, which may allow calls slightly over the limit. | Choose between a smoothing algorithm or an effective count algorithm. Smoothing is not coordinated across Message Processors. | `CountOnly` tracks token usage, `EnforceOnly` rejects requests over quota. Works with API products (app, developer, model, or LLM operation set). `<LLMTokenUsageSource>` extracts the token count from the response; `<LLMModelSource>` identifies the model. | Token calculation might differ slightly from the LLM's. `<UserPromptSource>` specifies the location of the user prompt in the request. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/develop/comparing-quota-and-spike-arrest-policies (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/spike-arrest-policy
- Applies to Apigee and Apigee hybrid.
- SpikeArrest and PromptTokenLimit are designed to use a Redis best-effort cache that is not replicated, so counts may be lost (for example when cache servers restart). The source recommends against them for use cases that require accurate counting; only the synchronous Quota or LLMTokenQuota policy offers accurate counting across all regions in a given timeframe.
- Other ways named in the source to protect slow backends: reusable shared flows and chaining API proxies together.
- Distance: LLMTokenQuota and PromptTokenLimit are AI policies documented in another category of `gcp-apigee`.
- The example is Example 2 of the SpikeArrest reference (`<UseEffectiveCount>true</UseEffectiveCount>`). The SpikeArrest reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/spike-arrest-policy, retrieved 2026-11-30) says "Although the default value is `false`, Apigee organizations should set this element to `true`." and "The use of `<UseEffectiveCount>` with a value or `false` is not supported for *any* Apigee organizations or for Apigee hybrid organizations running production workloads."
- Source inconsistency: this page says SpikeArrest "Lets you choose between a *smoothing* algorithm or an effective count algorithm" without a restriction, while the SpikeArrest reference says that smoothing (`<UseEffectiveCount>false</UseEffectiveCount>`, the default) is not supported for any Apigee organization or for Apigee hybrid organizations running production workloads. The table row is kept as the source writes it; smoothing is usable only in Apigee hybrid organizations that do not run production workloads.

## Related

- [quota-policy.md](./quota-policy.md)
- [spike-arrest-policy.md](./spike-arrest-policy.md)
- [reset-quota-policy.md](./reset-quota-policy.md)
