---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/lookup-cache-policy
---

# LookupCache policy

The LookupCache policy configures how cached values are retrieved at runtime, for general purpose short-term caching. It is used with the PopulateCache policy (writing) and the InvalidateCache policy (invalidating). It applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). It is an *Extensible policy*; use might have cost or utilization implications depending on your Apigee license. To cache backend responses, see the ResponseCache policy.

## Signature / Usage

A shared cache is included by default; omit `<CacheResource>` to use it.

```xml
<LookupCache async="false" continueOnError="false" enabled="true" name="Lookup-Cache-1">
    <DisplayName>Lookup Cache 1</DisplayName>
    <CacheKey>
        <Prefix/>
        <KeyFragment ref=""/>
    </CacheKey>
    <!-- Omit this element if you're using the included shared cache. -->
    <CacheResource/>
    <CacheLookupTimeoutInSeconds/>
    <Scope>Exclusive</Scope>
    <AssignTo>flowVar</AssignTo>
</LookupCache>
```

Cache key example (result `UserToken__apiAccessToken__<value_of_client_id>`):

```xml
<CacheKey>
    <Prefix>UserToken</Prefix>
    <KeyFragment>apiAccessToken</KeyFragment>
    <KeyFragment ref="request.queryparam.client_id" />
</CacheKey>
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
| `<AssignTo>` | Writable variable that receives the cache entry; not set if nothing is retrieved. | N/A | Required | String |
| `<CacheKey>` | Unique pointer to cached data (`<Prefix>`, `<KeyFragment>`). | N/A | Required | N/A |
| `<CacheKey>/<KeyFragment>` | Value in the key; literal or via `ref` (string, optional; not for literal values). | N/A | Optional | N/A |
| `<CacheKey>/<Prefix>` | Key prefix; overrides any `<Scope>`. | N/A | Optional | String |
| `<CacheLookupTimeoutInSeconds>` | Seconds after which an unsuccessful lookup is a cache miss; flow resumes on the cache-miss path. | 12 | Optional | Integer |
| `<CacheResource>` | Cache to use; omit entirely if this policy and the matching PopulateCache and InvalidateCache policies use the shared cache. | N/A | Optional | String |
| `<Scope>` | Enumeration for the key prefix when no `<Prefix>` is given. | `Exclusive` | Optional | String |

### `<Scope>` values

| Scope Value | Description |
|---|---|
| `Global` | Shared across all API proxies in the environment; prefix `orgName__envName__`. Example: `apifactory__test__apiAccessToken`. |
| `Application` | API proxy name prefix: `orgName__envName__applicationName`. |
| `Proxy` | ProxyEndpoint prefix: `orgName__envName__applicationName__proxyEndpointName`. |
| `Target` | TargetEndpoint prefix: `orgName__envName__applicationName__targetEndpointName`. |
| `Exclusive` | Default; most specific. ProxyEndpoint: `ApiProxyName_ProxyEndpointName`; TargetEndpoint: `ApiProxyName_TargetName`. Example: `apifactory__test__weatherapi__default__apiAccessToken`. |

### Flow variables

| Variables | Type | Permission | Description |
|---|---|---|---|
| `lookupcache.{policy-name}.cachename` | String | Read-Only | Returns the cache name used in the policy. |
| `lookupcache.{policy-name}.cachekey` | String | Read-Only | Returns the key used. |
| `lookupcache.{policy-name}.cachehit` | Boolean | Read-Only | True if the policy found a value for the specified cache key. |
| `lookupcache.{policy-name}.assignto` | String | Read-Only | Returns the variable to which cache is assigned. |

### Deployment errors

Error code prefix: N/A. No runtime errors; fault variables and example error response: N/A.

| Error name | Cause |
|---|---|
| `InvalidCacheResourceReference` | `<CacheResource>` names a cache that does not exist in the target environment. |
| `InvalidTimeout` | `<CacheLookupTimeoutInSeconds>` is a negative number. |
| `CacheNotFound` | The named cache has not been created on a specific Message Processor component. |

## Notes

- To retrieve a value written by a PopulateCache policy, the LookupCache `<CacheKey>` and `<Scope>` elements must be configured the same way as in that policy.
- If no value is retrieved, the `<AssignTo>` variable is not set.
- In the source, the `Application` / `Proxy` / `Target` / `Exclusive` rows use `applicationName` where the other cache pages use `apiProxyName`; kept as written.
- The source also shows no policy-attached error response (none exists).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/lookup-cache-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [populate-cache-policy.md](./populate-cache-policy.md)
- [response-cache-policy.md](./response-cache-policy.md)
- [working-cachekeys.md](./working-cachekeys.md)
- InvalidateCache policy: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/invalidate-cache-policy
- General purpose caching: https://docs.cloud.google.com/apigee/docs/api-platform/cache/optimize-performance-using-cache
