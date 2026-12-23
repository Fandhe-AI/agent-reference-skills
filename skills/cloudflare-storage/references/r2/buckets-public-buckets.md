---
source: https://developers.cloudflare.com/r2/buckets/public-buckets/
---

# Public buckets

Expose R2 bucket contents to the Internet via a custom domain or a Cloudflare-managed `r2.dev` subdomain. Buckets are never public by default.

## Signature / Usage

Custom domain (dashboard): bucket **Settings** > **Custom Domains** > **Add** > enter domain > **Continue** > review DNS record > **Connect Domain**.

Custom domain TLS settings are edited via the R2 custom domain settings API with the optional `minTLS` and `ciphers` parameters in the request body.

```txt
Public development URL (non-production): bucket Settings > Public Development URL > Enable > type "allow"
```

## Notes

- HTTP protocol support: R2 custom domains support HTTP/1.1 and HTTP/2. R2 enables HTTP/2 by default when you connect a custom domain. Turning off the zone-level HTTP/2 setting does not turn off HTTP/2 for R2 custom domains, and turning on the zone-level HTTP/3 setting does not enable HTTP/3 for them. The R2 dashboard and public R2 API do not provide a setting to turn HTTP/2 on or off. Source: https://developers.cloudflare.com/r2/buckets/public-buckets/ (cloudflare-docs production `71961e3c3c7862e3c5f3cad99e20e1c41f1a3466`, retrieved 2026-12-24).
- Custom domain: use Cloudflare Cache (Smart Tiered Cache recommended); by default only certain file types are cached, so set a Cache Everything page rule to cache all files. WAF custom rules, caching, access controls, and Bot Management require a custom domain and are not available on `r2.dev`.
- Access control for custom domains: Cloudflare Zero Trust Access and WAF Token Authentication. Disable the `r2.dev` public access when using WAF or Access, otherwise the bucket stays public via `r2.dev`.
- Caching and access policies: Access policies and WAF rules are checked before the cache, but they are not part of the cache key. Cloudflare caches responses to authorized requests like any other response, including objects with a default cached file extension (such as `.pdf` or `.png`) that have no `Cache-Control` header. If you later remove the Access application, anyone can read those cached responses until they expire; if you loosen the policy, newly allowed users can read them too, including versions you have since overwritten or deleted.
- To keep protected objects out of the cache, set `Cache-Control: private` or `no-store` on them and make sure no Cache Rule or Page Rule overrides it. The new header does not change responses that are already cached. To remove or loosen a policy safely: set the header, [purge the cache](https://developers.cloudflare.com/cache/how-to/purge-cache/), and only then change the policy.
- The domain must be a zone in the same account as the bucket. Non-Cloudflare domains need a partial (CNAME) setup. Enterprise zones: release the zone hold before adding the custom domain.
- Status goes from **Initializing** to **Active** in a few minutes; use **Retry connection** if stuck.
- **Disable domain** stops requests through that domain from reaching the bucket but keeps it connected; **Remove domain** disconnects it and removes the CNAME record.
- Disabling a domain does not purge Cloudflare Cache: responses already cached for the domain continue to be served until they expire, or longer if the objects set `stale-while-revalidate`. To stop serving them immediately, [purge the cache by hostname](https://developers.cloudflare.com/cache/how-to/purge-cache/purge-by-hostname/) after you disable the domain.
- Removing a domain does not purge Cloudflare Cache either. Before you connect the domain again (to this bucket or another one) or point the hostname at any other origin, purge the cache by hostname.
- `r2.dev` is rate-limited and for development only. Do not CNAME to the `r2.dev` subdomain (unsupported access path). Disable with **Public Development URL** > **Disable** > type `disallow`.
- Public buckets do not list bucket contents at the root of the (sub)domain.
- To test public object access on your machine, use the local public bucket endpoint (`/cdn-cgi/local/r2/public/<BUCKET_ID>/<KEY>`, see `local-development.md`). It does not require enabling public access on a deployed bucket.

## Related

- [Local development](./local-development.md)
- [CORS](./buckets-cors.md)
- [Create new buckets](./buckets-create.md)
- [Data Access Logs](./buckets-data-access-logs.md)
