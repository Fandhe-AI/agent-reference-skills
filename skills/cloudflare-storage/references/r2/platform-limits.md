---
source: https://developers.cloudflare.com/r2/platform/limits/
---

# Limits

Account, bucket, and object limits for R2.

## Signature / Usage

```txt
Object key length: 1,024 bytes | Object metadata: 8,192 bytes | Object size: 5 TiB
Single-part upload: 5 GiB | Multipart upload parts: 10,000 | REST API: 1,200 requests / 5 minutes
```

## Options / Props

| Feature | Limit |
| --- | --- |
| Data storage per bucket | Unlimited |
| Number of objects per bucket | Unlimited |
| Maximum number of buckets per account | 1,000,000 by default. The first 100,000 buckets are included. Each additional bucket costs $0.10 per month. |
| Maximum rate of bucket management operations per bucket | 50 per second |
| Number of custom domains per bucket | 100 |
| Object key length | 1,024 bytes |
| Object metadata size | 8,192 bytes |
| Object size | 5 TiB per object (4.995 TiB; 5 GiB less than 5 TiB) |
| Maximum upload size | 5 GiB (single-part) / 4.995 TiB (multi-part); 4.995 GiB (5 MiB less than 5 GiB) per request |
| Maximum upload parts | 10,000 |
| Maximum concurrent writes to the same object name (key) | 1 per second |
| Default bandwidth per account | 100 Gbps upload / 100 Gbps download |

## Notes

- Bandwidth: each account has a default R2 bandwidth limit of up to 100 Gbps; upload and download are measured separately, each with its own 100 Gbps limit. If your account exceeds it, R2 throttles requests rather than rejecting them (in-progress requests are never rejected; throttled requests complete more slowly). R2 returns `429 Too Many Requests` only for new requests when so many requests are concurrent that a new one would not get enough bandwidth to make progress. View the limit and usage on the R2 **Metrics** page in the dashboard or via the `bandwidthLimitBitsPerSecond` field of the bandwidth dataset (see `platform-metrics-analytics.md`). To request a higher bandwidth limit on Cloudflare's shared network, open [Limits in the Cloudflare dashboard](https://dash.cloudflare.com/?to=/:account/limits-usage), select **Request increase**, choose **R2**, then select **Upload bandwidth per account** or **Download bandwidth per account**. For reserved bandwidth on dedicated network links, contact the Cloudflare Sales team or your account team.
- Source: https://developers.cloudflare.com/r2/platform/limits/ (cloudflare-docs production `71961e3c3c7862e3c5f3cad99e20e1c41f1a3466`, retrieved 2026-12-24).
- MiB, GiB, TiB are base-2 units (1 GiB = 2^30 bytes), distinct from GB (10^9 bytes).
- Bucket management operations (create, delete, list, configure) are limited to 50 per second per bucket; this does not apply to reading or writing objects.
- Max upload size applies to a single upload request, an uploaded part, or a copy into a part. A Worker's inbound request size is constrained by Workers request limits, but not subrequests.
- Concurrent writes to the same key at a higher rate return HTTP 429.
- Managed `r2.dev` public access is rate limited (hundreds of requests/second) and may also throttle bandwidth, returning `429 Too Many Requests`. Use a custom domain for production.
- The Cloudflare REST API is limited to 1,200 requests per five minutes across all R2 REST API operations on your account; use the S3-compatible API or Workers API for high-throughput object operations.
- Request a limit increase: open [Limits in the Cloudflare dashboard](https://dash.cloudflare.com/?to=/:account/limits-usage) (**Manage account** > **Settings** > **Limits**), select **Request increase**, then choose the product and limit. If the product is listed but the limit is missing, select **Other** and describe the limit. If Cloudflare can increase the limit, they will contact you with next steps.

## Related

- [Error codes](./api-error-codes.md)
- [Pricing](./pricing.md)
- [Public buckets](./buckets-public-buckets.md)
