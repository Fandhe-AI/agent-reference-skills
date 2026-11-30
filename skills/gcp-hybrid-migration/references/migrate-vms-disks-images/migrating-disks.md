---
source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrating-disks
---

# Migrating VM disks to Persistent Disk (Migrate to Virtual Machines 5.0)

Migrate to Virtual Machines (documentation version 5.0) migrates the disks of a source VM to Persistent Disk volumes on Google Cloud with minimal interruption to the workload, and can optionally create a new VM instance and attach the migrated volumes to it. This page covers the disk migration of an onboarded source VM (all source types); unattached AWS disks are a separate flow.

## Signature / Usage

### Process

Disk migration follows the same steps as VM migration, so you can switch from VM migration to disk migration and the other way around at any point.

1. Onboard: select the VM whose disks you want to migrate.
2. Replicate: continuous background replication of the disks to Persistent Disk volumes until the final cut-over or until you delete the migration.
3. Set VM target details: settings for the Persistent Disk volumes, plus the VM instance settings if you create a new VM.
4. Clone disks to target (optional test-clone).
5. Cut-over disks to target: stops the source VM and performs a final replication.
6. Finalize: cleans up all resources consumed by the migration after a successful cut-over.

### Target project

The host project is automatically added as a target project. Additional target projects are listed with:

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/migration/vms/target-projects/list (gcloud 593.0.0 help):

Adapted (not in the official docs): the `$ ` shell-prompt prefix of the gcloud help example is removed.

```bash
gcloud migration vms target-projects list
```

### Console workflow

All steps are done in the Google Cloud console (Migrate to Virtual Machines page): **Sources** tab, **Add Migrations** > **Disk Migration**, then the **VM Disk Migrations** tab for **Migration** > **Start Replication**, **Pause** / **Resume**, **Edit Target Details**, **Cut-Over and Test-Clone**, **Finalize** and **Delete**. Replication is done at the VM level: all disks of the VM are replicated and you cannot select individual disks to replicate, but you can select individual disks to create in the test-clone or cut-over phases.

## Options / Props

### Prerequisites

| Requirement | Detail |
|---|---|
| Services | Enable Migrate to Virtual Machines services. |
| VMware sources only | Install the Migrate Connector. |

### Limits and defaults

| Item | Value |
|---|---|
| Migrations in progress | Up to 200 at a time (excluding migrations in the Finalize phase), per host project and region, across all source types (for example 100 VMs from VMware and 100 from AWS). |
| Replication interval | Every 2 hours by default (set in seconds in the Replication policy of the target details); the idle-time counter starts after the previous cycle ends. |
| Replication history | Up to 100 cycles per VM. |
| Replication mechanism | First sync snapshots the data disks; incremental steps replicate changed blocks using Change Block Tracking (CBT). |

### Replication status values

| Status | Meaning |
|---|---|
| Pending | VM is being onboarded. |
| Ready | VM is onboarded but not replicating yet. |
| First sync | First replication step, followed by the sub-step. |
| Active (Current cycle: XX%) / Active (Idle) | Incremental replication; first sync succeeded. |
| Paused | Replication paused. |

### Target details

| Section | Field | Description |
|---|---|---|
| General | Project | Project hosting the Persistent Disk volumes; must be an already added target project. |
| General | Zone | Zone for the Persistent Disk volumes. |
| Disk Configuration | Name | Disk name. |
| Disk Configuration | Disk Type | Persistent Disk type. |
| Disk Configuration | Customer managed encryption key | CMEK; the Compute Engine Service Agent needs the Cloud KMS CryptoKey Encrypter/Decrypter role. If a key is set for the source, the same key is used; if not, no encryption type can be selected. |
| Disk Configuration | Labels | Key/value labels. |
| Attach to a VM | Attach disks to VM | **Don't attach to a VM**, or **Create a VM from a disk image** (then set the VM target details as for VM migration). |
| Replication Policy | Replication idle duration between cycles | Replication frequency in seconds. |

## Notes

- Applies to Migrate to Virtual Machines documentation version 5.0.
- Boot disk: you can migrate a VM's boot disk as a data disk when OS adaptation is not needed; to migrate the boot disk with the OS so it can be used as a boot disk, VM migration is more suitable.
- Switching from disk migration to VM migration (Migration > Convert to VM migration) clears the target details but keeps the replication progress; update the target details before clone or cut-over.
- A VM in the Paused state can be test-cloned only if it has completed at least one replication. Each test-clone is built from the most recently completed replication cycle with the current target details; new replication data and target-detail changes apply only to new test-clones. Delete an existing test-clone instance before creating one with the same name, or set new unique disk names. Test-clone disks and VMs are managed with Compute Engine tools, not Migrate to Virtual Machines.
- Cut-over: replication cannot be paused; the source VM is shut down (a short downtime, so use a maintenance window), final replication runs, replication stops and the Persistent Disk volumes are created. Cancelling a cut-over does not restart the source VM; restart it manually. Retry: select a VM in the Cut-Over state, Migration > Resume Replication, retry. Roll back: restart the source VM, redirect traffic, copy new data if needed, optionally delete the Persistent Disk volumes, resume replication (from the last snapshot) and retry cut-over.
- Irreversible and billed: replication data is kept after cut-over and charged until you finalize; Finalize deletes all replication data and storage resources but does not delete Persistent Disk volumes (test-clone volumes must be deleted manually and are charged until then). In the Finalized state only deleting the migration and group add / remove are allowed. Deleting a migration removes replication data, disk configuration, monitoring history and the VM from the onboarded list, but not the source VM. Try these operations in a disposable project first.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/migration/vms/target-projects/list (gcloud 593.0.0 help); it lists the target projects that the source's "add the target project" step and the disk target details refer to. The source twin has no code block.
- Distance: `gcp-compute` holds Compute Engine disks and snapshots; `gcp-security` holds Cloud KMS / CMEK.
- Adapted from the official docs: the gcloud 593.0.0 help example is `$ gcloud migration vms target-projects list`; the `$ ` shell-prompt prefix is removed so the command can be pasted as it is.
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrating-disks (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [migrating-disk-groups.md](./migrating-disk-groups.md)
- [migrate-unattached-disks.md](./migrate-unattached-disks.md)
- [cmek.md](./cmek.md)
- [troubleshooting.md](./troubleshooting.md)
