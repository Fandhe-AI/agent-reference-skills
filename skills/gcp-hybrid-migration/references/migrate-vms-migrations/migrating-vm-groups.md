---
source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrating-vm-groups
---

# Migrating VM groups (Migrate to Virtual Machines 5.0)

Groups perform bulk migration tasks on multiple VMs so that VMs can be migrated in batches. The phases are the same as for an individual VM: Onboard, Replicate, Set VM target details, Test-clone (optional), Cut-over, Finalize. You add one or more source VMs to a group before starting replication, then run each phase on the whole group or on a subset. VM migration and disk migration can be switched at any point.

## Signature / Usage

### Target project

The host project is automatically added as a target project. Additional target projects are listed with:

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/migration/vms/target-projects/list (gcloud 593.0.0 help):

Adapted (not in the official docs): the `$ ` shell-prompt prefix of the gcloud help example is removed.

```bash
gcloud migration vms target-projects list
```

## Options / Props

### Group characteristics

| Rule | Detail |
|---|---|
| Source | All source VMs in a group must be from the same source. |
| Membership | A source VM can belong to one group or to no group. |
| Operations | On all VMs in a group, or on a subset. Target configuration can be set for the group and overridden per VM. |
| Group name | Only lowercase letters (a-z), numbers and hyphens; must start with a lowercase letter and end with a lowercase letter or a number. |
| Migrations in progress | Up to 200 at a time (excluding migrations in the Finalize phase). |
| VM power status when adding | Suspended, On or Off are all allowed. |
| Replication history | Up to 100 cycles saved and displayed per VM. |

### Per-phase behavior for groups

| Phase | Behavior |
|---|---|
| Start replication | **To replicate all VMs in the group**: Migration > Start Replication under **All migrations in group**. **Subset**: Start Replication under **Selected migrations**. Status shows **First sync**, **Active (Current cycle: XX%)** or **Active (Idle)**. |
| Configure targets | Most options apply to all selected VMs. Set individually per VM: Compute Engine instance **Name** (required), and **External IP** and **Internal IP** (optional). Settings not described in "Migrating individual VMs" are not supported. |
| Test-clone | Group-wide Test-clone ignores VMs without a valid target environment and VMs not in **Active (Current cycle: XX%)** or **Active (Idle)**. Selected VMs must all have a valid target and be in those states. A **Paused** VM can be tested if it completed at least one replication. |
| Cut-over | Same state and target rules as test-clone. A VM already in **Cut-over** state can be cut over again when you select it in the table (individually or with other selected VMs); group-wide Cut-Over performs it only on **Active** or **Active (Idle)** VMs. Replication cannot be paused on a VM. |
| Finalize | **Finalize** is enabled when selected VMs are all in **Cut-Over** state. Group-wide Migration > Finalize replication ignores VMs not in **Cut-Over**. Afterwards only Delete and add/remove from a group are allowed. |
| Remove from group | Group Assignment > Move to group or Remove from group, for all or selected migrations. The migration remains manageable on the **Migrations** tab. |

## Notes

- Cut-over includes a short VM downtime; schedule a maintenance window. Cut-over sequence: wait for active replication, shut down the source VMs, final replication, stop replication, create the Compute Engine instances from the final replicated data. To retry after cut-over, select a VM in **Cut-Over** state and choose Migration > Resume Replication.
- Azure source VMs with more than one disk: snapshots of each disk are taken independently and may have minor discrepancies; don't use test-clones as a production replacement when you cut over.
- Finalize deletes all replication data and other storage resources; storage is charged until then. It does not delete Compute Engine instances; test-clone instances are charged until deleted manually.
- Deleting a group has no effect on the individual VMs and their migration information is retained; deleting a group cannot be undone. Deleting a migration (also cannot be undone) removes replication data, Compute Engine configuration, monitoring history and the VM from its group; the source VM is unaffected and can be onboarded again.
- Switching to disk migration clears the target details (replication progress is kept); update them before clone or cut-over.
- Destructive or billed steps: try them in a disposable project first.
- Prerequisites as for an individual VM: Migrate to Virtual Machines services enabled and, for VMware VMs only, the Migrate Connector installed.
- Omitted: the source also shows the Console steps.
- No `gcloud migration vms groups` command exists in gcloud 593.0.0 help (GA or alpha); the snippet above is the closest matching command.
- Adapted from the official docs: the gcloud 593.0.0 help example is `$ gcloud migration vms target-projects list`; the `$ ` shell-prompt prefix is removed so the command can be pasted as it is.
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrating-vm-groups (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/migration/vms/target-projects/list (gcloud 593.0.0 help); it lists the target projects that the source's "Add a target project" step and the group's target details refer to.

## Related

- [migrating-vms.md](./migrating-vms.md)
- [migration-progress-details.md](./migration-progress-details.md)
