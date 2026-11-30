---
source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/fault-handling
---

# Handling Faults

How API proxies react to errors and how to customize error responses with FaultRules, DefaultFaultRule and the RaiseFault policy. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). When an error occurs the proxy leaves the normal flow pipeline, enters an error state and cannot return to the normal flow.

## Signature / Usage

### Custom errors with RaiseFault

A RaiseFault policy in a flow puts the proxy into the error state when no automatic error occurred:

```text
<TargetEndpoint name="default">
...
  <Response>
    <Step>
      <Name>Raise-Fault-1</Name>
      <Condition>message.content Like "*unavailable*"</Condition>
    </Step>
  </Response>
```

A FaultRule that processes a RaiseFault error (the RaiseFault policy always sets `fault.name` to `RaiseFault`):

```xml
<FaultRule name="raisefault_rule">
  <Step>
    <Name>POLICY-NAME-HERE</Name>
  </Step>
  <Condition>fault.name = "RaiseFault"</Condition>
</FaultRule>
```

### FaultRule and DefaultFaultRule

Policy that defines the custom message (it is referenced by name from a Step; it need not be attached to a flow):

```xml
<AssignMessage name="AM-Invalid-Key">
  <Set>
      <Payload contentType="text/plain">That is an error.</Payload>
      <StatusCode>401</StatusCode>
  </Set>
  <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
</AssignMessage>
```

FaultRules go in the ProxyEndpoint or TargetEndpoint (fragment from the source):

```text
<ProxyEndpoint name="default">
...
    <FaultRules>
       <FaultRule name="invalid_key_rule">
            <Step>
                <Name>invalid-key-message</Name>
            </Step>
            <Condition>(fault.name = "FailedToResolveAPIKey")</Condition>
        </FaultRule>
    </FaultRules>
    <DefaultFaultRule name="default-fault">
        <Step>
            <Name>Default-message</Name>
        </Step>
    </DefaultFaultRule>
```

Outer (FaultRule) condition vs inner (Step) condition:

```xml
<FaultRule name="over_quota">
            <Step>
                <Name>developer-over-quota-fault</Name>
                <!-- Inner (Step) condition. Only gets executed if
                     the FaultRule is executed. -->
                <Condition>(ratelimit.developer-quota-policy.exceed.count GreaterThan "0")</Condition>
            </Step>
            <!-- Outer (FaultRule) condition. Apigee evaluates this
                 to determine whether or not to execute
                 the FaultRule. -->
            <Condition>(fault.name = "QuotaViolation")</Condition>
        </FaultRule>
```

One FaultRule for a quota error in any Quota policy, with Step conditions to pick the message:

```xml
<FaultRule name="over_quota">
  <!-- This condition catches a QuotaViolation in *any* Quota policy -->
  <Condition>fault.name = "QuotaViolation"</Condition>
  <Step>
    <Name>AM-developer-over-quota-fault</Name>
    <Condition>ratelimit.developer-quota-policy.exceed.count GreaterThan 0</Condition>
  </Step>
  <Step>
    <Name>AM-global-over-quota-fault</Name>
    <Condition>ratelimit.global-quota-policy.exceed.count GreaterThan 0</Condition>
  </Step>
</FaultRule>
```

Run the DefaultFaultRule for every error, even if another FaultRule ran (it is always the last to execute):

```xml
<DefaultFaultRule name="fault-rule">
  <Step>
    <Name>AM-Return-Generic-Error</Name>
  </Step>
  <AlwaysEnforce>true</AlwaysEnforce>
</DefaultFaultRule>
```

### Handle a policy failure in the current flow (`continueOnError`)

With `continueOnError="true"` the proxy stays in the current flow, sets the failed flag and runs the next Step:

```xml
<VerifyAPIKey continueOnError="true" name="verify-api-key">
  <DisplayName>Verify API Key</DisplayName>
  <APIKey ref="request.queryparam.apikey"/>
</VerifyAPIKey>
```

```text
<ProxyEndpoint name="default">
  ...
  <PreFlow name="PreFlow">
    <Request>
      <Step>
        <Name>verify-api-key</Name>
      </Step>
      <Step>
        <Name>FaultInFlow</Name>
        <Condition>oauthV2.verify-api-key.failed = "true"</Condition>
      </Step>
    </Request>
    <Response/>
  </PreFlow>
</ProxyEndpoint>
```

### HTTP error codes from the target (`success.codes`)

```text
<TargetEndpoint name="default">
  ...
  <HTTPTargetConnection>
    <Properties>
          <Property name="success.codes">1xx,2xx,3xx,400,500</Property>
    </Properties>
    <URL>http://weather.yahooapis.com</URL>
  </HTTPTargetConnection>
</TargetEndpoint>
```

## Options / Props

### Evaluation order and execution

| Item | ProxyEndpoint | TargetEndpoint |
|---|---|---|
| FaultRule evaluation order | Bottom to top | Top to bottom |
| FaultRules executed | Only the first whose outer `<Condition>` is true | Only the first whose outer `<Condition>` is true |
| FaultRule with no outer condition | Implicitly true (not a best practice) | Implicitly true (not a best practice) |
| Steps inside the executed FaultRule | Evaluated top to bottom; Step conditions decide each policy | Same |
| Where Apigee looks | Errors in the client request / response side | Errors in the target request / response side |

### FaultRule elements and attributes named in the source

| Name | Description |
|---|---|
| `<FaultRules>` / `<FaultRule name>` | Custom error handling; each FaultRule holds Steps and an outer `<Condition>` |
| `<DefaultFaultRule>` | Runs if no FaultRule ran, no `<FaultRules>` is defined, or `<AlwaysEnforce>` is true; has no outer rule-level condition (put the `<Condition>` on a Step inside) |
| `<AlwaysEnforce>` | `true` runs the DefaultFaultRule even if a FaultRule ran; it does not run if a non-default FaultRule invoked a RaiseFault policy |
| `continueOnError` (policy attribute) | Default `false`: policy failure enters the error state. `true`: no error state, FaultRules are not evaluated |
| `success.codes` (target property) | Replaces the defaults (`1xx-3xx` success, `4xx-5xx` failure); example values `1xx,2xx,3xx,400,500` |

### FaultRule vs RaiseFault response data

| Item | Winner |
|---|---|
| Payload and status code | FaultRule / DefaultFaultRule (executed after RaiseFault); RaiseFault values are used only when the FaultRule does not set them |
| HTTP headers | Both are included; duplicate header names create a header with multiple values |

### Variables used in fault conditions

| Variable | Description |
|---|---|
| `fault.name` | Error name set when a policy fails (for example `FailedToResolveAPIKey`) |
| `{policy_namespace}.{policy_name}.failed` | Set when a policy fails: `raisefault.failed` (same for all RaiseFault policies), `oauthV2.Verify-API-Key-1.failed`, `ratelimit.Quota-1.failed` |
| `ratelimit.{quota_policy_name}.exceed.count` | Available when that Quota policy failed |
| `response.status.code`, `message.content`, `error.content` | HTTP message data that exists at the point of failure |

### Fault taxonomy

| Category | Subcategory | Fault Name | Description |
|---|---|---|---|
| Messaging | Custom faults | `{fault_name}` | Faults explicitly handled using the RaiseFault policy |
| Messaging | Response codes | InternalServerError, NotFound | HTTP error codes `5xx`, `4xx` |
| Messaging | Routing failures | NoRoutesMatched | Failure in selecting a named TargetEndpoint for a request |
| Messaging | Classification failures | NotFound | Request URI matches no BasePath of any ProxyEndpoint |
| Transport | Connectivity | ConnectionRefused, ConnectionReset, ConnectionTimeout | Failures establishing network or transport-level connections |
| Transport | Request validations | ContentLengthMissing, HostHeaderMissing | Semantics checks on every request |
| Transport | Response validations | ContentLengthMissing, HostHeaderMissing | Semantics checks on every response |
| Transport | IO errors | SSLHandshakeError, ReadTimeout, ReadError, WriteTimeout, WriteError, ChunkError | Read/write errors, timeouts, TLS/SSL errors, chunked errors |
| System | Memory | OutOfMemory, GCOverLimit | Memory-related failures |
| System | Thread | RogueTaskTerminated | Termination of run-away tasks |
| Policy | per policy | see policy reference | Faults for each policy type are in the Policy reference |

## Notes

- Processing of a FaultRule stops immediately if any policy in it causes an error or is a RaiseFault policy. Policies run in the order defined.
- Do not put RaiseFault policies as Steps within a FaultRule; use AssignMessage to set payload, headers or status code. Recommended pattern: a Step without a condition placed first, so later specific Steps take precedence.
- Only the MessageLogging policy can attach to the PostClientFlow, which executes after the error state and after the response is sent.
- The source says a DefaultFaultRule with a generic message also hides backend URLs and other information.
- The `continueOnError="true"` example continues past a failed API key verification unless a later Step stops the request; try fault handling in a disposable proxy first.
- Source inconsistency: the source's step-execution bullet (FaultRules execution, item 2) reads "Steps that have a `<Condition>` that evaluates to are executed (conditions that evaluate to `code` are not executed)"; the XML comments in the ProxyEndpoint sample state that Steps with a true condition run and Steps without conditions are automatically true.
- Source example `GreaterThan "0"` (quoted) and `GreaterThan 0` (unquoted) are both written in the source and left as is.
- Left out: the full ProxyEndpoint / TargetEndpoint execution samples, the `AM-Return-Generic-Error` policy (it uses `<Payload type=...>` where other samples use `contentType=`; not settled by a verification source) and the `invalid-key-message` policy. The source also shows videos and Console steps.
- The Debug tool is covered by `gcp-apigee-ops`; policy references are in `gcp-apigee`.
- Source inconsistency: the source says "Only the MessageLogging policy can be attached to this flow" (the PostClientFlow); the flows page (https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/what-are-flows, retrieved 2026-11-30) says "A PostClientFlow can include the following policies only" and lists the FlowCallout, MessageLogging and ServiceCallout policies. See [what-are-flows.md](https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/what-are-flows).
- Source inconsistency: the source says "`raisefault.failed` (same for all RaiseFault policies)"; the RaiseFault policy reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/raise-fault-policy, retrieved 2026-11-30) gives "`raisefault.policy_name.failed`", for example "`raisefault.RF-ThrowError.failed = true`". See [raise-fault-policy.md](https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/raise-fault-policy).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/fault-handling (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Policy error reference: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/error-code-reference
- RaiseFault policy: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/raise-fault-policy

## Related

- [what-you-need-know-about-policy-errors.md](./what-you-need-know-about-policy-errors.md)
- [flow-variables-and-conditions.md](./flow-variables-and-conditions.md)
