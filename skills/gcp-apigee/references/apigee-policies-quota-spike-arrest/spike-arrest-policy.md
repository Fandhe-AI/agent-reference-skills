---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/spike-arrest-policy
---

# SpikeArrest policy

The SpikeArrest policy protects against traffic surges by throttling, with the `<Rate>` element, the number of requests processed by an API proxy and sent to a backend. It is a *Standard policy* and can be deployed to any environment type. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately).

Use Quota to enforce business contracts or SLAs with developers and partners; use SpikeArrest to protect against sudden spikes in API traffic.

## Signature / Usage

### Syntax

```xml
<SpikeArrest
  continueOnError="[false|true]"
  enabled="[true|false]"
  name="policy_name"
>
  <DisplayName>display_name</DisplayName>
  <Properties/>
  <Identifier ref="flow_variable"/>
  <MessageWeight ref="flow_variable"/>
  <Rate ref="flow_variable">rate[pm|ps]</Rate>
  <UseEffectiveCount>[false|true]</UseEffectiveCount>
</SpikeArrest>
```

### Default policy added in the UI

The UI adds the policy with `<UseEffectiveCount>false</UseEffectiveCount>`; for Apigee and for Apigee hybrid organizations running production workloads, set it to `true`. The UI default keys the limit on a request header and takes the weight from another request header; a client sets both, so it can change the identifier or send a weight of `0` to avoid the limit. The example below instead groups requests by the app's consumer key, which a VerifyAPIKey policy named `verify-api-key` (run before this policy) sets in `verifyapikey.verify-api-key.client_id`, and leaves out `<MessageWeight>` (each request counts as 1).

Adapted (not in the official docs): `<UseEffectiveCount>` changed from `false` to `true`; `<Identifier ref="request.header.some-header-name"/>` replaced with `<Identifier ref="verifyapikey.verify-api-key.client_id"/>` and `<MessageWeight ref="request.header.weight"/>` removed.

```xml
<SpikeArrest async="false" continueOnError="false" enabled="true" name="Spike-Arrest-1">
  <DisplayName>Spike Arrest-1</DisplayName>
  <Properties/>
  <Identifier ref="verifyapikey.verify-api-key.client_id"/>
  <Rate>30ps</Rate>
  <UseEffectiveCount>true</UseEffectiveCount>
</SpikeArrest>
```

### Five requests per second

Smoothing example (`<UseEffectiveCount>false</UseEffectiveCount>`). The source says `false` is not supported for any Apigee organization or for Apigee hybrid organizations running production workloads, so this example applies only to Apigee hybrid organizations that do not run production workloads; elsewhere use `true` (see the next example).

```xml
<SpikeArrest name="SA-Static-5ps">
  <Rate>5ps</Rate>
  <UseEffectiveCount>false</UseEffectiveCount>
</SpikeArrest>
```

### Twelve requests per minute

```xml
<SpikeArrest name="SA-Static-12pm">
  <Rate>12pm</Rate>
  <UseEffectiveCount>true</UseEffectiveCount>
</SpikeArrest>
```

### Identifier and MessageWeight

```xml
<SpikeArrest name="SA-With-Dynamic-Weight-1">
  <Rate>12pm</Rate>
  <Identifier ref="client_id" />
  <MessageWeight ref="request_specific_weight" />
  <UseEffectiveCount>true</UseEffectiveCount>
</SpikeArrest>
```

### Rate from a flow variable

The source reads the rate from the request header `runtime_rate`, so the client chooses its own limit. The example below reads it from the custom attribute `spike_rate` of the API product, which a VerifyAPIKey policy named `verify-api-key` (run before this policy) sets in `verifyapikey.verify-api-key.apiproduct.spike_rate`; `30ps` applies when the variable is not set.

Adapted (not in the official docs): `<SpikeArrest name="SA-From-Inbound-Header-1">` and `<Rate ref="request.header.runtime_rate" />` replaced with `<SpikeArrest name="SA-From-Product-Attribute-1">` and `<Rate ref="verifyapikey.verify-api-key.apiproduct.spike_rate">30ps</Rate>`.

```xml
<SpikeArrest name="SA-From-Product-Attribute-1">
  <Rate ref="verifyapikey.verify-api-key.apiproduct.spike_rate">30ps</Rate>
  <UseEffectiveCount>true</UseEffectiveCount>
</SpikeArrest>
```

### Rate per developer

Adapted (not in the official docs): the closing tag `</Rate/>` was corrected to `</Rate>` so the XML is well-formed.

```xml
<SpikeArrest name="Spike-Arrest-1">
  <Identifier ref="developer.id"/>
  <Rate>42pm</Rate>
  <UseEffectiveCount>true</UseEffectiveCount>
</SpikeArrest>
```

### Sliding-window algorithm

Adapted (not in the official docs): `<MessageWeight ref="request.header.weight" />` removed, because a client could send a weight of `0` in the header.

```xml
<SpikeArrest name="Spike-Arrest-1">
  <Rate>12pm</Rate>
  <Identifier ref="client_id" />
  <UseEffectiveCount>true</UseEffectiveCount>
</SpikeArrest>
```

### Example error response

```json
{
   "fault":{
      "detail":{
         "errorcode":"policies.ratelimit.SpikeArrestViolation"
      },
      "faultstring":"Spike arrest violation. Allowed rate : 10ps"
   }
}
```

### Example fault rule

Adapted (not in the official docs): the `<` in the second `<Condition>` was escaped as `&lt;` so the XML is well-formed.

```xml
<FaultRules>
    <FaultRule name="Spike Arrest Errors">
        <Step>
            <Name>Assign-Message-1</Name>
            <Condition>(fault.name Matches "SpikeArrestViolation") </Condition>
        </Step>
        <Condition>(ratelimit.Spike-Arrest-1.exceed.count > 0) or (ratelimit.Spike-Arrest-1.available.count &lt; 1)</Condition>
    </FaultRule>
</FaultRules>
```

## Options / Props

### `<SpikeArrest>` attributes

| Attribute | Default | Required? | Description |
|---|---|---|---|
| `name` | N/A | Required | Internal policy name: letters, numbers, spaces, hyphens, underscores, periods; at most 255 characters. |
| `continueOnError` | false | Optional | `false` returns an error when the policy fails; `true` continues the flow. |
| `enabled` | true | Optional | `true` enforces the policy; `false` turns it off. |
| `async` | false | Deprecated | This attribute is deprecated. |

### Child elements

| Element | Default | Required? | Type | Description |
|---|---|---|---|---|
| `<DisplayName>` | `name` attribute | Optional | String | Label in the management UI proxy editor. |
| `<Identifier>` | n/a | Optional | String | `ref` (Required): flow variable that groups requests (for example per developer ID or from VerifyAPIKey variables). If the element is empty, one rate limit is enforced for all requests into the proxy. |
| `<MessageWeight>` | n/a | Optional | Integer | `ref` (Required): flow variable with the message weight. With `<Rate>` `10pm` and a weight of `2`, only five messages per minute are permitted. |
| `<Rate>` | n/a | Required | Integer | Rate in the form `intps` (per second, smoothed into milliseconds) or `intpm` (per minute, smoothed into seconds); `int` is a positive, non-zero integer. Optional attribute `ref` (flow variable; takes precedence when set in the request, the reverse when it is not set). If `ref` is given with no body value and the client passes no value, the policy throws an error. |
| `<UseEffectiveCount>` | false | Optional | Boolean | `true`: distributed in a region (counts synchronized across message processors) with a sliding-window algorithm and no smoothing. `false`: token-bucket smoothing; not supported for Apigee organizations or for Apigee hybrid organizations running production workloads (see Notes). |

### `<Rate>` traffic-throttling attributes

| Attribute | Description |
|---|---|
| `messagesPerPeriod` | Number of messages allowed within a defined period; for `10ps` it is 10. |
| `periodInMicroseconds` | Period over which `messagesPerPeriod` is calculated; for `10ps` it is 1,000,000 (one second). |
| `maxBurstMessageCount` | Maximum number of requests allowed instantly or in a short burst at the beginning of a new interval. |

### Flow variables

| Variable | Type | Permission | Description |
|---|---|---|---|
| `ratelimit.policy_name.available.count` | Long | Read-Only | Available SpikeArrest count in the time interval. |
| `ratelimit.policy_name.exceed.count` | Long | Read-Only | Returns 1 if the limit was exceeded in the current time window. |
| `ratelimit.policy_name.failed` | Boolean | Read-Only | `true` if the policy had an internal execution failure; do not use it to check whether a limit was exceeded. It may be `true` under high load due to the policy's "fail-open" design. |

### Runtime errors

| Fault code | HTTP status | Cause |
|---|---|---|
| `policies.ratelimit.FailedToResolveSpikeArrestRate` | `500` | The reference to the variable containing the rate in `<Rate>` cannot be resolved (rate is mandatory, in the form `intpm` or `intps`). |
| `policies.ratelimit.InvalidMessageWeight` | `500` | The `<MessageWeight>` flow variable value is invalid (non-integer). |
| `policies.ratelimit.SpikeArrestViolation` | `429` | The rate limit is exceeded. |

### Deployment errors

| Error name | Cause |
|---|---|
| `InvalidAllowedRate` | The `<Rate>` value is not an integer or does not have `ps` or `pm` as a suffix. |

### Fault variables

| Variable | Description |
|---|---|
| `fault.name="fault_name"` | Last part of the fault code, for example `fault.name Matches "SpikeArrestViolation"`. |
| `ratelimit.policy_name.failed` | Set for the policy that threw the fault, for example `ratelimit.SA-SpikeArrestPolicy.failed = true`. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/spike-arrest-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Applies to Apigee and Apigee hybrid. Maximum rate limits are listed in the SpikeArrest section of https://docs.cloud.google.com/apigee/docs/api-platform/reference/limits#spikearrest.
- Smoothing (`<UseEffectiveCount>false`): `5ps` is enforced as at most one request per 200 ms (1000/5); `30pm` as one request every 2 seconds (60/30), so a second request within the interval fails and so does a 31st within a minute. Smoothing never involves fractions of requests.
- With `<UseEffectiveCount>true`, `12pm` allows bursts as long as they do not exceed the configured limit (no smoothing).
- The source states that the default value is `false`, but Apigee organizations should set the element to `true`, rate smoothing is not supported for Apigee organizations, and `<UseEffectiveCount>` with `false` is not supported for any Apigee organization or Apigee hybrid organization running production workloads.
- To check whether the limit was enforced, use `ratelimit.policy_name.exceed.count > 0` or `ratelimit.policy_name.available.count < 1`.
- For error handling trap the `errorcode` part of the error response; do not rely on the `faultstring`, which could change. The HTTP status for exceeding a Quota or SpikeArrest limit is 429 (Too Many Requests).
- Source inconsistency: the `ref` attribute text of `<Rate>` illustrates `<Rate ref="request.header.custom_rate">1pm</Rate>` but then describes a limit of "10 requests per second" when the header is passed; the example block itself was not copied.
- Left out: a `curl http://...` call using the `runtime_rate` header (plain `http://` to a public host name), embedded videos, and the generic `<DisplayName>` syntax fragment.
- Corrected from the official docs: the "Identifier" example `<Rate>42pm</Rate/>` was corrected to `<Rate>42pm</Rate>`; the fault rule condition `ratelimit.Spike-Arrest-1.available.count < 1` was written as `... &lt; 1` inside the XML.
- Policy schemas: https://github.com/apigee/api-platform-samples/tree/master/schemas/policy
- Distance: the Quota policy is for per-client consumption limits over longer periods.
- Corrected from the official docs: the source's default policy example sets `<UseEffectiveCount>false</UseEffectiveCount>`, while the same page says "Although the default value is `false`, Apigee organizations should set this element to `true`." and "The use of `<UseEffectiveCount>` with a value or `false` is not supported for *any* Apigee organizations or for Apigee hybrid organizations running production workloads." The default policy example on this page uses `true`; the smoothing example (`SA-Static-5ps`) keeps `false` and is limited to Apigee hybrid organizations that do not run production workloads.
- Corrected from the official docs: the default policy example uses `<Identifier ref="request.header.some-header-name"/>` and `<MessageWeight ref="request.header.weight"/>`, and the sliding-window example uses `<MessageWeight ref="request.header.weight" />`. Request headers are set by the client, so the limit could be bypassed with a new identifier or a weight of `0`. The `<Identifier>` row of this page says the element groups requests "for example per developer ID or from VerifyAPIKey variables"; the VerifyAPIKey reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/verify-api-key-policy, retrieved 2026-11-30) lists `client_id` under the prefix `verifyapikey.{policy_name}`. The examples use `verifyapikey.verify-api-key.client_id` and drop the header weight.
- Corrected from the official docs: the example "Rate from a request flow variable" reads `<Rate ref="request.header.runtime_rate" />`, which lets the client set its own rate. The example reads the rate from the API product custom attribute `verifyapikey.verify-api-key.apiproduct.spike_rate` (the VerifyAPIKey reference, https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/verify-api-key-policy, lists `apiproduct.{custom_attrib_name}`), with `30ps` as the value used when the variable is not set (see the `<Rate>` row).

## Related

- [quota-policy.md](./quota-policy.md)
- [comparing-quota-and-spike-arrest-policies.md](./comparing-quota-and-spike-arrest-policies.md)
- [reference-overview-policy.md](./reference-overview-policy.md)
