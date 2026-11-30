---
source: https://docs.cloud.google.com/vmware-engine/docs/best-practices-migration
---

# Migration best practices

Best practices for migrating VMware VMs to a VMware Engine private cloud: plan the project, evaluate migration options, and use VMware HCX.

## Signature / Usage

The twin has no code. HCX in the private cloud is activated through an HCX activation key; the command below, from the gcloud help, creates one.

```bash
gcloud vmware private-clouds hcx activationkeys create key1 \
    --location=us-west2-a --project=my-project \
    --private-cloud=my-private-cloud
```

### Plan the migration project

- Identify the personnel: customer stakeholders, program sponsor and owner, the technical migration team, stakeholders for in-scope systems and applications, and the relevant Google Technical Account Manager (TAM), Partner Engineering Manager (PEM) or Customer Engineer (CE).
- Assess the source environment.
- Create a plan that defines the migration strategy, the architecture of the new environment, goals and success criteria (including UAT and QA scripts), roles and responsibilities, the communication model (daily standups, status reporting, escalation paths, chat rooms), the data that cannot be migrated and related strategies, and milestones and timings.
- Ensure alignment with all stakeholders.

### Evaluate migration options

- Plan the migration in waves: factor in application dependencies and mappings, group VMs by maintenance schedule, and align VMs with pending system updates with the switchover reboots to avoid multiple power cycles.
- Establish a backup and DR strategy, for example Google Cloud Backup and DR and VMware Engine Protected.
- Ensure on-premises vSphere, vCenter, HCX and, if applicable, NSX-T meet the minimum versioning compatibility with the VMware Engine component versions.
- Identify VMs whose memory, CPU or storage needs exceed the current node type or would cause contention (for example database servers or file storage servers).
- Develop pre- and post-migration strategies for content that cannot be migrated because of persistent hardware or tagging: mounted ISOs, NSX-T tags, DirectPath I/O passthrough devices, multi-writer disks and physical RDMs (for example, convert physical RDMs to virtual compatibility mode).
- Assess migration methods and prefer bulk migration, considering its requirements and restrictions.

### Use VMware HCX for migrations

- Set up HCX Management and HCX Uplink network profiles on separate networks and VLANs, although a flat topology is supported for HCX Connector and HCX Service Mesh.
- Keep the HCX version in your VMware environment current.
- Configure HCX backups and restore operations as required. The SRE team manages HCX Manager backups, but not HCX Connector backups. HCX service appliances (HCX-IX, HCX-NE) need no individual backups: a restored HCX Manager reconnects to existing service appliances created within the backup duration, or deploys new appliance VMs from the backed-up configuration.
- Enable TCP Flow Conditioning when stretching a Layer 2 network with HCX network extensions.
- For VMs communicating over an HCX L2 extension, configure the best MTU based on VPN endpoint configurations.

## Options / Props

| Item | Recommendation |
|------|----------------|
| VM interface MTU (on-premises endpoint to private cloud and conversely; VM in one private cloud to a VM in another private cloud over an L2 extension) | 1350 bytes to 1390 bytes or lower |

## Notes

- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/hcx/activationkeys/create (gcloud 593.0.0 help)
- Context from [migrate-workloads.md](./migrate-workloads.md): as of May 19, 2025, VMware Engine uses HCX 4.10.3 or later and HCX Connector keys are no longer required for activation.
- The source also links to the VMware HCX documentation for network profiles, service updates, backups and traffic engineering.
- Migration Center and Migrate to Virtual Machines are covered by `gcp-hybrid-migration`; Backup and DR is covered by `gcp-storage`; the Migrate to Google Cloud design guides are covered by `gcp-architecture`.
- Source: https://docs.cloud.google.com/vmware-engine/docs/best-practices-migration (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [migrate-workloads.md](./migrate-workloads.md)
- [best-practices-networking.md](./best-practices-networking.md)
- [best-practices-compute.md](./best-practices-compute.md)
- [best-practices-costs.md](./best-practices-costs.md)
