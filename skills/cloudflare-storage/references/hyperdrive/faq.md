---
source: https://developers.cloudflare.com/hyperdrive/reference/faq/
---

# FAQ

Answers on Hyperdrive connectivity, caching, pricing, and limits.

## Signature / Usage

Two bindings to the same database for read-after-write consistency:

```jsonc
{
	"hyperdrive": [
		{ "binding": "HYPERDRIVE", "id": "<CACHE_ENABLED_CONFIG_ID>" },
		{ "binding": "HYPERDRIVE_CACHE_DISABLED", "id": "<CACHE_DISABLED_CONFIG_ID>" }
	]
}
```

Enable an uploaded CA or client (mTLS) certificate before you create or update a configuration that uses it:

```sh
cf hyperdrive mtls bind --mtls-certificate-id <CERTIFICATE_ID> --enabled
```

## Notes

- Source: https://developers.cloudflare.com/hyperdrive/reference/faq/ (cloudflare-docs production `71961e3c3c7862e3c5f3cad99e20e1c41f1a3466`, retrieved 2026-12-24).
- Why enable a certificate after uploading it: uploading stores it in your Cloudflare account but does not make it available to Hyperdrive; enabling deploys it to the Cloudflare network so configurations can reference it. Wrangler does not have a command for this step; if you use Wrangler, run the command with `npx cf`.
- IPs: Hyperdrive connects from Cloudflare's IP ranges, shared by all configurations and other Cloudflare products.
- D1: not supported, because D1 gives fast connectivity from Workers by design and needs no connection round trips; Hyperdrive targets traditional regional SQL databases over TCP.
- Placement: yes if a Worker makes multiple queries per request (20-30ms down to 1-3ms per query). Use `placement.region` for databases in AWS, GCP, or Azure; `placement.host` for databases hosted elsewhere.
- Cache invalidation: no; a matching read can return a cached result until `max_age` expires, and during `stale_while_revalidate`.
- Read-after-write: use two bindings (cached and cache-disabled) to the same database; pass the cache-disabled client to ORM/auth libraries that need fresh reads.
- Pricing: no egress charge; available on the Free plan; no Hyperdrive compute charge (Workers compute billed per Workers pricing).

## Related

- [Query caching](./query-caching.md)
- [Pricing](./pricing.md)
- [Limits](./limits.md)
- [Firewall and networking configuration](./firewall-and-networking.md)
