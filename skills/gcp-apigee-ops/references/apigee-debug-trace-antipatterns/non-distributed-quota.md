---
source: https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/non-distributed-quota
---

# Antipattern: non-distributed quota

An API proxy request can be served by one or more distributed Message Processors. If the Quota policy is not distributed, each Message Processor keeps its own count, so the quota is likely exceeded. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately).

## Signature / Usage

### Antipattern

The policy should allow 100 requests per hour in total, but with two Message Processors serving requests (each keeping its own count, `quota_count_mp1` and `quota_count_mp2`), each allows 100 requests separately: a total of 200 requests are processed instead of 100.

```xml
<Quota name="CheckTrafficQuota">
  <Interval>1</Interval>
  <TimeUnit>hour</TimeUnit>
  <Allow count="100"/>
</Quota>
```

### Best practice

Set `<Distributed>` to `true` so a common counter tracks requests across all Message Processors.

```xml
<Quota name="CheckTrafficQuota">
  <Interval>1</Interval>
  <TimeUnit>hour</TimeUnit>
  <Distributed>true</Distributed>
  <Allow count="100"/>
</Quota>
```

## Options / Props

| Element | Role in the example |
|---------|---------------------|
| `<Interval>` / `<TimeUnit>` | Quota window (1 hour) |
| `<Allow count="100"/>` | Allowed request count |
| `<Distributed>` | `true` makes one counter shared by all Message Processors |

### Impact

| Effect |
|--------|
| Defeats the purpose of the quota configuration |
| Backend servers can be stressed by higher than expected traffic |
| Backend servers can become unresponsive to newer API requests, leading to 503 errors |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/non-distributed-quota (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The Quota policy reference itself belongs to `gcp-apigee`.

## Related

- [reusing-quota.md](./reusing-quota.md)
- [antipatterns-overview.md](./antipatterns-overview.md)
