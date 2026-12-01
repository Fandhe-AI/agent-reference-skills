---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/backint-backup-recovery
---

# Backint backup and recovery planning: bucket layout, encryption and compression

Planning guide for the Backint feature of Google Cloud's Agent for SAP (version 3.16 (latest) documentation). The feature backs up and recovers SAP HANA systems running on Google Cloud, on Bare Metal Solution, on premises, or on other cloud providers. It is certified by SAP and stores and retrieves backups directly in Cloud Storage by using SAP-native backup and recovery functions.

## Signature / Usage

### Backint configuration file

The agent creates a separate configuration file when you enable the feature. The default name is `parameters.json` and the default location is `/usr/sap/SID/SYS/global/hdb/opt/backint/backint-gcs/parameters.json` (`SID` is the SID of your SAP system). You can use one configuration, or separate files for the SAP HANA data volume, log volume and backup catalog, and you can rename or move them.

### Backup paths in the bucket

The agent creates one folder per SAP HANA database, system or tenant, and inside it separate folders for the data volume, log volume and backup catalog. Backups are named by the SAP HANA naming conventions. Example paths:

```text
BUCKET_NAME/SID/usr/sap/SID/SYS/global/hdb/backint/SYSTEMDB
```

```text
BUCKET_NAME/SID/usr/sap/SID/SYS/global/hdb/backint/DB_TENANT_SID
```

- `BUCKET_NAME`: the name of your Cloud Storage bucket
- `SID`: the system ID of your SAP system
- `TENANT_SID`: the system ID of your tenant database

## Options / Props

### Supported customizations (Backint configuration parameters)

| Parameter | Use case |
|-----------|----------|
| `metadata` | Associate key-value metadata with backup files (for example lifecycle management). Optional; available from version 3.3 of Google Cloud's Agent for SAP. Set while running the `configurebackint` command. |
| `object_retention_time` and `object_retention_mode` | From version 3.7 (see the parameters page). Per-backup retention through Cloud Storage Object Retention Lock instead of a bucket-level retention policy. Object retention must be enabled for the bucket first. |
| `folder_prefix` and `recovery_folder_prefix` | Organize backups of different SAP HANA systems in one bucket; a single folder (`folder1`) or a multi-level path (`folder1/folder2/folder3`). `folder_prefix` is available from version 3.1. The prefix is inserted between `BUCKET_NAME` and `SID`: backup `BUCKET_NAME/folder_prefix/SID/usr/sap/SID/SYS/global/hdb/backint/SYSTEMDB/basepath/ebid.bak`, restore `BUCKET_NAME/recovery_folder_prefix/SID/usr/sap/SID/SYS/global/hdb/backint/SYSTEMDB/basepath/ebid.bak`. If you used `folder_prefix` while creating backups, the agent uses it during recovery unless you set `recovery_folder_prefix`. |
| `shorten_folder_path` | Boolean, available from version 3.3. Shortens the path for a system database from `BUCKET_NAME/SID/usr/sap/SID/SYS/global/hdb/backint/SYSTEMDB/basepath/ebid.bak` to `BUCKET_NAME/SID/SYSTEMDB/basepath/ebid.bak`, and for a tenant database from `BUCKET_NAME/SID/usr/sap/SID/SYS/global/hdb/backint/DB_TENANT_SID/basepath/ebid.bak` to `BUCKET_NAME/SID/DB_TENANT_SID/basepath/ebid.bak`. With the prefix parameters the shortened path is `BUCKET_NAME/FOLDER_PREFIX/SID/...`. |

Changing `folder_prefix`, `recovery_folder_prefix` or `shorten_folder_path` changes the path of your backup files and can cause recovery failures; test backup and recovery with the new value in a non-production environment first (source warning).

### Encryption options for backups

Cloud Storage always encrypts data before it is stored. Additional layers:

| Option | Description |
|--------|-------------|
| Customer-managed encryption key | Set the key path in the `kms_key` parameter of `PARAMETERS.json`; give the agent's service account access to the key. |
| Customer-supplied encryption key | Set the key path in the `encryption_key` parameter of `PARAMETERS.json`; the key must be a base64-encoded AES-256 key string. |
| SAP HANA Backup Encryption | Available from SAP HANA 2.0 SP01; AES 256-bit for data and log volume backups. Backups of the SAP HANA backup catalog are never encrypted. Requires a Backup Encryption Root Key and extra SAP HANA configuration. From SAP HANA 2.0 SPS07, encryption for `/hana/data`, `/hana/log` and `/hanabackup` is enabled by default during installation unless you disable it. |

Encryption restrictions: if you specify both `kms_key` and `encryption_key`, the agent fails and exits with status `1`; if you specify `parallel_streams` with either `kms_key` or `encryption_key`, the agent fails and exits with status `1`.

### Compression options for backups

| Option | Description |
|--------|-------------|
| SAP HANA data backup compression | Recommended if you need compression. LZ4 supported from SAP HANA 2.0 SPS06; disabled by default. |
| Cloud Storage compression | The `compress` parameter in `PARAMETERS.json`. The source recommends not enabling it. |

As an alternative to compression the source suggests the Cloud Storage Autoclass feature.

### Multistreaming and parallel upload

| Setting | Source statement |
|---------|------------------|
| Multistreaming threshold | Before SAP HANA 2.0 SP05 multistreaming applies to databases larger than 128 GB; from SP05 the threshold is the SAP HANA parameter `parallel_data_backup_backint_size_threshold` (minimum backup size in GB). |
| Channels | Enable with `parallel_data_backup_backint_channels`. Start with 8 channels for a multi-regional bucket and 12 for a regional bucket. Each channel needs a 512 MB I/O buffer set by `data_backup_buffer_size` in the `backup` section of `global.ini`; SAP HANA 2.0 SP05 maximum is 4 GB. |
| Object size | Multistreaming helps databases larger than 5 TB, the maximum size of a single Cloud Storage object. |
| `rate_limit_mb` | Limits throughput in `PARAMETERS.json`. |
| `parallel_streams` | Parallel upload, mainly for log backups (not multistreamed by SAP HANA); a value of 32 or less is usually enough. For very large log volumes use `32` and raise `log_segment_size_mb` and `max_log_backup_size`. |

Parallel upload restrictions: it cannot be combined with `encryption_key` / `kms_key` (agent exits with status `1`); it cannot be combined with compression (if you set `parallel_streams` and omit `compress`, the agent exits with status `1`, as written in the source); and a bucket with a retention policy does not support parallel uploads because the parts cannot be reassembled.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/backint-backup-recovery (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Cost: you pay for Cloud Storage. Estimate with the Google Cloud Pricing Calculator using full / delta / incremental backup sizes and growth, daily log backup change rate times retention days, bucket location and type (single-region buckets must be used only for testing), storage class, Class A / Class B operations, and network egress (ingress into Cloud Storage is free). Prices are not copied; see https://cloud.google.com/storage/pricing.
- Object quotas of Cloud Storage apply to backups (https://docs.cloud.google.com/storage/quotas#objects).
- Bucket choice: select dual-regional or multi-regional buckets in regions the same as or close to your SAP HANA instances.
- Do not rename folders or files in the bucket: renaming changes the backup path, violates SAP standards for third-party backup tools and makes Backint fail during recovery until the name is reverted.
- Do not use one bucket for two or more SAP HANA databases with the same SID, because backup operations can overwrite or delete backups. Exceptions: HA, DR and scale-out deployments where all nodes share the SID.
- Deprecation: "[January 11, 2024] The Cloud Storage Backint agent for SAP HANA is deprecated, and is replaced by the *Backint* feature of version 3.0 of Google Cloud's Agent for SAP." (https://docs.cloud.google.com/sap/docs/release-notes, retrieved 2026-11-30)
- SAP certification: SAP Note [2031547](https://launchpad.support.sap.com/#/notes/2031547); SAP Note [2657261 - Long Backup duration with Backint in HANA DB](https://launchpad.support.sap.com/#/notes/2657261) (buffer size; testing in Google Cloud showed no benefit in increasing the buffer size significantly beyond the default, which may vary for your workload). Also https://wiki.scn.sap.com/wiki/pages/viewpage.action?pageId=451067853.
- Source inconsistency: this page says a bucket with a retention policy does not support parallel uploads, while the `parallel_streams` row of the configuration parameters (see the parameters page) also says that for a bucket with a retention policy you must set `xml_multipart_upload` to `true`. Both are kept as written.
- Source inconsistency: the parallel upload restrictions say the agent exits with status `1` if you specify `parallel_streams` "and omit the `compress` parameter" while also saying compression is incompatible with parallel upload; the text is kept as the source writes it.
- Backup and recovery operations using Backint: https://docs.cloud.google.com/sap/docs/sap-hana-operations-guide#performing_backup_and_recovery_using_backint (not collected here).
- Backup and DR as an alternative service is covered by the gcp-storage skill.

## Related

- [backint-planning-operations.md](./backint-planning-operations.md)
- [backint-configure.md](./backint-configure.md)
- [backint-parameters.md](./backint-parameters.md)
