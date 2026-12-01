---
source: https://docs.cloud.google.com/sap/docs/migrate-hana-to-bare-metal-instance
---

# Migrate SAP HANA to a Compute Engine bare metal instance

High-level steps and the migration methods Google Cloud recommends for moving SAP HANA workloads to Compute Engine bare metal machine types (X4 and C3). The page is for SAP Basis and SAP system administrators. Bare metal instances on Compute Engine are consumed and managed the same way as VM instances; the SAP-certified bare metal machine types are in https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide#bare-metal-machines-for-hana . You can migrate SAP HANA workloads that run on premises, on other cloud providers, on Compute Engine memory-optimized VMs, or on Bare Metal Solution servers.

## Signature / Usage

### High-level migration steps

1. Assess readiness: OS version, SAP HANA version, system configuration, compatibility of third-party products or services, HA and DR configurations.
2. Select your migration method (below).
3. Test and validate the migration in a non-production environment.
4. Prepare the workload: database backups, planned downtime, licenses and tools, updating the license key in the target system.
5. Migrate the workload (system replication, data transfer, or cutover activities).
6. Test and validate the workload.

### Migrate by using SAP HANA system replication (HSR)

HSR decouples the database migration from OS and infrastructure dependencies. With SAP HANA multi-target replication you extend HSR to new bare metal instances and keep the existing HA and DR configurations until the cutover.

1. Make sure a valid backup of the SAP HANA database is available.
2. Deploy the bare metal instances and install SAP HANA with the required HA and DR configurations (you can automate this with the Terraform configurations from Google Cloud; see the deployment guide for your SAP HANA scenario).
3. Install version 3.16 (latest) of Google Cloud's Agent for SAP on the bare metal instances (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-config-on-vm). It is installed automatically if you deployed with the Google Cloud Terraform configurations.
4. Configure the guest OS for optimal SAP operation with the agent (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/configure-bare-metal-instances).
5. Configure the network connection between the source system and the bare metal instance with sufficient bandwidth for the expected transaction log volume.
6. Load initial data from a backup into the SAP HANA database on the bare metal instances, or start a full synchronization as part of the next step.
7. Configure multi-target replication from the source system to the new system.
8. Perform at least one dry-run, including a performance or load test, to estimate the cutover.
9. Make sure the data is fully synchronized, then plan and initiate the cutover. If the source runs on Compute Engine VM instances, modify the internal load balancers to redirect their backends to the bare metal instances (this can also switch back if something goes wrong). If the source runs elsewhere, consider routes or DNS updates to redirect the external IP addresses.

### Migrate by using database backup and recovery

Deploy SAP HANA on the bare metal instances first (with the required HA and DR configurations) and then perform the recovery, to minimize cutover downtime. This method is commonly used for non-production environments and suits cases where downtime is not a significant concern.

1. Deploy the bare metal instances and install SAP HANA (as in HSR step 2).
2. Install version 3.16 (latest) of Google Cloud's Agent for SAP.
3. Configure the guest OS with the agent.
4. Perform at least one dry-run, including a performance or load test.
5. Create an initial full backup with your preferred tooling and transfer it to the target environment.
6. Stop the SAP application and database connections to the source SAP HANA database.
7. Create a delta backup of the source database with your preferred tool or file system dump; alternatively use a full backup if your outage window allows, in which case step 5 can be skipped.
8. Restore the backups to the SAP HANA database on the bare metal instances.
9. If applicable, enable replication and configure the HA cluster on the bare metal instances.
10. Make sure the data is fully recovered, then plan and initiate pre-go-live activities (load balancers for Compute Engine sources; routes or DNS updates for other sources).

Migrating multi-terabyte databases this way might require extended downtime because the system must stay offline during backup and recovery. Once the target has the last changes, prevent any further changes on the source system.

### Migrate by changing the machine type

For SAP HANA workloads on Compute Engine VM instances: change the machine type of the VM to the bare metal machine type (step 10). Adapted (not in the official docs): the `$ ` shell-prompt prefix of the gcloud help example is removed; the example sets `n1-standard-4` and is only an illustration of the command shape, not a bare metal machine type.

```bash
gcloud compute instances set-machine-type example-instance \
    --zone=us-central1-b --machine-type=n1-standard-4
```

1. Prerequisites: the VM's OS version is compatible with the target bare metal machine type (upgrade if not; https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide#hana-cert-table-oss); the correct OS feature flags are set (for example the required `UEFI_COMPATIBLE` feature must be active on the boot disk); you tested the OS image with the target machine type (for example create a test VM from a boot disk snapshot of the source and check that it starts on the target machine type); the VM is compatible with the required Hyperdisk type, including the boot volume and all attached block storage.
2. If the VM is in an HA cluster: the primary serving database instance must be active on the other nodes, and the cluster must be in maintenance mode to prevent automated failover.
3. If you use SAP HANA Fast Restart, specify the `nofail` option for the `tmpfs` mount in `/etc/fstab`, so the instance can continue through the boot process even if it has fewer NUMA nodes.
4. Stop your SAP HANA instance.
5. Stop your VM instance.
6. To enable rollback, make sure you have a valid, up-to-date full backup of your SAP HANA database, and create snapshots of the disks you modify, including the boot disk.
7. For each Persistent Disk volume, create the required type of Hyperdisk volume from the snapshots (https://docs.cloud.google.com/compute/docs/disks/migrate-to-hyperdisk; boot disks: https://docs.cloud.google.com/compute/docs/disks/detach-reattach-boot-disk; recommended storage: https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide#supported_block_storage).
8. Detach the Persistent Disk volumes from your VM.
9. Attach the Hyperdisk volumes that you created to your VM.
10. Edit your VM's machine type to the required Compute Engine bare metal machine type (https://docs.cloud.google.com/compute/docs/instances/changing-machine-type-of-stopped-instance; certified types: https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide#bare-metal-machines-for-hana).
11. Start your bare metal instance.
12. Configure the guest OS on the bare metal instance for optimal running of SAP workloads with Google Cloud's Agent for SAP (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/configure-bare-metal-instances).
13. If you use Fast Restart and the new instance does not have the same number of NUMA nodes as the source, update the Fast Restart configuration to map the `tmpfs` file system to the available NUMA nodes; for Google Cloud Terraform deployments run the `sap_lib_hdbfr.sh` script (https://docs.cloud.google.com/sap/docs/sap-hana-operations-guide#automation-fast-restart).
14. Start your SAP HANA database.
15. Verify that SAP HANA runs as expected on the bare metal instance.
16. If the bare metal instance is part of an HA cluster, repeat steps 3-13 for the other node in the cluster, then remove the cluster from maintenance mode.
17. Make sure the data is up to date, then plan and initiate pre-go-live activities.

If the OS version and disk type are not compatible with the bare metal machine type, downtime and rollback time can increase significantly. You can reduce downtime with a phased approach: use an HA cluster and migrate the VM to Hyperdisk volumes before the planned transition.

## Options / Props

### Select your migration method

| Situation | Method |
| --- | --- |
| New to Google Cloud, scale-out configuration, or complex requirements (very narrow migration and cutover windows; advanced networking requirements for effective bandwidth from the source; changing the load profile; changing multiple infrastructure aspects such as extra application servers or interfaces; migrating multiple systems at the same time) | The source strongly recommends contacting a Google Cloud representative for help designing the migration |
| Workload on Compute Engine VMs, OS version compatible with the bare metal machine type, and VMs compatible with the required Hyperdisk type (also the boot volume) | Migrate by changing the machine type (Google tools). If the OS or Hyperdisk type is not compatible, use SAP HANA system replication or backup/recovery |
| Workload on Bare Metal Solution servers | Migrate with SAP tools: SAP HANA System Replication or database backup and recovery; application servers in the same region can continue to be used |
| Workload on your own on-premises servers or another cloud | Full migration: can involve moving SAP HANA, application servers, and potentially interfacing systems; engage Google Cloud Professional Services Organization (PSO) or a Systems Integrator |

### Compare the migration methods

| Method | Benefits | Considerations | Recommended for |
| --- | --- | --- | --- |
| SAP HANA system replication | Shortest cutover window; parallel environment for rollback and load testing | More integration testing because host names and IP addresses change; overlapping hardware footprint is costly | Hybrid, on-premises, or Bare Metal Solution systems that need a shorter outage window; systems that cannot be migrated by changing the machine type |
| SAP HANA backup and recovery | Implicit data consistency checks; no direct connection between source and target; easier with Google Cloud's Agent for SAP and standard SAP tools | Longest migration and cutover time | Hybrid, on-premises, or Bare Metal Solution systems that can afford a generous outage window |
| Machine type change | Simplest process if requirements are met; no additional infrastructure; can use an HA configuration for a phased cutover | Usable only when OS and disk compatibility prerequisites are met; rollback during migration is more complicated than with parallel environments; load and integration testing is still required | Systems on Compute Engine VMs that meet the OS and disk type compatibility requirements |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/migrate-hana-to-bare-metal-instance (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/set-machine-type (gcloud 593.0.0 help); the source page has no code block of its own.
- Adapted from the official docs: the `$ ` prompt prefix of the help example is removed.
- The page describes migration to X4 and C3 bare metal machine types.
- Stopping SAP HANA and the VM, swapping disks, and cutover steps change a production SAP system; test and validate the chosen method in a non-production environment first, keep the snapshots and backups for rollback, and keep the cluster in maintenance mode only as long as the source says.
- The source also shows a flowchart for selecting the method (not reproduced).
- Compute Engine machine types, Hyperdisk, and instance operations belong to the `gcp-compute` skill; Migration Center SAP sizing belongs to `gcp-hybrid-migration`.

## Related

- [hana-bare-metal-backup-recovery.md](./hana-bare-metal-backup-recovery.md)
- [hana-bare-metal-maintenance-events.md](./hana-bare-metal-maintenance-events.md)
