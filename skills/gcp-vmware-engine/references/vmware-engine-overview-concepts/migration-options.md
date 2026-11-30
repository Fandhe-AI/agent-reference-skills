---
source: https://docs.cloud.google.com/vmware-engine/docs/concepts-migration-options
---

# Workload VM migration and backup

You can migrate VMs from an on-premises data center to your private cloud, which gives native access to vCenter and its migration tools, and protect workload VMs with the backup tools you already use.

## Signature / Usage

### Create an HCX activation key

HCX is the first migration option listed below; this command creates an HCX activation key in a private cloud.

```bash
gcloud vmware private-clouds hcx activationkeys create key1 \
    --location=us-west2-a --project=my-project \
    --private-cloud=my-private-cloud
```

### Migration options

- **VMware HCX:** hybrid infrastructure that presents on-premises and cloud vSphere resources to applications as one continuous resource.
- **Backup and disaster recovery tools:** use the private cloud as a restore target.
- **VMware PowerCLI:** migrate VMs from one vCenter to another with a command-line interface.
- **ISO files and templates:** upload an ISO file to the private cloud and use a VM template from your published vSphere content library.
- **NSX Layer 2 VPN:** live migrate workload VMs by making an on-premises subnet available on the private cloud.

### Migration requirements

Network connectivity between on-premises and the private cloud is required first. The path from the on-premises vCenter must support vMotion migration, the on-premises vMotion network must have routing abilities, and your firewall must allow all vMotion traffic between the on-premises vCenter and the private cloud vCenter. Routing on the private cloud vMotion network is configured by default.

### Backup solutions

- Google provides Backup and DR Service. Third-party agent-based solutions interoperate if they provide application-level backups and are certified by application vendors (for example RMAN for Oracle). You are responsible for licenses for backup software.
- Interoperable solutions must comply with the VMware vStorage API for Data Protection (VADP) and be certified by VMware for vSAN. Validated by VMware Engine: Cohesity DataPlatform, Dell EMC Data Protection Solution, Veeam Backup & Replication, Commvault Backup & Recovery, Rubrik Cloud Data Management.
- VADP-based backup is recommended when migrating workloads from on-premises because it needs fewer changes and gives flexibility on the repository location. Agent-based backup of migrated VMs needs more configuration when a Layer 2 network is stretched from on-premises or when the primary repository location changes during migration.
- Define the number of data copies from your requirements (locations, RTO, RPO).

### Backup repository choices

- **Persistent disks** as backend of a Compute Engine instance that exports an NFS mount; regional and can be replicated across regions.
- **Filestore** NFS volumes: managed, consistent performance, zonal, not replicated across zones or regions.
- **Cloud Storage:** data stored across zones and regions with user-defined tier triggers; check your backup vendor's integration documentation.
- **Google Cloud NetApp Volumes** NFS and SMB volumes: fully managed, regional, not replicated across zones or regions; performance tiers are dynamic so a volume can be raised during recovery to meet RTO and lowered afterward.
- Also: a different cluster of the same private cloud, a different private cloud (lowest RTO, potentially high storage cost), or on-premises storage (network outbound transfer charges). Cloud Storage has higher RTO at lower price; Compute Engine with persistent disk and Filestore sit between.

### IAM and vSphere permissions for backup

Backup administrators need permissions to deploy Compute Engine instances in a project and VPC network, connect the VPC network to VMware Engine, and configure firewall rules on the VPC network. vSphere users with the default `Cloud-Owner-Role` can deploy backup solution components; if a component needs more vCenter privileges than `Cloud-Owner-Role` provides, use a solution user account.

## Notes

- Source: https://docs.cloud.google.com/vmware-engine/docs/concepts-migration-options (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/concepts-backup-vms (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/hcx/activationkeys/create (gcloud 593.0.0 help)
- Migrating VMs is a side-effecting operation (a vMotion cutover moves the running VM): rehearse with a disposable VM in a disposable project first.
- Source inconsistency: the backup page says "Filestore instances are zonal, and data is not replicated across zones or regions." and describes NetApp Volumes as regional and "not replicated across zones or regions"; `gcp-storage` (Filestore overview) lists "Async replication to a standby instance in another region (zonal, regional, enterprise)", and `gcp-storage` (NetApp Volumes storage pools) says "Regional pools keep two synchronous replicas in two zones". Check `gcp-storage` for the current tiers and replication options.
- Source inconsistency: the source ends the IAM paragraph with an unresolved link placeholder `\[IAM\]\[\]` instead of a URL.
- Distance: Backup and DR Service, Filestore, Cloud Storage and NetApp Volumes are in `gcp-storage`; Migrate to Virtual Machines and Migration Center are in `gcp-hybrid-migration`; Compute Engine and persistent disks are in `gcp-compute`.

## Related

- [vmware-components.md](./vmware-components.md)
- [vpn-gateways.md](./vpn-gateways.md)
- [permission-model.md](./permission-model.md)
