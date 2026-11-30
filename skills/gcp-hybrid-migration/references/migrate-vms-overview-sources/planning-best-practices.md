---
source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/discover/migrating-vms-migrate-for-compute-engine-getting-started
---

# Migrating VMs with Migrate to Virtual Machines 5.0: getting started and best practices

How to design a VM migration with Migrate to Virtual Machines (documentation version 5.0) following the Assess, Plan, Deploy, Optimize framework of the Migrate to Google Cloud series, plus best practices for assessment, planning, migrating and troubleshooting. Source environments named: VMware vSphere, Microsoft Azure VM, Amazon EC2.

## Signature / Usage

### Check enabled services (a planning prerequisite)

Best practice: ensure your environment meets the requirements, including the required Google Cloud services (see enable-services). List the services enabled on the project.

```bash
gcloud services list
```

### Migrate your VMs

1. Organize the migration with groups (for example by application or by network) using what you gathered in the assessment phase.
2. Gather machine sizing recommendations and utilization insights by generating a source VM utilization report (https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/create-report).
3. Migrate each group; run test clones to validate VMs on Google Cloud before cut-over (https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrating-vm-groups).

### Uninstall after the migration

1. Delete and uninstall Migrate Connectors from your VMware vSphere data center.
2. Deactivate the Migrate to Virtual Machines service `vmmigration.googleapis.com`.
3. Delete any test clones you created to verify your workloads.

## Options / Props

### Migration framework phases

| Phase | What you do |
|---|---|
| Assess | Assess the source environment, the workloads to migrate, and which VMs support each workload. |
| Plan | Create the basic infrastructure for Migrate to Virtual Machines: resource hierarchy and network access. |
| Deploy | Migrate the VMs from the source environment to Compute Engine. |
| Optimize | Take advantage of cloud technologies and capabilities (for example rightsizing, managed services). |

### Structure of a migration

| Term | Meaning |
|---|---|
| VM migration lifecycle | Ordered set of phases each migrated VM follows; Migrate to Virtual Machines advances each VM automatically. |
| Groups | Sets of VMs migrated in batches; all lifecycle operations run on each VM in the group or optionally on a subset. |
| OS adaptations | Configuration changes the VMs need to function on Google Cloud, applied automatically. |

### Requirements to verify when planning

| Requirement | Detail |
|---|---|
| Supported operating systems | See supported-os-versions. |
| Roles and permissions | Required on Google Cloud and in the source environment (roles reference). |
| Google Cloud services | See enable-services. |
| Maximum concurrent migrations | See "Step 1: Onboard a VM" of the migrating-vms page. |
| MTU | Configure the maximum transmission unit considering recommended values for VPC networks, Cloud Interconnect and Cloud VPN to maximize throughput. |
| Quota | Check available quota, ensure it meets Migrate to Virtual Machines quota requirements, request an increase if necessary. |

## Notes

- Applies to Migrate to Virtual Machines documentation version 5.0.
- Assessment best practices: involve the teams responsible for workloads early (development, operations, security, legal and compliance); analyze complexity (unsupported operating systems, bare-metal or physical servers, hypervisor dependencies, licensing, VM count and dependencies); rightsize the target by gathering provisioned resources and utilization; analyze the migration plan with weighted medians and weighted means rather than single values (duration, VMs per time unit, cost, network throughput, backup and disaster recovery tool compatibility); adjust the plan at least once per iteration; schedule a maintenance window, because operations might require downtime (for example splitting and recomposing a cluster).
- For the migration process a VMware host and a VMware vCenter instance must be in the same network as the VMs to migrate. If there is no VMware host in the network the source recommends migrating VMware VMs with VMware HCX to Google Cloud VMware Engine, or migrating supported non-VMware VMs to a VMware environment with VMware HCX OS Assisted Migration.
- For workloads with high volumes of transactions, the synchronization speed during migration might be lower than the speed at which changes are generated, so the VMs in the target environment might not complete data synchronization and the migration wave could be impossible to complete; the source recommends assessing other data migration approaches.
- Migrating best practices: before migrating make sure VMware vCenter reports no guest OS warnings (fix by changing the configured guest OS); make sure VMs or physical servers are prepared without errors or warnings (Migrate to Virtual Machines prepares VMs automatically; see OS adaptations); verify VMs work on Google Cloud during replication (test clones in a sandbox environment, repeatable) and after cut-over before the finalize phase, with each workload owner.
- Troubleshooting: check the release notes, note the lifecycle phase and whether the issue is reproducible and not transient, and use Cloud Monitoring and Cloud Logging (audit logging page) to understand migration status and performance.
- Uninstalling removes billing and management effort; deactivating the service uses the Service Usage "Disabling services" flow. Try uninstall steps in a disposable project first.
- Foundation (source): the host project is required, target projects are optional; install the Migrate Connector to configure the source environment (https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrate-connector). Per the source, the required-permissions and supported-OS links in this page point to `migrate/compute-engine/docs/5.0/...` URLs.
- Snippet taken from https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/get-started/enable-services
- Distance: the Migrate to Google Cloud design guides are in `gcp-architecture`; VPC MTU and Cloud Interconnect in `gcp-networking`; Compute Engine quotas in `gcp-compute`; VMware HCX and VMware Engine in `gcp-vmware-engine`.
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/discover/migrating-vms-migrate-for-compute-engine-getting-started (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/discover/migrating-vms-migrate-for-compute-engine-best-practices (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [architecture-lifecycle.md](./architecture-lifecycle.md)
- [enable-services.md](./enable-services.md)
- [supported-os-versions.md](./supported-os-versions.md)
- [target-project.md](./target-project.md)
