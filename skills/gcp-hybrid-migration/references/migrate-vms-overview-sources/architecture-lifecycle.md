---
source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/discover/architecture
---

# Migrate to Virtual Machines 5.0: overview, architecture and VM migration lifecycle

Migrate to Virtual Machines (documentation version 5.0) migrates VMs and the disks of VMs from a vSphere data center (on-premises), AWS, Azure or Google Cloud VMware Engine to Compute Engine VM instances or Persistent Disk volumes. It replicates disk data continuously without downtime on the source, lets you create test clones, and performs a predictable cut-over.

## Signature / Usage

### Projects and services

A migration is defined by a migration source, a migration target, a host project and a target project (see Options / Props). The host project must have the Migrate to Virtual Machines service and the other required services enabled.

Adapted (not in the official docs): `--project=HOST_PROJECT_ID` is added so the services are enabled on the host project whatever the current default project is.

```bash
gcloud services enable vmmigration.googleapis.com servicemanagement.googleapis.com servicecontrol.googleapis.com iam.googleapis.com cloudresourcemanager.googleapis.com compute.googleapis.com --project=HOST_PROJECT_ID
```

### Migration phases

1. Onboard: select a source VM that you want to migrate (for a vSphere data center the Google Cloud console shows all VMs on the data center).
2. Replication: continuous background replication of disk data until the final cut-over or until you delete the migration. The first replication step snapshots the source data disks and replicates the snapshot (minutes or hours depending on disk data). Incremental steps then run at set intervals (every two hours by default); each step creates a new snapshot per data disk and replicates only the data updated since the previous step, using Change Block Tracking (CBT). You can pause and resume replication at any time.
3. Set VM target details: project, instance type, memory, network and more. You can modify them at any time; a test-clone or cut-over uses the settings at the time of the operation.
4. Test-clone (optional, highly recommended): clone the source VM to a Compute Engine instance after the initial replication step completes. A test-clone is a static snapshot of the current replication data and target details; new replication data and target-detail changes apply only to new test-clones.
5. Cut-over: Migrate to Virtual Machines shuts down the source VM, performs the final data replication (completing a running one, otherwise a final one), stops replication, and creates the Compute Engine instance from the final replicated data.
6. Finalize: deletes all replication data and other storage resources associated with the migrated VM and changes the VM state to Finalized. Allowed only on VMs in the Cut-Over state.

### OS adaptations

Migrated VMs might need configuration changes to run on Google Cloud (OS adaptation), applied at the completion of each replication step. Examples: adapting network configurations, deploying the Compute Engine agent, enabling the serial console.

### Cut-over outcomes

- Cut-over failed: the source VM is stopped and the final replication data is still valid; retry cut-over.
- Cut-over succeeded but the new VM does not work: delete the Compute Engine VM and start the source VM ("rollback"). Rollback is not automated; you must redirect traffic back to the source VM, and data written on the Compute Engine instance is not pushed back to the source VM. After fixing the error you can restart replication and retry.
- Cut-over succeeded and the new VM works: the migration is complete.

## Options / Props

### Migration sources (four)

| Source | Description |
|---|---|
| vSphere data center | Migrate on-premises VMs from the vSphere data center to Google Cloud. |
| VMware Engine data center | Migrate VMs from the VMware Engine data center to Compute Engine. |
| AWS Cloud service | Migrate your EC2 instances from your AWS account to Google Cloud. |
| Azure Cloud service | Migrate your VM instances from your Azure account to Google Cloud. |

### Projects and targets

| Term | Meaning |
|---|---|
| Migration source | An on-premises data center or cloud service hosting the VMs or VM disks to migrate. You can define multiple sources on a host project. |
| Migration target (VM migration) | A Compute Engine VM instance. |
| Migration target (disk migration) | Persistent Disk volumes. |
| Host project | The project you use to control the migration process; you enable the Migrate to Virtual Machines service and other required services in it. |
| Target project | The project that hosts the migration target. You can have multiple target projects; the host project can be one. |

## Notes

- Applies to Migrate to Virtual Machines documentation version 5.0. The product page is https://cloud.google.com/products/cloud-migration/virtual-machines; the docs index lists sources "vSphere on-premises data center, AWS cloud computing services, Azure cloud computing services, and Google Cloud VMware Engine".
- Use multiple target projects to isolate migrated VMs or disks from each other, for example Compute Engine VMs used for testing from production VMs. Migrated VMs or disks can also be deployed across multiple projects with Deployment Manager (see the source).
- Deprecated: the Deployment Manager suggestion is as the source writes it, but "Support for Deployment Manager was discontinued on April 1, 2026, and the service will be turned down after June 30, 2027." (https://docs.cloud.google.com/deployment-manager/docs/deprecations; see `gcp-iac`, which also covers its successor Infrastructure Manager).
- Test in a sandbox environment that isolates the test VM from the original source VM: the source VM keeps running and replicating during testing. Perform cut-over only after validations from the testing phase, and during a scheduled maintenance window because cut-over includes a short VM downtime.
- Cut-over stops the source VM and finalize deletes replication data: try the flow in a disposable project first. Source wording: "Performing finalize deletes all replication data and all other storage resources associated with the migrated VM". After finalize the only allowed operations on the migration are deleting it and adding it to or removing it from a group.
- Source: "You are charged for the storage used by the replication data until you delete it in the finalize phase." Finalize does not delete Compute Engine instances; test-clone instances must be deleted manually and are charged until deleted. The replication data is retained after cut-over, so you can create additional instances of the migrated VM from it.
- The Google Cloud console is the interface for all migration tasks (monitoring, logging, authentication); IAM controls access. The source also shows architecture and phase diagrams (images omitted).
- Compute Engine target characteristics can be customized (project, CPUs, memory, disk type, network). Example in the source: test on 2 CPUs and 8 GB RAM, production on 4 or 8 CPUs and 16 GB RAM.
- Lifecycle of a migrating VM (expiration timelines): see the source page https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/manage-migrating-vm.
- Distance: Compute Engine and Persistent Disk are covered by `gcp-compute`; resource hierarchy design (landing zone) by `gcp-architecture`.
- Snippet taken from https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/get-started/enable-services
- Adapted from the official docs: the source runs `gcloud services enable vmmigration.googleapis.com ...` without `--project`, so it acts on the current default project; [enable-services.md](./enable-services.md) first sets that default to the host project. The example names the host project with `--project=HOST_PROJECT_ID` (a gcloud-wide flag, gcloud 593.0.0 help).
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0 (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/discover/architecture (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/discover/lifecycle (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [enable-services.md](./enable-services.md)
- [target-project.md](./target-project.md)
- [planning-best-practices.md](./planning-best-practices.md)
- [supported-os-versions.md](./supported-os-versions.md)
