---
source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrating-disk-groups
---

# Migrating VM disk groups (Migrate to Virtual Machines 5.0)

Groups perform bulk disk migration tasks on multiple VMs so disks can be migrated in batches (documentation version 5.0). The phases are the same as for an individual VM disk migration: Onboard, Replicate, Set VM target details, Test-clone (optional), Cut-over, Finalize. You add source VMs to a group before starting replication, then run each phase on the whole group or on a subset.

## Signature / Usage

### Target project

The host project is automatically added as a target project. Additional target projects are listed with:

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/migration/vms/target-projects/list (gcloud 593.0.0 help):

Adapted (not in the official docs): the `$ ` shell-prompt prefix of the gcloud help example is removed.

```bash
gcloud migration vms target-projects list
```

### Console workflow

All steps are done in the Google Cloud console (Migrate to Virtual Machines page): **Sources** tab > **Add to group**; **Groups** tab for **Migration** > **Start Replication** (under **All migrations in group** or **Selected migrations**), **Edit Target Details**, **Cut-Over and Test-Clone** (Test-clone, Cut-Over, Cancel), **Group Operations** > **Finalize**, **Group Assignment** > **Move to group** / **Remove from group**, and **Delete**. Target details can be set for the entire group, a subset of VMs, or an individual VM; later changes can override earlier ones.

## Options / Props

### Group characteristics

| Rule | Detail |
|---|---|
| Source | All source VMs in a group must be from the same source. |
| Membership | A source VM can belong to one group or to no group. |
| Operations | On all VMs in a group or on a subset. |
| Target | Configure for the entire group, then override for individual VMs. |
| Group name | Only lowercase letters (a-z), numbers and hyphens; must start with a lowercase letter and end with a lowercase letter or a number. |

### Limits and defaults

| Item | Value |
|---|---|
| Migrations in progress | Up to 200 at a time (excluding migrations in the Finalize phase). |
| Replication interval | Every 2 hours by default; set in seconds in the Replication policy. |
| Replication history | Up to 100 cycles per VM. |

### Per-VM settings when configuring several VMs

| Setting | Required |
|---|---|
| Persistent Disk volume **Name** | Required |
| **External IP** and **Internal IP** addresses | Optional |

### Target details

| Section | Field | Description |
|---|---|---|
| General | Project | Already added target project hosting the Persistent Disk volumes. |
| General | Zone | Zone for the Persistent Disk volumes. |
| Disk Configuration | Name | Disk name. |
| Disk Configuration | Disk Type | Persistent Disk type. |
| Disk Configuration | Labels | Key/value labels. |
| Attach to a VM | Attach disks to VM | **Don't attach to a VM**, or **Create a VM from a disk image** (then set the VM target details as for VM migration). |
| Replication Policy | Replication idle duration between cycles | Frequency in seconds; the idle-time counter starts after the previous cycle ends. |

A checkbox next to each disk selects whether it is created in the target project on clone or cut-over.

## Notes

- Applies to Migrate to Virtual Machines documentation version 5.0. Prerequisites: enable Migrate to Virtual Machines services; for VMware sources only, install the Migrate Connector.
- You can migrate a VM's boot disk as a data disk when OS adaptation is not needed; migrate the boot disk with the OS through VM migration instead.
- You cannot switch the migration type of a VM that belongs to a group: remove the VM from the group (Group Assignment), then use Migration > Convert to VM migration on the Disk Migrations tab. Switching clears the target details but keeps replication progress.
- Test-clone: VMs without a valid target environment or not in Active (Current cycle: XX%) / Active (Idle) are ignored when you test the whole group; selected VMs must all qualify. A Paused VM can be test-cloned if it completed at least one replication. New replication data and target-detail changes apply only to new test-clones. Delete test-clone VMs afterwards to stop charges.
- Cut-over (a short VM downtime; plan a maintenance window): cut-over of the whole group only handles Active / Active (Idle) VMs; a VM already in the Cut-over state can be cut over again by selecting it in the table (individually or with other selected VMs); a group-wide Cut-Over skips it. Replication cannot be paused on a VM. Cancelling does not restart the source VM. Retry: Migration > Resume Replication, then cut over again. Roll back: restart the source VM, redirect traffic, copy new data, optionally delete the Persistent Disk volumes, resume replication, retry.
- Irreversible and billed: replication data is charged until Finalize; Finalize (only for VMs in the Cut-Over state) deletes replication data but not Persistent Disk volumes; Persistent Disk volumes created during the testing phase must be deleted manually and are charged until they are deleted. Deleting a group does not affect its VMs (migration information is retained). Deleting a migration removes replication data, disk configuration and monitoring history but not the source VM. Try these operations in a disposable project first.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/migration/vms/target-projects/list (gcloud 593.0.0 help); it lists the target projects that the source's "add the target project" step and the group's disk target details refer to. The source twin has no code block.
- Distance: `gcp-compute` holds Compute Engine disks.
- Adapted from the official docs: the gcloud 593.0.0 help example is `$ gcloud migration vms target-projects list`; the `$ ` shell-prompt prefix is removed so the command can be pasted as it is.
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrating-disk-groups (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [migrating-disks.md](./migrating-disks.md)
- [migrate-unattached-disks.md](./migrate-unattached-disks.md)
- [troubleshooting.md](./troubleshooting.md)
