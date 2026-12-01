---
source: https://docs.cloud.google.com/sap/docs/sap-lama-connector-planning
---

# Connector for LaMa planning: supported scenarios, known limitations and IAM permissions

Which SAP Landscape Management (LaMa) terms, scenarios and operations are supported on Google Cloud through the Connector for LaMa, the known issues and limitations, and the IAM permissions the connector's service account needs.

## Signature / Usage

### Meaning of SAP Landscape Management terms for Google Cloud

See the first table under Options / Props.

### Supported scenarios and operations

- Instance, system and host operations (see the table below). Starting and stopping systems and VM hosts uses the Cloud Operations Optimizer Workflow for Start System and Virtual Host and for Stop System and Virtual Host. Configure and run them following the SAP Landscape Management documentation (Instance Operations, System Operations).
- System provisioning: to deploy new VMs with SAP Landscape Management, first create Compute Engine VM instance templates. The image used for the template must include an installed and configured SAP Host Agent with all additional components, such as the storage library and the operation definitions and scripts.
- Creating SAP HANA System Replication tiers: copy of an original SAP HANA system to create a system replication tier; storage-based copy procedure; target VMs already exist; mount points and storage volumes containing the database logs, data and software are used only for the database instance and not shared with any other instance or database.
- Virtual host management operations map to `gcloud` commands (see the table below).

### Known issues and limitations

- SAP Landscape Management system: with a dedicated service account configuration you can run SAP Landscape Management outside Google Cloud, but you need an appropriate hybrid connectivity solution for performance and resiliency.
- IPv4 requirement: the SAP Landscape Management software stack requires IPv4. The installation instructions include a step for configuring the Java Virtual Machine (JVM) to use IPv4 (use the Java System Properties tool of SAP NetWeaver Administrator). See [SAP Note 2250890 - IPv6 addresses are used unexpectedly](https://launchpad.support.sap.com/#/notes/2250890) and [SAP Note 1888685 - Change the JVM parameter setting for NW7.1 and above releases](https://launchpad.support.sap.com/#/notes/1888685).
- Persistent disks: only zonal persistent disks are supported (regional disks are not); partitioning of disks to span multiple instances is not supported. For mount points managed by SAP Landscape Management: the `/etc/fstab` file cannot contain any entries; only one logical volume per volume group and one volume group per device is supported in the current version; all mount points associated with a logical volume in a volume group must be configured in the SAP Landscape Management mount configuration, otherwise operations like Unprepare lead to errors.
- Instance and system operations (Prepare/Unprepare and Relocation): if a mount point is busy the unmount during unprepare or relocate can fail (for example, a user logged on to the VM has the working directory under a managed mount point). If a VM instance has an external IP address, you cannot use SAP Landscape Management to update an alias IP range; avoid this by using a second NIC for the external IP.

### Required IAM resource permissions for the Connector for LaMa

Grant a service account for the connector all the permissions a user would need to execute the same functions. To allow stop and start actions on managed VMs you can assign the Compute Admin (`roles/compute.admin`) role. In production environments follow the principle of least privilege. If Compute Admin is too permissive, create a custom role and start with these permissions:

```text
compute.addresses.useInternal
  compute.disks.create
  compute.disks.createSnapshot
  compute.disks.delete
  compute.disks.get
  compute.disks.list
  compute.disks.setLabels
  compute.disks.update
  compute.disks.use
  compute.globalOperations.list
  compute.images.useReadOnly
  compute.instanceTemplates.list
  compute.instanceTemplates.useReadOnly
  compute.instances.attachDisk
  compute.instances.create
  compute.instances.delete
  compute.instances.detachDisk
  compute.instances.get
  compute.instances.list
  compute.instances.setMachineType
  compute.instances.setMetadata
  compute.instances.setServiceAccount
  compute.instances.setTags
  compute.instances.start
  compute.instances.stop
  compute.instances.suspend
  compute.instances.updateNetworkInterface
  compute.machineTypes.get
  compute.machineTypes.list
  compute.networks.use
  compute.projects.get
  compute.snapshots.create
  compute.snapshots.delete
  compute.snapshots.get
  compute.snapshots.list
  compute.snapshots.setLabels
  compute.snapshots.useReadOnly
  compute.subnetworks.use
  compute.zoneOperations.list
  compute.zones.list
  resourcemanager.projects.get
  resourcemanager.projects.list
  storage.objects.delete
  storage.objects.get
  storage.objects.list
```

## Options / Props

### SAP Landscape Management terms on Google Cloud

| SAP Landscape Management term | Google Cloud meaning |
| --- | --- |
| Cloud Manager | Google Cloud |
| Project Pool | Google Cloud Project |
| Zone Pool | Google Cloud Zone |
| Virtual Host | Compute Engine VM instance |
| Virtual Disk | Compute Engine Persistent Disk |

### Instance, system and host operations

| Action | SAP Landscape Management operation |
| --- | --- |
| SAP System / SAP Instance Start including Prepare | Preparing Systems and Instances; Starting Including Preparing Systems and Instances |
| SAP System / SAP Instance Stop including Unprepare | Stopping and Unpreparing Systems and Instances; Unpreparing Systems and Instances |
| Starting Systems and VM Hosts | Cloud Operations Optimizer Workflow for Start System and Virtual Host |
| Stopping Systems and VM Hosts | Cloud Operations Optimizer Workflow for Stop System and Virtual Host |
| SAP Application Instance Relocation | Relocating Not Running Systems and Instances; Relocating Running Systems and Instances |
| SAP Central Instance and Database Relocation | Relocating Not Running Systems and Instances; Relocating Running Systems and Instances |
| Virtual Host Operations | See Virtual host management operations below |

### System provisioning scenarios

| Scenario | Supported scenario and restrictions |
| --- | --- |
| SAP System Clone using Compute Engine snapshots | Clone a system to create a duplicate without renaming or post processing; storage-based copy based on persistent disk snapshots; existing VMs as target or deploy new VMs from instance templates |
| SAP System Copy | Copy to a renamed duplicate system with post processing; storage-based copy based on snapshots; existing VMs or new VMs from instance templates. Mount points and storage volumes with database logs, data and software can be used only by the database instance and cannot be shared with any other instance or database |
| SAP System Refresh | Refresh an existing system with data from a source system while maintaining the configuration; storage-based copy; target VMs must already exist. Same mount point restriction as above; install the database client software on a separate volume if the SAP application servers need it |
| SAP Database Refresh | Refresh a database keeping the application instance configuration; storage-based copy; target VMs and application instances must already exist. Same mount point restriction; install the database client software on a separate volume if the application servers need it |

### Virtual host management operations

| SAP Landscape Management operation | Google Cloud action |
| --- | --- |
| Activate | Start a VM instance; equivalent to `gcloud compute instances start` |
| Deactivate (Power off) | Stop a VM instance; equivalent to `gcloud compute instances stop` |
| Resize | Change the Compute Engine machine type; equivalent to `gcloud compute instances set-machine-type` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-lama-connector-planning (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The permission list is copied from the source's block as written (the source indents all lines after the first by two spaces).
- Roles: `roles/compute.admin` is broader than the connector needs; the source recommends a dedicated service account with only the minimum permissions in production (IAM roles are covered by the gcp-compute skill for `compute` and gcp-foundation for IAM in general).
- Resizing with `gcloud compute instances set-machine-type` works on a stopped (TERMINATED) VM only, per the gcloud 593.0.0 help. Stopping and resizing VMs, and clone / copy / refresh scenarios, change production SAP systems; test them in a non-production landscape first.
- Compute Engine persistent disk snapshots and instance templates are covered by the gcp-compute skill.

## Related

- [sap-lama-connector-planning-requirements.md](./sap-lama-connector-planning-requirements.md)
- [sap-lama-connector-deployment.md](./sap-lama-connector-deployment.md)
- [netweaver-operations-guide.md](./netweaver-operations-guide.md)
