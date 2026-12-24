---
source: https://docs.cloud.google.com/sap/docs/modifying_vm_configurations
---

# Example scenarios: M1 to M3 (gVNIC) and M2 to M4

High-level procedures for moving an SAP workload to a new Compute Engine instance when the network interface or disk type changes. For VM instances of third or later generation machine types, gVNIC replaces VirtIO-Net as the only supported network interface. Bare metal machine types such as X4 or `c3-metal` use the Intel Infrastructure Data Plane Function (IDPF) network interface. Because you cannot edit the network interface of an instance, you first deploy the required instance type and then move the SAP system.

## Signature / Usage

Step 1 of both scenarios (SAP HANA with Fast Restart): specify the `nofail` option for the `tmpfs` mount in `/etc/fstab`, so the target instance can continue booting even if it has fewer NUMA nodes (example entry: `tmpfsSBX0 /hana/tmpfs0/SBX tmpfs rw,nofail,relatime,mpol=prefer:0 0 0`).

The scenarios detach all disks except the boot disk with `gcloud compute instances detach-disk`.

Adapted (not in the official docs): the `$ ` shell-prompt prefix of the gcloud help example is removed.

```bash
gcloud compute instances detach-disk my-instance --disk=my-disk
```

### Migrate from M1 with VirtIO-Net to M3 with gVNIC

1. Apply the `nofail` step above (SAP HANA with Fast Restart only).
2. Before you stop the source instance, remove or update any hard-coded network interface names, `HWADDR` values or `GATEWAYDEV` entries in the guest OS network configuration files, such as `/etc/sysconfig/network` and `/etc/sysconfig/network-scripts/ifcfg-*` on RHEL. The predictable interface name can differ between machine series generations (for example `ens4` on M1 can become `ens3` on M3); this keeps the default network route and metadata server connectivity on the target instance.
3. Stop the SAP system, then stop the compute instance.
4. Create a snapshot of the boot disk.
5. From the boot disk snapshot, create a custom image with the `GVNIC` guest OS feature enabled.
6. Detach all disks except the boot disk (they can be reattached for rollback), using `gcloud compute instances detach-disk` (https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/detach-disk#--disk).
7. Optionally, cascade the original instance's metadata: note the instance name, IP address, labels and tags, reserve the IP address, delete the original (source) instance. Deleting the instance cannot be undone: do it only after the non-boot disks are detached (step 6) and the snapshots exist (step 4), and keep them for rollback until step 11 is verified. The same applies to the M2 to M4 variant below (there the snapshots also cover the other disks).
8. Create a new instance from the custom image: add the detached disks, use `gVNIC` as the network interface card, and apply the metadata you noted.
9. Verify the configuration of the new instance.
10. If you use Fast Restart and the NUMA node count differs, update the Fast Restart configuration to map the `tmpfs` file system to the available NUMA nodes. If your SAP HANA deployment is based on a Google Cloud Terraform configuration, run the `sap_lib_hdbfr.sh` script (https://docs.cloud.google.com/sap/docs/sap-hana-operations-guide#automation-fast-restart).
11. Start the SAP system and verify it runs as expected.
12. Clean up resources you no longer need: disk snapshots, custom image, and the original instance.

### Migrate from M2 to M4

An M2 instance with Persistent Disk volumes and VirtIO-Net moves to an M4 instance that supports only Hyperdisk volumes and gVNIC. The procedure is the same as above with these differences:

- Also create snapshots of the other disks attached to the instance (step 4 additionally covers all disks).
- After the optional metadata step, create Hyperdisk volumes from the disk snapshots (https://docs.cloud.google.com/compute/docs/disks/restore-snapshot#create-disk-from-snapshot).
- When creating the new instance from the custom image, add the Hyperdisk volumes you created (not the original disks) and use `gVNIC`.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/modifying_vm_configurations (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/detach-disk (gcloud 593.0.0 help); the scenario sections themselves contain no code block.
- Adapted from the official docs: the `$ ` prompt prefix of the help example (`$ gcloud compute instances detach-disk my-instance --disk=my-disk`) is removed. The help example names no zone; add `--zone=ZONE` with the zone of the instance (the gcloud help says that without `--zone` "you might be prompted to select a zone (interactive mode only)"). The scenarios detach the disks only after the instance is stopped (step 3).
- The official M2 to M4 section does not repeat the network interface name step (step 2). It is applied to that variant here because the operating system row of the same page covers moves from first- or second-generation (such as M1 or M2) to third- or fourth-generation (such as M3 or M4) machine types.
- Moving to a bare metal machine type such as X4 or C3-metal is covered by https://docs.cloud.google.com/sap/docs/migrate-hana-to-bare-metal-instance (category `bare-metal-solution` of this skill).
- Deleting the source instance and detaching disks changes a production SAP system; keep the disks and snapshots for rollback until the migration is verified and test the procedure in a non-production environment first.
- Compute Engine instances, images, and disks belong to the `gcp-compute` skill.

## Related

- [modify-vm-configurations.md](./modify-vm-configurations.md)
