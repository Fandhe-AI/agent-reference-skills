---
source: https://docs.cloud.google.com/sap/docs/netweaver-operations-guide
---

# SAP NetWeaver on Google Cloud operations guide

How to manage IT operations for a running SAP NetWeaver system on Compute Engine: VM lifetime and modification, capturing system state (snapshots, images, moving VMs), database operations, IAM operations and Cloud Logging. The guide does not cover the specifics of managing the SAP NetWeaver product itself (see the SAP NetWeaver Master Guide).

## Signature / Usage

### Maintaining VM availability

For VM instances in your SAP NetWeaver implementation, do not disable these Compute Engine availability features:

- Live migrate, which keeps your instance running when Compute Engine responds to an infrastructure maintenance event.
- Automatic restart, which restarts your instance after a crash. The SAP system does not automatically restart.

### Stopping and restarting a VM

You can stop one or multiple SAP NetWeaver hosts at any time. Stopping sends the ACPI power-off signal; if the shutdown doesn't complete within 2 minutes, the instance is forced to halt. As a best practice, first stop SAP NetWeaver before you stop the instance. The private IP is not released, so the instance restarts with the same private IP address, network and storage configuration. After it is stopped you are not billed for the VM instance, but attached persistent disks are not deleted and you continue to be charged for them. If the disk data is important, keep the disk or create a snapshot and delete the disk (you can create another disk from the snapshot later).

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/stop (gcloud 593.0.0 help)

```bash
gcloud compute instances stop test-instance
```

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/start (gcloud 593.0.0 help)

```bash
gcloud compute instances start example-instance \
    --zone=us-central1-a
```

### Modifying a VM

You can change various attributes of a VM, including the VM type, after deployment. Some changes might require you to restore your SAP system from backups, while others only require a VM restart. See Modifying VM configurations for SAP systems (https://docs.cloud.google.com/sap/docs/modifying_vm_configurations).

### Using snapshots

A snapshot is a point-in-time copy of a persistent disk. Compute Engine stores multiple copies of each snapshot across multiple locations, with automatic checksums. To obtain a consistent snapshot you must either stop SAP NetWeaver or stop the database from writing to the file system. Pay careful attention to the preparation steps in the Compute Engine instructions, such as flushing the disk buffers to disk.

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/disks/snapshot (gcloud 593.0.0 help)

```bash
gcloud compute disks snapshot test --zone=us-central1-a \
    --snapshot-names=snapshot-test \
    --description="This is an example snapshot"
```

### Creating images

To capture the state of a boot disk, create a custom image. An image is different from a backup because you use it to create new VM instances based on a single source VM. Creating an image is a destructive operation with regard to the source VM, so it is not something you would normally do in your live, production system. After the deployment guide you should already have created one or more images; create new ones after important changes such as installing an update of SAP NetWeaver binaries or upgrading the SAP NetWeaver version (Linux: Creating, Deleting, and Deprecating Custom Images; Windows: Creating a Windows image).

### Moving VMs between regions and zones

Compute Engine can move VMs between zones in the same region and zones in different regions. Considerations for SAP NetWeaver:

- SAP can run only in certain zones because of machine-type restrictions (see the planning guide).
- Migrating the VM changes the VM's ID. This triggers an SAP HW Key change, which requires you to import a new SAP license.
- You can use the same hostname in the new zone if it isn't already in use. If the hostname changes, use the generic operations feature of SAP's SWPM to run a rename operation to change the SAP NetWeaver hostname.

### Database operations

- SAP HANA: see the SAP HANA on Google Cloud Operations Guide (administration, backup and recovery, security, networking).
- SAP ASE: see SAP Adaptive Server Enterprise (https://help.sap.com/viewer/product/SAP_ASE/). IBM Db2: see SAP on IBM Db2 for Linux, UNIX and Windows (https://help.sap.com/viewer/p/DB6).
- Microsoft SQL Server: see the table below for the SAP-specific differences in best practices.

### IAM operations and Cloud Logging

- IAM provides unified control over permissions for Google Cloud resources (for example, who can create and modify VMs, persistent disks and networking for your SAP instances); SAP has its own user-management system. Add or remove team members and change permission levels as needed.
- By default Compute Engine automatically manages SSH keys. If you manage your own, add and remove keys during normal operations.
- A service account assigned to a Compute Engine VM is the default service account for applications that run on it; any application that uses it inherits the IAM roles and permissions granted to it (see Identity and access management for SAP programs on Google Cloud).
- Cloud Logging stores, searches, analyzes, monitors and alerts on log data and events; it requires the Cloud Logging agent on each VM. Cloud Audit Logs provides Admin Activity and Data Access logs.

## Options / Props

### Snapshot use cases

| Use case | Details |
| --- | --- |
| Migrate to a different type of storage | Move a persistent disk from one disk type, standard or SSD, to the other (restore a snapshot to a different disk type) |
| Migrate SAP NetWeaver to another zone | Move the system to another zone in the same region, or to another region |
| Backup solution | Software-independent, cost-effective backup of attached persistent disks, root disk and SAP NetWeaver installed binaries; for databases you might want a different approach (see Database operations) |

### Microsoft SQL Server best practices for SAP systems

The source links Best Practices for Microsoft SQL Server and Load Testing Microsoft SQL Server Using HammerDB. Important differences for SAP systems:

| Setting | SAP-specific guidance |
| --- | --- |
| Local SSD drives | Do not use local SSD drives; use persistent disk SSDs instead |
| Parallel query processing | Set the max degree of parallelism to 1, not 8 |
| Transaction log | Must be "FULL" for Microsoft SQL Server databases in production systems |
| Buffer pool extension | Do not use the buffer pool extension feature |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/netweaver-operations-guide (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the source says Cloud Logging "requires the Cloud Logging agent on each VM". The `gcp-observability` skill (`ops-agent-install-configure/legacy-agents.md`, `observability-overview/deprecations.md`) states that the legacy Logging agent reached end of support on September 28, 2026 and that the Ops Agent replaces it; use the Ops Agent for new installations.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/stop, https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/start and https://docs.cloud.google.com/sdk/gcloud/reference/compute/disks/snapshot (gcloud 593.0.0 help; Snippets taken from there because the source page has no code block)
- The gcloud examples stop an instance and create snapshots on an SAP host; stop SAP NetWeaver first as the guide says, and try the commands against a non-production system first. Stopping a VM halts it after 2 minutes if the shutdown does not complete.
- The source also shows Google Cloud console steps for stopping and restarting VMs (VM instances page, STOP / START); they are omitted here.
- Compute Engine VM lifetime, snapshots, images and moving instances are covered by the gcp-compute skill; Cloud Logging and Cloud Audit Logs by gcp-observability; IAM roles and service accounts by gcp-foundation.
- Related official pages not collected as separate pages: SAP NetWeaver on Linux Deployment Guide (https://docs.cloud.google.com/sap/docs/netweaver-deployment-guide-linux), SAP NetWeaver on Windows Deployment Guide (https://docs.cloud.google.com/sap/docs/netweaver-deployment-guide-windows).
- Source inconsistency: the source calls creating an image "a destructive operation with regard to the source VM". The Compute Engine documentation (https://docs.cloud.google.com/compute/docs/images/create-custom, retrieved 2026-12-01) states: "You can create an image from a disk even while it is attached to a running VM. However, your image is more reliable if you put the VM in a state that is easier for the image to capture", and recommends stopping the VM, or minimizing disk writes when it cannot be stopped; `gcloud compute images create` needs `--force` to use a disk of a running VM. Creating the image does not delete or change the source VM or disk; what affects a production system is the stop or write quiescing used to get a consistent image. Custom images belong to the gcp-compute skill.

## Related

- [sap-lama-connector-planning-requirements.md](./sap-lama-connector-planning-requirements.md)
- [sap-lama-connector-planning-operations.md](./sap-lama-connector-planning-operations.md)
- [sap-lama-connector-deployment.md](./sap-lama-connector-deployment.md)
