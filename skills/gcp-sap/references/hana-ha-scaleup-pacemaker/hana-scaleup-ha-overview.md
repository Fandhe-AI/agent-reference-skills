---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles
---

# SAP HANA scale-up HA cluster on SLES / RHEL: overview and prerequisites

Guide for deploying and configuring a performance-optimized SUSE Linux Enterprise Server (SLES) or Red Hat Enterprise Linux (RHEL) high-availability (HA) cluster for an SAP HANA scale-up system on Google Cloud. Google Cloud's Terraform configuration deploys the Google Cloud resources so that the system satisfies SAP supportability requirements and conforms to best practices; the rest is manual. The guide is intended for advanced SAP HANA users who are familiar with Linux HA configurations for SAP HANA. It does not cover deploying SAP NetWeaver.

## Signature / Usage

### Network setup used by the prerequisites (gcloud)

Create your own custom-mode VPC network (do not use a `default` network) and a subnetwork:

```bash
gcloud compute networks create NETWORK_NAME --subnet-mode custom
```

```bash
gcloud compute networks subnets create SUBNETWORK_NAME \
    --network NETWORK_NAME --region REGION --range RANGE
```

Replace `SUBNETWORK_NAME`, `NETWORK_NAME`, `REGION` and `RANGE` (CIDR, such as `10.1.0.0/24`). Non-overlapping CIDR ranges are required when you add more than one subnetwork; each subnetwork maps to a single region.

### Firewall rule

Adapted (not in the official docs): the official block lacks the `\` after `firewall-name`, so `--direction=INGRESS` would run as a separate command; the continuation was added.

```console
$ gcloud compute firewall-rules create firewall-name \
--direction=INGRESS --priority=1000 \
--network=network-name --action=ALLOW --rules=protocol:port \
--source-ranges ip-range --target-tags=network-tags
```

Cloud NAT: specify at least 160 as the minimum number of ports per compute instance (field **Minimum ports per VM** under **Advanced configurations**).

## Options / Props

### Resources the guide deploys

| Resource | Details |
| --- | --- |
| SAP HANA sites | Primary and secondary site, each an SAP HANA instance on a Compute Engine instance, in different zones of the same region |
| Storage | SAP-certified SSD-based Persistent Disk or Hyperdisk volumes for data and log |
| Replication | Synchronous replication between the sites |
| Cluster | Pacemaker-managed HA cluster with the vendor HA setup and a fencing mechanism (`fence_gce`, or SBD-based fencing) |
| SLES agent package | SLES for SAP 15 SP6 or later: SUSE `SAPHanaSR-angi`; earlier SLES: SUSE `SAPHanaSR` |
| Virtual IP (VIP) | Layer 4 TCP internal passthrough Network Load Balancer, a reservation of the VIP address, two Compute Engine instance groups, one Compute Engine health check |

### Prerequisites

| Requirement | Detail |
| --- | --- |
| Reading | SAP HANA planning guide and SAP HANA high-availability planning guide |
| Project | Google Cloud account and project for the deployment; Assured Workloads folder if data residency, access control, support personnel or regulatory requirements apply |
| OS Login | If enabled in project metadata, disable temporarily until the deployment is complete (the procedure configures SSH keys in instance metadata, which OS Login disables); enable it again afterwards |
| VPC internal DNS | `vmDnsSetting` project metadata must be `GlobalOnly` or `ZonalPreferred` to resolve node names across zones (default is `ZonalOnly`) |
| Exposure | Use a NAT gateway, firewall rules that block external access you do not need, a network tag per VM, and VMs without an external IP |

### Order of procedures

| Step | SLES | RHEL |
| --- | --- | --- |
| After system replication | HA packages, HA/DR provider hooks, load balancer, Pacemaker (cluster, fencing, resources) | load balancer, HA packages, Pacemaker (cluster, fencing), HA/DR provider hooks, cluster defaults and resources, listeners and health check |
| SBD-based fencing only | Create the SBD LUN and iSCSI targets (hana-scaleup-ha-sbd.md) before initializing the cluster | Create the SBD LUN and iSCSI targets (hana-scaleup-ha-sbd.md) before creating the cluster (`pcs cluster setup`) |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles (SLES) and https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-rhel (RHEL), retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0.
- Merged page: the SLES and RHEL guides share this text. OS-specific commands are in the sibling pages under `### SLES` / `### RHEL`.
- Compliance and data residency: see Compliance and sovereign controls for SAP on Google Cloud, https://docs.cloud.google.com/sap/docs/compliance-and-sovereign-controls. SAP HANA sizing and the HA planning guide: https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide and https://docs.cloud.google.com/sap/docs/sap-hana-ha-planning-guide.
- The guide also shows the Google Cloud console forms of the network and firewall steps; they are omitted here.
- VPC, Cloud NAT and firewall rules themselves are covered by `gcp-networking`; Compute Engine commands by `gcp-compute`.
- The firewall command shown in the source has the missing `\` corrected above (Adapted); the source text is `gcloud compute firewall-rules create firewall-name` followed by a line starting `--direction=INGRESS`.
- Source inconsistency: the SAP HANA scale-up HA Terraform guide (https://docs.cloud.google.com/sap/docs/sap-hana-ha-tf-deployment) and this page write `GlobalOnly` as an accepted `vmDnsSetting` value, while the scale-out HA Terraform guide (https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-tf-deployment) writes `GlobalDefault` or `ZonalPreferred`. Check the Compute Engine internal DNS documentation (gcp-compute skill) for the accepted values before you set it.

## Related

- [hana-scaleup-ha-terraform-deployment.md](./hana-scaleup-ha-terraform-deployment.md)
- [hana-scaleup-ha-hana-setup.md](./hana-scaleup-ha-hana-setup.md)
- [hana-scaleup-ha-support-operations.md](./hana-scaleup-ha-support-operations.md)
