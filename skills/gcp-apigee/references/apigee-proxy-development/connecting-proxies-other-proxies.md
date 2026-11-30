---
source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/connecting-proxies-other-proxies
---

# Chaining API Proxies Together

Proxy chaining makes one proxy the local target endpoint of another using `LocalTargetConnection` instead of `HTTPTargetConnection`, which avoids a network hop. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### LocalTargetConnection

```xml
<LocalTargetConnection>
    <APIProxy>myproxy2</APIProxy>
    <ProxyEndpoint>default</ProxyEndpoint>
</LocalTargetConnection>
```

### Connect by proxy name

```xml
<TargetEndpoint name="datamanager">
    <PreFlow name="PreFlow">
        <!-- PreFlow policies -->
    </PreFlow>
    <PostFlow name="PostFlow">
        <!-- PostFlow policies -->
    </PostFlow>
    <LocalTargetConnection>
        <APIProxy>data-manager</APIProxy>
        <ProxyEndpoint>default</ProxyEndpoint>
    </LocalTargetConnection>
</TargetEndpoint>
```

### Connect by path

```xml
<TargetEndpoint name="datamanager">
    <PreFlow name="PreFlow">
        <!-- PreFlow policies -->
    </PreFlow>
    <PostFlow name="PostFlow">
        <!-- PostFlow policies -->
    </PostFlow>
    <LocalTargetConnection>
        <Path>/v1/streetcarts/foodcarts/data-manager</Path>
    </LocalTargetConnection>
</TargetEndpoint>
```

## Options / Props

| Element | Description |
|---|---|
| `<LocalTargetConnection>` | Local connection to another proxy in the same organization and environment |
| `<APIProxy>` | Name of the target proxy; supports message templating |
| `<ProxyEndpoint>` | Name of the target proxy's ProxyEndpoint; supports message templating |
| `<Path>` | Path of the target proxy endpoint (host assumed the same as the current proxy); a string or a message template |

## Notes

- Each proxy in the chain is billed as one call and counts as one call toward limits.
- Proxies must be in the same organization and environment; for others use `HTTPTargetConnection` as an external resource.
- A local connection bypasses network features such as load balancers, routers and message processors.
- Take care to avoid infinite loop recursive callouts back into the same API proxy, which could result in system overload.
- Apigee hybrid v1.14 or newer with the `Enhanced per-environment proxy limits` feature: set the `enhanceProxyLimits` property to `true` in `overrides.yaml` to use proxy chaining.
- If you chain by proxy name, the second proxy does not show results in Debug even when you call Debug for it; use chaining by path if you need Debug on it.
- Both proxies are available to clients by default; Apigee does not support bundling the second proxy in a separate API product that clients should not access. To secure it, have the second proxy check the client IP address (local when chained), for example with the AccessControl policy.
- The source also shows the Apigee UI steps (replace the `<TargetEndpoint>` section in ProxyA with a `LocalTargetConnection` to ProxyB), omitted here.
- Proxy chaining is one way to reuse proxies; shared flows are another.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/connecting-proxies-other-proxies (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [shared-flows.md](./shared-flows.md)
- [understanding-routes.md](./understanding-routes.md)
