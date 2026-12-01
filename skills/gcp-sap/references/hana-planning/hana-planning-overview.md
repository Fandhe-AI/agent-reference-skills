---
source: https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide
---

# SAP HANA planning guide: overview, resources and machine types

Overview of what is required to run SAP HANA on Google Cloud: services used, pricing and quotas, licensing, identity, support, and the resource requirements (certified machine types, custom machine types, sole tenancy, memory, network). SAP HANA runs on Compute Engine instances; Compute Engine disks provide persistent storage.

## Signature / Usage

### Deployment guides

- Single-host scale-up: Terraform: SAP HANA scale-up deployment guide (`https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide-tf`).
- Multi-host scale-out: Terraform: SAP HANA multi-host scale-out deployment guide (`https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-deployment-tf`).
- Scale-out with host auto-failover: Terraform (`https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-tf-deployment-guide`) or manual on SLES (`https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-with-standby-nodes-manual-config-sles`).
- Scale-up HA cluster: Terraform (`https://docs.cloud.google.com/sap/docs/sap-hana-ha-tf-deployment`), manual on RHEL (`https://docs.cloud.google.com/sap/docs/sap-hana-ha-config-rhel`) or SLES (`https://docs.cloud.google.com/sap/docs/sap-hana-ha-config-sles`).
- Scale-out HA cluster: Terraform (`https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-tf-deployment`), manual on SLES (`https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-config-sles`).

### Interacting with Google Cloud

Three ways: the Google Cloud console (web UI), the `gcloud` command-line tool (a superset of the console's functionality) and client libraries. If you use the gcloud CLI, make sure that you are using the latest version.

### Pricing, quotas and licensing

- Use the pricing calculator to estimate usage costs. RHEL and SLES are premium images and all prices for premium images are in addition to charges for using a machine type. A sustained use discount of up to 30% might be possible for Compute Engine instances.
- Google Cloud resources are subject to quotas. If you plan to use high-CPU or high-memory machines, you might need to request additional quota. SAP HANA requires more CPU and memory than many workloads, so a new account (or one that has not asked for an increased quota) needs to request an increase to deploy SAP HANA.
- The Hyperdisk quota that you need is the sum of the Hyperdisk volume sizes that you deploy. For Persistent Disk quota, see the **Total size** column of the legacy disk-size tables on the disk storage page.
- Running SAP HANA on Google Cloud requires you to bring your own license (BYOL). After deployment, you must install your permanent SAP HANA license before the temporary license expires, otherwise the system might go into *database lockdown*.
- Workloads that must meet data residency, access control, support personnel or regulatory requirements must plan for Assured Workloads (see "Compliance and sovereign controls for SAP on Google Cloud", `https://docs.cloud.google.com/sap/docs/compliance-and-sovereign-controls`).

### User identification and resource access

Identify the user accounts and applications that need access to project resources, and the resources each needs. Add each user's Google account ID to the project as a principal; create a service account for application programs. Compute Engine VMs have their own service account that programs on the VM can use if it has the needed permissions. Assign predefined IAM roles that give just enough permissions, or create custom roles. See "Identity and access management for SAP programs on Google Cloud" (`https://docs.cloud.google.com/sap/docs/security-for-sap/iam-for-sap-programs`) and "Identity and access management overview for SAP on Google Cloud" (`https://docs.cloud.google.com/sap/docs/security-for-sap/iam-for-sap`).

### Sole tenancy

A sole-tenant node is a physical Compute Engine server dedicated to host the VMs of your SAP HANA deployment, which keeps them physically separate from other deployments and helps meet physical-isolation requirements. Automation of a sole-tenant node is supported for: SAP HANA scale-up; scale-up with high availability; multi-host scale-out without node anti-affinity; scale-out with high availability without node anti-affinity. It requires version `1.3.704310921` or later of the `sap_hana` and `sap_hana_ha` Terraform modules. Terraform then provisions:

- A sole-tenant node template based on the node type that you specify, in the region that corresponds to the zone that you specify.
- A sole-tenant node group for each SAP HANA node, created from that template.
- One or more sole-tenant nodes (depending on the architecture) on which the Compute Engine VMs are deployed.

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/sole-tenancy/node-templates/create (gcloud 593.0.0 help); the official guide does not show a command for creating the template:

```bash
gcloud compute sole-tenancy node-templates create \
    my-node-template --node-type=n1-node-96-624
```

### Memory configuration

Memory options are determined by the Compute Engine machine type. In "Certified solutions and machine types" (`https://docs.cloud.google.com/sap/docs/sap-certifications#certified-solutions-and-machine-types`), select **SAP HANA** in the **Certified SAP solution** menu, optionally filter with the **Memory** slider, and see the **Memory** column.

### Network configuration

- Network capability is determined by the machine family, not by the NIC or IP address. Depending on machine type, an instance has 2-32 Gbps network throughput; some machine types support up to 100 Gbps, which requires the Google Virtual NIC (gVNIC) interface type with a Tier_1 network configuration. Achievable rates also depend on traffic direction and the destination IP address type.
- A single NIC provides the needed performance for SAP HANA. Multiple virtual NICs can be used for traffic separation (for example Internet traffic or SAP HANA System Replication traffic) but offer no additional resilience or performance. Decide on traffic separation early and allocate additional NICs when you deploy the instances; too many segments complicate troubleshooting.
- Google recommends application traffic encryption and a least-privilege firewall policy; network isolation without encryption and port / IP allowlisting gives lower security. If you change your mind later, Compute Engine machine images can recreate the instance while retaining configuration, metadata and data.

## Options / Props

### Google Cloud services used by SAP deployments

| Service | Description |
| --- | --- |
| VPC networking | Connects Compute Engine instances to each other and to the internet. A VPC network cannot span projects; use Shared VPC to connect resources from multiple projects to a common network. |
| Compute Engine | Creates and manages compute instances with your choice of operating system and software stack. |
| Persistent Disk and Hyperdisk | Persistent Disk is standard HDD or SSD; for Balanced and SSD Persistent Disk, PD Async Replication provides asynchronous replication of SAP data between two regions. Hyperdisk Extreme provides higher maximum IOPS and throughput than SSD Persistent Disk. Default encryption at rest applies. |
| Google Cloud console | Browser-based tool for managing Compute Engine resources. |
| Cloud Storage | Store SAP database backups for added durability and reliability, with replication. |
| Cloud Monitoring | Visibility into deployment, performance, uptime and health of Compute Engine, network and persistent disks; compute metrics can be monitored at no cost. |
| IAM | Controls who can perform control-plane operations on compute instances, disks and networks. |

### Certified custom machine types for SAP HANA (production)

SAP certifies only a subset of the custom machine types. Custom machine types follow the customization rules defined by Compute Engine (see "Create a VM with a custom machine type").

| Base machine type | vCPUs | Memory (GB) | Operating system | CPU platforms |
| --- | --- | --- | --- | --- |
| `n1-highmem` | A number of vCPUs from 32 to 64 that is evenly divisible by 2. | 6.5 GB for each vCPU | RHEL, SUSE | Intel Broadwell |
| `n2-highmem` (Scale up only) | On Intel Ice Lake, a number of vCPUs from 32 to 80 that is evenly divisible by 4. On Intel Cascade Lake, a number of vCPUs from 32 to 80 that is evenly divisible by 4. | Up to 8 GB per vCPU | RHEL, SUSE | Intel Ice Lake, Intel Cascade Lake |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- SAP certifies only a subset of Compute Engine machine types; some are not available in all regions (see "Available regions & zones"). SAP also lists them in the Certified and supported SAP HANA hardware directory (`https://www.sap.com/dmc/exp/2014-09-02-hana-hardware/enEN/#/solutions?filters=iaas;ve:29`). The certified machine type table is generated from SAP certification data (see the `sap-overview` category, `sap-certifications` page, and `https://docs.cloud.google.com/sap/docs/sap-certifications#certified-solutions-and-machine-types`).
- Compute Engine machine types, machine families and sole-tenant node documentation belong to the `gcp-compute` skill; the compute IAM roles belong to `gcp-compute`.
- The custom-machine-type table lists RHEL / SUSE as links to the certified OS table; see `hana-os-support.md`.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/sole-tenancy/node-templates/create (gcloud 593.0.0 help).
- The source also shows deployment-architecture diagrams for sole-tenant nodes (scale-up and scale-up HA; multi-host scale-out and scale-out HA without node anti-affinity) and Console steps; they are omitted.
- Pricing, quota and licensing statements are copied from the source; prices are not copied (see the pricing pages linked from the source).

## Related

- [hana-os-support.md](./hana-os-support.md)
- [hana-disk-storage.md](./hana-disk-storage.md)
- [hana-architectures-automation.md](./hana-architectures-automation.md)
- [hana-ha-planning-cluster.md](./hana-ha-planning-cluster.md)
