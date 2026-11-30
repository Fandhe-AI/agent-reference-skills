---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/populate-cache-policy
---

# PopulateCache policy

The PopulateCache policy configures how values are written to a short-term general-purpose cache at runtime. It is used with the LookupCache policy (reading) and the InvalidateCache policy (invalidating). It applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). It is an *Extensible policy*; use might have cost or utilization implications depending on your Apigee license. To cache backend responses, see the ResponseCache policy.

## Signature / Usage

```xml
<PopulateCache async="false" continueOnError="false" enabled="true" name="Populate-Cache-1">
    <DisplayName>Populate Cache 1</DisplayName>
    <Properties/>
    <CacheKey>
        <Prefix/>
        <KeyFragment ref=""/>
    </CacheKey>
    <!-- Omit this element if you're using the included shared cache. -->
    <CacheResource/>
    <Scope>Exclusive</Scope>
    <ExpirySettings>
        <TimeoutInSeconds>300</TimeoutInSeconds>
    </ExpirySettings>
    <Source>flowVar</Source>
</PopulateCache>
```

### Cache key example

Result: `UserToken__apiAccessToken__<value_of_client_id>`.

```xml
<CacheKey>
    <Prefix>UserToken</Prefix>
    <KeyFragment>apiAccessToken</KeyFragment>
    <KeyFragment ref="request.queryparam.client_id" />
</CacheKey>
```

### Example fault rule

Adapted (not in the official docs): the outer condition names `Populate-Cache-1`, the policy defined on this page, instead of `POP-CACHE-1`.

```xml
<FaultRule name="Populate Cache Fault">
    <Step>
        <Name>AM-EntryCannotBeCached</Name>
        <Condition>(fault.name Matches "EntryCannotBeCached") </Condition>
    </Step>
    <Condition>(populatecache.Populate-Cache-1.failed = true) </Condition>
</FaultRule>
```

### Example error response

```json
{
  "fault": {
    "faultstring": "[entry] can not be cached. Only serializable entries are cached.",
    "detail": {
      "errorcode": "steps.populatecache.EntryCannotBeCached"
    }
  }
}
```

## Options / Props

### Policy attributes

| Attribute | Description | Default | Presence |
|---|---|---|---|
| `name` | Internal policy name: letters, numbers, spaces, hyphens, underscores, periods; max 255 characters. | N/A | Required |
| `continueOnError` | `false` returns an error when the policy fails; `true` continues flow execution. | false | Optional |
| `enabled` | `true` enforces the policy; `false` turns it off. | true | Optional |
| `async` | This attribute is deprecated. | false | Deprecated |

### Elements

| Element | Description | Default | Presence | Type |
|---|---|---|---|---|
| `<DisplayName>` | Natural-language label in the proxy editor. | Value of `name` | Optional | String |
| `<CacheKey>` | Unique pointer to cached data; limited to 2 KB. | N/A | Required | N/A |
| `<CacheKey>/<KeyFragment>` | Value in the key; literal or via `ref` (string, optional; not for literal values). | N/A | zero or more | N/A |
| `<CacheKey>/<Prefix>` | Fixed key prefix; overrides any `<Scope>`. | N/A | Optional | String |
| `<CacheResource>` | Cache to use; omit entirely if this policy and the matching LookupCache and InvalidateCache policies use the shared cache. | N/A | Optional | String |
| `<ExpirySettings>` | When the entry expires; use exactly one child element. | N/A | Required | N/A |
| `<Scope>` | Enumeration for the key prefix when no `<Prefix>` is given. | `Exclusive` | Optional | String |
| `<Source>` | Variable whose value is written to the cache. | N/A | Required | String |

### `<ExpirySettings>` child elements

| Child Element | Description |
|---|---|
| `<TimeoutInSeconds>` | Seconds after which the entry expires; replaces the now-deprecated `TimeoutInSec`. |
| `<ExpiryDate>` | Expiry date as `mm-dd-yyyy`. If the date is in the past, the policy applies the maximum time-to-live to the entry; this maximum is 30 days. |
| `<TimeOfDay>` | Expiry time as `HH:mm:ss` on a 24-hour clock, in the UTC time zone (ISO 8601 notation), for example 14:30:00. |

If several are specified, the order of precedence is `TimeoutInSeconds`, `ExpiryDate`, `TimeOfDay`. With the optional `ref` attribute on a child element, the value is read from the named variable; if the variable is not defined, the literal text of the element is used.

### `<Scope>` values

| Scope Value | Description |
|---|---|
| `Global` | Shared across all API proxies in the environment; prefix `orgName__envName__`. Example: `apifactory__test__apiAccessToken`. |
| `Application` | API proxy name prefix: `orgName__envName__apiProxyName`. |
| `Proxy` | ProxyEndpoint prefix: `orgName__envName__apiProxyName__proxyEndpointName`. |
| `Target` | TargetEndpoint prefix: `orgName__envName__apiProxyName__targetEndpointName`. |
| `Exclusive` | Default; most specific. ProxyEndpoint: `ApiProxyName_ProxyEndpointName`; TargetEndpoint: `ApiProxyName_TargetName`. Example: `apifactory__test__weatherapi__default__apiAccessToken`. |

### Runtime errors

| Fault code | HTTP Status | Occurs when |
|---|---|---|
| `policies.populatecache.EntryCannotBeCached` | `500` | An entry cannot be cached. The message object being cached is not an instance of a class that is Serializable. |

### Deployment errors

| Error name | Cause |
|---|---|
| `InvalidCacheResourceReference` | `<CacheResource>` names a cache that does not exist in the target environment. |
| `CacheNotFound` | The cache specified in `<CacheResource>` does not exist. |

### Fault variables

| Variables | Where | Example |
|---|---|---|
| `fault.name="fault_name"` | `fault_name` is the last part of the fault code from the Runtime errors table. | `fault.name = "EntryCannotBeCached"` |
| `populatecache.policy_name.failed` | `policy_name` is the user-specified name of the policy that threw the fault. | `populatecache.POP-CACHE-1.failed = true` |

## Notes

- `<Source>`: JSON objects are stored only in the in-memory cache (L1); to cache them in the persistent cache (L2), serialize them to a string first.
- Cache limits (name and value size, number of caches, items per cache, expiration) apply: see https://docs.cloud.google.com/apigee/docs/api-platform/reference/limits
- Cache and KVM data are always encrypted (Apigee and Apigee hybrid version 1.4 and later).
- Deprecated: the Apigee hybrid supported-platforms page (https://docs.cloud.google.com/apigee/docs/hybrid/supported-platforms, retrieved 2026-11-30) says "The official EOL dates for Apigee hybrid versions 1.13 and older have been reached." The hybrid 1.4 minimum version above is kept as in the source.
- Source inconsistency: the Runtime errors table lists the fault code `policies.populatecache.EntryCannotBeCached`, while the example error response shows `"errorcode": "steps.populatecache.EntryCannotBeCached"`; both kept as written.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/populate-cache-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the fault rule's outer condition `populatecache.POP-CACHE-1.failed` names no policy on this page; it now uses `populatecache.Populate-Cache-1.failed` for the policy defined above. Replace it with the name of the PopulateCache policy you handle. The fault variables table keeps the source's example name `POP-CACHE-1`.

## Related

- [lookup-cache-policy.md](./lookup-cache-policy.md)
- [response-cache-policy.md](./response-cache-policy.md)
- [working-cachekeys.md](./working-cachekeys.md)
- InvalidateCache policy: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/invalidate-cache-policy
- Cache internals: https://docs.cloud.google.com/apigee/docs/api-platform/cache/cache-internals
