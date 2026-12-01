---
source: https://docs.cloud.google.com/sap/docs/backup-recovery-for-hana-on-bare-metal-instances
---

# Backup and recovery for SAP HANA on Compute Engine bare metal instances

The backup and recovery strategy and best practices that Google Cloud recommends for SAP HANA systems on Compute Engine bare metal instances (C3 and X4). These multi-terabyte workloads need specific settings to optimize backup and recovery. The page is meant for SAP Basis administrators; backup guidance not specific to bare metal is in https://docs.cloud.google.com/sap/docs/sap-hana-operations-guide#backup_and_recovery, and the SAP-certified bare metal machine types are in https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide#bare-metal-machines-for-hana.

## Signature / Usage

Create backups during periods of lower processing activity to avoid resource contention. Disk snapshot based backups keep their snapshot in Google Cloud: deleting the entry of a storage snapshot from the SAP HANA backup catalog does not delete the disk snapshot, which you delete separately. The example below deletes two snapshots by name. Adapted (not in the official docs): the `$ ` shell-prompt prefix of the gcloud help example is removed.

```bash
gcloud compute snapshots delete snapshot-1 snapshot-2
```

Per the source, disk snapshot based backups are retained by default; you need your own retention policy and must delete snapshots manually when no longer required. Deleting an older snapshot does not invalidate a more recent one (https://docs.cloud.google.com/compute/docs/disks/snapshots#snapshot_deletion and https://docs.cloud.google.com/compute/docs/disks/manage-snapshots).

## Options / Props

### Recommended backup strategy (SAP HANA on C3 and X4 bare metal)

| Frequency | Activity |
| --- | --- |
| Weekly, at least once | Create a full system backup, for example with the Backint feature of Google Cloud's Agent for SAP (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/backint-backup-recovery) |
| Daily, at least once | Create a snapshot based backup of the SAP HANA data volume, for example with the disk snapshot feature of the agent (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/disk-snapshot-backup-recovery) |
| Every alternate day, at least once | Create a delta backup of the SAP HANA data volume |
| Every 15 minutes or less, depending on the database's log backup interval, or when the SAP HANA log segment becomes full | Create an SAP HANA log backup, for example with Backint |
| At least once during a backup retention cycle | Test the consistency of your backups, and test them with test recovery operations to verify that they are usable |

### Backint parameter values for maximum performance

For log backups, create a separate Backint configuration file and specify its path in the `log_backup_parameter_file` parameter of the SAP HANA `global.ini` file; in that Backint configuration file set:

| Parameter | Value |
| --- | --- |
| `parallel_streams` | 32 |
| `xml_multipart_upload` | `true` |
| `rate_limit_mb` | 2500 |

For data backups, set in the SAP HANA `global.ini` file:

| Parameter | Value |
| --- | --- |
| `parallel_data_backup_backint_channels` | 32 |

### Best practices

| Topic | Recommendation |
| --- | --- |
| Consistency and integrity checks | Backint based backups are checked for consistency during creation; use the `hdbbackupcheck` tool (https://help.sap.com/docs/SAP_HANA_ONE/1c837b3899834ddcbae140cc3e7c7bdd/77522ef1e3cb4d799bab33e0aeb9c93b.html) for integrity. Disk snapshot based backups are not checked automatically: use the `hdbpersdiag` tool (considerable time and manual effort, but required); see "Validate snapshot consistency" in https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/perform-disk-snapshot-backup-recovery#validate_snapshot_consistency |
| Recoverability checks | Use SAP's `hdbbackupdiak` tool (spelling as in the source; https://help.sap.com/docs/SAP_HANA_ONE/1c837b3899834ddcbae140cc3e7c7bdd/f60cd67cd71846a9ae3da198a78f7851.html) |
| Backup catalog housekeeping | Maintain the backup catalog and backup storage (https://help.sap.com/docs/SAP_HANA_ONE/1c837b3899834ddcbae140cc3e7c7bdd/cac903c28b0e4301b39814ef41dbf568.html) |
| Database encryption | SAP HANA can encrypt the data volume, log volume, and backups; encrypting the data volume and backups can negatively affect backup and recovery performance, so consider it in your RTO and backup strategy. Encrypting Google Cloud disks and snapshots has minimal impact |
| Backup encryption | Backint and disk snapshot backups are encrypted at rest by default; additional options: Backint "Encryption options for backups" and disk snapshot "Encrypt disk snapshots" in the Agent for SAP guides |
| Long term retention | Backint backups in Cloud Storage: set a retention policy on the bucket (https://docs.cloud.google.com/storage/docs/bucket-lock). Disk snapshots: see above |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/backup-recovery-for-hana-on-bare-metal-instances (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/snapshots/delete (gcloud 593.0.0 help); the source page has no code of its own.
- Adapted from the official docs: the `$ ` prompt prefix of the help example (`$ gcloud compute snapshots delete snapshot-1 snapshot-2`) is removed.
- Rationale in the source: a standard disk snapshot is an incremental point-in-time block copy that moves large amounts of data to a durable location such as Cloud Storage faster and with fewer resources; snapshot backups do not perform a logical integrity check, so corruption in the data volume is copied into the snapshot, which is why a weekly Backint full system backup (implicit consistency check) is required; point-in-time recovery to meet RPO combines Backint log volume backups with snapshot or Backint full database backups.
- Limitations of disk snapshot based backup with the agent: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/disk-snapshot-backup-recovery#limitations . You can add more Backint or snapshot backups to suit your RTO and RPO objectives.
- Deleting snapshots, or changing Backint retention or bucket retention policies, removes backups from a production system; try the commands in a disposable project first. Compute Engine snapshots belong to the `gcp-compute` skill; Backup and DR and Cloud Storage bucket lock belong to `gcp-storage`.

## Related

- [hana-bare-metal-maintenance-events.md](./hana-bare-metal-maintenance-events.md)
- [migrate-hana-to-bare-metal.md](./migrate-hana-to-bare-metal.md)
