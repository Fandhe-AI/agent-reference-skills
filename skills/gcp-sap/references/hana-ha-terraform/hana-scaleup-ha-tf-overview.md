---
source: https://docs.cloud.google.com/sap/docs/sap-hana-ha-tf-deployment
---

# SAP HANA scale-up HA cluster with Terraform: overview, prerequisites and network

This guide automates the deployment of SAP HANA in a Red Hat Enterprise Linux (RHEL) or SUSE Linux Enterprise Server (SLES) high-availability (HA) cluster that uses an internal passthrough Network Load Balancer to manage the virtual IP (VIP) address. Terraform deploys two Compute Engine VMs, two SAP HANA scale-up systems (primary active and secondary standby, in the same region, ideally in different zones), the VIP with the load balancer, and an OS-based HA cluster.

## Signature / Usage

### What the deployed cluster includes

- The Pacemaker high-availability cluster resource manager.
- A fencing mechanism. SBD-based fencing is enabled by specifying the required arguments.
- A VIP that uses a level 4 TCP internal load balancer: a reservation of the VIP address, two Compute Engine instance groups, a TCP internal load balancer and a Compute Engine health check.
- RHEL: the Red Hat high-availability pattern and the Red Hat resource agent and fencing packages.
- SLES: the SUSE high-availability pattern; for SLES for SAP 15 SP6 or later the SUSE `SAPHanaSR-angi` resource agent package, for earlier versions the SUSE `SAPHanaSR` package.
- Synchronous system replication, memory preload, and automatic restart of the failed instance as the new secondary instance.

### Download the configuration file

Snippet taken from https://docs.cloud.google.com/sap/docs/sap-hana-ha-tf-deployment (step 3 of the deployment procedure; the arguments are described in the deploy page):

```console
$ wget https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana_ha/terraform/sap_hana_ha.tf
```

## Options / Props

### Prerequisites

| Prerequisite | Condition |
|---|---|
| Planning guides | Read the SAP HANA planning guide and the SAP HANA high-availability planning guide. |
| Project | A Google Cloud account and a project for the SAP HANA deployment. |
| Assured Workloads | Required if the SAP workload must meet data residency, access control, support personnel or regulatory requirements. |
| Installation media | Stored in a Cloud Storage bucket available in the deployment project and region. |
| OS Login | If enabled in project metadata, disable it temporarily until the deployment is complete: the procedure configures SSH keys in instance metadata, and the deployment fails while OS Login is enabled. |
| VPC internal DNS | `vmDnsSetting` in project metadata must be `GlobalOnly` or `ZonalPreferred` so node names resolve across zones (as this guide writes it; the scale-out guide writes `GlobalDefault` instead of `GlobalOnly`, and the Compute Engine Project resource lists `GLOBAL_DEFAULT`, not a `GlobalOnly` value; see Notes). The default is `ZonalOnly`. |
| Quotas | Persistent disk and CPU quotas must be sufficient, otherwise the deployment fails. |

### Network and firewall

| Topic | Requirement |
|---|---|
| Network | Create a new custom mode network and a subnetwork with region and IP range; do not use the `default` VPC network. |
| Internet access | Needed during deployment to download Google Cloud's Agent for SAP and, with SAP-certified Linux images, to register the license and reach OS vendor repositories. A Cloud NAT gateway plus VM network tags provides this without external IPs. |
| Cloud NAT | Specify at least 160 as the minimum number of ports per compute instance; OS updates run concurrent processes that can exceed the default and cause activation or download errors. |
| Firewall rules | HA clusters for SAP HANA need at least two: one allowing the Compute Engine health check to reach the cluster nodes and one allowing the nodes to communicate with each other. |
| Non-shared VPC | Create the node-to-node rule yourself; the Terraform configuration file creates the health check rule (modifiable after deployment). |
| Shared VPC | A network administrator creates both rules in the host project. |
| VM exposure | Use a NAT gateway, block external access you do not need, set `network_tags = ["TAG"]` and `public_ip = false` in the provided Terraform configuration file. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-ha-tf-deployment (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source writes `network_tags = "TAG"`, but `variables.tf` of the official module (https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana_ha/sap_hana_ha_module.zip, checked 2026-12-24) declares `network_tags` as `list(string)`.
- Source inconsistency: this guide writes `GlobalOnly` as an accepted `vmDnsSetting` value, while the scale-out guide (https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-tf-deployment) writes `GlobalDefault`. The Compute Engine `Project` resource (published gcp-compute skill, `rest-schemas/compute`) documents `vmDnsSetting` as an output-only field with the values `GLOBAL_DEFAULT`, `UNSPECIFIED_VM_DNS_SETTING`, `ZONAL_DEFAULT` and `ZONAL_ONLY`, so `GlobalOnly` is not a Compute Engine value there. This page keeps the source's text; confirm the accepted project metadata value in the Cloud DNS / Compute Engine internal DNS documentation before you set it.
- The guide is intended for advanced SAP HANA users familiar with Linux high-availability configurations for SAP HANA.
- For a scale-out system with standby hosts and SAP HANA automatic host failover, the source points to https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-tf-deployment-guide; for a system without a Linux HA cluster or standby hosts it points to https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide-tf.
- Compliance and Assured Workloads: https://docs.cloud.google.com/sap/docs/compliance-and-sovereign-controls (covered in the gcp-sap overview category). The source also shows the Console steps for network, NAT and firewall rules; they are omitted. Creating VPC networks, Cloud NAT and firewall rules belongs to the gcp-networking skill.
- The page's diagrams (generic HA cluster and SBD-fencing architecture) are not reproduced.

## Related

- [hana-scaleup-ha-tf-deploy.md](./hana-scaleup-ha-tf-deploy.md)
- [hana-scaleup-ha-tf-verify.md](./hana-scaleup-ha-tf-verify.md)
- [hana-scaleup-ha-tf-failover-post.md](./hana-scaleup-ha-tf-failover-post.md)
