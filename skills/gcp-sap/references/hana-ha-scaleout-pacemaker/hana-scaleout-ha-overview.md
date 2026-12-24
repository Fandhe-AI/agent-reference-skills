---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-manual-config-sles
---

# SAP HANA scale-out HA cluster on Google Cloud: overview and prerequisites

Deploy and configure a performance-optimized high-availability (HA) cluster for an SAP HANA scale-out system on Google Cloud, on SUSE Linux Enterprise Server (SLES) or Red Hat Enterprise Linux (RHEL). The cluster uses an internal passthrough Network Load Balancer to reroute traffic after a failure and a Pacemaker cluster to manage the SAP systems and other resources during a failover. The guide also covers SAP HANA system replication, but the SAP documentation is definitive for that. It is for advanced SAP HANA users who are familiar with Linux high-availability configurations for SAP HANA. This is a merged SLES / RHEL page set; the final system comprises:

- A primary and secondary site where each instance has a zonal counterpart.
- Two sites configured for synchronous replication.
- A single compute instance to act as a majority maker (also called tie-breaker node), which keeps the cluster quorum if one zone is lost.
- A Pacemaker high-availability cluster resource manager with a fencing mechanism.
- Hyperdisk or Persistent Disk volumes for the SAP HANA data and log directories, attached to each SAP HANA instance.

## Signature / Usage

### Prerequisites

- You have read the SAP HANA planning guide (https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide) and the SAP HANA high-availability planning guide (https://docs.cloud.google.com/sap/docs/sap-hana-ha-planning-guide).
- A Google Cloud account and a project for the SAP HANA deployment exist (https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide-tf#setting-up-your-google-account).
- If the SAP workload must meet data residency, access control, support personnel or regulatory requirements, create the required Assured Workloads folder (https://docs.cloud.google.com/sap/docs/compliance-and-sovereign-controls).
- The SAP HANA installation media is stored in a Cloud Storage bucket in the deployment project and region (https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide-tf#creating_a_cloud_storage_bucket_for_the_sap_hana_installation_files).
- If OS login is enabled in the project metadata, disable it temporarily until the deployment is complete: this procedure configures SSH keys in instance metadata, and when OS login is enabled, metadata-based SSH key configurations are disabled and the deployment fails. Enable OS login again afterwards.
- If you use VPC internal DNS, the `vmDnsSetting` project metadata variable must be `GlobalOnly` or `ZonalPreferred` to resolve node names across zones. The default is `ZonalOnly`.
- An NFS solution, such as managed Filestore, shares the SAP HANA `/hana/shared` and `/hanabackup` volumes among the hosts of the scale-out system. The primary and secondary sites must have their own dedicated NFS paths to avoid overwriting data; to use a single Filestore instance, configure distinct sub-directories as the mount path.

To avoid unintentionally exposing VMs to the internet: use a NAT gateway; create firewall rules that block all external access you don't require; specify a network tag for each VM (Terraform: `network_tags = ["TAG"]`); create the VMs without an external IP (Terraform: `public_ip = false`).

### Network, NAT gateway and firewall rules

- Create a new custom mode VPC network and a subnetwork (region and IP range). Do not use the `default` VPC network, so that only firewall rules you create are in effect.
- During deployment, instances need internet access to download Google Cloud's Agent for SAP; with SAP-certified Linux images they also need it to register the license and reach OS vendor repositories. A NAT gateway plus VM network tags provides this without external IPs.
- Cloud NAT (or a separate NAT gateway instance) lets VMs without public IPs reach the internet. When you configure Cloud NAT, specify at least 160 as the minimum number of ports per compute instance (**Minimum ports per VM** under **Advanced configurations**); OS updates run concurrent processes that can exceed the default and cause activation or download errors.
- By default an implied firewall rule blocks incoming connections from outside the VPC network. Create rules to allow the default SAP ports listed in TCP/IP of All SAP Products (https://help.sap.com/viewer/575a9f0e56f34c6e8138439eefc32b16/2.0/en-US/616a3c0b1cc748238de9c0341b15c63c.html) and connections from your computer or corporate network to the instances.

### Optional: list of instances for script automation

To automate repetitive steps with bash scripts, create a file `nodes.txt` with one line per deployed VM: zone name, whitespace, VM instance name. The sample file used throughout the guide:

```text
# cat nodes.txt
  us-west1-a hana-ha-vm-1
  us-west1-a hana-ha-vm-1w1
  us-west1-a hana-ha-vm-1w2
  us-west1-b hana-majoritymaker
  us-west1-c hana-ha-vm-2
  us-west1-c hana-ha-vm-2w1
  us-west1-c hana-ha-vm-2w2
 
```

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-manual-config-sles (SLES) and https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-config-rhel (RHEL), retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0.
- Corrected from the official docs: the source writes `network_tags = "TAG"`, but `variables.tf` of the official module (https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana/sap_hana_module.zip, checked 2026-12-24) declares `network_tags` as `list(string)`.
- Merged SLES / RHEL page set. SLES guide: "performance-optimized" SLES HA cluster; RHEL guide: "manually configure" RHEL HA cluster with an internal passthrough Network Load Balancer managing the virtual IP (VIP). The two guides share the text of this page.
- Source inconsistency: the guide says "Two sites configured for synchronous replication" but later says "The SAP HANA systems use asynchronous system replication" (Terraform deployment step) while `hdbnsutil -sr_register` uses `--replicationMode=syncmem`.
- For a scale-out system with standby hosts for SAP HANA automatic host failover, the source points to https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-tf-deployment-guide. For SAP HANA without a Linux HA cluster or standby node host: https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide-tf (scale-up) and https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-deployment-tf (multi-host scale-out).
- The guide uses SAP HANA Studio (or SAP HANA Cockpit) to test system replication; installation: https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide#install_hana_studio and https://help.sap.com/viewer/a2a49126a5c546a9864aae22c05c3d0e/2.0.02/en-US.
- The source also shows the Console / Terraform links for creating the network, NAT gateway and firewall rules (https://docs.cloud.google.com/vpc/docs/using-vpc, https://docs.cloud.google.com/nat/docs/set-up-network-address-translation, https://docs.cloud.google.com/vpc/docs/using-firewalls); those steps are not repeated here.
- The commands in this page set run as root against a production SAP system in the later pages; test them in a non-production cluster first.
- Boundary: VPC networks, Cloud NAT and firewall rules are covered by `gcp-networking`; Filestore by `gcp-storage`; Compute Engine machine types by `gcp-compute`; Assured Workloads by `gcp-security-compliance`.
- Source inconsistency: the SAP HANA scale-up HA Terraform guide (https://docs.cloud.google.com/sap/docs/sap-hana-ha-tf-deployment) and this page write `GlobalOnly` as an accepted `vmDnsSetting` value, while the scale-out HA Terraform guide (https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-tf-deployment) writes `GlobalDefault` or `ZonalPreferred`. Check the Compute Engine internal DNS documentation (gcp-compute skill) for the accepted values before you set it.

## Related

- [hana-scaleout-ha-terraform-deployment.md](./hana-scaleout-ha-terraform-deployment.md)
- [hana-scaleout-ha-verify-agent.md](./hana-scaleout-ha-verify-agent.md)
- [hana-scaleout-ha-host-preparation.md](./hana-scaleout-ha-host-preparation.md)
- [hana-scaleout-ha-system-replication-hooks.md](./hana-scaleout-ha-system-replication-hooks.md)
- [hana-scaleout-ha-load-balancer.md](./hana-scaleout-ha-load-balancer.md)
- [hana-scaleout-ha-pacemaker-cluster.md](./hana-scaleout-ha-pacemaker-cluster.md)
- [hana-scaleout-ha-resources-sles.md](./hana-scaleout-ha-resources-sles.md)
- [hana-scaleout-ha-resources-rhel.md](./hana-scaleout-ha-resources-rhel.md)
- [hana-scaleout-ha-failover-test-support.md](./hana-scaleout-ha-failover-test-support.md)
