---
source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/understanding-routes
---

# Understanding Routes

A route determines the path of a request from the `ProxyEndpoint` to the `TargetEndpoint`, including the URL used to access the proxy and the backend URL defined by the target. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Proxy endpoint URL

```text
https://www.example.com/shopping/cart/addItem
        |_____________| |___________| |_____|
               |             |           |
            hostname      basepath     resource
```

Example request URL:

```text
http://example.com/v1/weather/forecastrss
```

### Direct URL

```xml
<RouteRule name="default">
  <URL>http://example.com/myAPI</URL>
</RouteRule>
```

### Single target

```xml
<RouteRule name="default">
  <TargetEndpoint>default</TargetEndpoint>
</RouteRule>
```

### Conditional targets

```text
<RouteRule name="MyRoute">
  <Condition>request.header.routeTo = "TargetEndpoint1"</Condition>
  <TargetEndpoint>TargetEndpoint1</TargetEndpoint>
</RouteRule>
<RouteRule name="default">
  <TargetEndpoint>TargetEndpoint2</TargetEndpoint>
</RouteRule>
```

### Null route

```xml
<RouteRule name="GoNowhere"/>
```

## Options / Props

| URL part (`http://example.com/v1/weather/forecastrss`) | Determined by |
|---|---|
| `http://example.com` | A host name defined on an environment group; the proxy is deployed to one or more environments in that group |
| `/v1/weather` | The `<BasePath>` element in the `ProxyEndpoint`; unique to the API proxy for the environment |
| `/forecastrss` | A resource defined by the API proxy with the corresponding conditional flow in `<Flows>` |

| Target kind | Meaning |
|---|---|
| Direct URL | The ProxyEndpoint calls a backend service directly, bypassing any named `TargetEndpoint`; only the ProxyEndpoint flows can hold policies |
| Single target | One `TargetEndpoint` referenced by name |
| Conditional targets | Multiple `TargetEndpoint`s chosen by a condition (flow variables, query parameters, HTTP headers, message content, time of day, locale) |
| Null route | The request is not forwarded; all processing and response generation occur on Apigee |

## Notes

- The `<RouteRule>` is evaluated after all policies in the PreFlow, conditional flows and PostFlow of the ProxyEndpoint request have been processed.
- Order matters: rules are evaluated top-down and the first `RouteRule` to match is executed; a `RouteRule` with no condition always matches. Define the default (no condition) rule last.
- The conditional targets block contains two root elements and is shown as `text`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/understanding-routes (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [what-are-flows.md](./what-are-flows.md)
- [connecting-proxies-other-proxies.md](./connecting-proxies-other-proxies.md)
