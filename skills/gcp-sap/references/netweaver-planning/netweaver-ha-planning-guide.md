---
source: https://docs.cloud.google.com/sap/docs/netweaver-ha-planning-guide
---

# High-availability planning guide for SAP NetWeaver on Google Cloud

Options, recommendations and general concepts to know before you deploy a high-availability (HA) SAP NetWeaver system on Google Cloud: cluster architecture (ENSA2 and ENSA1), HA clustering software, zones and regions, shared storage, networking and virtual IP (VIP) implementations.

The guide focuses solely on HA for SAP NetWeaver and does not cover HA for database systems (for SAP HANA see the SAP HANA high availability planning guide). It assumes you understand the general concepts of an SAP NetWeaver HA system (for example, the SAP best practices document Building High Availability for SAP NetWeaver and SAP HANA on Linux).

## Signature / Usage

### Deployment architecture

A basic Linux HA cluster uses Pacemaker cluster software with two hosts, a primary and a secondary, each in a different zone within the same region. The cluster uses SAP Standalone Enqueue Server 2 (ENSA2): the active Central Services instance is on the primary host and the active Enqueue Replication Server 2 (ERS) instance is on the secondary host. Central Services and ERS each have their own VIP. "Central Services" means ABAP SAP Central Services or, for a Java stack, SAP Central Services. See [SAP Note 2711036 - Usage of the Standalone Enqueue Server 2 in an HA Environment](https://launchpad.support.sap.com/#/notes/2711036).

ENSA1 architecture: the active Central Services instance (with the lock management / Enqueue service) and the inactive ERS instance are on the primary host; the active ERS instance and the inactive Central Services instance are on the secondary host, each pair with its own VIP. On failure, the HA clustering software has to relocate the Standalone Enqueue Server to the node where the ERS is running to retain the lock information. Consider updating to Standalone Enqueue Server 2 if your software version supports it ([SAP Note 2630416 - Support for Standalone Enqueue Server 2](https://launchpad.support.sap.com/#/notes/2630416)).

### HA clustering software

- You can use RHEL for SAP Solutions, SLES for SAP Applications, or Windows Server Failover Clustering.
- Recent versions of both RHEL and SLES include integrated HA support enabled for Google Cloud. To check whether your Linux version includes it, look for "GC-HA" in the quick reference table of Operating system support for SAP NetWeaver on Google Cloud.
- Oracle Database based installations: a Compute Engine instance that runs Oracle Database or any other closely-coupled auxiliary system must use a supported operating system. As an exception, an instance that runs only the SAP Central Services instance (ASCS or ERS) can use any SAP-certified OS as long as it doesn't host the Oracle Database or have any Oracle software installed.
- Windows Server: use WSFC. Incoming traffic to the active node is routed by Cloud Load Balancing (health checks determine the active node), which does not require an alias IP or static route VIP implementation.

### Zones, regions and Compute Engine VMs

Deploy the nodes of your HA cluster across two or more zones within the same region, so nodes are on different physical machines, protected against a zonal failure, and close enough geographically to meet SAP latency requirements for HA systems.

Compute Engine live migration and automatic restart are on by default for standard instances; the guide recommends not changing either setting. Live migration events usually occur without impacting the HA cluster, but test the HA cluster by simulating a live migration of the active host after the cluster is set up, especially if the cluster monitor has a low failover threshold. A migrated instance keeps its instance ID, private IP address, metadata and storage.

### Shared storage options

The SAP NetWeaver global file system is a single point of failure that must be available to all SAP NetWeaver instances. Use highly available shared storage (Filestore, Google Cloud NetApp Volumes, NetApp Cloud Volumes ONTAP) or, for Linux systems, replicated zonal persistent disks using a Distributed Replicated Block Device (DRBD). The Regional (formerly Enterprise) tier of Filestore can be used for multi-zone HA deployments and the Basic tier for single-zone deployments. Compute Engine regional persistent disks are not supported for SAP NetWeaver HA systems.

When using Google Cloud NetApp Volumes, account for potential I/O pauses during NetApp Volumes maintenance events: if Pacemaker timeouts are not adjusted, I/O pauses can trigger cluster failovers. When deploying a cluster, increase the interval and timeout monitor settings for the `Filesystem` and `SAPInstance` resources (see the "Create the file system resources" sections of the RHEL and SLES guides). The manual RHEL and SLES guides the source cites are not collected; of the collected Terraform-based guides, only the SLES one carries this monitor timeout advice for NetApp Volumes, and the RHEL Terraform guide gives no equivalent (see Notes).

### Networking options

In addition to creating a network, complete these HA-specific tasks: choose your VIP implementation for Linux systems (Windows systems use an internal load balancer, which doesn't require the same VIP solutions), define the communication path between the SAP Central Services instance and the ERS instance, and define firewall rules to support those paths.

### Virtual IP implementation on Google Cloud

A VIP (floating IP) moves the workload from one cluster node to another without the IP address changing. On Google Cloud, gratuitous ARP requests cannot be used to announce the change. Implementation methods:

- Internal passthrough Network Load Balancer failover support (recommended).
- Google Cloud static routes.
- Deprecated: Google Cloud alias IP addresses.

For the load balancer health check, specify a target host port in the private range 49152-65535 to avoid clashing with other services, and configure the target port on the host VM with a secondary helper service such as the socat utility or HAProxy. By default, with a load balancer you can't send TCP traffic directly from a secondary node to the primary node through the VIP: traffic sent to the VIP from a back-end cluster node is returned by the load balancer's back-end service to the sending node and the health check is ignored.

Static route VIPs require a VIP outside the IP ranges of your existing VPC subnets and not conflicting with external IP addresses in your extended network, and can introduce complexity with shared VPC configurations; consult your network administrator.

Alias IP VIP implementations are deprecated for multi-zone HA deployments. Alias IP addresses must not be used for VIPs in multi-zone HA clusters, but have other use cases such as logical host names and IP assignments for flexible SAP deployments managed by SAP Landscape Management. Existing multi-zone clusters with an alias IP VIP can migrate to an internal passthrough Network Load Balancer without changing the VIP address.

### Configuring HA clusters

Google Cloud provides a Terraform configuration file to automate deployment of SAP NetWeaver HA systems, or you can deploy and configure manually. The automated method deploys a performance-optimized HA Linux cluster with automatic failover, automatic restart, a reservation of the VIP you specify, failover support from internal TCP/UDP load balancing, a firewall rule for Compute Engine health checks, the Pacemaker cluster resource manager, the `fence_gce` fencing agent, and a VM with the required Persistent Disk or Hyperdisk volumes for each SAP NetWeaver instance.

The Terraform guide's completed configuration file for the cluster (comments omitted for clarity):

Snippet taken from https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles-tf

```hcl
   # ...
     module "sap_nw_ha" {
     source = "https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_nw_ha/sap_nw_ha_module.zip"
   #
   # By default, this source file uses the latest release of the terraform module
   # for SAP on Google Cloud.  To fix your deployments to a specific release
   # of the module, comment out the source argument above and uncomment the source argument below.
   #
   # source = "https://storage.googleapis.com/cloudsapdeploy/terraform/202201240926/terraform/sap_nw_ha/sap_nw_ha_module.zip"
   #
   # ...
   #
   project_id = "example-project-123456"
   machine_type = "n2-highmem-32"
   network = "example-network"
   subnetwork = "example-subnet-us-central1"
   linux_image = "sles-15-sp3-sap"
   linux_image_project = "suse-sap-cloud"

   sap_primary_instance = "example-nw1"
   sap_primary_zone = "us-central1-a"

   sap_secondary_instance = "example-nw2"
   sap_secondary_zone = "us-central1-c"

   nfs_path = "10.223.55.130:/pr1_nw"

   sap_sid = "PR1"
   # ...
}
```

## Options / Props

### VIP implementations

| Method | Status | Conditions from the guide |
| --- | --- | --- |
| Internal passthrough Network Load Balancer failover support | Recommended | 99.99% availability SLA; supports multi-zone HA clusters with predictable cross-zone failover times; failover usually triggered within seconds; uses IP ranges from your own VPC network; easy to reroute to a secondary system for planned maintenance |
| Static routes | Supported | VIP outside the IP ranges of existing VPC subnets; complexity with shared VPC |
| Alias IP | Deprecated for multi-zone HA | "Alias IP VIP implementations are deprecated for multi-zone HA deployments because, if a zone fails, the reallocation of the alias IP to a node in a different zone can be delayed or time out." |

### Shared storage

| Option | Use |
| --- | --- |
| Filestore Regional tier (formerly Enterprise) | Multi-zone HA deployments |
| Filestore Basic tier | Single-zone deployments |
| Google Cloud NetApp Volumes, NetApp Cloud Volumes ONTAP | Highly available shared storage (adjust Pacemaker `Filesystem` / `SAPInstance` monitor interval and timeout for NetApp Volumes maintenance events) |
| DRBD over zonal persistent disks | Linux systems |
| Compute Engine regional persistent disks | Not supported for SAP NetWeaver HA systems |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/netweaver-ha-planning-guide (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles-tf (retrieved 2026-11-30; the Terraform snippet, CC BY 4.0, code samples Apache 2.0)
- The source page has no code block; the Terraform snippet is borrowed from the SLES Terraform HA guide of the same product. That guide uses `sles-15-sp3-sap` as its example image; use an image from the OS support table.
- Deprecated: "Alias IP VIP implementations are deprecated for multi-zone HA deployments because, if a zone fails, the reallocation of the alias IP to a node in a different zone can be delayed or time out." (source: https://docs.cloud.google.com/sap/docs/netweaver-ha-planning-guide, retrieved 2026-11-30)
- Source inconsistency: the source advises increasing the `Filesystem` and `SAPInstance` monitor interval and timeout for NetApp Volumes on both SLES and RHEL clusters. Among the collected guides, only the SLES Terraform guide (https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles-tf) states this advice (see netweaver-ha-pacemaker, `netweaver-ha-config-tf-cluster-resources.md`, marked SLES only); the RHEL Terraform guide (https://docs.cloud.google.com/sap/docs/netweaver-ha-config-rhel-tf) does not mention NetApp Volumes. The RHEL advice is in the manual RHEL guide, which is not collected.
- Guides for moving existing alias IP VIP clusters to an internal passthrough Network Load Balancer are not collected: https://docs.cloud.google.com/sap/docs/sap-netweaver-ha-vip-migration-for-sles and https://docs.cloud.google.com/sap/docs/sap-netweaver-ha-vip-migration-for-rhel.
- The manual HA cluster configuration guides, which the source links, are not collected: https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles and https://docs.cloud.google.com/sap/docs/netweaver-ha-config-rhel. Their steps for the NetWeaver shared file storage are therefore not in this skill. Deployment Manager is covered by the gcp-iac skill; the Terraform-based guides are https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles-tf and https://docs.cloud.google.com/sap/docs/netweaver-ha-config-rhel-tf.
- The source links the HANA VIP deployment guides for load balancer VIPs: https://docs.cloud.google.com/sap/docs/sap-hana-ha-tf-deployment, https://docs.cloud.google.com/sap/docs/sap-hana-ha-config-rhel and https://docs.cloud.google.com/sap/docs/sap-hana-ha-config-sles.
- The source's network step links the Deployment Manager based guide https://docs.cloud.google.com/sap/docs/netweaver-deployment-linux-dm (not collected).
- Cloud Load Balancing is covered by the gcp-load-balancing skill; Filestore and NetApp Volumes by gcp-storage; Compute Engine live migration and availability policies by gcp-compute.
- Commands in the referenced HA guides (`crm` / `pcs`, fencing) run against a production SAP system; test them in a non-production cluster first. This page itself has no such commands.

## Related

- [netweaver-planning-overview.md](./netweaver-planning-overview.md)
- [netweaver-os-support.md](./netweaver-os-support.md)
- [netweaver-dr-planning.md](./netweaver-dr-planning.md)
- [sap-web-dispatcher.md](./sap-web-dispatcher.md)
