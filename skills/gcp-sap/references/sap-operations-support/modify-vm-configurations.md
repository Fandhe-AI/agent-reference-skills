---
source: https://docs.cloud.google.com/sap/docs/modifying_vm_configurations
---

# Modify the configuration of Compute Engine instances that run SAP

Considerations and framework for changing the configuration of the Compute Engine instances that run SAP workloads after deployment (workload growth, faster storage or networking, price-to-performance). Typical changes: disk size or type, a later CPU platform, a different machine type, storage layout or partitioning, a different network interface card or VPC network configuration.

## Signature / Usage

### Before you begin

- If you run SAP HANA with the SAP HANA Fast Restart option, specify the `nofail` option for the `tmpfs` mount in `/etc/fstab`, so the target instance can continue booting even if it has fewer NUMA nodes. The source's example entry (in the NUMA nodes row below): `tmpfsSBX0 /hana/tmpfs0/SBX tmpfs rw,nofail,relatime,mpol=prefer:0 0 0`.
- Back up your SAP system, review how to avoid downtime, and test the modifications in a non-production environment.

### Back up the instance configuration

Options: a boot disk snapshot (https://docs.cloud.google.com/compute/docs/disks/create-snapshots), a custom image of the boot disk (https://docs.cloud.google.com/compute/docs/images/create-custom), and a saved copy of the configuration details (not everything is captured by snapshots or images). To display the configuration:

```bash
gcloud compute instances describe INSTANCE_NAME
```

Replace `INSTANCE_NAME` with the name of your compute instance. In the Google Cloud console the **VM instance details** page has an **Equivalent REST** button. After creating the backup, test the snapshot or image by creating an instance from it (https://docs.cloud.google.com/compute/docs/disks/restore-snapshot#create-vm-boot-disk and https://docs.cloud.google.com/compute/docs/instances/create-vm-from-custom-image).

### Avoid downtime

Changes are simplest when no restore from backups is needed and the business tolerates a short downtime. If no downtime is tolerated, SAP systems usually run in an HA configuration and you can change nodes one at a time; while a secondary node is changed it is not available for failover. The same one-node-at-a-time approach applies to OS patching, database patching, SAP kernel patching with rolling kernel updates, and reconfiguring VM service accounts or networking (these are outside the scope of the source).

### Determine the modification procedure

Depending on the architecture and the change, the procedure is: perform in-place modifications, move the SAP workload to new compute instances, or a combination of both.

To modify the **machine type**, compare each feature of the source and target configuration (table below) and follow the instructions for the differing features.

### Modify disk type or size

Create new disks from the existing ones and keep the existing disks until the migration is confirmed. High-level procedure for changing the type or size of attached disks:

Adapted (not in the official docs): the source lists "resize the file system" as step 7, before "Restart the compute instance" (step 8), while the instance is stopped; the two steps are swapped so that the file system is resized on the running instance.

1. Stop the SAP system.
2. Stop the compute instance.
3. Create snapshots of the Persistent Disk or Hyperdisk volumes that you modify (https://docs.cloud.google.com/compute/docs/disks/create-snapshots).
4. Create new disks of the needed size and type from the snapshots (https://docs.cloud.google.com/compute/docs/disks/restore-snapshot). For SAP HANA, the new disks must meet the SAP HANA performance requirements (https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide#persistent_disk_storage).
5. Detach the original disks (they can be reattached for rollback).
6. Attach the new disks.
7. Restart the compute instance.
8. If the new disks are larger, connect to the instance and resize the partition and file system (https://docs.cloud.google.com/compute/docs/disks/resize-persistent-disk).
9. Restart the SAP system.
10. Verify that the system runs as expected.
11. Clean up resources you no longer need, such as disks and disk snapshots.

## Options / Props

### Machine type modification: features to compare

| Feature | What to check |
| --- | --- |
| Machine type | Record `SOURCE_MACHINE_TYPE` and `TARGET_MACHINE_TYPE`. The target must be an SAP-certified machine type (https://docs.cloud.google.com/sap/docs/sap-certifications). Moving from a first or second generation machine series to a third or later generation series requires "Move your workload to a new compute instance" (https://docs.cloud.google.com/compute/docs/import/migrate-to-new-vm); in other cases you might follow "Edit the machine type of a compute instance" (https://docs.cloud.google.com/compute/docs/instances/changing-machine-type-of-stopped-instance), depending on the other features. |
| Compute instance type | Record `VM_OR_BARE_METAL` for source and target. A machine type name that contains `metal` is a bare metal instance. Moving from a VM with live migration to a bare metal machine type such as X4 requires the new-instance procedure; live migration is not feasible for bare metal instances, so consider the operational implications. |
| Disk types | Record `SOURCE_DISK_TYPES` and `TARGET_DISK_TYPES`. The target must use SAP-certified disk types (SAP HANA and SAP NetWeaver planning guides, "Persistent disk storage"). If the target machine type does not support the current disk types, create snapshots, create new disks of a supported type, and attach them to a new compute instance. |
| Operating system | Record `SOURCE_OS_VERSION` and `TARGET_OS_VERSION`. The target must be an SAP-certified OS version (OS support guides for SAP HANA and SAP NetWeaver). If the OS does not support in-place upgrade you must create a new boot disk; data on the source boot disk is lost unless copied to a temporary non-boot disk. The OS must be compatible with the disk and network interface of the target machine type; with a different disk interface (for example NVMe instead of SCSI) device names change, so use persistent device names or symlinks. When migrating from a Linux-based first or second generation machine type (such as M1 or M2) to a third or fourth generation one (such as M3 or M4), the predictable network interface name in the guest OS can change (for example from `ens4` to `ens3`): before you stop the source instance, remove or update hard-coded interface names, `HWADDR` values or `GATEWAYDEV` entries in files such as `/etc/sysconfig/network` and `/etc/sysconfig/network-scripts/ifcfg-*` on RHEL, so that the target instance keeps its default network route and metadata server connectivity. |
| Number of NUMA nodes | Record `SOURCE_NUMA_NODE_COUNT` and `TARGET_NUMA_NODE_COUNT` (use `numactl` or `lscpu`). Relevant only for SAP HANA with Fast Restart: when you resize the instance, update the Fast Restart configuration to match the NUMA topology (https://docs.cloud.google.com/sap/docs/manage-hana-fast-restart-config). |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/modifying_vm_configurations (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Caution (verbatim in meaning): if you deployed the SAP system or the underlying infrastructure with an Infrastructure as Code tool such as Terraform, do not modify your compute instances or disks manually; modify the relevant configuration files instead.
- Excluded pages (not collected in this skill): Migrate Persistent Disk to Hyperdisk for SAP HANA, https://docs.cloud.google.com/sap/docs/migrate-hana-pd-to-hyperdisk ; Migrate SAP HANA file systems to individual disks, https://docs.cloud.google.com/sap/docs/migrate-hana-fs-to-individual-disks .
- The source also lists the Compute Engine pages for changing disks: https://docs.cloud.google.com/compute/docs/disks/migrate-to-hyperdisk, https://docs.cloud.google.com/compute/docs/disks/modify-hyperdisks, https://docs.cloud.google.com/compute/docs/disks/modify-persistent-disk, https://docs.cloud.google.com/compute/docs/disks/resize-persistent-disk.
- Compute Engine machine types, disks, snapshots, and images belong to the `gcp-compute` skill.
- Stopping instances and detaching disks changes a production SAP system; test the procedure in a non-production environment first.
- Corrected from the official docs: the disk procedure lists "resize the file system" (step 7) before "Restart the compute instance" (step 8), while the instance is stopped from step 2. The Compute Engine page the source links resizes the file system from an SSH session on the instance ("Click **SSH**. The browser opens a terminal connection to the instance.", https://docs.cloud.google.com/compute/docs/disks/resize-persistent-disk, section "Resize the file system and partitions", retrieved 2026-12-01), which needs the instance running. The page restarts the instance first and resizes the file system after it.
- The source's `gcloud compute instances describe INSTANCE_NAME` names no zone. The gcloud 593.0.0 help for `--zone` says: "If not specified, you might be prompted to select a zone (interactive mode only)." (https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/describe); add `--zone=ZONE` with the instance's zone when you run it in a script.

## Related

- [modify-vm-example-scenarios.md](./modify-vm-example-scenarios.md)
- [host-errors.md](./host-errors.md)
