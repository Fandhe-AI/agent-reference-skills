---
source: https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/caching-error
---

# Antipattern: caching error responses

By default the ResponseCache policy caches HTTP responses with any possible status code, so both success and error responses can be cached. Caching error responses without thought can keep serving errors after the backend has recovered. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately).

## Signature / Usage

### Antipattern: default configuration

Adapted (not in the official docs): `<Key Fragment ref="request.uri" />` was not well-formed XML and is written as `<KeyFragment ref="request.uri" />`, the element name the source uses in its best-practice example.

```xml
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<ResponseCache async="false" continueOnError="false" enabled="true" name="TargetServerResponseCache">
  <DisplayName>TargetServer ResponseCache</DisplayName>
  <CacheKey>
    <KeyFragment ref="request.uri" /></CacheKey>
    <Scope>Exclusive</Scope>
    <ExpirySettings>
      <TimeoutInSec ref="flow.variable.here">600</TimeoutInSec>
    </ExpirySettings>
  <CacheResource>targetCache</CacheResource>
</ResponseCache>
```

### Best practice: exclude error responses

With `<ExcludeErrorResponse>` set to `true`, only responses with the default success codes 200 to 205 (unless the success codes are modified) are cached.

Adapted (not in the official docs): `TimeoutinSec` is written as `TimeoutInSec`, the spelling the source uses in its default-configuration example.

```xml
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<ResponseCache async="false" continueOnError="false" enabled="true" name="TargetServerResponseCache">
  <DisplayName>TargetServerResponseCache</DisplayName>
  <CacheKey>
    <KeyFragment ref="request.uri" />
  </CacheKey>
  <Scope>Exclusive</Scope>
  <ExpirySettings>
    <TimeoutInSec ref="flow.variable.here">600</TimeoutInSec>
  </ExpirySettings>
  <CacheResource>targetCache</CacheResource>
  <ExcludeErrorResponse>true</ExcludeErrorResponse>
</ResponseCache>
```

## Options / Props

### Scenarios

| Scenario | Cause | Problem |
|----------|-------|---------|
| 1: temporary backend or resource failure | A temporary network glitch, a busy backend, a temporarily removed resource, slow processing | Failures last an unknown time; cached errors continue after the fix |
| 2: protracted or fixed failure | A resource unavailable for 1 hour, or a backend unavailable for 24 hours | Expiration can be set to match, but the policy must then be modified once the backend is back, or one-off failures get cached (scenario 1) |

### Elements

| Element | Role |
|---------|------|
| `<ExcludeErrorResponse>` | `true` prevents error responses from being cached |
| `<ExpirySettings>` | Cache expiration; keep it no longer than the time a known failure lasts if you must cache errors |

## Notes

- Apigee does not recommend caching 5xx responses from backend servers.
- If you must cache error responses, do it only if you are absolutely sure the failure is not brief or temporary, set the expiration to no longer than the failure, and omit `<ExcludeErrorResponse>`. After the failure is fixed, remove or disable the ResponseCache policy; otherwise error responses for temporary failures may get cached.
- Impact: error responses are sent after the problem is resolved, and users may spend a lot of effort troubleshooting without knowing it is cached errors.
- Corrected from the official docs: the default-configuration example had `<Key Fragment ref="request.uri" />`; the best-practice example had `<TimeoutinSec ref="flow.variable.here">600</TimeoutinSec>`. The element names used here are the ones the source writes in its other example; the ResponseCache policy reference belongs to `gcp-apigee`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/caching-error (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [antipatterns-overview.md](./antipatterns-overview.md)
