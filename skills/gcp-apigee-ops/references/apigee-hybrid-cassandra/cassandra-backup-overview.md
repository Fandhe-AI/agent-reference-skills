---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/cassandra-backup-overview
---

# Cassandra backup and restore overview (Apigee hybrid v1.17)

Apigee hybrid backup and restore creates backups of the hybrid runtime data (Cassandra) and restores them to a previous working snapshot in disaster scenarios. Backup availability and retention depend on the backup infrastructure you provide.

## Signature / Usage

Backups are configured in `overrides.yaml` and run as a Kubernetes cron job. The `cassandra.backup` block for a Cloud Storage backup looks like this:

```text
cassandra:
    ...

    backup:
      enabled: true
      serviceAccountPath: SA_JSON_FILE_PATH
      dbStorageBucket: CLOUD_STORAGE_BUCKET_NAME
      schedule: BACKUP_SCHEDULE_CODE
      cloudProvider: "GCP"  # For remote server backup set this to HYBRID (all caps)

    ...
```

`SA_JSON_FILE_PATH` is the path to the backup service account key file, relative to the `apigee-datastore` chart directory (for example `myproject-apigee-cassandra.json`), as the backup scheduling page (schedule-cassandra-backup-gcs.md) requires.

## Options / Props

### Backup methods

| Method | Recommended for | Storage |
|---|---|---|
| Apigee hybrid CSI backup and restore (Kubernetes CSI snapshots) | Hybrid instances hosted in Google Cloud, AWS or Azure | Disk snapshots of the underlying storage system |
| Non-CSI hybrid backup in Cloud Storage | On-prem installations | Configured Cloud Storage buckets in your Google Cloud project |
| Non-CSI hybrid backup in a remote server | On-prem installations | A directory on a remote server that you specify |

### What is backed up

| Entity | Description |
|---|---|
| Cassandra schema | Including the user schema (Apigee keyspace definitions). |
| Partition token information | Per Cassandra node in the cluster. |
| Cassandra data snapshot | A snapshot of the persisted runtime data at backup time. |

## Notes

- The chart-relative rule for `serviceAccountPath` comes from https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/schedule-cassandra-backup-gcs (retrieved 2026-11-30): "The path must be relative to the apigee-datastore chart directory."
- Applies to Apigee hybrid v1.17.
- Components other than Cassandra (MART, Controller and Watcher, Istio, Runtime / Sync / UDCA, Telemetry, Cert manager, Redis) are stateless; reinstalling them with the existing overrides is sufficient during recovery.
- Do not store backups on a Kubernetes node inside the hybrid cluster (nodes can be autoscaled, the host filesystem deleted, instances terminated). Use a network volume mount on a highly available server.
- Cassandra keeps at least three copies of the data in each region or data center. Backups are not enabled by default. They are intended for disaster recovery, not for restoring data lost to accidental deletion.
- Once a schedule is applied, a Kubernetes backup job runs per the schedule, triggers a backup script on each Cassandra node, archives the node data and sends the archive to Cloud Storage or a directory on a remote server.
- Take a backup of the `overrides.yaml` file(s) and keep a copy for recovery. Backup of Kubernetes Secrets, Certificates and ConfigMaps is out of scope; consult your Kubernetes vendor.
- Timestamps in file and snapshot names are in UTC.
- Security: Cloud Storage backups are encrypted by default. For backups elsewhere, data is encrypted during transfer to the remote server, but you must ensure it is encrypted at rest on the server.
- Distance line: Backup and DR, Transfer Appliance and Storage Transfer Service are in `gcp-storage`.
- Snippet taken from https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/schedule-cassandra-backup-gcs
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/cassandra-backup-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [schedule-cassandra-backup-gcs.md](./schedule-cassandra-backup-gcs.md)
- [cassandra-csi-backup-restore.md](./cassandra-csi-backup-restore.md)
- [monitor-cassandra-backups.md](./monitor-cassandra-backups.md)
- [restore-cassandra-backup.md](./restore-cassandra-backup.md)
