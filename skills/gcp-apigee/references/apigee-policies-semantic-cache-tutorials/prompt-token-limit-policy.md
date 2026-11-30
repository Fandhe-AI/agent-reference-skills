---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/prompt-token-limit-policy
---

# PromptTokenLimit policy

The PromptTokenLimit policy is an extensible policy that protects LLM backends from traffic surges by throttling the number of tokens in user prompts. It is similar to SpikeArrest, which limits requests, while PromptTokenLimit limits tokens within those requests. Applies to Apigee and Apigee hybrid (Apigee hybrid version 1.16.1 and later); Apigee Edge is documented separately.

PromptTokenLimit is for operational traffic management (sudden spikes in token usage); the LLMTokenQuota policy enforces consumption limits on client apps over longer periods (hours, days, months).

## Signature / Usage

### Policy syntax

```xml
<PromptTokenLimit continueOnError="false" enabled="true" name="POLICY_NAME">
  <DisplayName></DisplayName>
  <Properties/>
  <UserPromptSource>{jsonPath('$.contents[-1].parts[-1].text',request.content,true)}</UserPromptSource>
  <Identifier ref=""/>
  <Rate ref="">[pm|ps]</Rate>
  <UseEffectiveCount>[false|true]</UseEffectiveCount>
  <IgnoreUnresolvedVariables>[false|true]</IgnoreUnresolvedVariables>
</PromptTokenLimit>
```

### Limiting within a single replica

This example uses `<UseEffectiveCount>false</UseEffectiveCount>` (limiting within a single replica). The source says `false` is not supported for any Apigee organization or for Apigee hybrid organizations running production workloads, so this example applies only to Apigee hybrid organizations that do not run production workloads; elsewhere use `true` as in the distributed example.

The source keys the limit on `request.url`, so a client gets a new counter by changing the path or query string. This example and the next one key it on the app's consumer key, set by a VerifyAPIKey policy named `verify-api-key` that runs before this policy.

Adapted (not in the official docs): `<Identifier ref="request.url"/>` replaced with `<Identifier ref="verifyapikey.verify-api-key.client_id"/>`.

```xml
<PromptTokenLimit continueOnError="false" enabled="true" name="PTL-limitTokens-1">
  <DisplayName></DisplayName>
  <Properties/>
  <UserPromptSource>{jsonPath('$.contents[-1].parts[-1].text',request.content,true)}</UserPromptSource>
  <Identifier ref="verifyapikey.verify-api-key.client_id"/>
  <Rate>1pm</Rate>
  <UseEffectiveCount>false</UseEffectiveCount>
</PromptTokenLimit>
```

### Distributed limiting (sliding window)

Adapted (not in the official docs): `<Identifier ref="request.url"/>` replaced with `<Identifier ref="verifyapikey.verify-api-key.client_id"/>`.

```xml
<PromptTokenLimit continueOnError="false" enabled="true" name="PTL-limitTokens-1">
  <DisplayName></DisplayName>
  <Properties/>
  <UserPromptSource>{jsonPath('$.contents[-1].parts[-1].text',request.content,true)}</UserPromptSource>
  <Identifier ref="verifyapikey.verify-api-key.client_id"/>
  <Rate>1pm</Rate>
  <UseEffectiveCount>true</UseEffectiveCount>
</PromptTokenLimit>
```

### Context window size limiting per request

This example uses `<UseEffectiveCount>false</UseEffectiveCount>` (limiting within a single replica, for context window size limiting per request). The source says `false` is not supported for any Apigee organization or for Apigee hybrid organizations running production workloads, so this example applies only to Apigee hybrid organizations that do not run production workloads; elsewhere use `true` as in the distributed example.

```xml
<PromptTokenLimit continueOnError="false" enabled="true" name="PTL-limitTokens-1">
  <DisplayName></DisplayName>
  <Properties/>
  <UserPromptSource>{jsonPath('$.messages',request.content,true)}</UserPromptSource>
  <Identifier ref="messageid"/>
  <Rate>1pm</Rate>
  <UseEffectiveCount>false</UseEffectiveCount>
</PromptTokenLimit>
```

### Rate: five tokens per second

This example uses `<UseEffectiveCount>false</UseEffectiveCount>` (smoothing). The source says `false` is not supported for any Apigee organization or for Apigee hybrid organizations running production workloads, so this example applies only to Apigee hybrid organizations that do not run production workloads; elsewhere use `true` as in the distributed example.

```xml
<PromptTokenLimit name="PTL-Static-5ps">
  <Rate>5ps</Rate>
  <UseEffectiveCount>false</UseEffectiveCount>
</PromptTokenLimit>
```

### Example error response

```json
{  
   "fault":{  
      "detail":{  
         "errorcode":"policies.prompttokenlimit.PromptTokenLimitViolation"
      },
      "faultstring":"Prompt Token Limit Violation. Allowed rate : MessageRate{capacity=10, period=Minutes}"
   }
}
```

### Example fault rule

```xml
<FaultRules>
    <FaultRule name="Prompt Token Limit Errors">
        <Step>
            <Name>Assign-Message-1</Name>
        </Step>
        <Condition>(fault.name Matches "PromptTokenLimitViolation")</Condition>
    </FaultRule>
</FaultRules>
```

## Options / Props

### Attributes (common to all policies)

| Attribute | Default | Required? | Description |
|---|---|---|---|
| `name` | N/A | Required | Internal policy name; letters, numbers, spaces, hyphens, underscores, periods; at most 255 characters. |
| `continueOnError` | false | Optional | `false` returns an error when the policy fails; `true` continues flow execution. |
| `enabled` | true | Optional | `false` turns the policy off even if it stays attached to a flow. |
| `async` | false | Deprecated | This attribute is deprecated. |

### Child elements

| Element | Required? | Default | Description |
|---|---|---|---|
| `<DisplayName>` | Optional | policy `name` | Label in the proxy editor. |
| `<Identifier>` | Optional | N/A | Groups requests per client (attribute `ref`, required, a flow variable such as `developer.id`). If empty, one rate limit applies to all requests into the API proxy. |
| `<Rate>` | Required | N/A | Integer tokens per period: `intps` (per second, smoothed into milliseconds) or `intpm` (per minute, smoothed into seconds); `int` must be a positive, non-zero integer. Optional `ref` flow variable; if both `ref` and the body are set, `ref` wins when the variable is set. If `ref` is set, the body is empty and the client passes no value, the policy throws an error. |
| `<UseEffectiveCount>` | Optional | false | `true`: distributed in a region (counts synchronized across message processors, sliding window). `false`: token bucket algorithm with rate smoothing; not supported for Apigee organizations or for Apigee hybrid organizations running production workloads (see Notes). Optional `ref` attribute. |
| `<UserPromptSource>` | Optional | N/A (Example 4 states the default is `{jsonPath('$.messages',request.content,true)}`) | Message template returning a single value of the user prompt text. |
| `<IgnoreUnresolvedVariables>` | Optional | false | `true` ignores unresolved variables and continues. |

### `<Rate>` internal attributes

| Attribute | Description |
|---|---|
| `messagesPerPeriod` | Number of tokens allowed within a defined period (for `10ps`, 10). |
| `periodInMicroseconds` | Period in microseconds over which `messagesPerPeriod` is calculated (for `10ps`, 1,000,000). |
| `maxBurstMessageCount` | Maximum number of tokens allowed instantly or in a short burst at the beginning of a new interval. |

### Flow variables

| Variable | Type | Permission | Description |
|---|---|---|---|
| `ratelimit.POLICY_NAME.failed` | Boolean | Read-Only | `true` if the policy experienced an internal execution failure. Do not use it to check whether a rate limit was exceeded; it may be `true` under high load due to the policy's "fail-open" design. |
| `ratelimit.POLICY_NAME.resolvedUserPrompt` | String | Read-Only | The extracted user prompt. |
| `ratelimit.POLICY_NAME.userPromptSource` | String | Read-Only | The message template for the user prompt specified in the policy. |
| `ratelimit.POLICY_NAME.userPromptTokenCount` | String | Read-Only | Token count of the extracted user prompt. |

### Runtime errors

| Fault code | HTTP status | Apigee fault | Cause |
|---|---|---|---|
| `policies.prompttokenlimit.FailedToExtractUserPrompt` | `400` | FALSE | Unable to extract the user prompt from the API request. |
| `policies.prompttokenlimit.PromptTokenLimitViolation` | `429` | FALSE | PromptTokenLimit violation. |
| `policies.prompttokenlimit.FailedToCalculateUserPromptTokens` | `500` | TRUE | Tokens cannot be calculated for the user prompt. |

### Deployment errors

| Fault code | HTTP status | Apigee fault | Cause |
|---|---|---|---|
| `policies.prompttokenlimit.MessageWeightNotSupported` | 500 | FALSE | MessageWeight is not supported for the PromptTokenLimit policy. |

### Fault variables

| Variables | Where | Example |
|---|---|---|
| `ratelimit.policy_name.fault.name` | `fault_name` is the name of the fault, as listed in Runtime errors; the last part of the fault code. | `fault.name Matches "PromptTokenLimitViolation"` |
| `ratelimit.policy_name.failed` | `policy_name` is the user-specified name of the policy that threw the fault. | `ratelimit.PTL-PromptTokenLimitPolicy.failed = true` |

## Notes

- Extensible policy: use might have cost or utilization implications depending on your Apigee license.
- `<UseEffectiveCount>`: the default is `false`, but the source says Apigee organizations should set it to `true`, and that rate smoothing is not supported for Apigee organizations. The source's note on `<Rate>` says `false` is not supported for any Apigee organizations or for Apigee hybrid organizations running production workloads. With `false`, 30pm means one token every 2 seconds, 10ps one token every 100 milliseconds; smoothing never uses fractions of tokens. The source's own examples 1, 3 and 4 use `false`.
- Rate examples: `5ps` is smoothed to one token every 200 milliseconds (1000/5); `12pm` to one token every five seconds (60/12). The number of MPs and `UseEffectiveCount` change the internal attribute values (for `10ps` with 10 MPs and `UseEffectiveCount` enabled, each MP's rate is 1ps).
- The HTTP status code for exceeding a limit set by an LLMTokenQuota or PromptTokenLimit policy is 429 (Too Many Requests). SpikeArrest policy errors may also be seen.
- For error handling, trap the `errorcode` part of the error response, not the `faultstring`.
- Omitted blocks: the `<Identifier>` Example 1 in the source contains `<Rate>42pm</Rate/>`, which is not well-formed XML and cannot be repaired from the twin alone (reported); Example 4 (default `<UserPromptSource>`), the `<UseEffectiveCount>` `true` snippet, the 12pm snippet, and the `<DisplayName>` blocks (contain `...`) are also omitted.
- Policy schemas (`.xsd`) are available at https://github.com/apigee/api-platform-samples/tree/master/schemas/policy. See also https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/llm-token-quota-policy, https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/spike-arrest-policy, https://docs.cloud.google.com/apigee/docs/api-platform/develop/rate-limiting and https://docs.cloud.google.com/apigee/docs/api-platform/develop/comparing-quota-and-spike-arrest-policies.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/prompt-token-limit-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the source's examples for a single replica, context window size limiting per request and the `5ps` rate use `<UseEffectiveCount>false</UseEffectiveCount>`, while the same page (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/prompt-token-limit-policy, retrieved 2026-11-30) says "Although the default value is `false`, Apigee organizations should set this element to `true`." and "The use of `<UseEffectiveCount>` with a value or `false` is not supported for *any* Apigee organizations or for Apigee hybrid organizations running production workloads." The examples are kept as the source writes them, and the text before each limits it to Apigee hybrid organizations that do not run production workloads.
- Corrected from the official docs: the single-replica and distributed examples use `<Identifier ref="request.url"/>` (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/prompt-token-limit-policy). The request URL is chosen by the client, so a different path or query string starts a new counter. The `<Identifier>` row says it groups requests per client; the examples use the consumer key `verifyapikey.verify-api-key.client_id` from a VerifyAPIKey policy (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/verify-api-key-policy, retrieved 2026-11-30).

## Related

- [using-ai-token-policies.md](./using-ai-token-policies.md)
- [add-spike-arrest.md](./add-spike-arrest.md)
