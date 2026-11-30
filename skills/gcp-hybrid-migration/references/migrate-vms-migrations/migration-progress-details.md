---
source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migration-progress-details
---

# Migration progress details and migrating VM lifecycle (Migrate to Virtual Machines 5.0)

Lists the steps and sub-steps of replication cycles, test-clone and cut-over, the adaptation report generated during migrations, and (merged from the "Lifecycle of a migrating VM" page) the 100-day lifespan, extension and states of a migrating VM.

## Signature / Usage

### Adaptation report example

Migrate to Virtual Machines generates adaptation reports during replication cycles, test-clone and cut-over. The report is available after at least one replication cycle: open the migrating VM, **Replication History** tab, a completed replication cycle, then the Cloud Logging icon.

```text
"Adaptation report: root:{type:{value:\"linux\"} osinfo:{value:\"ubuntu14.04\"} distro:{value:\"ubuntu\"} product_name:{value:\"Ubuntu 14.04.5 LTS\"} major_version:{value:14} minor_version:{value:4}} boot_type:BIOS guest_os_features:\"VIRTIO_SCSI_MULTIQUEUE\" applied_license:{type:NONE default:true}"
```

## Options / Props

### Replication cycle sub-steps

| Replication status sub-step | Actions performed |
|---|---|
| Initializing replication | Initiating migration cycle, creating a snapshot of the source VM, and scanning for changes in the source VM disk data. |
| Replicating | Live progress of the source VM data upload. |
| Post processing | Creating a snapshot of the target disks, running OS adaptations, and deleting the source VM snapshot. |
| Idle | There is no active cycle. |

### Test-clone sub-steps

| Sub-step | Actions performed | Comments |
|---|---|---|
| OS Adaptation | Running OS adaptation | (Optional) Visible if the target license has changed since the last successful adaptation run. |
| Preparing VM Disks | Preparing VM disks for migration, creating an image of the source VM. | |
| Instantiating Migrated VM | Creating the target VM with the migrated workload. | |

### Cut-over sub-steps

| Sub-step | Actions performed | Comments |
|---|---|---|
| Previous Replication Cycle | Identical to any replication cycle (including the same sub-steps). | (Optional) Visible if a prior replication cycle was active when the cut-over job was created. |
| Shutting down VM | Shut down the source VM. | Initiates source VM down-time. |
| Final sync | Final replication cycle (including the same sub-steps). | |
| Preparing VM disks | Preparing VM disks for migration, creating an image of the source VM. | An identical action is performed during the test-clone phase. |
| Instantiating Migrated VM | Creating the target VM with the migrated workload. | An identical action is performed during the test-clone phase. |

### Adaptation report fields

| Field | Description |
|---|---|
| status | Status of this adaptation report: `SUCCESS`, `FAILURE`. |
| errors | List of errors in this adaptation report. |
| warnings | List of warnings in this adaptation report. |
| root | The root file system of the OS. |
| boot_type | Boot type of the VM: `UNKNOWN`, `BIOS`, `UEFI`. |
| guest_os_features | Guest OS Features to attach on the boot disk. |
| licenses | Licenses to attach on the boot disk. |
| applied_license | License information to support user license type setting. `applied_license.default` indicates whether the default license is applied: `TRUE` (default) or `FALSE`. `applied.license.type` specifies the applied license if `applied_license.default` is `FALSE`: `UNSPECIFIED`, `NONE`, `BYOL`, `PAYG`. |

### Migrating VM lifespan

| Item | Value |
|---|---|
| Active period | 100 days from the time the VM appears in the **VM Migrations** tab. Active states: `FIRST_SYNC`, `ACTIVE`, `PAUSED`, `CUTTING_OVER`, `FINAL_SYNC`, `CUTOVER`, `FINALIZING`. |
| `EXPIRED` | 100 days after creation; stays 30 days. Like `PAUSED`: the VM stops cycling but its resources aren't deleted. |
| Extension | Extend by an additional 100 days, only once, only two weeks before expiry and during the expiration period (86 to 130 days from creation). Maximum total lifespan 200 days including the extension. Extending sets the VM state to `ACTIVE`. |
| `FINALIZED_EXPIRED` | If not extended between 86 and 130 days. Cannot be recovered; allocated resources are deleted (like `FINALIZED`). |
| Direct expiry | A VM in `PENDING`, `READY`, `ERROR` or `FINALIZED` state for 100 days moves directly to `FINALIZED_EXPIRED`. |

### States of a migrating VM

| VM Status | Description |
|---|---|
| `ACTIVE` | The replication is active, and the replication is running or scheduled to run. |
| `CUTOVER` | The source VM was stopped and replicated. The replication is currently paused. |
| `CUTTING_OVER` | The source VM is being turned off, and a final replication is currently running. |
| `ERROR` | The replication process encountered an unrecoverable error and was aborted. |
| `EXPIRED` | The migrating VM is moved to the `EXPIRED` state a 100 days after creation. The VM stays in this state for 30 days. In this state, the VM stop cycling, but its resources won't be deleted. |
| `FIRST_SYNC` | Migration is going through the first sync cycle. |
| `FINAL_SYNC` | A cutover job is active and replication cycle is running the final sync. |
| `FINALIZING` | The migrating VM is being finalized and migration resources are being removed. |
| `FINALIZED` | The replication process is complete and the migrating VM is finalized. |
| `FINALIZED_EXPIRED` | The migrating VM is expired and finalized. |
| `PENDING` | The VM in the source is being verified. |
| `PAUSED` | The replication was paused by the user and no cycles are scheduled to run. |
| `READY` | The source VM was verified and the VM is ready to start replication. |

## Notes

- At least one snapshot per volume is maintained between cycles. Don't delete these snapshots or you will need to restart your replication process. Snapshots include the tags from **User tags** of the source creation plus tags unique to Migrate to Virtual Machines; deprecated snapshots are cleaned on a best-effort basis.
- Corrected from the official docs: the source's states table describes `CUTOVER` as "paused by you", `CUTTING_OVER` as "stopped and replicated" and `PAUSED` as "stopped and replicated"; the `vmmigration` v1 Discovery document describes `CUTTING_OVER` as "The source VM is being turned off, and a final replication is currently running.", `CUTOVER` as "The source VM was stopped and replicated. The replication is currently paused." and `PAUSED` as "The replication was paused by the user and no cycles are scheduled to run." The `CUTOVER`, `CUTTING_OVER` and `PAUSED` rows use the Discovery descriptions (https://vmmigration.googleapis.com/$discovery/rest?version=v1, bundled with google-api-python-client v2.202.0).
- Extend a migrating VM: **VM Migrations** tab, select VMs, Migrations > **Extend migration**. The source also shows the Console steps for the adaptation report.
- Extending the lifespan avoids `FINALIZED_EXPIRED`, which deletes the VM's resources irreversibly; try lifecycle operations in a disposable project first.
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migration-progress-details (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/manage-migrating-vm (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [migrating-vms.md](./migrating-vms.md)
- [vm-adaptations.md](./vm-adaptations.md)
- [os-adaptation-errors-warnings.md](./os-adaptation-errors-warnings.md)
