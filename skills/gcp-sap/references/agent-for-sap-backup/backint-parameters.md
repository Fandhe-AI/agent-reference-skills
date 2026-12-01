---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/configure-backint-backup-recovery
---

# Backint configuration parameters (PARAMETERS.json)

Parameters of the Backint feature of Google Cloud's Agent for SAP (3.16 (latest) documentation), set in `PARAMETERS.json`. Parameters of the agent itself (metrics collection) are in the agent installation guides.

## Signature / Usage

Completed `PARAMETERS.json` from the source:

```json
{
  "bucket": "example-bucket-backup",
  "recovery_bucket": "example-bucket-recovery",
  "parallel_streams": 8,
  "service_account_key": "path/to/key/file.json",
  "rate_limit_mb": 100,
  "log_to_cloud": true,
  "log_level": "DEBUG"
}
```

## Options / Props

| Parameter | Type | Description |
|-----------|------|-------------|
| `bucket` | String | Cloud Storage bucket the agent writes to and reads from. Objects use the bucket's storage class (all classes supported); Compute Engine default encryption at rest. |
| `recovery_bucket` | String | Optional. Bucket read during `RESTORE`. If omitted, `bucket` is used for `BACKUP`, `RESTORE`, `INQUIRE`, `DELETE` and `DIAGNOSE`. Recommended for system copy / refresh, but incompatible with `CHECK ACCESS USING BACKINT` during SAP HANA restore. |
| `log_to_cloud` | Boolean | Optional. Send Backint logs to Cloud Logging. Default `true`; must be `false` for on-premises SAP HANA. |
| `log_level` | String | Optional. `DEBUG`, `INFO`, `WARNING`, `ERROR`; default `INFO`. Do not change unless directed by Cloud Customer Care. |
| `compress` | Boolean | Optional. Compress while writing to the bucket. Default `false`; the source recommends not enabling it (more CPU, slower effective throughput). Restores support compressed and uncompressed files regardless of this parameter. |
| `encryption_key` | String | Optional. Fully qualified path to a base64-encoded AES-256 customer-supplied encryption key. Cannot be combined with `kms_key` or `parallel_streams`. |
| `kms_key` | String | Optional. Customer-managed key path `projects/KMS_PROJECT_ID/locations/LOCATION/keyRings/KEY_RING_NAME/cryptoKeys/KMS_KEY_NAME`; must be accessible to the Compute Engine instance, or to the agent's service account elsewhere. Cannot be combined with `encryption_key` or `parallel_streams`. |
| `folder_prefix` | String | Optional. Folder prefix between `BUCKET_NAME` and `SID`; single folder or multi-level path. From version 3.1. Changing it changes backup paths (test first). |
| `recovery_folder_prefix` | String | Optional. Prefix read during `RESTORE`. From version 3.1. Incompatible with `CHECK ACCESS USING BACKINT`. Changing it changes paths (test first). |
| `shorten_folder_path` | Boolean | Optional. Shorten object paths for all Backint operations. From version 3.3. Changing it changes paths (test first). |
| `retries` | Int | Maximum retries of a failed Cloud Storage read or write. Default `5` (recommended). |
| `parallel_streams` | Int | Optional. Parallel upload streams, maximum `32` (higher values are capped). Default `1` disables parallel upload. To parallelize streaming data or for a bucket with a retention policy also set `xml_multipart_upload` to `true`. Do not use with a retention policy bucket or with `encryption_key` / `kms_key` (agent exits with status `1`). |
| `xml_multipart_upload` | Boolean | Optional. Use XML API multipart upload. Default `false`; from version 3.2. Requires `parallel_streams` greater than `1`; if `true` without `parallel_streams`, `parallel_streams` becomes `16`. Recommended only for log or catalog backups; for data backups use `parallel_data_backup_backint_channels` in `global.ini`. Failed multipart uploads are aborted and the data deleted; set Cloud Storage `AbortIncompleteMultipartUpload` lifecycle conditions. |
| `parallel_recovery_streams` | Int | Optional. Parallel download streams, maximum `32` (capped). Default `1` disables. From version 3.7. Recommended only for log or catalog backups. Do not enable while downloading compressed backups (agent exits with status 1). |
| `storage_class` | String | Optional. `STANDARD`, `NEARLINE`, `COLDLINE`, `ARCHIVE`. From version 3.2. From version 3.7 the default is the bucket's storage class; earlier versions default to `STANDARD`. |
| `metadata` | Map<String, String> | Optional. Key:value object metadata, from version 3.3. Default metadata is `{"X-Backup-Type": "PIPE"}` or `{"X-Backup-Type": "FILE"}`; the key `X-Backup-Type` must not be overwritten. |
| `custom_time` | String | Optional. `Custom-Time` metadata for uploaded backups, from version 3.4. `UTCNow` sets the creation time; from version 3.6 `UTCNow+NUMBERd` sets a future date (for example `"UTCNow+30d"`); or an explicit timestamp such as `"2024-06-25T13:25:00Z"`. |
| `rate_limit_mb` | Int | Optional. Upper limit in MB for outbound Compute Engine network bandwidth during backup or restore. No limit by default. |
| `service_account_key` | String | Fully qualified path of the JSON service account key. Required when not on Compute Engine; on Compute Engine the source recommends omitting it and using default authentication. |
| `diagnose_file_max_size_gb` | Int | Optional. Upper limit in GB for the temporary file of self diagnostics. Default 16 GB; from version 3.3. Free space must be at least 2-3 GB more than the value. |
| `diagnose_tmp_directory` | String | Optional. Directory for self diagnostics temporary files. Default `/tmp/backint-diagnose`; from version 3.3. |
| `send_metrics_to_monitoring` | Boolean | Optional. Send Backint file status and throughput metrics to Cloud Monitoring. Default `true`; from version 3.3. Must be `false` for on-premises SAP HANA. |
| `object_retention_time` | String | Optional. Retain the backup until a date: `UTCNow+NUMBERd` (for example `"UTCNow+30d"`) or an RFC 3339 timestamp `YYYY-MM-DD'T'HH:MM:SS.SS'Z'` (or without fraction when milliseconds are zero), for example `2024-06-25T13:25:00Z`. From version 3.7. Requires `object_retention_mode`. |
| `object_retention_mode` | String | Optional. `Locked` or `Unlocked`. From version 3.7. Requires `object_retention_time`. |

### Advanced tuning parameters

Do not modify these unless instructed by Customer Care; defaults rarely need to be changed.

| Parameter | Type | Description |
|-----------|------|-------------|
| `threads` | Int | Number of worker threads. Default is the number of processors in the host. |
| `file_read_timeout_ms` | Int | Maximum time in milliseconds to open the backup file. Default `60000` (60 seconds). |
| `buffer_size_mb` | Int | Size of HTTPS requests to Cloud Storage. Default 100 MB, maximum 250 MB. Smaller values mean less retransmission after a failure; larger values can improve throughput but use more memory and resend time. Memory use is multiplied by `parallel_streams`. |
| `retry_backoff_initial` | Int | Initial retry period in seconds for exponential backoff. Default `10`. |
| `retry_backoff_max` | Int | Maximum retry period in seconds. Default `300`. |
| `retry_backoff_multiplier` | Float | Backoff multiplier, must be greater than `1`. Default `2`. |
| `log_delay_sec` | Int | Logging delay in seconds for read / write progress updates. Default `60`. |
| `client_endpoint` | String | Cloud Storage client endpoint. Default `storage.googleapis.com`. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/configure-backint-backup-recovery (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the `parallel_streams` row says that if your bucket has a retention policy you "must also set `xml_multipart_upload` to `true`", and in the same row says not to enable parallel upload when the target bucket uses a retention policy (the agent exits with status `1`). The planning page says a bucket with a retention policy does not support parallel uploads. The text is kept as the source writes it; no primary source settles it, so avoid `parallel_streams` greater than `1` on a retention-policy bucket.
- The defaults are optimized for performance for most systems; test new values in a non-production environment before editing (source caution).
- The `metadata` and `custom_time` examples in the source show a `PARAMETERS.json` with `bucket`, the parameter and `"log_to_cloud": true`.
- A typo in the source ("Otional") for `custom_time` is not reproduced.
- Mapping from the legacy Backint agent parameters: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/operations#backint_migration.
- Storing the key path in `service_account_key` means the key file sits on the SAP HANA host; Cloud KMS keys are covered by the gcp-security skill.

## Related

- [backint-configure.md](./backint-configure.md)
- [backint-planning.md](./backint-planning.md)
- [backint-planning-operations.md](./backint-planning-operations.md)
