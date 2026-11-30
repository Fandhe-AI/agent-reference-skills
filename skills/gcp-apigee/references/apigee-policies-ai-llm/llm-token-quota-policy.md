---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/llm-token-quota-policy
---

# LLMTokenQuota policy

The LLMTokenQuota policy counts and limits LLM tokens (input or output) that an API proxy may consume per time period (minute, hour, day, week or month). It reads the token count and the model name from the LLM message through `<LLMTokenUsageSource>` and `<LLMModelSource>`. This is an Extensible policy (cost or utilization implications depend on your Apigee license). The page applies to Apigee and Apigee hybrid; Apigee Edge is documented separately. Supported on Apigee and on Apigee hybrid version 1.16.1 and later.

## Signature / Usage

### Full element syntax

`<CountOnly>` or `<EnforceOnly>` must be `true` (exactly one). `UPPER_REQUEST_LIMIT` and similar values are placeholders.

```xml
<LLMTokenQuota continueOnError="false" enabled="true" name="LTQ-TokenQuota-1" type="calendar">
  <DisplayName>Quota 3</DisplayName>
  <LLMTokenUsageSource>{jsonPath('$.usageMetadata.candidatesTokenCount',response.content,true)}</LLMTokenUsageSource>
  <LLMModelSource>{jsonPath('$.model',request.content,true)}</LLMModelSource>
  <Allow count="UPPER_REQUEST_LIMIT"
      countRef="verifyapikey.my-verify-key-policy.apiproduct.developer.llmQuota.limit"/>
  <Allow>
    <Class ref="request.queryparam.time_variable">
      <Allow class="peak_time" count="UPPER_LIMIT_DURING_PEAK"/>
      <Allow class="off_peak_time" count="UPPER_LIMIT_DURING_OFFPEAK"/>
    </Class>
  </Allow>
  <Interval ref="verifyapikey.my-verify-key-policy.apiproduct.developer.llmQuota.interval">
    1
  </Interval>
  <TimeUnit ref="verifyapikey.my-verify-key-policy.apiproduct.developer.llmQuota.timeunit">
    month
  </TimeUnit>
  <StartTime>2025-7-16 12:00:00</StartTime>
  <Distributed>false</Distributed>
  <Synchronous>false</Synchronous>
  <AsynchronousConfiguration>
    <SyncIntervalInSeconds>20</SyncIntervalInSeconds>
    <SyncMessageCount>5</SyncMessageCount>
  </AsynchronousConfiguration>
  <Identifier/>
  <IgnoreUnresolvedVariables>false</IgnoreUnresolvedVariables>
  <UseQuotaConfigInAPIProduct>
    <DefaultConfig>
      <Allow>
        <Class ref="request.queryparam.time_variable">
          <Allow class="peak_time" count="5000"/>
          <Allow class="off_peak_time" count="1000"/>
        </Class>
      </Allow>
      <Interval ref="verifyapikey.my-verify-key-policy.apiproduct.developer.llmQuota.interval">
        1
      </Interval>
      <TimeUnit ref="verifyapikey.my-verify-key-policy.apiproduct.developer.llmQuota.timeunit">
        month
      </TimeUnit>
    </DefaultConfig>
  </UseQuotaConfigInAPIProduct>
  <SharedName/>
  <EnforceOnly>true</EnforceOnly>
</LLMTokenQuota>
```

### Basic quota: 10,000 tokens per hour

The source shows this sample and the dynamic quota sample below without `<CountOnly>` or `<EnforceOnly>`. Its deployment error table rejects such a policy with `policies.llmtokenquota.InvalidConfiguration` ("Exactly one of `<CountOnly>` or `<EnforceOnly>` must be set to true"), so these two samples show only the `<Allow>`, `<Interval>` and `<TimeUnit>` settings. To deploy them, use the pair in "Shared counter: enforce on request, count on response" below: an `<EnforceOnly>` policy in the request flow and a `<CountOnly>` policy in the response flow with the same `<SharedName>`, each with these settings.

```xml
<LLMTokenQuota name="MyLLMTokenQuota">
  <Interval>1</Interval>
  <TimeUnit>hour</TimeUnit>
  <Allow count="10000"/>
</LLMTokenQuota>
```

### Dynamic quota from the API product

```xml
<LLMTokenQuota name="CheckLLMTokenQuota">
  <Interval ref="verifyapikey.verify-api-key.apiproduct.developer.llmQuota.interval">1</Interval>
  <TimeUnit ref="verifyapikey.verify-api-key.apiproduct.developer.llmQuota.timeunit">hour</TimeUnit>
  <Allow count="200" countRef="verifyapikey.verify-api-key.apiproduct.developer.llmQuota.limit"/>
</LLMTokenQuota>
```

### Shared counter: enforce on request, count on response

Enforcing policy (request flow):

```xml
<LLMTokenQuota name="LLMTokenQuota-Enforce-Only" type="rollingwindow">
  <SharedName>common-counter</SharedName>
  <EnforceOnly>true</EnforceOnly>
  <Allow count="15000"/>
  <Interval>30</Interval>
  <TimeUnit>minute</TimeUnit>
  <Distributed>true</Distributed>
</LLMTokenQuota>
```

Counting policy:

```xml
<LLMTokenQuota name="LLMTokenQuota-Count-Only" type="rollingwindow">
  <SharedName>common-counter</SharedName>  <!-- Same name as the first LLMTokenQuota policy -->
  <CountOnly>true</CountOnly>
  <Allow count="15000"/>
  <Interval>30</Interval>
  <TimeUnit>minute</TimeUnit>
  <Distributed>true</Distributed>
  <LLMTokenUsageSource>
    {jsonPath('$.usageMetadata.candidatesTokenCount',response.content,true)}
  </LLMTokenUsageSource>
  <LLMModelSource>{jsonPath('$.model',response.content,true)}</LLMModelSource>
</LLMTokenQuota>
```

### SSE streams

Counting policy (the token usage and model are read from the current event, with `want-array` set to `false`):

```xml
<LLMTokenQuota name="LTQ-Count-Only" type="rollingwindow">
  <SharedName>common-counter</SharedName>
  <CountOnly>true</CountOnly>
  <Allow count="15000"/>
  <Interval>30</Interval>
  <TimeUnit>minute</TimeUnit>
  <Distributed>true</Distributed>
  <LLMTokenUsageSource>
    {jsonPath('$.usageMetadata.candidatesTokenCount',response.event.current.data,false)}
  </LLMTokenUsageSource>
  <LLMModelSource>{jsonPath('$.modelVersion',response.event.current.data,false)}</LLMModelSource>
</LLMTokenQuota>
```

Attach it in the event flow:

```xml
<EventFlow content-type="text/event-stream">
    <Response>
      <Step>
        <Name>LTQ-Count-Only</Name>
      </Step>
    </Response>
  </EventFlow>
```

### Fault rule

Adapted (not in the official docs): the outer condition names `LTQ-TokenQuota-1`, the LLMTokenQuota policy in the first sample on this page, instead of `LLMTokenQuota-1`.

```xml
<FaultRules>
    <FaultRule name="LLMTokenQuota Errors">
        <Step>
            <Name>JavaScript-1</Name>
            <Condition>(fault.name Matches "LLMTokenQuotaViolation") </Condition>
        </Step>
        <Condition>ratelimit.LTQ-TokenQuota-1.failed=true</Condition>
    </FaultRule>
</FaultRules>
```

## Options / Props

### `<LLMTokenQuota>` attributes

| Attribute | Description | Default | Presence |
|---|---|---|---|
| `type` | Quota policy type: `calendar`, `rollingwindow` or `flexi`. If not set, the counter begins at the beginning of the minute/hour/day/week/month. | N/A | Optional |
| `name` | Internal policy name (letters, numbers, spaces, hyphens, underscores, periods; at most 255 characters). | N/A | Required |
| `continueOnError` | `false` returns an error when the policy fails; `true` continues flow execution. | false | Optional |
| `enabled` | `true` enforces the policy; `false` turns it off. | true | Optional |
| `async` | This attribute is deprecated. | false | Deprecated |

### Child elements

| Element | Required | Type | Default | Description |
|---|---|---|---|---|
| `<DisplayName>` | Optional | String | `name` attribute | Label in the proxy editor. |
| `<Allow>` | Optional | Integer or complex | N/A | Token allowance per interval. Attributes: `count` (default 2000) and `countRef` (flow variable; takes precedence, `count` is used when it does not resolve). May contain `<Class>`. |
| `<Class>` | Optional | Complex | N/A | Child of `<Allow>`. `ref` (required) names the flow variable whose value selects a child `<Allow class="..." count="...">` (both attributes required); one counter per class. An invalid value returns a quota violation error. Cannot be combined with `<Identifier>`. |
| `<IgnoreUnresolvedVariables>` | Optional | Boolean | false | `true` ignores unresolved `ref` variables (the element's value is used if present, else the default or an empty string); `false` returns an error. |
| `<Interval>` | Required | Integer | N/A | Number of time units; attribute `ref` (flow variable, takes precedence; the value is used if it does not resolve). |
| `<TimeUnit>` | Required | String | N/A | `minute`, `hour`, `day`, `week`, `month` or `year`; attribute `ref`. |
| `<StartTime>` | Optional (required for `calendar`) | ISO 8601 string | First day of the current month if omitted | Start of counting for `calendar` quotas (GMT). Example `2025-7-16 12:00:00`. |
| `<Distributed>` | Optional | Boolean | false | `true` keeps a central counter synchronized across nodes (zones / regions). `false` can exceed the quota because per-node counts are not shared. |
| `<Synchronous>` | Optional | Boolean | false | `true` updates the distributed counter on each request (possible lower throughput; may fail some transactions). `false` updates asynchronously (default interval 10 seconds). |
| `<AsynchronousConfiguration>` | Optional | Complex | N/A | Ignored when `<Synchronous>` is `true`. Children `<SyncIntervalInSeconds>`, `<SyncMessageCount>`. |
| `<SyncIntervalInSeconds>` | Optional | Integer | 10 seconds | Must be >= 10 seconds (see Limits). |
| `<SyncMessageCount>` | Optional | Integer | N/A | Synchronize after this many requests, or every 10 seconds, whichever comes first. |
| `<LLMTokenUsageSource>` | Optional | String (message template) | `{jsonPath('$.usageMetadata.candidatesTokenCount',response.content,true)}` | Resolves to one token count. Outside an event flow, failure throws a runtime error. In SSE use `response.event.current.data` with `want-array` `false`. |
| `<LLMModelSource>` | Optional | String (message template) | `{jsonPath('$.model',request.content,true)}` | Model name. If omitted and the request has no `model` field, the model is resolved from the LLM operation configured in the API product. |
| `<Identifier>` | Optional | String | N/A | Attribute `ref`: flow variable (for example `client_id`) that selects the counter. Without it, one counter per policy. |
| `<UseQuotaConfigInAPIProduct>` | Optional | Complex | N/A | Attribute `stepName` (required): name of a VerifyAPIKey policy or of an OAuthV2 policy with the `VerifyAccessToken` operation in the flow. Apigee then ignores the policy's `<Allow>`, `<Interval>`, `<TimeUnit>`. |
| `<DefaultConfig>` | Optional | Complex | N/A | Child of `<UseQuotaConfigInAPIProduct>`; `<Allow>`, `<Interval>`, `<TimeUnit>` are all required. API product settings take precedence over policy settings. |
| `<SharedName>` | Optional | String | N/A | Policies with the same value in a proxy share one counter. |
| `<CountOnly>` | Optional | Boolean | false | Counts tokens in the response flow without sending an error on exceedance; needs `<SharedName>`; not with `<EnforceOnly>`. |
| `<EnforceOnly>` | Optional | Boolean | false | Enforces in the request flow without incrementing; needs `<SharedName>`; not with `<CountOnly>`. |

### Reset behavior by type

| Time Unit | `default` (or null) | `calendar` | `flexi` |
|---|---|---|---|
| minute | Start of next minute | One minute after `<StartTime>` | One minute after first request |
| hour | Top of next hour | One hour after `<StartTime>` | One hour after first request |
| day | Midnight GMT of the current day | 24 hours after `<StartTime>` | 24 hours after first request |
| week | Midnight GMT Sunday at the end of the week | One week after `<StartTime>` | One week after first request |
| month | Midnight GMT of the last day of the month | One month (28 days) after `<StartTime>` | One month (28 days) after first request |

`rollingwindow` has no reset: the counter is recalculated on each request over the lookback window set by `<Interval>` and `<TimeUnit>`.

### Flow variables

| Variable | Type | Permissions | Description |
|---|---|---|---|
| `ratelimit.{policy_name}.allowed.count` | Long | Read-Only | Allowed quota count. |
| `ratelimit.{policy_name}.used.count` | Long | Read-Only | Quota used within the interval. |
| `ratelimit.{policy_name}.available.count` | Long | Read-Only | Available quota count. |
| `ratelimit.{policy_name}.exceed.count` | Long | Read-Only | Returns 1 after the quota is exceeded. |
| `ratelimit.{policy_name}.total.exceed.count` | Long | Read-Only | Returns 1 after the quota is exceeded. |
| `ratelimit.{policy_name}.expiry.time` | Long | Read-Only | UTC time (milliseconds) when the interval expires; not valid for `rollingwindow`. |
| `ratelimit.{policy_name}.identifier` | String | Read-Only | The client identifier reference attached to the policy. |
| `ratelimit.{policy_name}.class` | String | Read-Only | Class associated with the client identifier. |
| `ratelimit.{policy_name}.class.allowed.count` | Long | Read-Only | Allowed count defined in the class. |
| `ratelimit.{policy_name}.class.used.count` | Long | Read-Only | Used quota within a class. |
| `ratelimit.{policy_name}.class.available.count` | Long | Read-Only | Available quota in the class. |
| `ratelimit.{policy_name}.class.exceed.count` | Long | Read-Only | Tokens over the limit in the class in the current interval. |
| `ratelimit.{policy_name}.class.total.exceed.count` | Long | Read-Only | Tokens over the limit in the class across all intervals (sum of `class.exceed.count`). |
| `ratelimit.{policy_name}.failed` | Boolean | Read-Only | Whether the policy failed. |
| `llmtokenquota.{policy_name}.model` | String | Read-Only | Model extracted. |

### Runtime errors

| Fault code | HTTP status | Cause |
|---|---|---|
| `policies.llmtokenquota.FailedToResolveModelName` | `400` | The model name could not be resolved. |
| `policies.llmtokenquota.FailedToResolveTokenUsageCount` | `500` | The token usage count could not be resolved. |
| `policies.llmtokenquota.MessageTemplateExtractionFailed` | `400` | The message template extraction failed. |
| `policies.llmtokenquota.LLMTokenQuotaViolation` | `429` | The LLM token quota limit was exceeded. |
| `policies.ratelimit.FailedToResolveQuotaIntervalReference` | `500` | `<Interval>` is not defined (mandatory). |
| `policies.ratelimit.FailedToResolveQuotaIntervalTimeUnitReference` | `500` | `<TimeUnit>` is not defined (mandatory). |

### Deployment errors

| Error name | Cause |
|---|---|
| `policies.llmtokenquota.MessageWeightNotSupported` | Error when the 'MessageWeight' element is used, as it is not supported. |
| `policies.llmtokenquota.InvalidConfiguration` | Exactly one of `<CountOnly>` or `<EnforceOnly>` must be set to true. |
| `InvalidQuotaInterval` | `<Interval>` is not an integer (for example 0.1). |
| `InvalidQuotaTimeUnit` | Unsupported `<TimeUnit>`; supported are `minute`, `hour`, `day`, `week`, and `month`. |
| `InvalidQuotaType` | Invalid `type`; supported are `default`, `calendar`, `flexi`, and `rollingwindow`. |
| `InvalidStartTime` | `<StartTime>` not in `yyyy-MM-dd HH:mm:ss` (for example `7-16-2017 12:00:00`). |
| `StartTimeNotSupported` | `<StartTime>` specified for a quota type other than `calendar`. |
| `InvalidSynchronizeIntervalForAsyncConfiguration` | `<SyncIntervalInSeconds>` value less than zero. |
| `InvalidAsynchronizeConfigurationForSynchronousQuota` | Source wording: the value of `<AsynchronousConfiguration>` set to `true` in a policy that also defines `<AsynchronousConfiguration>`. |

### Fault variables

| Variables | Where | Example |
|---|---|---|
| `fault.name="fault_name"` | `fault_name` is the last part of the fault code. | `fault.name Matches "LLMTokenQuotaViolation"` |
| `ratelimit.policy_name.failed` | `policy_name` is the name of the policy that threw the fault. | `ratelimit.QT-LLMTokenQuotaPolicy.failed = true` |

## Notes

- Corrected from the official docs: the `stepName` text says "a `ValidateToken` policy operation of the OAuthv2 policy". The OAuthV2 policy reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/oauthv2-policy, retrieved 2026-11-30) describes `ValidateToken` as reinstating ("approving") a previously revoked access token, and an access token is verified with the `VerifyAccessToken` operation; this page's own API product steps say "Apply the `VerifyAPIKey` or `VerifyAccessToken` policy". The `<UseQuotaConfigInAPIProduct>` row therefore names an OAuthV2 policy with the `VerifyAccessToken` operation.
- Applies to Apigee and Apigee hybrid (1.16.1 and later); Apigee Edge is documented separately.
- Differs from the standard `<Quota>` policy: token usage and model come from sources, not `<MessageWeight>`; exactly one of `<CountOnly>` / `<EnforceOnly>` must be `true`. The PromptTokenLimit policy limits token rate to prevent spikes; use it for second-level limits instead of `second` here (`second` works only with `<Distributed>` `false`).
- With API products: apply `VerifyAPIKey` or `VerifyAccessToken` plus an enforcement policy in the request flow and a counting policy in the response flow; the model is matched to the API product's LLM operation set. Quota counters are per operation by default; the `/apiproducts` API attribute `quotaCounterScope` set to `PROXY` shares one counter per proxy for operations without their own quota. Without API products, one counter per policy `name`, scoped to the containing proxy.
- In SSE, tokens are counted only when the event carries token usage metadata; other events are NO-OP; a response without tokens skips counting (visible in debug sessions).
- Times are UTC (ISO 8601). Using one policy in several places of a flow is an anti-pattern (counter runs out faster).
- Source inconsistency: the `<LLMTokenUsageSource>` text says the failure throws `policies.ratelimit.FailedToResolveTokenUsageCount`, while the runtime error table lists `policies.llmtokenquota.FailedToResolveTokenUsageCount`.
- Source inconsistency: `<TimeUnit>` lists `year`, but the `InvalidQuotaTimeUnit` row lists only `minute`, `hour`, `day`, `week`, `month`.
- Source inconsistency: `<SyncIntervalInSeconds>` must be >= 10 seconds, while the deployment error is raised for values less than zero.
- `<Distributed>` `false` can exceed the quota; set `<Distributed>` and `<Synchronous>` to `true` to keep counters synchronized on every request.
- Omitted code blocks to keep the page short: the `type` illustration, `calendar` start-time, `<Identifier>` and `<Class>` samples, the AssignMessage sample that returns quota variables as headers, the ProxyEndpoint sample for shared counters, the samples with API product variables, the Distributed / Synchronous / AsynchronousConfiguration snippets and the example error response (errorcode `policies.llmtokenquota.LLMTokenQuotaViolation`, `faultstring` "Rate limit LLM Token quota violation. Quota limit exceeded." followed by the identifier).
- Source inconsistency: the source says "one of the `<CountOnly>` or `<EnforceOnly>` elements must be specified and set to `true`", but its basic samples (the 10,000 tokens per hour and dynamic API product quotas above) set neither element. The samples are kept as the source writes them, and the text above them points to the shared counter pair for a deployable configuration.
- The full element syntax block is a list of elements, not a valid configuration as written; the source introduces it with "Note that some element combinations are mutually exclusive or not required. See the samples for specific usage." Compared with the element table on this page, the block has `<Class ref=...>` alongside `<Identifier>` (`<Class>` "Cannot be combined with `<Identifier>`"), `<EnforceOnly>true</EnforceOnly>` with an empty `<SharedName/>` (`<EnforceOnly>` "needs `<SharedName>`") and with an `<LLMTokenUsageSource>` that reads `response.content` although an `<EnforceOnly>` policy is placed in the request flow (token usage is read by the `<CountOnly>` policy in the response flow; see "Shared counter: enforce on request, count on response"), `<UseQuotaConfigInAPIProduct>` without the required `stepName` attribute, and `<StartTime>2025-7-16 12:00:00</StartTime>`, which does not match the `yyyy-MM-dd HH:mm:ss` format of the `InvalidStartTime` row. The block is kept verbatim.
- Counting / `429` note: requests over LLMTokenQuota or PromptTokenLimit thresholds return HTTP `429 Too Many Requests`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/llm-token-quota-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the fault rule's outer condition `ratelimit.LLMTokenQuota-1.failed=true` names no policy on this page; it now uses `ratelimit.LTQ-TokenQuota-1.failed=true` for the first sample's policy. Replace it with the name of the LLMTokenQuota policy you handle; the step's fault name `LLMTokenQuotaViolation` is in the runtime errors table. The fault variables table keeps the source's example name `QT-LLMTokenQuotaPolicy`.

## Related

- [sanitize-llm-response-policy.md](./sanitize-llm-response-policy.md)
- [sanitize-user-prompt-policy.md](./sanitize-user-prompt-policy.md)
