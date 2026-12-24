---
source: https://docs.cloud.google.com/sap/docs/sap-business-one-planning-guide
---

# SAP Business One on Google Cloud

Planning and deployment overview for SAP Business One, version for SAP HANA, on Google Cloud: supported versions, certified machine types, storage, operating systems, licensing, the single-node deployment architecture, support, and the high-level deployment steps.

## Signature / Usage

### Planning

- SAP supports Business One on Google Cloud with either SAP HANA or Microsoft SQL Server. These guides cover Business One with SAP HANA only.
- You deploy SAP Business One and SAP HANA on a Compute Engine VM. SAP Business One is business management software for small and medium-sized enterprises.
- Licensing: bring your own license (BYOL) for SAP Business One and SAP HANA; contact SAP. You can install Business One and apply your existing license before the grace period ends.
- Storage: SSD-based persistent disks provide block storage on certified VM types. On a VM with 32 or more vCPUs an 834 GB SSD persistent disk can achieve up to 400 MB/sec for writes and 400 MB/sec for reads, which meets the minimum performance requirements for `/hana/data` and `/hana/log`. The default backup storage uses standard HDD persistent disks (sequential large-block I/O); you can also use the Backint feature of Google Cloud's Agent for SAP to store backups directly in Cloud Storage.
- Deployment architecture (single node): one Compute Engine VM with an SSD-based persistent disk (network bandwidth up to 16 Gbps) partitioned and mounted to `/hana/data`, hosting both the SAP HANA database and the SAP Business One Server; VPC firewall rules; optionally a Persistent Disk for SAP HANA backups (not needed with Backint); automated SAP HANA installation with a configuration file; an optional NAT bastion host in the same subnetwork (so an external IP is not exposed); an optional but recommended subnetwork and Internet gateway; an optional VM for SAP HANA Studio; an optional VM for the SAP Business One Client. Local backups in `/hanabackup` can be copied to Cloud Storage; this mount must be sized equal to or greater than the data mount.
- Support: issues with Google Cloud infrastructure go to Customer Care; SAP product issues go to SAP support, which can transfer a ticket to the Google Cloud components `BC-OP-LNX-GOOGLE` or `BC-OP-NT-GOOGLE`. Minimum support plan requirements: see [SAP Note 2456406 - SAP on Google Cloud Platform: Support Prerequisites](https://launchpad.support.sap.com/#/notes/2456406) (an SAP user account is required).

### Deployment (high-level steps)

1. Create a compute instance and install SAP HANA on it by following "Terraform: SAP HANA scale-up deployment guide" (https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide-tf; see the `hana-deployment-terraform` category of this skill).
2. Verify that these Linux packages are installed on the target compute instance: `python-crypto`, `samba`, `samba-client`.
3. Install SAP Business One, version for SAP HANA, by following the "SAP Business One Administrator's Guide, version for SAP HANA" in the SAP Help Portal (select your version).

Snippet taken from https://docs.cloud.google.com/sap/docs/tf-for-sap (Terraform configuration files for SAP HANA, module `source` versioning):

```text
#...
module "sap_hana" {
  source = "https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana/sap_hana_module.zip"
  #...
  # source = "https://storage.googleapis.com/cloudsapdeploy/terraform/1.5.784645858/terraform/sap_hana/sap_hana_module.zip"
  #...
  # arguments...
  #...}
```

## Options / Props

### Supported software versions

| SAP Business One version | SAP HANA | Operating system (SLES) |
| --- | --- | --- |
| 10.0 for SAP HANA | SAP HANA 2.0 | SLES 15 and later service packs (x86_64); listed OS: SLES 15 SP1, SLES 15 SP1 for SAP |

### Certified machine types

The planning guide no longer lists VM types. For the machine types SAP has certified to run SAP Business One with SAP HANA, open "Certified solutions and machine types" (https://docs.cloud.google.com/sap/docs/sap-certifications#certified_solutions_and_machine_types) and select "SAP Business One with SAP HANA" in the **Certified SAP solution** menu; select "SAP HANA" for the types certified for SAP HANA. The **Memory** column shows the memory of each machine type. The rows tagged "SAP Business One with SAP HANA" are also in [sap-certifications-general-purpose.md](./sap-certifications-general-purpose.md).

### Google Cloud services typically used

| Service | Role |
| --- | --- |
| VPC networking | Connects instances to each other and the internet; Shared VPC connects resources from multiple projects to a common VPC network (a VPC network cannot span projects) |
| Compute Engine | Compute instances with your choice of OS and software stack |
| Persistent Disk and Hyperdisk | Block storage; PD Async Replication replicates Balanced and SSD Persistent Disk data between two regions; default encryption at rest |
| Google Cloud console | Browser-based management tool |
| Cloud Storage | SAP database backups with replication |
| Cloud Monitoring | Visibility into deployment, performance, uptime and health |
| IAM | Control over who can perform control-plane operations |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-business-one-planning-guide (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/sap-business-one-deployment-guide (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sap/docs/tf-for-sap (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0). The Business One guides themselves contain no code; the snippet shows the Terraform module used to deploy SAP HANA. It is tagged `text` because the closing brace is inside a comment.
- The deployment guide links the Terraform-based SAP HANA scale-up guide. The planning guide still links the Deployment Manager based guide (https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide), which is not collected here. Deployment Manager is covered by the gcp-iac skill.
- The operating system must be compatible with the Business One version you install (SAP product availability matrix). For machine families and their use cases, see https://docs.cloud.google.com/compute/docs/machine-resource.
- Pricing and quotas: use the pricing calculator; high-CPU or high-memory machines might need additional quota.
- SAP Business One for MSSQL is not covered by these guides. Compute Engine machine types are covered by the gcp-compute skill.

## Related

- [sap-certifications.md](./sap-certifications.md)
- [sap-certifications-general-purpose.md](./sap-certifications-general-purpose.md)
- [tf-for-sap.md](./tf-for-sap.md)
- [overview-of-sap-on-google-cloud.md](./overview-of-sap-on-google-cloud.md)
