---
source: https://docs.cloud.google.com/filestore/docs/service-tiers
---

# Filestore service tiers

Filestore tiers vary in capacity, performance and features: Zonal, Regional, Multishares for GKE (Enterprise), plus legacy Basic HDD and Basic SSD.

## Signature / Usage

Select a tier with `--tier` when creating an instance (tier cannot change later). Regional example with custom performance:

Adapted (not in the official docs): removed the invalid `reserved-ip-range="10.0.7.0/29"` (a /29 block is for Basic tier only) so Filestore allocates the range.

```bash
gcloud filestore instances create render1 \
  --project=myproject \
  --region=us-central1 \
  --tier=REGIONAL \
  --performance=max-iops-per-tb=17000 \
  --network=name="default" \
  --flags-file=nfs-export-options.json
```

## Options / Props

| Service tier | Provisionable capacity | Scalability | Performance | Availability | Protocol | Data protection |
|---|---|---|---|---|---|---|
| Zonal | 100 GiB to 10,239 GiB | Up or down in 1 GiB units | Configurable | Zonal | NFSv3, NFSv4.1 | Backups, Snapshots, Replication |
| Zonal | 10 TiB to 100 TiB | Up or down in 2.5 TiB units | Configurable | Zonal | NFSv3, NFSv4.1 | Backups, Snapshots, Replication |
| Regional | 100 GiB to 10,239 GiB | Up or down in 1 GiB units | Configurable | Regional | NFSv3, NFSv4.1 | Backups, Snapshots, Replication |
| Regional | 10 TiB to 100 TiB | Up or down in 2.5 TiB units | Configurable | Regional | NFSv3, NFSv4.1 | Backups, Snapshots, Replication |
| Multishares for GKE (Enterprise) | 1 TiB to 10 TiB | Up or down in 256 GiB units | Scales with capacity | Regional | NFSv3, NFSv4.1 (single-share only) | Backups, Snapshots, Replication (single-share only) |
| Basic HDD (on GKE) | 100 GiB to 63.9 TiB | Up only in 1 GiB units | Standard fixed | Zonal | NFSv3 | Backups |
| Basic HDD | 1 TiB to 63.9 TiB | Up only in 1 GiB units | Standard fixed | Zonal | NFSv3 | Backups |
| Basic SSD | 2.5 TiB to 63.9 TiB | Up only in 1 GiB units | Premium fixed | Zonal | NFSv3 | Backups |

### Small capacity instances

Regional and zonal instances below 1,024 GiB let you start small and expand over time (development, testing, low traffic). Capacity ranges for regional and zonal instances:

| Capacity range | Specifications |
|---|---|
| Lower | 100 GiB to 10,239 GiB (about 0.097 TiB to 9.99 TiB); capacity increment 1 GiB; IOPS increment 100 |
| Higher | 10 TiB to 100 TiB; capacity increment 2.5 TiB; IOPS increment 1,000 |

Below 1,024 GiB (regional or zonal) you must use custom performance: fixed IOPS not lower than 2,000, or an IOPS per TiB ratio between 4,000 and 17,000 with calculated IOPS not lower than 2,000.

## Notes

- Zonal: optimized for HPC and localized workloads. Regional: regional availability and resilience against zone outages. Multishares for GKE (Enterprise): GKE workloads needing high availability and multiple shares. Basic tiers are legacy (automation backward compatibility or specific cost/performance needs).
- Enterprise: NFSv4.1, backups, snapshots and instance replication are supported for single-share enterprise instances only, not for Filestore multishares for GKE (footnote of the tier table).
- Small capacity zonal instances (from 100 GiB in 1 GiB steps, up to 10,239 GiB) are generally available since November 23, 2026 (Filestore release notes feed).
- Basic HDD on GKE means basic HDD instances with minimum 100 GiB provisioned with the Filestore CSI driver; those below 1 TiB consume 1 TiB of quota.
- Project capacity and instance quota depend on region and tier; check the Quotas & Limits page in the console. Pricing: https://cloud.google.com/filestore/pricing
- Filestore is managed NFS file storage, not an object API (distinct from Cloud Storage and Cloud Storage FUSE).
- Source: https://docs.cloud.google.com/filestore/docs/service-tiers (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/feeds/filestore-release-notes.xml (November 23, 2026 entry; on 2026-12-24 the release notes page itself did not list it yet; retrieved 2026-12-24)
- Snippet taken from https://docs.cloud.google.com/filestore/docs/creating-instances.
- The `nfs-export-options.json` flags file referenced by the example is shown in [creating-instances.md](./creating-instances.md); when it sets IP-based access rules, at least one rule must grant `admin` access (`READ_WRITE` + `NO_ROOT_SQUASH`) at instance creation.
- Corrected from the official docs: the regional example passed `--network=name="default",reserved-ip-range="10.0.7.0/29"` (described as "Reserved IP address range is `10.0.7.0/29`"), but a /29 block is valid only for Basic tier; the creating-instances page requires a block size of 26 for zonal, regional and enterprise instances. `reserved-ip-range` is optional (per the `gcloud filestore instances create` help), so it is removed and Filestore allocates a free range, which the page recommends.

## Related

- [overview.md](./overview.md)
- [creating-instances.md](./creating-instances.md)
- [limits.md](./limits.md)
