---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/working-cachekeys
---

# Working with cache keys

Cache keys make cached value identifiers unique, so you get out the same data you put in. They are used with the PopulateCache, LookupCache, InvalidateCache and ResponseCache policies, and the key is composed the same way in all of them. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately).

## Signature / Usage

Apigee composes the key from a prefix part and a fragment part separated by a double underscore: `PREFIX_PART__FRAGMENT_PART`. The prefix comes from `<Scope>`, or from `<CacheKey>/<Prefix>` if present; the fragment part joins every `<KeyFragment>` value with double underscores.

### Prefix and fragments

With the following configuration (result: `system1__apiAccessToken__application/json__bar` when `request.header.Content-Type` is `application/json`):

```xml
<CacheKey>
  <Prefix>system1</Prefix>
  <KeyFragment>apiAccessToken</KeyFragment>
  <KeyFragment ref="request.header.Content-Type" />
  <KeyFragment>bar</KeyFragment>
</CacheKey>
```

### Dynamic fragments

```text
<KeyFragment ref="request.header.Content-Type"/>
```

### Keys from query parameters

URL used in the example:

```text
http://myaccount.apigee.net/mydata?param1=value1&param2=value2
```

Adapted (not in the official docs): the closing tag `<CacheKey>` is written as `</CacheKey>` so the XML is well-formed.

```xml
<CacheKey>
    <KeyFragment ref="request.queryparam.param1" />
    <KeyFragment ref="request.queryparam.param2" />
</CacheKey>
```

The key then includes the values concatenated: `prefix_part__value1__value2`.

### Global scope prefix

With organization `mycompany` and environment `prod`, scope `Global` prepends:

```text
mycompany__prod__[FRAGMENT_PART]
```

## Options / Props

### Key elements

| Cache Configuration Element | Description |
|---|---|
| `<Scope>` or `<CacheKey>` / `<Prefix>` | Prefix for the final key. `<Scope>` enumerates predefined values; `<CacheKey>/<Prefix>` overrides `<Scope>` with a fixed value of your own. |
| `<CacheKey>` / `<KeyFragment>` | One or more elements forming the unique identifier; values are static literals or set from variables. |

### Scope and prefix examples

Assumes revision 16 of proxy `weatherapi` in organization `mycompany`, environment `prod`, proxyEndpoint `default`, with the cache policy attached in the proxyEndpoint. Fragments are `hello` and `world`.

| Scope / Prefix | Result |
|---|---|
| `Global` | `mycompany__prod__hello__world` |
| `Exclusive` | `mycompany__prod__weatherapi__16__default__hello__world` |
| `Exclusive` with `<Prefix>system1</Prefix>` | `system1__hello__world` (the `<Prefix>` overrides `<Scope>`) |

## Notes

- In ResponseCache, one configuration defines the key for both caching and retrieval. In PopulateCache and LookupCache, each policy must have identical `<CacheKey>` elements so a retrieved value matches the one stored.
- The ResponseCache policy can optionally append values of the `Accept`, `Accept-Encoding`, `Accept-Language` and `Accept-Charset` request headers to the key (`<UseAcceptHeader>`).
- Source inconsistency: this page says the ResponseCache policy can append "values from the response Accept header", while the `<UseAcceptHeader>` element reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/response-cache-policy#UseAcceptHeader, retrieved 2026-11-30) says "Apigee uses the `Accept`, `Accept-Encoding`, `Accept-Language` and `Accept-Charset` request headers when calculating the cache key." The note above follows the element reference.
- A shared scope or prefix lets one InvalidateCache policy call invalidate every value sharing that prefix.
- `request.querystring` inserts the whole parameter string literally; if parameter order varies between requests (`param1=value1&param2=value2` vs `param2=value2&param1=value1`) the keys differ.
- `<Scope>` values range from broad to narrow (`Global` to `Exclusive`); `Exclusive` is the default and has minimal risk of namespace collisions.
- Source inconsistency: this page gives the `Exclusive` prefix as `orgName__envName__apiProxyName__deployedRevisionNumber__nameof(proxyEndpoint|targetEndpoint)__[serializedCacheKey]` (including the deployed revision number), while the policy reference pages describe it as `orgName__envName__apiProxyName__proxy|TargetName__[serializedCacheKey]` without a revision; both kept as written. The twin's `proxyNameITargetName` spelling on the policy pages is likewise left verbatim.
- Corrected from the official docs: the twin shows `<CacheKey>` instead of `</CacheKey>` as the closing tag in the query-parameter example (and in the `myprefix` example, the `Global` / `Exclusive` result-table cells, which are not reproduced here).
- Omitted: the `myprefix` example (`myprefix__hello__world`) and the table-cell examples, kept as inline results only.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/working-cachekeys (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [populate-cache-policy.md](./populate-cache-policy.md)
- [lookup-cache-policy.md](./lookup-cache-policy.md)
- [response-cache-policy.md](./response-cache-policy.md)
- InvalidateCache policy: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/invalidate-cache-policy
