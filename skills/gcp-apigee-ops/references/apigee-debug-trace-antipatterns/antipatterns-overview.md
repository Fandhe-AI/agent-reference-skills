---
source: https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/intro
---

# Apigee API proxy antipatterns overview

An antipattern is a software design practice that is ineffective or counterproductive, the opposite of a best practice: something the software allows but that may have an adverse functional or performance impact. This section covers common antipatterns that arise when API proxies are deployed on Apigee. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately).

The source's example is the "god class" in object-oriented programming, a class that controls too many classes; it is hard to maintain and a single point of failure when the application runs.

## Signature / Usage

Example of rectifying one listed antipattern (non-distributed Quota, see [non-distributed-quota.md](./non-distributed-quota.md)):

```xml
<Quota name="CheckTrafficQuota">
  <Interval>1</Interval>
  <TimeUnit>hour</TimeUnit>
  <Distributed>true</Distributed>
  <Allow count="100"/>
</Quota>
```

## Options / Props

### Summary of antipatterns

| Category | Antipattern | Page |
|----------|-------------|------|
| Policy | Issuing refresh tokens without invoking refresh flow | https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/issuing-refresh-tokens |
| Policy | Use waitForComplete() in JavaScript code | [wait-for-complete.md](./wait-for-complete.md) |
| Policy | Set a long expiration time for OAuth tokens | [oauth-long-expiration.md](./oauth-long-expiration.md) |
| Policy | Use greedy quantifiers in the RegularExpressionProtection policy | https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/greedy-quantifiers |
| Policy | Cache error responses | [caching-error.md](./caching-error.md) |
| Policy | Store data greater than 256 KB size in cache | https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/caching-large |
| Policy | Invoke MessageLogging multiple times in an API proxy | https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/messagelogging-multiple-times |
| Policy | High-cardinality identifiers in Quota policy | https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/high-cardinality-identifiers-quota-policy |
| Policy | Configure non-distributed quota | [non-distributed-quota.md](./non-distributed-quota.md) |
| Policy | Reuse a Quota policy | [reusing-quota.md](./reusing-quota.md) |
| Policy | Use the RaiseFault policy under inappropriate conditions | https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/raise-fault-conditions |
| Policy | Access multi-value HTTP headers incorrectly in an API Proxy | https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/multi-value-http-headers |
| Policy | Use Service Callout to invoke backend service in no target proxy | https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/service-callout-no-target |
| Generic | Invoke Management API calls from an API Proxy | [invoking-management.md](./invoking-management.md) |
| Generic | Invoke a proxy within a proxy using custom code or as a target | https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/proxy-within-proxy |
| Generic | Manage Apigee resources without using source control management | https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/no-source-control |
| Generic | Load Balance with a single target server with MaxFailures set to a non-zero value | https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/load-balancing-maxfailures |
| Generic | Access the request/response payload when streaming is enabled | https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/payload-with-streaming |
| Generic | Define multiple ProxyEndpoints in an API Proxy | https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/multiple-proxyendpoints |
| Backend | Allow a slow backend | https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/slow-backend |
| Backend | Disable HTTP persistent (reusable keep-alive) connections | https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/disable-persistent-connections |

## Notes

- Only the antipatterns whose links are relative are written up in this category; the others are listed with the official URL.
- The source also offers "The Book of Apigee Antipatterns v2.0 (PDF)" as an eBook download: https://docs.apigee.com/files/Apigee_Edge_Antipatterns_2_0.pdf
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/non-distributed-quota (the best-practice Quota block).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/intro (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [invoking-management.md](./invoking-management.md)
- [wait-for-complete.md](./wait-for-complete.md)
- [reusing-quota.md](./reusing-quota.md)
- [non-distributed-quota.md](./non-distributed-quota.md)
- [caching-error.md](./caching-error.md)
- [oauth-long-expiration.md](./oauth-long-expiration.md)
