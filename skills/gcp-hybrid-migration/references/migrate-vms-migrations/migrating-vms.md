---
source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrating-vms
---

# Migrating individual VMs (Migrate to Virtual Machines 5.0)

Migrate to Virtual Machines 5.0 migrates a source VM in six phases: Onboard, Replicate, Set VM target details, (Optional) Test-clone, Cut-over and Finalize. The VMs created during a migration are called migrating VMs. Replication is continuous until the final cut-over or until you delete the migration. VM migration follows the same steps as disk migration, so you can switch from VM migration to disk migration (and back) at any point. The source shows the Google Cloud console steps; this page keeps the phases, limits and conditions.

## Signature / Usage

### Prerequisites

- Enable the Migrate to Virtual Machines services.
- Only for VMware VM migration: install the Migrate Connector (see `migrate-connector.md`).
- Compute Engine guest agents and services are installed automatically during migration; security features such as SELinux, anti-viruses and firewalls may interfere with them.
- You need at least 128 MB of free space in the boot partition of a VM that you want to migrate.

### Target project

The host project is automatically added as a target project. The target projects that exist can be listed with the following command.

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/migration/vms/target-projects/list (gcloud 593.0.0 help):

Adapted (not in the official docs): the `$ ` shell-prompt prefix of the gcloud help example is removed.

```bash
gcloud migration vms target-projects list
```

### Additional licenses (target details)

Up to 10 additional licenses (valid URL format) can be added in the Additional configuration section of Target details, for example:

```text
https://www.googleapis.com/compute/beta/projects/windows-sql-cloud/global/licenses/sql-server-2012-enterprise
```

### BIOS to UEFI conversion

Migrate to Virtual Machines can convert a legacy BIOS VM instance to a UEFI-enabled Shielded VM instance during migration. The conversion is performed during the instance adaptation process and is enabled by setting the **Boot mode** to **UEFI** in the Compute Engine target details.

1. Onboard the source VM: **Migrate to VMs** page > **Sources** tab > choose the source (status must be **Active (connected)**; troubleshoot **Offline** or **Pending**) > select VMs > **Add Migrations** > **VM Migration** > confirm (replication status shows **Pending** or **Ready**).
2. Start replication: **Migrations** tab > VMs with status **Ready** > **Migration** > **Start Replication**. The first sync performs a full disk snapshot and may take time; **Active** indicates incremental sync every two hours.
3. Convert: **Migrations** tab > select VMs > **Edit target details** > in the side panel configure the Compute Engine target settings and set **Boot mode** to **UEFI** in the advanced settings.

## Options / Props

### Phases

| Phase | What happens |
|---|---|
| Onboard | Select the VMs to migrate. Replication status is **Pending** (being onboarded) then **Ready** (onboarded, not replicating yet). |
| Replicate | First replication step: initial snapshot of the data disks (status **First sync**). Incremental steps follow every two hours by default, using Change Block Tracking (CBT) (status **Active**). |
| Set VM target details | Project, instance type, memory, network, and more. Can be modified at any time; the settings at the time of the operation are used. |
| Test-clone (optional) | Clone from the most recently completed replication cycle using the current target details. |
| Cut-over | Waits for an active cycle, shuts down the source VM, final replication, stops replication, creates the Compute Engine instance from the final data. |
| Finalize | Deletes all replication data and other storage resources of the migrated VM. Allowed only for VMs in the **Cut-Over** state. |

### Limits and conditions

| Item | Value |
|---|---|
| Migrations in progress | Up to 200 at a time (excluding migrations in the Finalize phase), per host project and region, for VMs of all source types (for example 100 from VMware and 100 from AWS). |
| Many disks | When migrating VM instances with 16 or more disks to regions that don't support N2 machines, migrate fewer than 200 VMs concurrently. |
| Replication history | Up to 100 cycles are saved and displayed per VM. |
| Replication interval | Default 2 hours (set in seconds in **Replication policy**); the idle time counter starts after the previous cycle ends. |
| Source power status | Suspended, On or Off VMs can all be migrated. |
| Test-clone / cut-over states | Only VMs in **Active (Current cycle: XX%)** or **Active (Idle)** state. A VM in the **Paused** state can be test-cloned if it has completed at least one replication. |
| Cut-over | Replication cannot be paused. Includes short VM downtime; schedule a maintenance window. |
| Azure source VMs with more than one disk | Disk snapshots are taken independently, so data may have minor discrepancies; do not use test-clones as a production replacement when you cut over. |
| Licensing | PAYG and BYOL, based on the source operating system; PAYG is applied by default where supported. Some OS types (such as CentOS and Debian) don't support a license; an unsupported license type causes an error at test-clone or cut-over. |

### Target details

| Section | Field | Notes |
|---|---|---|
| General | Instance name, Project, Zone, Labels | Project must already be added as a target. The region is the one specified when the Migrate Connector was registered. |
| Machine configuration | Machine type series, Machine type | OS type is determined automatically from the source VM; PAYG licensing is applied. |
| Machine configuration | On host maintenance | Default: Migrate VM Instance (Recommended); or Terminate. |
| Machine configuration | Automatic restart | Default: On (Recommended). |
| Machine configuration | Metadata | Limit of 64K characters for all metadata key/value pairs per migrated VM. |
| Networking | Network name, Subnetwork name | Subnetwork must belong to the network. |
| Networking | External IP address | Default None; or Ephemeral. |
| Networking | Internal IP address | Default Ephemeral (Automatic); Ephemeral (Custom); or a reserved internal IP. |
| Networking | Hostname | RFC 1035. Windows hostname can be changed via the TargetDetails API; update Active Directory afterwards so AD trust doesn't break. |
| Networking | Add Network Interface | Additional NICs on the same VPC network are supported only if attached to the same VPC network as `nic0`; other configurations may save but instantiation fails. A NIC cannot be added or removed after the instance is created by `test-clone` or `cut-over`. |
| Networking | Network tags | For firewall rules and routes. |
| Additional configuration | Service account | None assigned by default. To attach one, both the calling principal and the Migrate to Virtual Machines service agent need `roles/iam.serviceAccountUser` on it; the calling principal's permission is verified when you configure target details and when you create a test-clone or cut-over job. |
| Additional configuration | Disk type | Regional `pd-standard` disks smaller than 200 GB are increased to 200 GB. |
| Additional configuration | Storage pools | Enabled only for Hyperdisk Balanced disks on a supported machine series; the storage pool must be in the same zone and project as the target VM. |
| Additional configuration | Customer managed encryption key | Grant the Cloud KMS CryptoKey Encrypter/Decrypter role to the Compute Engine Service Agent. |
| Additional configuration | Convert BIOS to UEFI | Only for operating systems marked in **BIOS to UEFI conversion supported** in Supported operating systems. |
| Additional configuration | Secure boot | All selected VMs must have an EFI boot option. |
| Additional configuration | License type, Additional licenses | Up to 10 additional licenses. |
| Sole tenancy | Node affinity labels, Minimum vCPUs allocated | Requires a sole-tenant node template and node group in the target project and zone. |
| Replication Policy | Replication idle duration between cycles | In seconds. |

### BIOS to UEFI conversion prerequisites

| Requirement | Detail |
|---|---|
| VM instances | Existing VM instances to migrate to, or create new ones. |
| IAM role | VM Migration Administrator (`roles/vmmigration.admin`). |
| IAM role | VM Migration Service Agent (`roles/vmmigration.serviceAgent`). |

## Notes

- Test-clone: new replication data and target detail changes apply only to new test-clones. A test-clone is a snapshot; delete the instance (it is billed until deleted) before reusing its name, or set a new instance name and different reserved/custom IPs. Manage and delete test-clone instances with Compute Engine tools.
- Cut-over: cancel with Cancel Cut-Over; if you want to resume use of the source VM you must restart it manually. To retry, select a VM in **Cut-Over** state, choose Resume Replication, then retry. Rollback: start the stopped source VM, redirect traffic, copy new data if needed, optionally delete or shut down the Compute Engine instance, resume replication (from the last snapshot) and retry cut-over.
- Finalize: replication data is retained after cut-over (storage is charged until finalize). Finalize does not delete Compute Engine instances; test-clone instances must be deleted manually. In **Finalized** state only Delete and add to/remove from a group are allowed.
- Delete a migration: removes replication data, Compute Engine configuration, monitoring history and the VM from its group; the source VM is not affected and can be onboarded again.
- Switching from VM migration to disk migration clears the target details (replication progress is kept); update them before clone or cut-over.
- Destructive/irreversible: cut-over shuts down the source VM; finalize and delete remove replication data. Try the flow in a disposable project first; replication and instances are billed.
- Omitted: the source also shows the Console click-paths for each phase.
- No `gcloud migration vms migrating-vms` command exists in gcloud 593.0.0 help (GA or alpha); the snippet above is the only matching command.
- Source inconsistency: the Add Network Interface row above follows this source ("supported only if the additional network interfaces are attached to the same VPC network as the `nic0` interface"), while the machine image import page (https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/machine-image-import, see [machine-image-import.md](../migrate-vms-disks-images/machine-image-import.md)) says "Attaching multiple network interfaces to the same VPC network is not supported." Both are kept as written.
- Source inconsistency: the 128 MB boot-partition minimum above differs from the "up to 256 MiB in `/boot`" that the OS adaptation page lists; see [vm-adaptations.md](./vm-adaptations.md).
- The Compute Engine instance configuration is owned by `gcp-compute`; the target project and service account setup is described in the same category's overview pages (https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/get-started/target-project).
- Adapted from the official docs: the gcloud 593.0.0 help example is `$ gcloud migration vms target-projects list`; the `$ ` shell-prompt prefix is removed so the command can be pasted as it is.
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrating-vms (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/migration/vms/target-projects/list (gcloud 593.0.0 help); it lists the target projects that the source's "Add a target project" step and the VM target details refer to.

### BIOS to UEFI conversion notes

- The BIOS to UEFI source page contains no code.
- Costs: the source lists Compute Engine as the billable component and links the pricing pages and Google Cloud Pricing Calculator.
- The source describes the Shielded VM security benefits on a separate page (Use Shielded VMs to strengthen cloud security) and links "Migrate individual VMs" (this page) for the full VM migration flow.
- Distance: `gcp-compute` holds Shielded VM and Compute Engine boot modes.
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/bios-to-uefi-upgrade (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [migrating-vm-groups.md](./migrating-vm-groups.md)
- [migration-progress-details.md](./migration-progress-details.md)
- [migrate-connector.md](./migrate-connector.md)
