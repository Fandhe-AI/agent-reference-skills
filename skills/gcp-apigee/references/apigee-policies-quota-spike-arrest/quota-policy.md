---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/quota-policy
---

# Quota policy

The Quota policy keeps counters of the requests an API proxy receives and rejects calls once the allotted count is reached for the interval (minute, hour, day, week, or month) or until the counter is reset with the ResetQuota policy. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). Quota is an *Extensible policy*: using it might have cost or utilization implications depending on your Apigee license, and it can be used only in intermediate and comprehensive environment types.

Quotas defined in a Quota policy apply to individual API proxies and are not distributed among API proxies; an API product quota with `quotaCounterScope` set to `PRODUCT` is the exception, where the product-level limits act as one global counter for all operations (see Notes). Quota counters are scoped to the API proxy that contains the policy; Quota policies with the same name in different proxies keep separate counters. Use SpikeArrest, not Quota, to shield against traffic spikes.

## Signature / Usage

### Quota type and when the quota resets

`type` is set on `<Quota>`: `calendar` (explicit `<StartTime>`), `rollingwindow` (lookback window sized by `<Interval>` and `<TimeUnit>`; the counter never resets but is recalculated on each request), `flexi` (counter starts at the first request).

```xml
<Quota name="QuotaPolicy" type="calendar">
  <StartTime>2021-02-18 10:30:00</StartTime>
  <Interval>5</Interval>
  <TimeUnit>hour</TimeUnit>
  <Allow count="99"/>
</Quota>
```

### Basic quota (10,000 calls per hour)

```xml
<Quota name="MyQuota">
  <Interval>1</Interval>
  <TimeUnit>hour</TimeUnit>
  <Allow count="10000"/>
</Quota>
```

### Separate counters with Identifier

The source takes the identifier from the request header `clientId`, so a client gets a fresh counter by sending another value. The example below uses the app's consumer key, set by a VerifyAPIKey policy named `verify-api-key` that runs before this policy.

Adapted (not in the official docs): `<Identifier ref="request.header.clientId"/>` replaced with `<Identifier ref="verifyapikey.verify-api-key.client_id"/>`.

```xml
<Quota name="QuotaPolicy" type="calendar">
  <Identifier ref="verifyapikey.verify-api-key.client_id"/>
  <StartTime>2021-02-18 10:00:00</StartTime>
  <Interval>5</Interval>
  <TimeUnit>hour</TimeUnit>
  <Allow count="99"/>
</Quota>
```

### Class-based limits

The source takes the class from the request header `developer_segment`, so a client could ask for the `platinum` limit. The example below reads it from the custom developer attribute `segment`, set by a VerifyAPIKey policy named `verify-api-key` that runs before this policy.

Adapted (not in the official docs): `<Class ref="request.header.developer_segment">` replaced with `<Class ref="verifyapikey.verify-api-key.developer.segment">`.

```xml
<Quota name="QuotaPolicy">
  <Interval>1</Interval>
  <TimeUnit>day</TimeUnit>
  <Allow>
    <Class ref="verifyapikey.verify-api-key.developer.segment">
      <Allow class="platinum" count="10000"/>
      <Allow class="silver" count="1000" />
    </Class>
  </Allow>
</Quota>
```

### Dynamic quotas (settings from the API product)

```xml
<Quota name="CheckQuota">
  <Interval ref="verifyapikey.verify-api-key.apiproduct.developer.quota.interval">1</Interval>
  <TimeUnit ref="verifyapikey.verify-api-key.apiproduct.developer.quota.timeunit">hour</TimeUnit>
  <Allow count="200" countRef="verifyapikey.verify-api-key.apiproduct.developer.quota.limit"/>
</Quota>
```

Custom attributes on the developer:

```xml
<Quota name="DeveloperQuota">
  <Identifier ref="verifyapikey.verify-api-key.client_id"/>
  <Interval ref="verifyapikey.verify-api-key.developer.timeInterval"/>
  <TimeUnit ref="verifyapikey.verify-api-key.developer.timeUnit"/>
  <Allow countRef="verifyapikey.verify-api-key.developer.limit"/>
</Quota>
```

### Use the API product's quota configuration

```xml
<UseQuotaConfigInAPIProduct stepName="POLICY_NAME">
  <DefaultConfig>
    <Allow>allow_count</Allow>
    <Interval>interval</Interval>
    <TimeUnit>[minute|hour|day|week|month]</TimeUnit>
  </DefaultConfig>
</UseQuotaConfigInAPIProduct>
```

```xml
<DefaultConfig>
  <Allow>10000</Allow>
  <Interval>1</Interval>
  <TimeUnit>week</TimeUnit>
</DefaultConfig>
```

### Shared counters (enforce on request, count on response)

Attach a Quota with `<EnforceOnly>` to the request flow, an ExtractVariables policy to the response flow, and a second Quota with `<CountOnly>` and `<MessageWeight>` to the response flow. Both use the same `<SharedName>`. The ExtractVariables policy reads the token count from the LLM response, so the request must be forwarded to a target endpoint (here `default`, pointing at the LLM).

Adapted (not in the official docs): the second, empty `<Response/>` in `<PreFlow>` is removed; `<RouteRule name="noroute"/>` replaced with a route rule to the target endpoint `default`.

```xml
<ProxyEndpoint name="default">
  <PreFlow name="PreFlow">
    <Request>
      <Step>
        <Name>Quota-Enforce-Only</Name>
      </Step>
    </Request>
    <Response>
      <Step>
        <Name>EV-Token-Count</Name>
      </Step>
      <Step>
        <Name>Quota-Count-Only</Name>
      </Step>
    </Response>
  </PreFlow>
  <Flows/>
  <PostFlow name="PostFlow">
    <Request/>
    <Response/>
  </PostFlow>
  <HTTPProxyConnection>
    <BasePath>/quota-shared-name</BasePath>
  </HTTPProxyConnection>
  <RouteRule name="default">
    <TargetEndpoint>default</TargetEndpoint>
  </RouteRule>
</ProxyEndpoint>
```

```xml
<Quota name="Quota-Enforce-Only" type="rollingwindow">
  <SharedName>common-counter</SharedName>
  <EnforceOnly>true</EnforceOnly>
  <Allow count="15000"/>
  <Interval>30</Interval>
  <TimeUnit>minute</TimeUnit>
  <Distributed>true</Distributed>
</Quota>
```

```xml
<ExtractVariables name='EV-Token-Count'>
  <Source>response</Source>
  <VariablePrefix>extracted</VariablePrefix>
  <JSONPayload>
    <Variable name='tokenCount'>
      <JSONPath>$[1].usageMetadata.totalTokenCount</JSONPath>
    </Variable>
  </JSONPayload>
</ExtractVariables>
```

```xml
<Quota name="Quota-Count-Only" type="rollingwindow">
  <SharedName>common-counter</SharedName>  <!-- Same name as the first Quota policy -->
  <CountOnly>true</CountOnly>
  <Allow count="15000"/>
  <Interval>30</Interval>
  <TimeUnit>minute</TimeUnit>
  <Distributed>true</Distributed>
  <MessageWeight ref="extracted.tokenCount"/>
</Quota>
```

### Distributed and synchronous counters

```xml
<Distributed>true</Distributed>
<Synchronous>true</Synchronous>
```

```xml
<AsynchronousConfiguration>
   <SyncIntervalInSeconds>20</SyncIntervalInSeconds>
   <SyncMessageCount>5</SyncMessageCount>
</AsynchronousConfiguration>
```

### Return quota flow variables as response headers

```xml
<AssignMessage continueOnError="false" enabled="true" name="ReturnQuotaVars">
  <AssignTo createNew="false" type="response"/>
  <Set>
    <Headers>
      <Header name="QuotaLimit">{ratelimit.QuotaPolicy.allowed.count}</Header>
      <Header name="QuotaUsed">{ratelimit.QuotaPolicy.used.count}</Header>
      <Header name="QuotaResetUTC">{ratelimit.QuotaPolicy.expiry.time}</Header>
    </Headers>
  </Set>
  <IgnoreUnresolvedVariables>false</IgnoreUnresolvedVariables>
</AssignMessage>
```

### Error response and fault rule

```json
{
   "fault":{
      "detail":{
         "errorcode":"policies.ratelimit.QuotaViolation"
      },
      "faultstring":"Rate limit quota violation. Quota limit  exceeded. Identifier : _default"
   }
}
```

Adapted (not in the official docs): the outer condition names `QuotaPolicy`, the Quota policy in the first sample on this page, instead of `Quota-1`.

```xml
<FaultRules>
    <FaultRule name="Quota Errors">
        <Step>
            <Name>JavaScript-1</Name>
            <Condition>(fault.name Matches "QuotaViolation") </Condition>
        </Step>
        <Condition>ratelimit.QuotaPolicy.failed=true</Condition>
    </FaultRule>
</FaultRules>
```

## Options / Props

### Reset time by time unit and type

| Time Unit | `default` (or null) | `calendar` | `flexi` |
|---|---|---|---|
| minute | Start of next minute | One minute after `<StartTime>` | One minute after first request |
| hour | Top of next hour | One hour after `<StartTime>` | One hour after first request |
| day | Midnight GMT of the current day | 24 hours after `<StartTime>` | 24 hours after first request |
| week | Midnight GMT Sunday at the end of the week | One week after `<StartTime>` | One week after first request |
| month | Midnight GMT of the last day of the month | One month (28 days) after `<StartTime>` | One month (28 days) after first request |

### `<Quota>` attributes

| Attribute | Description | Default | Presence |
|---|---|---|---|
| `type` | `calendar`, `rollingwindow`, or `flexi`. If not set, the counter begins at the beginning of the minute/hour/day/week/month. | N/A | Optional |
| `name` | Internal policy name: letters, numbers, spaces, hyphens, underscores, periods; at most 255 characters. | N/A | Required |
| `continueOnError` | `false` returns an error when the policy fails; `true` continues the flow. | false | Optional |
| `enabled` | `true` enforces the policy; `false` turns it off. | true | Optional |
| `async` | This attribute is deprecated. | false | Deprecated |

### Child elements of `<Quota>`

| Element | Default | Required | Type | Description |
|---|---|---|---|---|
| `<DisplayName>` | `name` attribute | Optional | String | Label in the management UI proxy editor. |
| `<Allow>` | n/a | Optional | Integer or complex | Count limit; may contain `<Class>`. Attributes: `count` (default 2000), `countRef` (flow variable, takes precedence; if it does not resolve, `count` is used). |
| `<Class>` (child of `<Allow>`) | n/a | Optional | Complex | `ref` (Required): flow variable whose value is matched to the `class` attribute of child `<Allow>` elements; one counter per child. Cannot be used together with `<Identifier>`. |
| `<Allow>` (child of `<Class>`) | n/a | Optional | Complex | Attributes `class` (counter name, Required) and `count` (limit, Required). |
| `<Interval>` | n/a | Required | Integer | Number of time units; attribute `ref` (flow variable, takes precedence; if unresolved the value is used). |
| `<TimeUnit>` | n/a | Required | String | `minute`, `hour`, `day`, `week`, `month`, or `year`; attribute `ref`. `second` is supported only when `<Distributed>` is `false`. |
| `<StartTime>` | n/a | Optional (Required when `type` is `calendar`) | ISO 8601 string | When the counter begins counting; GMT. Use it only with `type="calendar"` (other types fail deployment with `StartTimeNotSupported`). The source marks it required for `calendar`, and also says that if it is omitted the quota period starts on the first day of the current month by default (see Notes). |
| `<Distributed>` | false | Optional | Boolean | `true` keeps a central counter synchronized across nodes (across availability zones and regions). |
| `<Synchronous>` | false | Optional | Boolean | `true` updates the distributed counter at the time the quota is checked. May reduce throughput and could cause some transactions to fail. |
| `<AsynchronousConfiguration>` | n/a | Optional | Complex | Ignored when `<Synchronous>` is `true`. Children `<SyncIntervalInSeconds>` and `<SyncMessageCount>`. |
| `<SyncIntervalInSeconds>` | 10 seconds | Optional | Integer | Must be >= 10 seconds. |
| `<SyncMessageCount>` | n/a | Optional | Integer | Synchronize every M requests or every 10 seconds, whichever comes first. |
| `<Identifier>` | n/a | Optional | String | Attribute `ref` (flow variable, for example `client_id`); one counter per value. Without it all calls use a single counter. |
| `<MessageWeight>` | n/a | Optional | Integer | Flow variable (attribute `ref`) giving each message's weight; 0 does not affect the counter. |
| `<UseQuotaConfigInAPIProduct>` | n/a | Optional | Complex | Attribute `stepName` (Required): name of a VerifyAPIKey policy or of an OAuthV2 policy with the `VerifyAccessToken` operation in the flow. Apigee then ignores `<Allow>`, `<Interval>`, `<TimeUnit>` in `<Quota>`. |
| `<DefaultConfig>` | n/a | Optional | Complex | Child of `<UseQuotaConfigInAPIProduct>`; when defined, `<Allow>`, `<Interval>`, `<TimeUnit>` are all required. |
| `<SharedName>` | n/a | Optional | String | Policies in a proxy with the same value share one counter. |
| `<CountOnly>` | false | Optional | Boolean | Increments the counter without an error when the limit is exceeded; requires `<SharedName>`, must not be used with `<EnforceOnly>`. Place in the ProxyEndpoint response flow. |
| `<EnforceOnly>` | false | Optional | Boolean | Enforces without incrementing; requires `<SharedName>`, must not be used with `<CountOnly>`. Place in the request flow. |

### Flow variables

| Variable | Type | Permission | Description |
|---|---|---|---|
| `ratelimit.{policy_name}.allowed.count` | Long | Read-Only | Allowed quota count. |
| `ratelimit.{policy_name}.used.count` | Long | Read-Only | Current quota used within a quota interval. |
| `ratelimit.{policy_name}.available.count` | Long | Read-Only | Available quota count in the quota interval. |
| `ratelimit.{policy_name}.exceed.count` | Long | Read-Only | Returns 1 after the quota is exceeded. |
| `ratelimit.{policy_name}.total.exceed.count` | Long | Read-Only | Returns 1 after the quota is exceeded. |
| `ratelimit.{policy_name}.expiry.time` | Long | Read-Only | UTC time in milliseconds when the quota expires and the new interval starts; not valid for `rollingwindow`. |
| `ratelimit.{policy_name}.identifier` | String | Read-Only | The (client) identifier reference attached to the policy. |
| `ratelimit.{policy_name}.class` | String | Read-Only | Class associated with the client identifier. |
| `ratelimit.{policy_name}.class.allowed.count` | Long | Read-Only | Allowed quota count defined in the class. |
| `ratelimit.{policy_name}.class.used.count` | Long | Read-Only | Used quota within a class. |
| `ratelimit.{policy_name}.class.available.count` | Long | Read-Only | Available quota count in the class. |
| `ratelimit.{policy_name}.class.exceed.count` | Long | Read-Only | Requests exceeding the limit in the class in the current quota interval. |
| `ratelimit.{policy_name}.class.total.exceed.count` | Long | Read-Only | Sum of `class.exceed.count` across all quota intervals. |
| `ratelimit.{policy_name}.failed` | Boolean | Read-Only | Whether the policy failed. |

### Runtime errors

| Fault code | HTTP status | Cause |
|---|---|---|
| `policies.ratelimit.FailedToResolveQuotaIntervalReference` | `500` | `<Interval>` is not defined (mandatory). |
| `policies.ratelimit.FailedToResolveQuotaIntervalTimeUnitReference` | `500` | `<TimeUnit>` is not defined (mandatory). |
| `policies.ratelimit.InvalidMessageWeight` | `500` | `<MessageWeight>` flow variable value is invalid (non-integer). |
| `policies.ratelimit.QuotaViolation` | `500` | The quota limit was exceeded. |

### Deployment errors

| Error name | Cause |
|---|---|
| `InvalidQuotaInterval` | `<Interval>` is not an integer (for example 0.1). |
| `InvalidQuotaTimeUnit` | Unsupported `<TimeUnit>`; supported: `minute`, `hour`, `day`, `week`, `month`. |
| `InvalidQuotaType` | Invalid `type`; supported: `default`, `calendar`, `flexi`, `rollingwindow`. |
| `InvalidStartTime` | `<StartTime>` not in `yyyy-MM-dd HH:mm:ss` (ISO 8601), for example `7-16-2017 12:00:00`. |
| `StartTimeNotSupported` | `<StartTime>` used with a quota type other than `calendar`. |
| `InvalidSynchronizeIntervalForAsyncConfiguration` | `<SyncIntervalInSeconds>` is less than zero. |
| `InvalidAsynchronizeConfigurationForSynchronousQuota` | Synchronous quota that also defines `<AsynchronousConfiguration>`. |

### Fault variables

| Variable | Description |
|---|---|
| `fault.name="fault_name"` | Last part of the fault code, for example `fault.name Matches "QuotaViolation"`. |
| `ratelimit.policy_name.failed` | Set for the policy that threw the fault, for example `ratelimit.QT-QuotaPolicy.failed = true`. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/quota-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Applies to Apigee and Apigee hybrid. Extensible policy: cost / utilization implications depend on the license.
- All Quota times are UTC (ISO 8601). `second` is supported as a time unit only for non-distributed counters; the source recommends SpikeArrest for second-level limits.
- Without an API product, one counter per policy `name` is shared by every flow that uses the policy; reusing one Quota policy in several places is an anti-pattern because quota runs out faster than expected.
- With API products, Apigee keeps a separate counter per operation: an operation quota overrides the product-level quota, which overrides the policy settings. Set `quotaCounterScope` to `PRODUCT` or `PROXY` on the API product (via the Apigee API `organizations.apiproducts`); with `PROXY`, operations without their own quota share one counter per proxy. A VerifyAPIKey or OAuthv2 `VerifyAccessToken` policy must run before the Quota policy so the API product is known.
- If both a value and a reference are set (`ref`, `countRef`), the reference takes priority; if it does not resolve, the value is used.
- `developer.id` / `developer.app.id` used as `<Identifier>` may change during a rare future maintenance period, so the quota would not be strictly enforced in that window.
- Synchronous counters: set `<Distributed>` and `<Synchronous>` to `true` to guarantee counters are synchronized and updated on every request. With `<Distributed>false` the count of each node is not shared and the quota may be exceeded. Evaluation organizations typically have two Message Processors.
- Asynchronous sync: neither child present means sync every 10 seconds; only `<SyncMessageCount>` means every M messages or 10 seconds; both means whichever comes first.
- Limits: the sync interval must be >= 10 seconds (see https://docs.cloud.google.com/apigee/docs/api-platform/reference/limits#quota).
- Source inconsistency: the runtime errors table lists HTTP status `500` for `QuotaViolation`, while the source also states that exceeding a Quota or SpikeArrest limit returns `429 Too Many Requests`.
- Source inconsistency: the `<TimeUnit>` element lists `year` among valid values, while the `InvalidQuotaTimeUnit` deployment error lists only `minute`, `hour`, `day`, `week`, `month`.
- Left out: the source's element-reference block contains stray closing tags (`</SharedName>`, `</CountOnly>`, `</EnforceOnly>`) and is not well-formed XML, so it is omitted; the same elements are shown in the samples above. A second `<Class>` / `<Allow>` illustration without `class` attributes is also omitted. The source also shows tutorial links and a figure about `quotaCounterScope`.
- The `<StartTime>` samples in the source use `2021-7-16 12:00:00`, while the deployment-error text names the format `yyyy-MM-dd HH:mm:ss`; the sample was not copied.
- Distance: API products and developer apps are covered in other categories of `gcp-apigee`; LLM token quotas use the LLMTokenQuota policy.
- Corrected from the official docs: the `stepName` text names "a `ValidateToken` policy operation of the OAuthv2 policy" (the OAuthV2 reference, https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/oauthv2-policy retrieved 2026-11-30, describes `ValidateToken` as "Reinstates or "approves" an access token that was previously revoked."), while the source's API product setup steps require "an OAuthv2 policy with a VerifyAccessToken operation in the request flow". The `stepName` row names an OAuthV2 policy with the `VerifyAccessToken` operation.
- Corrected from the official docs: the shared-counter ProxyEndpoint sample in the source has a second, empty `<Response/>` in `<PreFlow>` after the `<Response>` block that attaches `EV-Token-Count` and `Quota-Count-Only`; a flow has one request and one response section, so the empty duplicate is removed.
- Corrected from the official docs: the shared-counter sample uses `<RouteRule name="noroute"/>`, which names no target and is a null route, where "the request message does not need to be forwarded to a `TargetEndpoint`" (https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/understanding-routes, retrieved 2026-11-30). The same section says to "extract the `totalTokenCount` value from the response received from the LLM target" (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/quota-policy), which needs a forwarded request, so the sample routes to the target endpoint `default`.
- Corrected from the official docs: the fault rule's outer condition `ratelimit.Quota-1.failed=true` names no policy on this page; it now uses `ratelimit.QuotaPolicy.failed=true` for the first sample's policy. Replace it with the name of the Quota policy you handle; the step's fault name `QuotaViolation` is in the runtime errors table. The fault variables table keeps the source's example name `QT-QuotaPolicy`.
- Corrected from the official docs: the Identifier sample uses `<Identifier ref="request.header.clientId"/>` and the class sample `<Class ref="request.header.developer_segment">`. Request headers are set by the client, which could then pick a new counter or the `platinum` class. The samples use `verifyapikey.verify-api-key.client_id` (the form the source uses in its Quota examples) and the custom developer attribute `verifyapikey.verify-api-key.developer.segment` (the VerifyAPIKey reference, https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/verify-api-key-policy, retrieved 2026-11-30, lists `developer.{custom_attrib_name}`). `developer.id` is not used: the VerifyAPIKey reference says not to use it for a Quota identifier because it is not guaranteed to stay the same.
- Corrected from the official docs: the source says "Quotas apply to individual API proxies and are not distributed among API proxies" (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/quota-policy). The Apigee API Discovery document describes `quotaCounterScope` `PRODUCT` on `GoogleCloudApigeeV1ApiProduct` as "the limits set at product level will be used as a global counter for quota evaluation by all the operations"; the sentence is qualified for that case.
- Source inconsistency: for `<StartTime>` the source says "Optional (Required when `type` is set to `calendar`)" and also "If you omit the `<StartTime>` element ..., the quota period will start on the first day of the current month, by default." (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/quota-policy); its deployment errors include `StartTimeNotSupported` for types other than `calendar`. The `<StartTime>` row states both.

## Related

- [reset-quota-policy.md](./reset-quota-policy.md)
- [spike-arrest-policy.md](./spike-arrest-policy.md)
- [comparing-quota-and-spike-arrest-policies.md](./comparing-quota-and-spike-arrest-policies.md)
- [reference-overview-policy.md](./reference-overview-policy.md)
