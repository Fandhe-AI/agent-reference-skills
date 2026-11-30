---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/response-cache-policy
---

# ResponseCache policy

The ResponseCache policy caches data from a backend resource, reducing the number of requests to the resource, and returns cached responses for repeated requests to the same URI. It applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). It is an *Extensible policy*; use might have cost or utilization implications depending on your Apigee license.

## Signature / Usage

### 10-minute cache

Cached responses are kept for 10 minutes, keyed on the query parameter `w`.

```xml
<ResponseCache name="ResponseCache">
    <CacheKey>
        <KeyFragment ref="request.queryparam.w" />
    </CacheKey>
    <ExpirySettings>
        <TimeoutInSeconds>600</TimeoutInSeconds>
    </ExpirySettings>
</ResponseCache>
```

### Skip cache lookup

When the `<SkipCacheLookup>` condition (evaluated in the request path) is true, the lookup is skipped and the cache is refreshed.

```xml
<ResponseCache name="ResponseCache">
    <CacheKey>
        <KeyFragment ref="request.queryparam.w" />
    </CacheKey>
    <!-- Explicitly refresh the cached response -->
    <SkipCacheLookup>request.header.bypass-cache = "true"</SkipCacheLookup>
    <ExpirySettings>
        <TimeoutInSeconds>600</TimeoutInSeconds>
    </ExpirySettings>
</ResponseCache>
```

### Element reference

```xml
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<ResponseCache async="false" continueOnError="false" enabled="true" name="Response-Cache-1">
    <DisplayName>Response Cache 1</DisplayName>
    <Properties/>
    <CacheKey>
        <Prefix/>
        <KeyFragment ref="request.uri" />
    </CacheKey>
    <Scope>Exclusive</Scope>
    <ExpirySettings>
        <ExpiryDate/>
        <TimeOfDay/>
        <TimeoutInSeconds ref="flow.variable.here">300</TimeoutInSeconds>
    </ExpirySettings>
    <CacheResource>cache_to_use</CacheResource>
    <CacheLookupTimeoutInSeconds/>
    <ExcludeErrorResponse/>
    <SkipCacheLookup/>
    <SkipCachePopulation/>
    <UseAcceptHeader/>
    <UseResponseCacheHeaders/>
</ResponseCache>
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
| `<CacheKey>` | Unique pointer to cached data; limited to 2 KB. Contains `<Prefix>` and `<KeyFragment>`. | N/A | Required | N/A |
| `<CacheKey>/<KeyFragment>` | Value included in the key; literal, or from a variable via the `ref` attribute (string, optional). All fragments plus the prefix are concatenated. | N/A | Optional | N/A |
| `<CacheKey>/<Prefix>` | Cache key prefix; overrides `<Scope>`. | N/A | Optional | String |
| `<CacheLookupTimeoutInSeconds>` | Seconds after which an unsuccessful lookup counts as a cache miss; flow resumes on the cache-miss path. | 30 | Optional | Integer |
| `<CacheResource>` | Cache to store messages in; omit to use the included shared cache. Name it if you want to clear entries administratively. | N/A | Optional | String |
| `<ExcludeErrorResponse>` | `true` excludes error responses from caching; `false` caches responses with any status code. Status codes 200 to 205 are still cached when `true`. | true | Optional | Boolean |
| `<ExpirySettings>` | When an entry expires. `<TimeoutInSeconds>` overrides `<TimeOfDay>` and `<ExpiryDate>`. | N/A | Required | N/A |
| `<ExpirySettings>/<ExpiryDate>` | Expiry date in the form `mm-dd-yyyy`; `ref` (string, optional) names a variable. | N/A | Optional | String |
| `<ExpirySettings>/<TimeOfDay>` | Expiry time in `HH:mm:ss` (24-hour clock); `ref` names a variable. Default locale and time zone depend on where the code runs. | N/A | Optional | String |
| `<ExpirySettings>/<TimeoutInSeconds>` | Seconds until expiry; `ref` names a variable. Provide a default value in case the variable has no value. | N/A | Optional | String |
| `<ExpirySettings>/<TimeoutInSec>` | Deprecated; use `TimeoutInSeconds`. If both are present, `TimeoutInSeconds` is used. | N/A | Deprecated | N/A |
| `<Scope>` | Enumeration for the key prefix when no `<Prefix>` is given. | `Exclusive` | Optional | String |
| `<SkipCacheLookup>` | Condition; when true at runtime, lookup is skipped and the cache is refreshed. | N/A | Optional | String |
| `<SkipCachePopulation>` | Condition; when true, the write to the cache is skipped (for example `response.status.code >= 400`). | N/A | Optional | String |
| `<UseAcceptHeader>` | `true` appends values of the `Accept`, `Accept-Encoding`, `Accept-Language` and `Accept-Charset` request headers to the cache key. | false | Optional | Boolean |
| `<UseResponseCacheHeaders>` | `true` considers `Cache-Control s-maxage`, `Cache-Control max-age` and `Expires` when setting the TTL, comparing them with `<ExpirySettings>`. | false | Optional | Boolean |

### `<Scope>` values

| Scope Value | Description |
|---|---|
| `Global` | Key shared across all API proxies in the environment; prefix `orgName__envName__`. |
| `Application` | API proxy name prefix: `orgName__envName__apiProxyName`. |
| `Proxy` | ProxyEndpoint prefix: `orgName__envName__apiProxyName__proxyEndpointName`. |
| `Target` | TargetEndpoint prefix: `orgName__envName__apiProxyName__targetEndpointName`. |
| `Exclusive` | Default; most specific, minimal risk of collisions. ProxyEndpoint: `ApiProxyName_ProxyEndpointName`; TargetEndpoint: `ApiProxyName_TargetName`. Example: `apifactory__test__weatherapi__default__apiAccessToken`. |

### Flow variables

| Variables | Type | Permission | Description |
|---|---|---|---|
| `responsecache.{policy_name}.cachename` | String | Read-Only | Returns the cache used in the policy |
| `responsecache.{policy_name}.cachekey` | String | Read-Only | Returns the key used |
| `responsecache.{policy_name}.cachehit` | Boolean | Read-Only | True if the policy execution is successful |
| `responsecache.{policy_name}.invalidentry` | Boolean | Read-Only | True if the cache entry in not valid |

### Deployment errors

Error code prefix: N/A. The policy throws no runtime errors; fault variables and example error response: N/A.

| Error name | Cause |
|---|---|
| `InvalidTimeout` | `<CacheLookupTimeoutInSeconds>` is set to a negative number. |
| `InvalidCacheResourceReference` | `<CacheResource>` names a cache that does not exist in the target environment. |
| `ResponseCacheStepAttachmentNotAllowedReq` | The same policy is attached to multiple request paths within any flows of the proxy. |
| `ResponseCacheStepAttachmentNotAllowedResp` | The same policy is attached to multiple response paths within any flows of the proxy. |
| `InvalidMessagePatternForErrorCode` | `<SkipCacheLookup>` or `<SkipCachePopulation>` contains an invalid condition. |
| `CacheNotFound` | The named cache has not been created on a specific Message Processor component. |

## Notes

- Attach this policy at most once in the proxy request flow and once in the response flow; it cannot be used in a shared flow.
- The maximum size of each cached object is 256 KB.
- With `<UseResponseCacheHeaders>` true, Apigee uses the lowest of the header-derived value and `<ExpirySettings>`; `s-maxage` takes precedence over `max-age`. Example: `max-age` 300, `Expires` in three days and `TimeoutInSeconds` 600 gives a TTL from `max-age`.
- Cache and KVM data are always encrypted (Apigee and Apigee hybrid version 1.4 and later).
- Deprecated: the Apigee hybrid supported-platforms page (https://docs.cloud.google.com/apigee/docs/hybrid/supported-platforms, retrieved 2026-11-30) says "The official EOL dates for Apigee hybrid versions 1.13 and older have been reached." The hybrid 1.4 minimum version above is kept as in the source.
- The source also shows a video, antipattern and best-practice links, and per-error "Fix" links (their link text is empty in the twin); the example request URLs are omitted.
- Distance: the general purpose PopulateCache / LookupCache / InvalidateCache policies are on separate pages; this policy is for backend responses.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/response-cache-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the `<UseAcceptHeader>` element reference and the cache-key section say the cache key is appended with values from "response Accept headers", while the same element reference says "Apigee uses the `Accept`, `Accept-Encoding`, `Accept-Language` and `Accept-Charset` request headers when calculating the cache key." The table above follows the request-header sentence.

## Related

- [lookup-cache-policy.md](./lookup-cache-policy.md)
- [populate-cache-policy.md](./populate-cache-policy.md)
- [working-cachekeys.md](./working-cachekeys.md)
- InvalidateCache policy: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/invalidate-cache-policy
- Cache internals: https://docs.cloud.google.com/apigee/docs/api-platform/cache/cache-internals
