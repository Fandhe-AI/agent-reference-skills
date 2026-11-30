---
source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/best-practices-api-proxy-design-and-development
---

# Best Practices for API Proxy Design and Development

Set of best practices for developing API proxies with Apigee, covering design, coding, policy use, monitoring, and debugging, gathered from developers implementing API programs ("a living document"). Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately). See also the Introduction to antipatterns (https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/intro).

## Signature / Usage

### Development standards

- Provide inline comments in `ProxyEndpoint` and `TargetEndpoint` configurations; make them useful, avoid obvious comments, keep indentation and spacing consistent.
- Framework-style coding: store proxy resources in your own version control system for reuse; make policies and scripts specialized and reusable (for example `ExtractVariables.ExtractRequestParameters`); remove unused policies and resources, especially large ones that slow import and deploy.
- Naming: the policy `name` attribute and the XML file name must be identical; the Script and ServiceCallout policy `name` attribute and the resource file name should be identical; `DisplayName` should describe the function to someone new to the proxy; use short prefixes such as `AM-xxx` for AssignMessage (see also the apigeelint tool, https://github.com/apigee/apigeelint); use `.js`, `.py`, `.jar` extensions; keep variable names consistent (camelCase or under_score) and use prefixes such as `Consumer.username`.

### Initial design

- Do not call the Apigee API from inside API proxies: it is for administrative management, and longer-lived cache entries on the Apigee API servers can show stale data, particularly after quick writes then reads. Use policies instead.
- Use Apigee policies wherever possible; avoid coding all proxy logic in JavaScript, Java, or Python resources.
- Multiple Flows, each with a single condition, are preferable to multiple conditional attachments to the same PreFlow and PostFlow.
- Create a default API proxy with a ProxyEndpoint BasePath of `/` as a failsafe instead of returning `messaging.adaptors.http.flow.ApplicationNotFound`.
- Use TargetServer resources to decouple TargetEndpoint configurations from concrete URLs.
- With multiple RouteRules, make the last one the default (no condition); RouteRules are evaluated top-down in ProxyEndpoint.
- Add the CORS policy to the request PreFlow of the ProxyEndpoint before publishing. If you use a cache policy, ensure the CORS policy response is not cached.

### Large payloads

The message payload size in request or response flows is restricted by default to 10MB. A higher limit (up to 30MB) is configured with the `response.payload.parse.limit` or `request.payload.parse.limit` properties in the `<Properties>` element of the ProxyEndpoint or TargetEndpoint. Exceeding the limit results in a `protocol.http.TooBigBody` error. One recommended strategy is streaming, shown here by the ProxyEndpoint block from the streaming page:

```xml
<ProxyEndpoint name="default">
  <HTTPProxyConnection>
    <BasePath>/v1/weather</BasePath>
    <Properties>
      <Property name="allow.http10">true</Property>
      <Property name="response.streaming.enabled">true</Property>
      <Property name="request.streaming.enabled">true</Property>
    </Properties>
  </HTTPProxyConnection>
</ProxyEndpoint>
```

### Fault handling

- Use FaultRules for all fault handling (RaiseFault stops the message flow and sends processing to the FaultRules flow).
- In FaultRules, build the fault response with an AssignMessage policy, not a RaiseFault policy, executed conditionally by fault type.
- Always include a default catch-all fault handler; make fault responses match standard formats; use meaningful, human-readable error messages that suggest a solution.

### Persistence

- Key/value maps: only for limited data sets (stored in Cassandra, not a long-term data store).
- Response cache: do not populate for unsuccessful responses or non-GET requests (for example `<SkipCachePopulation>response.status.code != 200 or request.verb != "GET"</SkipCachePopulation>`); populate with a single consistent content type; make the cache key sufficient (often `request.querystring`) and exclude the API key (`client_id`) unless required; set appropriate expiration; do lookup in the ProxyEndpoint request PreFlow and populate as late as possible in the response PostFlow (after mediation); with several cache policies use mutually exclusive conditions and different `<CacheResource>` values.

### Policy or custom code

- Use built-in policies first (for example AssignMessage and ExtractVariables instead of JavaScript for payloads and XPath / JSONPath extraction). JavaScript is preferred over Python and Java, but if performance is the primary requirement Java should be used over JavaScript; do not use Python unless absolutely required.
- JavaScript: use `jsc` resources folder with JavaScript steps (pre-compiled at deployment); the policy has a time limit so infinite loops are blocked; supports XML via E4X.
- Java: reliance on Java libraries included with Apigee is not supported; use `context.getMessage()`; import libraries and JAR files with the Apigee resources API instead of including them in the proxy; do not use Java for resource handling (for example thread pools).
- Script callouts: use a global try/catch, throw and catch meaningful exceptions early, perform null / undefined checks, and avoid HTTP/S requests inside a script callout (use ServiceCallout).
- ServiceCallout: avoid infinite recursive callouts when chaining proxies; build the request with AssignMessage; the URL protocol (`https://`) cannot be a variable, and the domain portion and the rest of the URL need separate variables; store the response in a separate message variable.
- AccessEntity: look up apps by `uuid` instead of app name. Logging: use a common syslog policy.

### Security and monitoring

- Use IP address restriction (AccessControl policy) to limit access to the test environment; always apply content protection policies (JSONThreatProtection / XMLThreatProtection / RegularExpressionProtection / SOAPMessageValidation) to production proxies.
- Cloud customers need not check individual Apigee components; Apigee Analytics gives non-critical monitoring; the Debug tool traces runtime issues.

## Options / Props

### Limits and defaults

| Item | Value stated in the source |
|---|---|
| API proxy basepaths | No more than 3,000 per Apigee environment or environment group; exceeding it can increase latency for all new and existing deployments |
| API proxy bundle size | Cannot be larger than 15MB |
| Message payload size (request or response flows) | 10MB by default; up to 30MB with `request.payload.parse.limit` / `response.payload.parse.limit`; larger sizes give `protocol.http.TooBigBody` |
| Pay-as-you-go billing | Use configurable limits for large payloads only for proxies deployed in a Comprehensive environment |

### Choosing a custom-logic policy

| Policy | When to use | When not to use |
|---|---|---|
| JavaScript / PythonScript | Equivalent capability; inline logic that is not overly complex and needs no third-party libraries; JavaScript is recommended for better performance | Apigee is not an application server; if the callout always takes over a second, logic belongs in the underlying service |
| JavaCallout | Inline performance is critical; existing Java libraries provide the logic | No frameworks such as Spring / JEE; code that accesses certain crypto libraries or the file system is blocked; large JARs slow gateway boot |
| ExternalCallout | Externalized custom logic with access to the message context; implements gRPC; consider Cloud Functions or Cloud Run on Google Cloud | Lightweight logic that can execute quickly inline |
| ServiceCallout | Complex logic with its own life cycle; existing or easy REST / SOAP / GraphQL endpoint | Lightweight inline logic; when the proxy must transfer or receive context (such as variables) |

Summary from the source: simple logic uses JavaScript (preferably) or PythonScript; better performance uses JavaCallout; externalized logic uses ExternalCallout; existing REST implementations use ServiceCallout.

## Notes

- Applies to Apigee and Apigee hybrid.
- Source inconsistency: the streaming page states "Message payload size is restricted to 30 MB." while this page states a default of 10MB, configurable up to 30MB. Both are kept as written.
- This page has no code block of its own; the ProxyEndpoint block is borrowed from the streaming page.
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/develop/enabling-streaming
- With streaming enabled, policies no longer have access to the message content.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/best-practices-api-proxy-design-and-development (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/develop/enabling-streaming (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [enabling-streaming.md](./enabling-streaming.md)
- [introduction-flow-variables.md](./introduction-flow-variables.md)
- [understanding-handling-request-response-data.md](./understanding-handling-request-response-data.md)
