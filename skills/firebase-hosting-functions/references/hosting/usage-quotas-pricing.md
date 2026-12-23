---
source: https://firebase.google.com/docs/hosting/usage-quotas-pricing
---

# Usage levels, quotas, and pricing

Hosting pricing is based on storage and data transfer. Quotas are per project, not per site or channel.

## Signature / Usage

Monitor usage on the [Hosting Usage dashboard](https://console.firebase.google.com/project/_/hosting/usage) (all sites or each site) and the project [Usage and billing dashboard](https://console.firebase.google.com/project/_/usage).

> [!CAUTION]
> On the Blaze plan, [set up budget alerts](https://firebase.google.com/docs/projects/billing/budget-alerts) and use the [pricing calculator](https://firebase.google.com/pricing#blaze-calculator). Budget alerts do **not** cap usage or charges.

### Hosting storage

Files of new and retained previous releases count toward Hosting storage, which is separate from Cloud Storage or database storage. Individual files can be at most 2 GB. No-cost storage is 10 GB. Without Blaze, you cannot deploy after reaching it until you delete releases or upgrade; on Blaze, each additional GB is billed at $0.026.

To control storage: [limit the number of releases to keep](./manage-hosting-resources.md), delete releases, or store larger files in [Cloud Storage for Firebase](https://firebase.google.com/docs/storage). Short-lived preview channels help too:

Snippet taken from https://firebase.google.com/docs/hosting/manage-hosting-resources
```
firebase hosting:channel:deploy new-awesome-feature --expires 7d
```

### Hosting data transfer

Cache hits and misses both count. No-cost data transfer is 10 GB/month. Without Blaze, after a short grace period your sites are disabled until the next month unless you upgrade; on Blaze, each additional GB is billed at $0.15.

To control data transfer: tune [client-side caching](https://web.dev/http-cache/#cache-control), avoid loading unneeded images and videos, and use service workers (see [reserved URLs](./reserved-urls.md) if you load SDKs from Hosting).

## Notes

- The official pages disagree: the Hosting guide says no-cost data transfer is 10 GB/month, while the [Firebase pricing page](https://firebase.google.com/pricing) lists 360 MB/day (checked 2026-12-23). Both list $0.15/GB beyond it, and 10 GB with $0.026/GB for storage.
- Prices and quotas can change; confirm on the pricing page before relying on them.
- Source: https://firebase.google.com/docs/hosting/usage-quotas-pricing (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Manage channels, releases, and versions](./manage-hosting-resources.md)
- [Manage cache behavior](./manage-cache.md)
