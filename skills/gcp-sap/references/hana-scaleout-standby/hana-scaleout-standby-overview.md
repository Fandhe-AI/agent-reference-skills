---
source: https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-tf-deployment-guide
---

# SAP HANA scale-out with standby hosts (host auto-failover): overview and prerequisites

Two guides deploy an SAP HANA scale-out system with the SAP HANA host auto-failover fault-recovery solution on Compute Engine: the Terraform guide (Terraform installs SAP HANA) and the manual SLES guide (Terraform deploys only the infrastructure, then you configure the OS, storage and SAP HANA yourself). Both are for advanced SAP HANA users who know scale-out configurations with standby hosts for high availability and network file systems.

## Signature / Usage

### System that the guides deploy

- One master host, up to 15 worker hosts and up to 3 standby hosts, all in a single Compute Engine zone.
- The Google Cloud storage manager for SAP HANA standby nodes (storage manager for SAP HANA, `gceStorageClient`), which manages the transfer of storage devices from the failed host to the standby host during a failover. It is installed in the SAP HANA `/hana/shared` volume. Its required IAM permissions are described in "The storage manager for SAP HANA" of the SAP HANA high-availability planning guide (https://docs.cloud.google.com/sap/docs/sap-hana-ha-planning-guide#host_auto_failover_sm4sh).
- SAP's description of the solution: "Host Auto-Failover" in the SAP HANA documentation.

Which guide to use:

| Need | Guide |
| --- | --- |
| Host auto-failover, Terraform installs SAP HANA | This category: Terraform guide (https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-tf-deployment-guide) |
| Host auto-failover, manual installation on SLES with `gceStorageClient` | This category: manual SLES guide (https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-with-standby-nodes-manual-config-sles) |
| Scale-out without host auto-failover | Category `hana-deployment-terraform` (https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-deployment-tf) |
| Scale-up without host auto-failover | Category `hana-deployment-terraform` (https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide-tf) |
| SAP HANA in a Linux high-availability cluster | Terraform: SAP HANA HA cluster configuration guide (https://docs.cloud.google.com/sap/docs/sap-hana-ha-tf-deployment) |

### Prerequisites

- You have read the SAP HANA planning guide and the SAP HANA high-availability planning guide.
- You have a Google Cloud account and a project for the deployment.
- For data residency, access control, support personnel or regulatory requirements, the required Assured Workloads folder exists.
- The SAP HANA installation media is in a Cloud Storage bucket in your deployment project and region (Terraform guide).
- An NFS solution such as Filestore shares `/hana/shared` and `/hanabackup` among the hosts; you specify the mount points of the NFS servers in the Terraform configuration before you deploy (`sap_hana_shared_nfs`, `sap_hana_backup_nfs`). Terraform guide: the NFS mount point for `/hana/shared` must be empty before you apply the Terraform configuration. Manual guide: verify that both NFS volumes you created (`/hana/shared` and `/hanabackup`) are empty.
- Communication is allowed between all VMs in the SAP HANA subnetwork that host a scale-out node (a new VPC subnetwork and firewall rules; see below).
- The terminal has the Google Cloud CLI and the Terraform CLI (manual guide).
- If OS login is enabled in the project metadata, disable it temporarily until the deployment is complete: the procedure configures SSH keys in instance metadata, metadata-based SSH keys are disabled when OS login is on, and the deployment fails. Enable it again afterwards.

To avoid exposing a VM to the internet: use a NAT gateway, create firewall rules that block external access you do not need, give each VM a network tag (`network_tags = ["TAG"]`) and create it without an external IP (`public_ip = false`).

### Network, Cloud NAT and firewall rules

- Create a new VPC network (do not use the `default` network) as a custom mode network with a subnetwork that has a region and IP range. The VMs need internet access during deployment to download Google Cloud's Agent for SAP and, with SAP-certified Linux images, to register the license and reach OS vendor repositories; a NAT gateway with VM network tags provides this without external IPs.
- Cloud NAT (or a separate VM as NAT gateway): specify at least 160 as the minimum number of ports per compute instance (**Minimum ports per VM** under **Advanced configurations**), because some OS updates run concurrent processes that can exceed the Cloud NAT default and cause activation or download errors.
- Firewall rules allow the default SAP ports ("TCP/IP of All SAP Products"), connections from your computer or corporate network, and, in the Terraform guide, communication between the VMs of the SAP HANA subnetwork (traffic that originates from within the subnetwork). The `default` VPC network adds rules such as `default-allow-internal`.

The Terraform guide starts from the Google-provided `sap_hana_scaleout.tf`:

```bash
wget https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana_scaleout/terraform/sap_hana_scaleout.tf
```

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-tf-deployment-guide (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-with-standby-nodes-manual-config-sles (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source writes `network_tags = "TAG"`, but `variables.tf` of the official module (https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana_scaleout/sap_hana_scaleout_module.zip, checked 2026-12-24) declares `network_tags` as `list(string)`.
- Snippet taken from https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-tf-deployment-guide (the overview has no code of its own).
- The manual guide is SLES only (SUSE Linux Enterprise Server for SAP); the Terraform guide lists no OS restriction beyond the `linux_image` and `linux_image_project` arguments.
- Excluded pages: the Terraform guide links the Deployment Manager based SAP HANA deployment guide (https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide) and the HA cluster configuration guides (https://docs.cloud.google.com/sap/docs/sap-hana-ha-config-rhel, https://docs.cloud.google.com/sap/docs/sap-hana-ha-config-sles). Deployment Manager is covered by the gcp-iac skill; the Terraform-based guide is https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide-tf. The Deployment Manager page carries "Cloud Deployment Manager reaches end of support on March 31, 2026." (https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide, retrieved 2026-11-30); the SAP HANA HA configuration guides carry "Cloud Deployment Manager reached end of support on December 31, 2025." (https://docs.cloud.google.com/sap/docs/sap-hana-ha-config-sles, retrieved 2026-11-30). Source inconsistency: SAP pages give different dates and tenses for the end of support; each is kept as written.
- Source inconsistency: both standby guides say the example hosts run on an `n2-highmem-32` VM in the prose but their example configuration uses `machine_type = "n1-highmem-32"`; each example is kept as written.
- Other categories of this skill (`hana-deployment-terraform`, Pacemaker HA, planning) are named by category and official URL only; no relative links point outside this category.
- Compute Engine machine types and NAT / VPC / firewall details belong to the gcp-compute and gcp-networking skills; Filestore belongs to gcp-storage; Assured Workloads belongs to gcp-security-compliance.

## Related

- [hana-scaleout-standby-terraform-arguments.md](./hana-scaleout-standby-terraform-arguments.md)
- [hana-scaleout-standby-terraform-deploy-verify.md](./hana-scaleout-standby-terraform-deploy-verify.md)
- [hana-scaleout-standby-failover-test.md](./hana-scaleout-standby-failover-test.md)
- [hana-scaleout-standby-fast-restart.md](./hana-scaleout-standby-fast-restart.md)
- [hana-scaleout-standby-manual-infrastructure.md](./hana-scaleout-standby-manual-infrastructure.md)
