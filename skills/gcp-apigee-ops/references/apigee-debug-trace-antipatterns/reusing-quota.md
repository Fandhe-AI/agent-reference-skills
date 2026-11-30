---
source: https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/reusing-quota
---

# Antipattern: reusing a Quota policy

If a Quota policy is reused (in the same or different flows, or in different target endpoints of an API proxy), the quota counter is decremented each time the policy executes, wherever it is used, so Quota violation errors appear earlier than expected for the interval. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately).

## Signature / Usage

### Antipattern

Example proxy "TestTargetServerQuota" routes `/target-us` to `target-US.somedomain.com` and `/target-eu` to `target-EU.somedomain.com`, each meant to allow 10 requests per minute, with one shared policy:

```xml
<Quota name="Quota-Minute-Target-Server">
  <Interval>1</Interval>
  <TimeUnit>minute</TimeUnit>
  <Distributed>true</Distributed>
  <Allow count="10"/>
</Quota>
```

The policy is used in the PreFlow of both target endpoints (shown for "Target-US"):

```xml
<TargetEndpoint name="Target-US">
  <PreFlow name="PreFlow">
    <Request>
      <Step>
        <Name>Quota-Minute-Target-Server</Name>
      </Step>
    </Request>
  </PreFlow>
  <HTTPTargetConnection>
    <URL>http://target-us.somedomain.com</URL>
  </HTTPTargetConnection>
</TargetEndpoint>
```

After 10 requests in 30 seconds (4 to `/target-us`, 6 to `/target-eu`), an 11th request to `/target-us` at about 32 seconds gets a Quota violation error, because a single counter tracks both endpoints.

### Best practice 1: one policy, separate counters with `<Identifier>`

```xml
<Quota name="Quota-Minute-Target-Server">
  <Interval>1</Interval>
  <TimeUnit>minute</TimeUnit>
  <Allow count="10"/>
  <Identifier ref="request.header.target_id"/>
  <Distributed>true</Distributed>
</Quota>
```

With header `target_id` equal to `US` requests go to "Target-US", with `EU` to "Target-EU"; separate counters are kept per `<Identifier>` value.

### Best practice 2: a separate Quota policy per target endpoint

```xml
<Quota name="Quota-Minute-Target-Server-US">
  <Interval>1</Interval>
  <TimeUnit>minute</TimeUnit>
  <Distributed>true</Distributed>
  <Allow count="10"/>
</Quota>
```

```xml
<Quota name="Quota-Minute-Target-Server-EU">
  <Interval>1</Interval>
  <TimeUnit>minute</TimeUnit>
  <Distributed>true</Distributed>
  <Allow count="10"/>
</Quota>
```

```xml
<TargetEndpoint name="Target-EU">
  <PreFlow name="PreFlow">
    <Request>
      <Step>
        <Name>Quota-Minute-Target-Server-EU</Name>
      </Step>
    </Request>
    <Response/>
  </PreFlow>
  <HTTPTargetConnection>
    <URL>http://target-eu.somedomain.com</URL>
  </HTTPTargetConnection>
</TargetEndpoint>
```

## Options / Props

| Element | Role |
|---------|------|
| `<Identifier ref="...">` | Keeps a distinct counter per identifier value in a single Quota policy |
| `<Class>` | Alternative to `<Identifier>` for multiple unique counters |
| `<Distributed>` | `true` shares the counter across Message Processors |
| `<Allow count="10"/>` | 10 requests per minute in the example |

## Notes

- Impact: a fundamental mismatch of expectations, seen as quota limits being exhausted ahead of time.
- Source inconsistency: in the source's antipattern example for "Target-EU", the `<URL>` is `http://target-us.somedomain.com`, while the best-practice example uses `http://target-eu.somedomain.com`; the antipattern block is not shown here for that endpoint.
- The source's traffic-pattern table is malformed and is described in prose above.
- The Quota policy reference belongs to `gcp-apigee`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/reusing-quota (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [non-distributed-quota.md](./non-distributed-quota.md)
- [antipatterns-overview.md](./antipatterns-overview.md)
