---
source: https://docs.cloud.google.com/apigee/docs/api-platform/develop/attaching-policy-proxyendpoint-or-targetendpoint-flow
---

# Attaching a Policy to a ProxyEndpoint or TargetEndpoint Flow

A policy does not execute until it is attached to a flow by naming it in a `Step` of the request or response flow of a ProxyEndpoint or TargetEndpoint. The attachment point determines the behavior (for example, a Quota policy that enforces the limit is a step on the request flow; a Quota policy with `<CountOnly>` goes in the response flow). This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Step format

```xml
<Step>
    <Name>{policy_name}</Name>
</Step>
```

```xml
<Step>
    <Name>QuotaPolicy</Name>
</Step>
```

### Minimal ProxyEndpoint with no attachments

In Apigee and Apigee hybrid, `<HTTPProxyConnection>` takes `<BasePath>` and `<Properties>`; requests reach the proxy through environment group hostnames, so the source's `<VirtualHost>` element (an Apigee Edge element) is left out of the examples.

Adapted (not in the official docs): `<VirtualHost>default</VirtualHost>` removed from `<HTTPProxyConnection>`.

```xml
<ProxyEndpoint name="default">
    <HTTPProxyConnection>
        <BasePath>/weather</BasePath>
    </HTTPProxyConnection>
    <RouteRule name="default">
        <TargetEndpoint>default</TargetEndpoint>
    </RouteRule>
</ProxyEndpoint>
```

### Quota in the request PreFlow

Adapted (not in the official docs): `<VirtualHost>default</VirtualHost>` removed from `<HTTPProxyConnection>`.

```xml
<ProxyEndpoint name="default">
  <PreFlow>
    <Request>
      <Step><Name>QuotaPolicy</Name></Step>
    </Request>
  </PreFlow>
  <HTTPProxyConnection> 
    <BasePath>/weather</BasePath> 
  </HTTPProxyConnection> 
  <RouteRule name="default"> 
    <TargetEndpoint>default</TargetEndpoint> 
  </RouteRule> 
</ProxyEndpoint>
```

### Request PostFlow attachment

```xml
<PostFlow>
  <Request>
    <Step><Name>JSONtoXMLPolicy</Name></Step>
  </Request>
</PostFlow>
```

### Response PostFlow attachment

```xml
<PostFlow>
  <Response>
    <Step><Name>XMLtoJSONPolicy</Name></Step>
  </Response>
</PostFlow>
```

## Notes

- `{policy_name}` must equal the `name` attribute of the policy stored under `/policies`; name matching is case-sensitive.
- A request PostFlow policy executes on the request message after all PreFlow (and conditional flow) policies. The ProxyEndpoint response PostFlow is the final processing phase before the response is returned to the client app.
- Conditional flows can execute between the PreFlow and PostFlow phases.
- Corrected from the official docs: the examples include `<VirtualHost>default</VirtualHost>` in `<HTTPProxyConnection>`. The API proxy configuration reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/api-proxy-configuration-reference, retrieved 2026-11-30) lists only `BasePath` and `Properties` under `HTTPProxyConnection`, and the Apigee feature summary (https://docs.cloud.google.com/apigee/docs/api-platform/get-started/apigee-feature-summary, retrieved 2026-11-30) says for Virtual Hosts on Apigee: "Each instance exposes an HTTPS endpoint via self-signed certificate." Hostnames come from environment groups (https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/environmentgroups-working-with, retrieved 2026-11-30). The element is removed.
- Corrected from the official docs: the source says "a Quota policy must be a step on the request flow"; the Quota policy reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/quota-policy, retrieved 2026-11-30) places a Quota with `<CountOnly>` in the ProxyEndpoint response flow, so the sentence is limited to a Quota policy that enforces the limit.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/develop/attaching-policy-proxyendpoint-or-targetendpoint-flow (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [what-are-flows.md](./what-are-flows.md)
- [flow-configurations.md](./flow-configurations.md)
- [policy-attachment-and-enforcement.md](./policy-attachment-and-enforcement.md)
