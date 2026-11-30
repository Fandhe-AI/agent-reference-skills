---
source: https://docs.cloud.google.com/apigee/docs/api-platform/tutorials/using-ai-token-policies
---

# Get started with LLM token policies

Apigee's LLM token policies provide cost control, performance optimization and platform stability by using LLM token usage and user prompt token metrics to enforce limits and give real-time monitoring. This page applies to Apigee, but not to Apigee hybrid (Apigee Edge is documented separately). It covers the PromptTokenLimit policy (throttles tokens from user prompts, like a spike arrest for AI prompts) and the LLMTokenQuota policy (token consumption quotas per API product over minute, hour, day or month).

## Signature / Usage

### PromptTokenLimit: 1,000 tokens per minute

Add this policy to the request flow of your API proxy.

Adapted (not in the official docs): added `<UseEffectiveCount>true</UseEffectiveCount>`.

```xml
<PromptTokenLimit continueOnError="false" enabled="true" name="PTL-limitTokens-1">
  <DisplayName>Limit Prompt Tokens</DisplayName>
  <!-- The rate at which to limit tokens. Here, 1,000 per minute -->
  <Rate>1000pm</Rate>
  <!-- Specifies where to get the user's prompt from the request -->
  <UserPromptSource>{jsonPath('$.contents[-1].parts[-1].text',request.content,true)}</UserPromptSource>
  <UseEffectiveCount>true</UseEffectiveCount>
</PromptTokenLimit>
```

### LLMTokenQuota: enforce on request, count on response (API product)

Add an `EnforceOnly` policy to the request flow to check whether the quota was exceeded, and a `CountOnly` policy to the response flow to count tokens used in the LLM response. Both policies use the same `<SharedName>`, so they share one counter. The quota settings come from the API product through the flow variables of a VerifyAPIKey policy named `verify-api-key` (the `verify-api-key` part of `verifyapikey.verify-api-key.*`). Apply that policy along with the enforcing policy in the request flow.

Enforcing policy (request flow):

```xml
<LLMTokenQuota name="Quota-Enforce-Only" type="rollingwindow">
  <SharedName>common-counter</SharedName>
  <EnforceOnly>true</EnforceOnly>
<Interval ref="verifyapikey.verify-api-key.apiproduct.developer.llmQuota.interval">1</Interval>
  <TimeUnit ref="verifyapikey.verify-api-key.apiproduct.developer.llmQuota.timeunit">hour</TimeUnit>
  <Allow count="200" countRef="verifyapikey.verify-api-key.apiproduct.developer.llmQuota.limit"/>
  <Distributed>true</Distributed>
</LLMTokenQuota>
```

Counting policy (response flow):

```xml
<LLMTokenQuota name="LTQ-Count-Only" type="rollingwindow">
  <SharedName>common-counter</SharedName>
  <CountOnly>true</CountOnly>
<Interval ref="verifyapikey.verify-api-key.apiproduct.developer.llmQuota.interval">1</Interval>
  <TimeUnit ref="verifyapikey.verify-api-key.apiproduct.developer.llmQuota.timeunit">hour</TimeUnit>
  <Allow count="200" countRef="verifyapikey.verify-api-key.apiproduct.developer.llmQuota.limit"/>
  <Distributed>true</Distributed>
  <LLMTokenUsageSource>
    {jsonPath('$.usageMetadata.candidatesTokenCount',response.content,true)}
  </LLMTokenUsageSource>
  <LLMModelSource>{jsonPath('$.model',response.content,true)}</LLMModelSource>
</LLMTokenQuota>
```

## Options / Props

### Elements used in the examples

| Element | Policy | Description |
|---|---|---|
| `<Rate>` | PromptTokenLimit | The rate at which to limit tokens. |
| `<UserPromptSource>` | PromptTokenLimit | Where to get the user's prompt from the request. |
| `<EnforceOnly>` | LLMTokenQuota | When `true`, rejects API calls once the token quota is exceeded. |
| `<CountOnly>` | LLMTokenQuota | When `true`, counts the tokens in the response flow without returning an error when the quota is exceeded; needs `<SharedName>`, not with `<EnforceOnly>`. |
| `<SharedName>` | LLMTokenQuota | LLMTokenQuota policies in an API proxy with the same value share one quota counter; required with `<EnforceOnly>` or `<CountOnly>`. |
| `<Distributed>` | LLMTokenQuota | Determines whether Apigee uses one or more nodes to process requests. |
| `<Interval>` | LLMTokenQuota | Time interval over which tokens from LLM responses are calculated; used with `<TimeUnit>` and `<Allow>`. |
| `<TimeUnit>` | LLMTokenQuota | Time unit for `<Interval>`; valid values include `minute`, `hour`, `day`, or `month`. |
| `<Allow>` | LLMTokenQuota | Number of tokens allowed in the `<Interval>`. |
| `<LLMTokenUsageSource>` | LLMTokenQuota | Message template giving a single value of token usage from the LLM response. |
| `<LLMModelSource>` | LLMTokenQuota | Message template giving a single value of the model name from the LLM response or request. |

### Limitations

| Policy | Limitation |
|---|---|
| LLMTokenQuota | Supports only text-based tokens. |
| LLMTokenQuota | The last allowed request may consume more tokens than the remaining quota. |
| LLMTokenQuota | Requires the exact JSON path for the LLM tokens consumed in the response payload; it cannot detect it automatically. |
| PromptTokenLimit | Supports only text-based tokens. |
| PromptTokenLimit | Uses a standard library to count tokens, which may differ from how some LLM providers count tokens. |
| PromptTokenLimit | Requires the exact JSON path for the prompt text; it cannot find it dynamically. |

## Notes

- `CountOnly` tracks token usage without enforcing a hard limit (monitoring and reporting); `EnforceOnly` rejects calls once the quota is exceeded.
- Both are configured in the Apigee UI when creating an API product, creating an API proxy, or attaching policies; the source also shows those Console steps.
- Reference pages: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/llm-token-quota-policy (examples, flow variables, errors); LLMTokenQuota with streaming server-sent events: https://docs.cloud.google.com/apigee/docs/api-platform/develop/server-sent-events#llm-token-quota; REST: https://docs.cloud.google.com/apigee/docs/reference/apis/apigee/rest/v1/organizations.apiproducts
- Source inconsistency: the tutorial "applies to **Apigee** , but not to **Apigee hybrid**"; the PromptTokenLimit and LLMTokenQuota policy references (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/prompt-token-limit-policy and https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/llm-token-quota-policy, retrieved 2026-11-30) both say "This policy is supported on Apigee, and on Apigee hybrid **version 1.16.1 and later**."
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/tutorials/using-ai-token-policies (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the tutorial's PromptTokenLimit example has no `<UseEffectiveCount>` element, so it uses the default `false`. The PromptTokenLimit reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/prompt-token-limit-policy, retrieved 2026-11-30) says "Although the default value is `false`, Apigee organizations should set this element to `true`." and "The use of `<UseEffectiveCount>` with a value or `false` is not supported for *any* Apigee organizations or for Apigee hybrid organizations running production workloads." The example on this page adds `<UseEffectiveCount>true</UseEffectiveCount>`.
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/llm-token-quota-policy ("Enforce Quota with API Product, Developer, and App" and "Count Quota Dynamic Variables using API Product, Developer, and App").
- Corrected from the official docs: the tutorial shows a single `Quota-Enforce-Only` policy for the request flow with `<EnforceOnly>true</EnforceOnly>`, no `<SharedName>`, `<Allow count="10000" ...>`, and `<LLMTokenUsageSource>` / `<LLMModelSource>` read from `response.content`. The LLMTokenQuota reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/llm-token-quota-policy, retrieved 2026-11-30) says for `<EnforceOnly>`: "Place an LLMTokenQuota policy with this element set to `true` in the request flow of an API proxy to enforce a token limit without incrementing the quota counter. If this element is present, the `<SharedName>` must also be present and the `<CountOnly>` element must not be present.", for `<CountOnly>`: "Place an LLMTokenQuota policy with this element set to `true` in a step in the ProxyEndpoint response flow to track the number of tokens", and for `<SharedName>`: "All LLMTokenQuota policies in an API proxy with the same `<SharedName>` value share the same underlying quota counter." In the request flow there is no response yet, so this page uses the reference's enforcing and counting examples instead: the enforcing policy has no response-based sources (the `<LLMModelSource>` default is `{jsonPath('$.model',request.content,true)}`), and the token usage and model are read from `response.content` only in the counting policy. The reference examples use `count="200"` where the tutorial uses `count="10000"`. The reference says "If you specify both `count` and `countRef`, then `countRef` gets the priority. If `countRef` does not resolve at runtime, then the value of `count` is used.", so the limit normally comes from the API product's LLM quota settings, and `count` is only the fallback; set it to your own fallback limit (the tutorial's value is 10,000).
- The VerifyAPIKey policy name `verify-api-key` comes from the LLMTokenQuota reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/llm-token-quota-policy, retrieved 2026-11-30), which describes a "VerifyAPIKey policy, named `verify-api-key`" and says to "Apply the `VerifyAPIKey` or `VerifyAccessToken` policy along with the `LLMTokenQuota` enforcement policy in the request of the API Proxy".

## Related

- [prompt-token-limit-policy.md](./prompt-token-limit-policy.md)
- [using-model-armor-policies.md](./using-model-armor-policies.md)
