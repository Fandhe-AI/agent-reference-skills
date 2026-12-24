---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/backint-backup-recovery
---

# Backint backup and recovery planning: access, proxy, diagnostics and deployment scenarios

Second part of the Backint planning guide for Google Cloud's Agent for SAP (3.17 (latest) documentation): authentication, proxy servers, performance tuning, self diagnostics, metrics, logging, and use in HA, DR, scale-out and high isolation level SAP HANA deployments.

## Signature / Usage

### Proxy settings

By default the agent bypasses any HTTP proxy and does not read proxy environment variables such as `http_proxy`, `https_proxy` or `no_proxy`. Proxy settings are in the `net.properties` file:

```text
/usr/sap/SID/SYS/global/hdb/opt/backint/backint-gcs/jre/conf/net.properties
```

To make the bypass explicit, set `http.nonProxyHosts` in that file:

```text
http.nonProxyHosts=localhost|127.*|[::1]|*.googleapis.com|169.254.169.254|metadata.google.internal
```

To send backups through a proxy (not recommended) set the proxy host and port. Queries to the Compute Engine instance metadata cannot use a proxy, so keep the metadata names in `http.nonProxyHosts`:

```text
http.proxyHost=PROXY_HOST
http.proxyPort=PROXY_PORT
http.nonProxyHosts=localhost|127.*|[::1]|169.254.169.254|metadata.google.internal
https.proxyHost=PROXY_HOST
https.proxyPort=PROXY_PORT
```

## Options / Props

### Required permissions and service account

| Item | Source statement |
|------|------------------|
| Role | The service account used by the host must have Storage Object Admin (`storage.objectAdmin`). |
| Compute Engine host | By default the agent uses the instance's service account (project-level permissions shared with other processes). For the strictest access control create a separate service account and grant bucket-level access. |
| Not on Compute Engine | Create a service account in the project that holds the bucket, create a key, store it on the SAP HANA host and set its path in `service_account_key` in `PARAMETERS.json`. On Compute Engine, specifying a key makes the agent use that key's service account instead of the instance's. |
| Customer-managed key | Give the service account access to the Cloud KMS key. |
| Network | The agent needs access to Google Cloud IP addresses and hosts during backup and recovery. |

### Backint metrics

Metric strings are prefixed with `workload.googleapis.com/`. Collection is on by default; disable with `send_metrics_to_monitoring` = `false` in `PARAMETERS.json`.

| Metric | Labels | Description |
|--------|--------|-------------|
| `sap/agent/backint/backup/status` | `fileName`, `fileSize` (bytes; `0` means the upload was unsuccessful) | Sent for every file uploaded; `true` uploaded, `false` failed. |
| `sap/agent/backint/backup/throughput` | `fileName`, `fileSize`, `transferTime` (seconds, includes network, disk and memory operations) | Sent if the upload succeeded and `fileSize` is at least `1 GB`; value is the average transfer speed in MBps. |
| `sap/agent/backint/restore/status` | `fileName`, `fileSize` (`0` means the download was unsuccessful) | Sent for every file downloaded; `true` / `false`. |
| `sap/agent/backint/restore/throughput` | `fileName`, `fileSize`, `transferTime` | Sent if the download succeeded and the fileSize is at least `1 GB`; average transfer speed in MBps. |

### Logging

| Item | Value |
|------|-------|
| Backint log directory | `/usr/sap/SID/SYS/global/hdb/opt/backint/backint-gcs/logs` |
| Agent Backint log | `/var/log/google-cloud-sap-agent/` when run as `root`; from version 3.17, `~/.local/state/google-cloud-sap-agent/` when run as a non-root user |
| Rotation | When a log file reaches 25 MB |
| Cloud Logging | Sent by default; disable with `log_to_cloud` = `false` in `PARAMETERS.json` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/backint-backup-recovery (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Proxy warning from the source: routing backups through a proxy negatively impacts the performance and reliability of all proxy traffic while sending or retrieving backups from Cloud Storage; Google Cloud strongly advises against using HTTP proxies with the agent.
- Service account keys are a security risk; the source recommends choosing a more secure alternative where possible and following the key management best practices. A key acquired from an external source must be validated before use.
- Performance tuning (source list): enable multistreaming (`parallel_data_backup_backint_channels`, `data_backup_buffer_size`); enable parallel uploads (`parallel_streams`) especially for log backups; prefer SAP HANA built-in compression if compression is needed; optimize log backup configuration per the SAP HANA documentation; make sure SAP HANA on Compute Engine uses SAP-certified Persistent Disk or Hyperdisk volumes, because other disk types can hurt backup performance, especially for the data volume.
- Self diagnostics (from version 3.0): the tool creates temporary files, needs at least 18 GB of free space in `/tmp`, uploads them to the bucket, restores, verifies and deletes them, and prints API access issues. Optional parameters `diagnose_file_max_size_gb` and `diagnose_tmp_directory`; you can also test `compress`, `parallel_streams` and `threads`. See `backint-configure.md` for the command.
- HA: install the agent and enable Backint on each cluster node, with the same configuration and bucket on each, because only the active SAP HANA instance writes backups. During maintenance, make sure backups are triggered only on the primary: change the `bucket` parameter in `PARAMETERS.json`, or break the symbolic link `/usr/sap/SID/SYS/global/hdb/opt/hdbbackint` (more useful short term). The agent cannot schedule backups, so use SAP mechanisms such as ABAP transaction `DB13`, which connects through the virtual IP and therefore reaches the active instance. A local OS script on both nodes can make both write backups, which can overwrite or delete backups.
- DR: use different buckets for backup and recovery (`bucket` and `recovery_bucket` in `PARAMETERS.json`); during DR testing the recovery instance may trigger backups that could overwrite primary data if it shares the bucket. In a real disaster you can update the Backint configuration to reference the multi-regional bucket that the primary HA system uses.
- Scale-out: install the agent on each node; `PARAMETERS.json` files and the service account key can be placed in a shared NFS directory.
- High isolation level databases: with SAP HANA database isolation enabled, the agent sets the required permissions on the Backint binaries and you can use separate `PARAMETERS.json` files per database. See the SAP document "Set the isolation level to high for backups with third-party backup tools".
- The proxy file changes and `hdbbackint` link changes run against a production SAP system; test them in a non-production system first.
- SAP HANA (Compute Engine machine types, disks) and Backup and DR are covered by the gcp-compute and gcp-storage skills respectively; IAM role `roles/storage.objectAdmin` belongs to the gcp-storage skill.

## Related

- [backint-planning.md](./backint-planning.md)
- [backint-configure.md](./backint-configure.md)
- [backint-parameters.md](./backint-parameters.md)
