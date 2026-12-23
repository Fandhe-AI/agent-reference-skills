---
source: https://firebase.google.com/docs/app-hosting/costs
---

# App Hosting costs

App Hosting needs the **Blaze** plan. You pay for outgoing bandwidth and for the underlying Google Cloud products above the no-cost limits, which are shared by billing account and reset monthly.

## Signature / Usage

The `runConfig` settings drive Cloud Run cost:

Snippet taken from https://firebase.google.com/docs/app-hosting/configure
```yaml
# Settings for Cloud Run
runConfig:
  minInstances: 2
  maxInstances: 100
  concurrency: 100
  cpu: 2
  memoryMiB: 1024
```

**Set up [budget alerts](https://firebase.google.com/docs/projects/billing/budget-alerts) and a [spend cap on Cloud Run](https://firebase.google.com/docs/projects/billing/spend-caps).** App Hosting relies on Cloud Run, so a cap on Cloud Run effectively caps App Hosting.

Formulas:

- Cloud Run vCPU-seconds (or GiB-seconds) = vCPU (or GiB) per instance × latency in seconds × visits × requests per visit × (1 − cache-hit rate) ÷ concurrency
- Million SSR requests = (visits × requests per visit ÷ 1M) × (1 − cache-hit rate)
- Build minutes = builds × minutes per build
- Uncached GiB = (1 − cache-hit rate) × visits × requests per visit × response bytes per request ÷ 2^30
- Cached GiB = cache-hit rate × visits × requests per visit × response bytes per request ÷ 2^30

## Options / Props

| Product and item | No-cost limit | Price above the limit |
| --- | --- | --- |
| App Hosting outgoing bandwidth | 10 GiB/month | $0.15/cached GiB, $0.20/uncached GiB |
| Artifact Registry storage | 0.5 GB/month | $0.10/GB/month |
| Cloud Run CPU | 180k vCPU-seconds | $0.000024/vCPU-second |
| Cloud Run memory | 360k GiB-seconds | $0.0000025/GiB-second |
| Cloud Run requests | 2M | $0.40/million |
| Cloud Build | 2500 build-minutes | $0.006/minute |
| Cloud Logging storage | 50 GiB/project/month | $0.50/GiB |
| Cloud Logging retention | 30 days | $0.01/GiB/month |
| Secret Manager active versions | 6/month | $0.06/version/location |
| Secret Manager access | 10,000 operations | $0.03/10,000 |
| Secret Manager rotation notifications | 3 | $0.05/rotation |
| Cloud Storage standard storage | 5 GB-months | $0.020/GB/month |
| Cloud Storage Class A operations | 5,000 | $0.005/1,000 |
| Cloud Storage Class B operations | 50,000 | $0.0004/1,000 |
| Cloud Storage data transfer | 100 GB from North America (excluding Australia and China) | $0.02/GB North America and Europe, $0.08/GB Asia |

## Notes

- Cloud Storage is used only for [deploys from source](./alt-deploy.md), and its Always Free quotas apply to backends in US-CENTRAL1 only.
- Uncached bandwidth is data sent from the origin (between Cloud Run and Cloud CDN), including cache filling.
- App Hosting typically keeps only the latest image in Artifact Registry and deletes older ones after 30 minutes. Cloud Run stores the images of deployed revisions separately, so this does not shorten the retention for rollbacks in [the build process](./build.md).
- [Route monitoring](./monitor-routes.md) may increase Cloud Logging usage. Prices change; confirm on the [pricing page](https://firebase.google.com/pricing).
- Corrected: the official CPU and memory formulas count all requests. Only uncached requests reach Cloud Run, as the official formula for SSR requests assumes, so `(1 − cache-hit rate)` is added. The result assumes that instances run at full `concurrency`, and excludes the idle time of `minInstances`.
- The official bandwidth formulas use "outgoing bandwidth per request" without a unit; the division by 2^30 converts bytes to the GiB that the price table uses.
- Omitted: the official sample bill. Its assumptions (10 requests per visit, 400 KiB average response, 1M visits) give about 3,815 GiB of bandwidth, but its table totals 400 GiB, and its image storage of 2 × 380 MB does not match the 0.6 GiB listed.
- Source: https://firebase.google.com/docs/app-hosting/costs (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Cache app content](./optimize-cache.md)
- [Configure a backend](./configure.md)
