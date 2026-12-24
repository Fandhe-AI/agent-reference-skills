---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/troubleshooting
---

# Troubleshooting Google Cloud's Agent for SAP: Backint, disk snapshots, metrics, quota

Resolutions for issues with version 3.17 (latest) of Google Cloud's Agent for SAP that involve SAP HANA monitoring metrics, the Backint feature, disk snapshot based backup and recovery, and Compute Engine quotas. Installation, permission, and startup issues are in troubleshooting.md.

## Signature / Usage

### Issue: Collection of the SAP HANA monitoring metrics failed (after upgrading from the monitoring agent for SAP HANA)

You see this error:

```text
tls: failed to verify certificate: x509: certificate relies on legacy Common Name field, use SANs instead
```

Cause: the target SAP HANA instances use SSL certificates specified with Common Name (CN). Resolution: switch to a Subject Alternate Name (SAN) SSL certificate. Then in `/etc/google-cloud-sap-agent/configuration.json` set `enabled` to `true` in `hana_monitoring_configuration`, and for each instance in `hana_monitoring_configuration.hana_instances` that uses TLS/SSL set `enable_ssl` to `true`, `host_name_in_certificate` to the hostname in the certificate, and `tls_root_ca_file` to the certificate path. Save. On agent 3.6 or earlier restart the agent (from 3.7 the change applies within 30 seconds), verify that metrics are collected (operations-agent-lifecycle.md), and uninstall the monitoring agent for SAP HANA.

```bash
sudo systemctl restart google-cloud-sap-agent
```

### Issue: Low throughput (Backint)

Compression enabled with the `compress` parameter can lower throughput. In the Backint configuration file (replace `SID` with the SID of the system where the Backint files are installed) verify that `compress` is `false`:

```text
/usr/sap/SID/SYS/global/hdb/opt/backint/backint-gcs/parameters.json
```

### Issue: Multistreaming errors (Backint)

A higher number of parallel streams can cause errors while multistreaming data backups. In the same `parameters.json` file, if `parallel_streams` is set, lower it to `1`. If that doesn't resolve the error, contact Customer Care.

### Issue with connecting to Cloud Storage

Possible causes: a temporary connectivity issue, missing permissions of the agent's service account, or a configuration issue. Check:

- Retry the failed backup or recovery.
- With the compute instance's service account: the instance needs all cloud scopes, or at least access to `storage.googleapis.com` (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/configure-backint-backup-recovery#enable_api_ip_access).
- With a service account you created: it needs the **Storage Object Admin** role, and the **Cloud KMS CryptoKey Encrypter/Decrypter** role if a customer-managed encryption key encrypts the backups (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/backint-backup-recovery#encryption_options_for_backups).
- The parameters in the Backint configuration file `PARAMETERS.json` and in the SAP HANA `global.ini` file must be correct.

You can test bucket access with the agent's built-in self-diagnosis (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/backint-backup-recovery#self_diagnostics).

When you test bucket access from the command line as the SAP HANA administrator user (`SID_LCadm`), use the `gcloud storage` CLI instead of `gsutil`. On systems with legacy Python or Java environments, `gsutil` under `SID_LCadm` might fail with `AssertionError: SRE module mismatch` because of conflicting Python runtime module versions.

```text
gcloud storage ls gs://BUCKET_NAME
```

### Issue: Backup fails with `java.lang.ClassNotFoundException: com.google.cloud.partners.sap.backint.Main`

Cause: SAP HANA is attempting to run the unsupported, deprecated standalone Java-based Cloud Storage Backint agent (version 1.0.x) instead of Google Cloud's Agent for SAP. This typically happens after files in the legacy `backint-gcs` directory are modified or removed, or when SAP HANA backup configuration parameters still reference the legacy agent. Resolution:

1. Upgrade from the legacy Backint agent to Google Cloud's Agent for SAP (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/operations#upgrade_from_backint) and enable the Backint feature.
2. Ensure that the Backint parameter files in the SAP HANA `global.ini` file point to the agent's `parameters.json` (`/usr/sap/SID/SYS/global/hdb/opt/backint/backint-gcs/parameters.json`) and that `/usr/sap/SID/SYS/global/hdb/opt/hdbbackint` is symlinked to the wrapper script `/usr/sap/SID/SYS/global/hdb/opt/backint/backint-gcs/backint`.
3. Verify bucket access and configuration with the Backint validation command (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/configure-backint-backup-recovery#validate-requirements).

### Issue: Backint backup fails with Write Pipe Channel error when using Workload Identity Federation

SAP HANA's `backup.log` shows:

```text
Generic stream error: $msg$ - , rc=$sysrc$: $sysmsg$. Failed to process item 0x0000123456a00000 - WritePipeChannel pipeAddress: <PIPE_ADDRESS>
```

and `backint.log` shows:

```text
"err":"failed to init multipart upload, err: multipart upload failed, err: <?xml version='1.0' encoding='UTF-8'?><Error><Code>AccessDenied</Code><Message>Access denied.</Message><Details>Provided scope(s) are not authorized</Details></Error>;
```

Cause: the `GOOGLE_APPLICATION_CREDENTIALS` environment variable is not provided to the application, so the agent cannot authenticate with Workload Identity Federation and defaults to the Compute Engine service account, which might lack the right permissions or scopes. Resolution: export the variable in the script executed for Backint operations:

```bash
#!/bin/bash
export GOOGLE_APPLICATION_CREDENTIALS=/path/to/your/wlif_credentials.json

/usr/bin/google_cloud_sap_agent backint "$@"
exit $?
```

### Issue with a disk snapshot based backup or recovery operation

A `hanadiskbackup` or `hanadiskrestore` operation fails. Possible causes: the agent hits an error and exits; creating or uploading the snapshot takes longer than expected because of an underlying Google Cloud service issue; the agent crashes with no clear message; an OS-level issue; or SAP HANA makes the agent wait longer than expected under a heavy workload.

Backup not successful:

1. Verify that the agent is running; if not, restart it and retry the backup (operations-agent-lifecycle.md).
2. If it is running, check the snapshot creation status (`CREATING`, `UPLOADING`, or `READY`). Replace `PROJECT_ID`, `ZONE_ID` (for example `us-central1-a`), and `DISK_NAME`.

Adapted (not in the official docs): added a `\` line continuation so the `--filter` flag belongs to the `gcloud` command.

```bash
gcloud compute snapshots list \
  --filter="sourceDisk:projects/PROJECT_ID/zones/ZONE_ID/disks/DISK_NAME"
```

3. If the status is `CREATING` or `UPLOADING`, wait for completion, especially for the first snapshot of the disk with your `/hana/data` volume. If the operation fails, the agent exits the procedure and updates logs; retry with `hanadiskbackup`, which finishes the unsuccessful backup in SAP HANA and creates a new snapshot based backup. If you used `-confirm-data-snapshot-after-create` (available from version 3.4 of the agent) and the upload fails, manually delete the snapshot's entry from the SAP HANA backup catalog with the `BACKUP CATALOG DELETE` statement (https://help.sap.com/docs/SAP_HANA_PLATFORM/4fe29514fd584807ac9f2a04f6754767/22275913eb9e4a5bb539fc8df3da77f1.html) and retry (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/perform-disk-snapshot-backup-recovery#create_snapshot_based_backup).
4. If the status is `READY` but `hanadiskbackup` still appears to be running, the agent is waiting on SAP HANA. If it runs longer than expected, resume normal operations: unfreeze the XFS file system that contains the `/hana/data` volume:

```bash
xfs_freeze -u PATH_TO_HANA_DATA_VOLUME
```

Get the backup ID of the failed storage snapshot from SAP HANA:

```sql
SELECT BACKUP_ID, STATE_NAME, COMMENT FROM M_BACKUP_CATALOG WHERE ENTRY_TYPE_NAME = 'data snapshot' and STATE_NAME = 'prepared'
```

Mark the failed snapshot as unsuccessful (replace `BACKUP_ID`):

```text
BACKUP DATA FOR FULL SYSTEM CLOSE SNAPSHOT BACKUP_ID UNSUCCESSFUL 'Do not use - manually terminated';
```

5. To resolve the unsuccessful backup, contact Customer Care with the agent's support bundle (getting-support-diag-info.md).

Recovery not successful:

1. Verify that the original disk that hosts the `/hana/data` volume is attached to the host instance; if not, attach it with `gcloud compute instances attach-disk` (https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/attach-disk).
2. Rescan the volume groups and logical volumes:

```bash
sudo /sbin/dmsetup remove_all
sudo /sbin/vgscan -v --mknodes
sudo /sbin/vgchange -ay
sudo /sbin/lvscan
sudo mount -av
```

3. If the rescan fails, restart the host instance so the OS rescans the volume groups. In SAP HANA verify that `/hana/data` is live; if not, contact Customer Care with the support bundle.

### Metrics based on SAP HANA monitoring views are missing

The agent logs show:

```text
{sql: Scan error on column index 0, name \"MEM_USED\": converting NULL to int64 is unsupported"}
```

Cause: the database user in `hana_monitoring_configuration.hana_instances.user` can't read the SAP HANA monitoring views, so the queries return no data. Resolution: with an administrative user such as `SYSTEM`, grant the `MONITORING` role (replace `DB_USERNAME`; see the `GRANT` statement, https://help.sap.com/docs/SAP_HANA_PLATFORM/4fe29514fd584807ac9f2a04f6754767/20f674e1751910148a8b990d33efbdc5.html):

```sql
GRANT MONITORING TO DB_USERNAME
```

or the `CATALOG READ` system privilege:

```sql
GRANT CATALOG READ TO DB_USERNAME
```

### Issue: Exceeding the `Filtered list cost overhead` quota

Quotas: 'Filtered list cost overhead' and `Filtered list cost overhead per minute per region`. Cause: version 3.7 or earlier of the agent frequently calls the `compute.zoneOperations.list` API to detect a live migration event, which can exhaust the quota in projects with many operations. Resolution: update to version 3.8 or later, which no longer calls that API for live migration checks (see operations-update-upgrade.md).

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/troubleshooting (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source writes the `gcloud compute snapshots list` command as two lines, `gcloud compute snapshots list` and `  --filter="sourceDisk:projects/PROJECT_ID/zones/ZONE_ID/disks/DISK_NAME"`, without a `\` continuation.
- Source inconsistency: the error text shown for the missing monitoring views contains `name \"MEM_USED\": ... unsupported"}` with unbalanced quoting; it is kept as the source writes it.
- Destructive or production-affecting steps, run as root against a production SAP system: `dmsetup remove_all`, `vgchange -ay`, `mount -av`, `xfs_freeze -u`, `BACKUP DATA FOR FULL SYSTEM CLOSE SNAPSHOT ... UNSUCCESSFUL`, and restarting the host instance. Keep the source's order and try them in a non-production system first. `GRANT MONITORING` / `GRANT CATALOG READ` give the user read access to SAP HANA monitoring views.
- Backint and disk snapshot features are in category agent-for-sap-backup (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/backint-backup-recovery). Cloud Storage roles belong to the gcp-storage skill, `roles/cloudkms.*` to gcp-security, snapshots and `attach-disk` to gcp-compute, quotas to gcp-foundation.
- To get support, gather the diagnostic information in getting-support-diag-info.md and contact Cloud Customer Care.

## Related

- [troubleshooting.md](./troubleshooting.md)
- [getting-support-diag-info.md](./getting-support-diag-info.md)
- [operations-update-upgrade.md](./operations-update-upgrade.md)
