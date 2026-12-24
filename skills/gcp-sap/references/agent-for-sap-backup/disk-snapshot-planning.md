---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/disk-snapshot-backup-recovery
---

# Disk snapshot backup and recovery planning

Planning guide for the disk snapshot feature of Google Cloud's Agent for SAP (3.17 (latest) documentation). It backs up and recovers SAP HANA systems running on Compute Engine instances by integrating with the SAP HANA Data snapshots feature, using standard or archive snapshots of the disks that host `/hana/data`. Availability (from the agent planning guide): generally available (GA) for scale-up systems with `/hana/data` on a single disk; Preview for scale-up systems with striped disks and for scale-out systems without host auto-failover (contact Customer Care).

## Signature / Usage

### IaC-deployed systems: recover by changing the disk definition

The agent can create snapshot backups for systems deployed with Infrastructure as Code (IaC) tools such as Terraform but cannot perform recovery, because recovery recreates the `/hana/data` disks and conflicts with IaC state management (a later IaC check could reattach the old disks or delete the new ones, which can severely affect the SAP HANA database). The source's high-level procedure: stop SAP HANA, stop the Compute Engine instance(s) (all instances in HA or DR), change the definition of the `/hana/data` disks (primary node for HA / DR) so they are recreated from an existing snapshot, apply the configuration, then recover the database. For the Terraform configurations provided by Google Cloud, include the `snapshot` argument in `./terraform/modules/sap_hana/main.tf` (single `/hana/data` disk only; contact Customer Care for more than one disk):

```text
# Split data/log/sap disks
resource "google_compute_disk" "sap_hana_data_disks" {
 count   = var.use_single_shared_data_log_disk ? 0 : var.sap_hana_scaleout_nodes + 1
 name    = format("${var.instance_name}-data%05d", count.index + 1)
 type    = local.final_data_disk_type
 zone    = var.zone
 size    = local.data_pd_size
 snapshot = "hana-SID-snapshot-YYYYMMDD-HHMMSS"
 project = var.project_id
 provisioned_iops = local.final_data_iops
}
```

Apply the modified configuration:

```bash
terraform validate
terraform apply
```

## Options / Props

### Limitations

| Limitation | Source statement |
|------------|------------------|
| Scale-out host auto-failover | Not usable for SAP HANA scale-out host auto-failover deployments. |
| `/hana/data` layout | Hosted on one or more SSD-based Persistent Disk or Hyperdisk volumes that host no other SAP HANA volume (the snapshot must not include the log area, see SAP Note [2039883 - FAQ: SAP HANA database and data snapshots (storage snapshots)](https://me.sap.com/notes/2039883)); mapped to a logical volume; with more than one disk the feature is usable only if the underlying disks are Hyperdisk volumes. |
| IaC deployments | The agent can create backups but cannot perform recovery. |
| Agent location | Backup and recovery must use the agent instance on the same Compute Engine instance that hosts the SAP HANA database. |
| `sudo` access | Root access or an appropriate `sudo` group for certain OS commands. |
| Storage pools | Instant snapshots and consistency group backups are not supported if the disks are part of a storage pool. |

Striped data disks (`/hana/data` on more than one disk): contact Customer Care to back up such deployments (source note).

### Permissions to set

Permissions are set for the Google Cloud project, for the OS user that runs the agent commands (the SAP HANA OS user or your own user) and for the SAP HANA database user used by the agent. Details are on the backup page.

### Backup steps by topology

| Topology | Agent steps after `hanadiskbackup` |
|----------|------------------------------------|
| Scale-up, `/hana/data` on one disk | Validate arguments; connect to SAP HANA; verify there is no existing snapshot of the disk (otherwise exit and create no backup unless `abandon-prepared=TRUE`); tell SAP HANA snapshot creation started; snapshot the Persistent Disk or Hyperdisk; tell SAP HANA it succeeded. |
| Scale-up, `/hana/data` on multiple disks | Validate; connect; find the disks (skipped from agent version 3.7 if `-source-disks` is given); verify all disks belong to the same consistency group (CG); verify there is no existing snapshot based backup (unless `abandon-prepared=TRUE`); inform SAP HANA; create the SAP HANA snapshot through HDBSQL; create an instant snapshot group; convert all instant snapshots to standard or archive snapshots (standard by default, `snapshot-type=ARCHIVE` for archive); delete the instant snapshot group; inform SAP HANA of success. |
| Scale-out except host auto-failover | Same sequence as the multiple-disk case, without the disk discovery step. |

If the agent fails any step it marks the snapshot `UNSUCCESSFUL` in SAP HANA and exits; review `hanadiskbackup.log` (in `/var/log/google-cloud-sap-agent/` when run as `root`; from version 3.17 in `~/.local/state/google-cloud-sap-agent/` when run as a non-root user) and re-run `hanadiskbackup`.

### Recovery steps by topology (`hanadiskrestore`)

| Topology | Agent steps |
|----------|-------------|
| One data disk | Validate arguments; stop SAP HANA; unmount `/hana/data`; detach the disk; create a new disk from the snapshot; attach it; rescan SAP HANA volume groups. Then recover the database manually. |
| Striped data disks | Validate; stop SAP HANA; unmount `/hana/data`; detach the disks; remove them from the consistency group; filter the snapshots for the consistency group; create new disks; attach; add to the consistency group; rescan. Then recover the database manually. |
| Scale-out except host auto-failover | You stop SAP HANA and unmount `/hana/data` on all nodes; the agent validates, detaches, removes from the CG, filters snapshots, creates and attaches disks and adds them to the CG; then you rescan volume groups and recover. Review `hanadiskrestore.log` if a step fails (in `/var/log/google-cloud-sap-agent/` as `root`; from version 3.17 in `~/.local/state/google-cloud-sap-agent/` as a non-root user). |

Point-in-time recovery additionally needs SAP HANA delta and log backups (log backups by Backint or a file system backup); a timestamp in the future recovers to the most recent state. Snapshot backups of one system can recover another system (system copy / refresh).

### Encryption

Data is encrypted at rest with AES-256 by default; snapshots can use CMEK or CSEK, and SAP HANA data volume encryption adds a further layer. During `hanadiskrestore` the agent supports these CMEK pathways for single or striped disks: Google default encryption (GMEK) to CMEK; CMEK to the same CMEK; CMEK to a different CMEK; cross-project CMEK; cross-organization CMEK (the source service account needs IAM permissions on the key and the destination organization's policies, such as Domain Restricted Sharing and VPC Service Controls, must permit access). CSEK is supported only for single-disk restorations (`-source-snapshot`), not for multi-disk restorations (`-group-snapshot-name`); CSEK and CMEK are mutually exclusive for the target disk.

### Metrics

Emitted to Cloud Monitoring on each `hanadiskbackup` run (controlled by `-send-metrics-to-monitoring`, default `TRUE`):

| Metric | Description |
|--------|-------------|
| `workload.googleapis.com/sap/agent/hanadiskbackup/status` | Boolean: `true` success, `false` failure. |
| `workload.googleapis.com/sap/agent/hanadiskbackup/totaltime` | Int seconds to create the snapshots, including the time to upload them to the specified Cloud Storage bucket. |
| `workload.googleapis.com/sap/agent/hanadiskbackup/dbfreezetime` | Int seconds the SAP HANA file system was frozen during the backup. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/disk-snapshot-backup-recovery (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0). Availability statement from https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/planning.
- Snippet fence tag: the source Terraform block has no language tag; it is shown as `text` because it is a fragment (a comment line precedes the resource).
- Cost: standard snapshots are charged; estimate with the Pricing Calculator from snapshot full / delta sizes, frequency, retention, single- or multi-region redundancy and inter- / intra-region transfer. Prices are not copied.
- Snapshots are incremental: after the first snapshot based backup, later backups are delta backups by default; no action is needed.
- HA: install the agent on primary and standby nodes; run `hanadiskbackup` only for `/hana/data` on the primary node, again on the new primary after failover, and give the SAP HANA hostname or IP address of the primary node's host, not the cluster virtual IP (VIP). Recovery can target the disks of either node.
- DR: install the agent on primary and standby hosts; run `hanadiskbackup` on the primary instance and, after promoting the standby, on the new primary; recover on the primary database instance.
- Scale-out: up to version 3.6 of the agent the feature is not compatible with scale-out deployments; from version 3.7 it works for scale-out systems without host auto-failover. Alternatives: Backup and DR (https://docs.cloud.google.com/backup-disaster-recovery/docs/backup/back-up-sap-hana-scaleout, gcp-storage skill) or the Backint feature.
- Best practices: combine methods (for example snapshots plus a full Backint or file system backup); run `hdbpersdiag` page consistency checks on `/hana/data` (requires downtime) and on temporary disks created from snapshots on another instance; delete old snapshots yourself because the agent does not maintain them; see https://docs.cloud.google.com/compute/docs/disks/snapshot-best-practices.
- Logging: `hanadiskbackup.log` and `hanadiskrestore.log` are in `/var/log/google-cloud-sap-agent/` when run as `root`; from version 3.17, when run as a non-root user (such as `SIDadm`), in `~/.local/state/google-cloud-sap-agent/`. A custom path can be set with `-log-path`; from version 3.16, a support bundle generated for a failed backup includes that custom log file. Default level `info`, change with `-loglevel`.
- The Terraform change and the recovery steps run against a production SAP system and stop SAP HANA and the instances; try them in a non-production system first. Terraform on Google Cloud is covered by the gcp-iac skill; Compute Engine disks and snapshots by the gcp-compute skill.

## Related

- [disk-snapshot-backup.md](./disk-snapshot-backup.md)
- [disk-snapshot-recovery.md](./disk-snapshot-recovery.md)
- [hanadiskrestore-arguments.md](./hanadiskrestore-arguments.md)
