---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-tf-deployment
---

# SAP HANA scale-out HA cluster on SLES with Terraform: overview, prerequisites and network

This guide automates the deployment of an SAP HANA scale-out system in a SUSE Linux Enterprise Server (SLES) high-availability (HA) cluster on Google Cloud. Terraform deploys a multi-host SAP HANA scale-out system (primary and secondary systems in the same region, ideally in different zones, plus a majority maker VM), a virtual IP address (VIP) with an internal passthrough Network Load Balancer, and an OS-based HA cluster, following best practices from Google Cloud, SAP and SUSE. It covers SLES only.

## Signature / Usage

### What the deployed cluster includes

- The Pacemaker high-availability cluster resource manager.
- A Google Cloud fencing mechanism.
- A VIP that uses a level 4 TCP internal load balancer: a reservation of the VIP address, two Compute Engine instance groups, a TCP internal load balancer and a Compute Engine health check.
- The SUSE high-availability pattern and the SUSE SAPHanaSR resource agent package.
- Synchronous system replication, memory preload, and automatic restart of the failed instance as the new secondary instance.

### Download the configuration file

Snippet taken from https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-tf-deployment (step 3 of the deployment procedure; the arguments are described in the deploy page):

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
| VPC internal DNS | `vmDnsSetting` in project metadata must be `GlobalDefault` or `ZonalPreferred` so node names resolve across zones. The default is `ZonalOnly`. |
| Quotas | Persistent disk and CPU quotas must be sufficient, otherwise the deployment fails. |

### Network and firewall

| Topic | Requirement |
|---|---|
| Network | Create a new custom mode network and a subnetwork with region and IP range; do not use the `default` VPC network. |
| Internet access | Needed during deployment to download Google Cloud's Agent for SAP and, with SAP-certified Linux images, to register the license and reach OS vendor repositories. A Cloud NAT gateway plus VM network tags provides this without external IPs. |
| Cloud NAT | Specify at least 160 as the minimum number of ports per compute instance; OS updates run concurrent processes that can exceed the default and cause activation or download errors. |
| Firewall rules | The implied rule blocks incoming connections from outside the VPC network. Create rules for the default SAP ports (TCP/IP of All SAP Products) and for connections from your computer or corporate network. |
| VM exposure | Use a NAT gateway, block external access you do not need, set `network_tags = ["TAG"]` and `public_ip = false` in the provided Terraform configuration file. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-tf-deployment (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source writes `network_tags = "TAG"`, but `variables.tf` of the official module (https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana_ha/sap_hana_ha_module.zip, checked 2026-12-24) declares `network_tags` as `list(string)`.
- Source inconsistency: the scale-up guide (https://docs.cloud.google.com/sap/docs/sap-hana-ha-tf-deployment) lists `GlobalOnly` as the accepted `vmDnsSetting` value together with `ZonalPreferred`, while this guide writes `GlobalDefault`; each page keeps its own value.
- The guide is intended for advanced SAP HANA users familiar with Linux high-availability configurations for SAP HANA.
- For a scale-out system with standby hosts for SAP HANA automatic host failover, the source points to https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-tf-deployment-guide and https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-with-standby-nodes-manual-config-sles; for a system without a Linux HA cluster or standby hosts, to https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide-tf.
- Compliance and Assured Workloads: https://docs.cloud.google.com/sap/docs/compliance-and-sovereign-controls (covered in the gcp-sap overview category). The source also shows the Console steps for network, NAT and firewall rules; they are omitted. Creating VPC networks, Cloud NAT and firewall rules belongs to the gcp-networking skill.

## Related

- [hana-scaleout-ha-tf-deploy.md](./hana-scaleout-ha-tf-deploy.md)
- [hana-scaleout-ha-tf-verify.md](./hana-scaleout-ha-tf-verify.md)
- [hana-scaleout-ha-tf-failover-post.md](./hana-scaleout-ha-tf-failover-post.md)
- [hana-scaleup-ha-tf-overview.md](./hana-scaleup-ha-tf-overview.md)
