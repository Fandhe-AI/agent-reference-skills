---
source: https://docs.cloud.google.com/apigee/docs/api-platform/develop/attaching-policy-proxyendpoint-or-targetendpoint-flow
---

# Attaching a Policy to a ProxyEndpoint or TargetEndpoint Flow

A policy does not execute until it is attached to a flow by naming it in a `Step` of the request or response flow of a ProxyEndpoint or TargetEndpoint. The attachment point determines the behavior (for example, a Quota policy must be a step on the request flow). This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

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

```xml
<ProxyEndpoint name="default">
    <HTTPProxyConnection>
        <BasePath>/weather</BasePath>
        <VirtualHost>default</VirtualHost>
    </HTTPProxyConnection>
    <RouteRule name="default">
        <TargetEndpoint>default</TargetEndpoint>
    </RouteRule>
</ProxyEndpoint>
```

### Quota in the request PreFlow

```xml
<ProxyEndpoint name="default">
  <PreFlow>
    <Request>
      <Step><Name>QuotaPolicy</Name></Step>
    </Request>
  </PreFlow>
  <HTTPProxyConnection> 
    <BasePath>/weather</BasePath> 
    <VirtualHost>default</VirtualHost> 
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
- The examples use `<VirtualHost>default</VirtualHost>` as the source writes it (not verified against the current proxy configuration reference).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/develop/attaching-policy-proxyendpoint-or-targetendpoint-flow (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [what-are-flows.md](./what-are-flows.md)
- [flow-configurations.md](./flow-configurations.md)
- [policy-attachment-and-enforcement.md](./policy-attachment-and-enforcement.md)
