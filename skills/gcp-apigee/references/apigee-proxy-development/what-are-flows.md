---
source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/what-are-flows
---

# Flows

Flows are the sequential stages along an API proxy's request processing path; you add policies and code as steps in a flow and attach conditions to control whether they run. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### A flow with a condition and a policy step

```xml
<Flow name="Get Food Carts">
    <Description>Get Food Carts</Description>
    <Request>
        <Step>
            <Name>Verify-API-Key</Name>
        </Step>
    </Request>
    <Condition>(proxy.pathsuffix MatchesPath "/") and (request.verb = "GET")</Condition>
</Flow>
```

The `Verify-API-Key` name refers to a policy configured elsewhere in the proxy.

```xml
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<VerifyAPIKey async="false" continueOnError="false" enabled="true" name="Verify-API-Key">
    <DisplayName>Verify API Key</DisplayName>
    <Properties/>
    <APIKey ref="request.header.x-api-key"/>
</VerifyAPIKey>
```

### PreFlow

```xml
<PreFlow name="MyPreFlow">
    <Request>
        <Step>
            <Name>Spike-Arrest</Name>
        </Step>
        <Step>
            <Name>Quota</Name>
        </Step>
    </Request>
    <Response/>
</PreFlow>
```

### Conditional flow

```xml
<Flow name="MyFlow">
    <Description/>
    <Request>
        <Step>
            <Name>Quota</Name>
        </Step>
    </Request>
    <Response/>
    <Condition>(proxy.pathsuffix MatchesPath "/issue/**") and (request.verb = "GET")</Condition>
</Flow>
```

### PostFlow

```xml
<PostFlow>
    <Response>
        <Step>
            <Name>SetResponseHeaders</Name>
        </Step>
    </Response>
 </PostFlow>
```

### PostClientFlow

```text
      <ProxyEndpoint name="endpoint1">
        ...
        <PostFlow name="PostFlow">
            <Request/>
            <Response/>
        </PostFlow>
        <PostClientFlow>
            <Response>
                <Step>
                    <Name>Message-Logging-1</Name>
                </Step>
            </Response>
        </PostClientFlow>
        ...
      </ProxyEndpoint>
```

### Raising a fault from a flow

```xml
<PreFlow name="PreFlow">
    <Response>
        <Step>
            <Name>RaiseFault</Name>
            <Condition>(response.status.code GreaterThan "200")</Condition>
        </Step>
    </Response>
</PreFlow>
```

## Options / Props

### Flows supported by each endpoint type

| Endpoint type | Description | Flows supported |
|---|---|---|
| ProxyEndpoint | Flows closest to the client; logic acts first on the client request, then last on the response to the client. | PreFlow, conditional flows, PostFlow, PostClientFlow |
| TargetEndpoint | Flows closest to the backend resource; prepares the request for, then handles the response from, the backend. | PreFlow, conditional flows, PostFlow |

### Flow execution sequence

| Position | Flow type | Description |
|---|---|---|
| 1 | PreFlow | Runs before anything else in its endpoint and direction. In the request pipeline, a TargetEndpoint PreFlow executes after the ProxyEndpoint PostFlow. In the response pipeline, a ProxyEndpoint PreFlow executes after the TargetEndpoint PostFlow. |
| 2 | Conditional Flow | Executes after the PreFlow and before the PostFlow. Only one conditional flow is executed per segment: the first flow whose condition evaluates to true, so at most one conditional flow runs in each of the ProxyEndpoint request, TargetEndpoint request, TargetEndpoint response and ProxyEndpoint response segments. |
| 3 | PostFlow | Executes after conditional flows and PreFlow. In the request pipeline, if there is a target endpoint, the ProxyEndpoint PostFlow executes before the TargetEndpoint PreFlow. In the response pipeline, the TargetEndpoint PostFlow executes before the ProxyEndpoint PreFlow, and the ProxyEndpoint PostFlow is the last flow before PostClientFlow. |
| 4 | PostClientFlow (proxy flow only) | Logging after a response is returned to the client. |

### Policies allowed in a PostClientFlow

| Policy | Note |
|---|---|
| FlowCallout | Can only call shared flows that themselves contain only policies allowed in the PostClientFlow. |
| MessageLogging | |
| ServiceCallout | |

## Notes

- In a conditional flow the condition is evaluated in both the request and the response; you cannot have separate conditions for request and response.
- Corrected from the official docs: the source notes "In the above code the path condition, `(proxy.pathsuffix MatchesPath "/")`, is always true because `"/"` is always matched. So you could just remove it from the **Condition** element and just use the verb condition". The `MatchesPath` description (https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/flow-variables-and-conditions#matchespath, retrieved 2026-11-30) says the operator "looks at a path as a series of parts", that "The single asterisk matches one path element. The double asterisk matches one or many path elements.", and that `/animals/*` does not match `/animals/cats/wild` because the single asterisk matches only one element. By that description the pattern `"/"` has no wildcard and does not match a suffix with path elements such as `/animals/cats`, so the condition is not always true. Removing the path condition makes the flow (and the `Verify-API-Key` step in it) apply to every `GET` request; keep the path condition unless that is intended. The fence above is kept as the source writes it.
- The raise-fault example tests `(response.status.code GreaterThan "200")` while the prose says a fault is raised if the response is not `200`; kept as written.
- The PostClientFlow block is shown as `text` because the source block contains `...` elisions.
- The Debug tool does not illustrate the separation between PreFlow, conditional flows and PostFlow.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/what-are-flows (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the source's flow table says "If the PreFlow is in a target endpoint, it executes after the proxy endpoint's PostFlow." and "If the PostFlow is in a proxy endpoint, and there's a target endpoint, the proxy endpoint PostFlow executes before the target endpoint PreFlow." without naming a direction; that order is the request pipeline. The API proxy configuration reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/api-proxy-configuration-reference, retrieved 2026-11-30) lists "Request Pipeline:" as "Proxy Request PreFlow", "Proxy Request Conditional Flows (Optional)", "Proxy Request PostFlow", "Target Request PreFlow", "Target Request Conditional Flows (Optional)", "Target Request PostFlow" and "Response Pipeline:" as "Target Response PreFlow", "Target Response Conditional Flows (Optional)", "Target Response PostFlow", "Proxy Response PreFlow", "Proxy Response Conditional Flows (Optional)", "Proxy Response PostFlow", "PostClientFlow Response (Optional)". The table on this page gives the order for both directions.

## Related

- [flow-configurations.md](./flow-configurations.md)
- [attaching-policy-proxyendpoint-or-targetendpoint-flow.md](./attaching-policy-proxyendpoint-or-targetendpoint-flow.md)
- [shared-flows.md](./shared-flows.md)
