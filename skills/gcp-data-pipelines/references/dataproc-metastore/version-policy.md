---
source: https://docs.cloud.google.com/dataproc-metastore/docs/version-policy
---

# Dataproc Metastore version policy

Supported Apache Hive Metastore versions, the Hive version support window, and the compatible Managed Service for Apache Spark (formerly Dataproc) image versions. If you don't select a Hive version when creating a service, Hive version 3.1.2 is used by default.

## Signature / Usage

A service created without `--hive-metastore-version` uses the default Hive version 3.1.2 (example from the create-service page):

```bash
gcloud metastore services create SERVICE \
  --location=LOCATION
```

### Supported stable Hive patch versions

The source lists 3.1.2, 2.3.6, 2.2.0 and 1.2.2 (see the Source inconsistency line in Notes for 2.2.0 and 1.2.2). When Dataproc Metastore adds support for a new version of Hive, the previous versions are still supported for the periods in the support window table.

## Options / Props

### Hive version support window

| Months after initial Hive version release | New services | Existing services |
|---|---|---|
| 0-12 | Supported | Supported |
| 12-24 | Not Supported | Supported |
| 24+ | Not supported | Not supported |

### Managed Service for Apache Spark compatibility

| Dataproc Metastore | Managed Service for Apache Spark |
|---|---|
| 3.1.2 | 2.*x* and 1.5\* |
| 2.3.6 | 1.5 |

## Notes

- Source: https://docs.cloud.google.com/dataproc-metastore/docs/version-policy (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/dataproc-metastore/docs/create-service (the source page has no code)
- Source inconsistency: this page lists 2.2.0 and 1.2.2 as supported, while the release notes say "The Hive Metastore versions 1.2.2 and 2.2.0 are deprecated. You can no longer create services with these versions. Existing services will continue to function." (https://docs.cloud.google.com/dataproc-metastore/docs/release-notes, retrieved 2026-11-28).
- \* Using Managed Service for Apache Spark 1.5 with Dataproc Metastore 3.1.2 might result in backward compatibility issues. If you need both, use the auxiliary versions feature, with the primary version set to 3.1.2 and the auxiliary version to 2.3.6.
- Managed Service for Apache Spark 3.x versions are incompatible with Dataproc Metastore.
- End-of-life Hive versions no longer receive upstream contributions and have limited support for performance improvements, security fixes and new feature requests. After a Hive version is deprecated it's no longer supported.
- Release channels: https://docs.cloud.google.com/dataproc-metastore/docs/release-channel. Service tiers: https://docs.cloud.google.com/dataproc-metastore/docs/service-tier.

### CVE-2026-85269

- CVE-2026-85269 is an unauthenticated remote code execution vulnerability in Dataproc Metastore versions `2.3.6` and `3.1.2`, caused by unsafe Kryo deserialization in the `get_partitions_by_expr` Thrift RPC. Google Cloud patched the managed service on November 26, 2026; you don't need to take any action for managed instances.
- The public `gcr.io/cloud-metastore-public/hive-metastore/*` container images are deprecated and removed. Don't use them.
- Source: https://docs.cloud.google.com/dataproc-metastore/docs/release-notes (retrieved 2026-12-24; December 19, 2026 entry)

## Related

- [create-service.md](./create-service.md)
- [attach-dataproc.md](./attach-dataproc.md)
- [import-metadata.md](./import-metadata.md)
