---
source: https://docs.cloud.google.com/sap/docs/netweaver-planning-guide
---

# SAP NetWeaver on Google Cloud planning guide: architecture, machines, images and deployment

Overview of how SAP NetWeaver works on Google Cloud, for planning a migration of an existing SAP NetWeaver system or a new system. Google Cloud is certified for running SAP NetWeaver application servers ABAP and Java, and SAP products based on these application server stacks. The guide does not cover the specifics of deploying the SAP NetWeaver system; for deployment planning it points to the [SAP NetWeaver Master Guide](https://help.sap.com/doc/18cb1a50b9924bc3b94c2988cc8c51d9/7.5/en-US/mg_nw_75.pdf).

## Signature / Usage

### Google Cloud basics

- When running SAP products on Google Cloud, you mainly use the IaaS-based services offered through Compute Engine and Cloud Storage, plus some platform-wide features such as tools.
- Three ways to interact with the platform: the Google Cloud console (web UI), the `gcloud` command-line tool (a superset of the console functionality), and client libraries (useful when building your own tools).
- If you use the gcloud CLI, make sure you use the latest version.
- Use the pricing calculator to estimate costs (Compute Engine, Cloud Storage and Google Cloud Observability pricing). Resources are subject to quotas; if you plan to use high-CPU or high-memory machines, you might need to request additional quota.
- If the SAP workload must comply with data residency, access control, support personnel, or regulatory requirements, you must plan for using Assured Workloads. See [Compliance and sovereign controls for SAP on Google Cloud](https://docs.cloud.google.com/sap/docs/compliance-and-sovereign-controls).

### Overview of SAP NetWeaver on Google Cloud

Running SAP NetWeaver on Google Cloud is similar to running it in your own data center (compute, storage, networking, backups and disaster recovery for the database still need planning). Differences: infrastructure is consumed through services (Compute Engine instances and persistent disks, Virtual Private Cloud networks and firewalls, Cloud Storage buckets), the services have their own features and limitations, and SAP NetWeaver and the Google Cloud services work together in particular ways.

- The system uses Compute Engine instances and persistent disks that host the software, including the main database system.
- The SAP NetWeaver system consists of its usual application components plus a Host Agent component.
- The SAP Host Agent/SAPOSCOL component collects monitoring metadata from Google Cloud's Agent for SAP, which aggregates metrics from Cloud Monitoring.
- All communication between Google Cloud components and external components passes through a networking layer (firewalls, routes, internet gateways, VPN, and so on).

### Two-tier and three-tier architecture

- Two-tier: all components run on a single Compute Engine instance with 5 attached Persistent Disk volumes (see the table below). The database server is likely to require higher performance persistent disks than SAP NetWeaver; the data volumes you need depend on the database server.
- Three-tier: the system distributes work across multiple NetWeaver Application Servers (AS) on multiple VMs. All AS nodes share the same database on a separate VM, and mount a shared file system that hosts the SAP NetWeaver profiles. The shared file system is on a persistent disk attached to VM 1, along with the SAP central services.
- For an SAP HANA deployment: the "Data volume" disk contains the data files, the "Logs" disk contains the HANA log files, the HANA binaries and shared files can be on the disk labeled "NetWeaver", and you need an additional volume for database backups.
- SAP HANA: see the SAP HANA planning guide sections "Deployment architecture" and "Persistent disk storage for SAP HANA". SAP ASE: SAP ASE Planning Guide "Deployment architecture". SAP MaxDB: SAP MaxDB Planning Guide "Deployment architecture". IBM Db2: IBM Db2 for SAP Planning Guide "Deployment architecture" (more disk drives than the two-tier figure). Microsoft SQL Server: Windows on Compute Engine.
- Up to a limit, the performance of an SSD or balanced persistent disk improves as the size of the disk and the number of vCPUs increases. If you use one of these types, create a larger PD volume and logically partition it in the guest OS (for SAP HANA you can map `/hana/data`, `/hana/log` and `/hana/shared` to a single persistent disk). Striping over multiple persistent disk volumes does not provide a significant performance benefit for SAP on Google Cloud.

### Machine types and images

- All machine types can run operating systems, host SAP central services, host SAP AS and host database servers. Google Cloud provides bare-metal machines through Bare Metal Solution.
- For the machine types SAP has certified for SAP NetWeaver, go to [Certified solutions and machine types](https://docs.cloud.google.com/sap/docs/sap-certifications#certified-solutions-and-machine-types) and in the **Certified SAP solution** menu select **SAP NetWeaver**. Confirm the machine type is available in your region and zones.
- For machine types and SAPS: [SAP Note 2456432 - SAP Applications on Google Cloud: Supported Products and Google Cloud machine types](https://launchpad.support.sap.com/#/notes/2456432).
- Image options for VMs: the Terraform configuration file provided by Google Cloud, a public image (must contain components supported for SAP NetWeaver), or your own custom image (including by importing an existing boot disk). For supported OS versions, see [OS support for SAP NetWeaver on Google Cloud](https://docs.cloud.google.com/sap/docs/netweaver-os-support). For Bare Metal Solution, the machine becomes available with the operating system you specified already installed.
- Plan for the management of custom images (see Image Management Best Practices in the Compute Engine documentation).

### Regions and zones

Ensure that your SAP Application Server and your database are in the same region. Global resources (pre-configured disk images, snapshots) are accessible across regions and zones; regional resources (regional static external IP addresses) only within the same region; zonal resources (instances, disks) only within the same zone. Consider the location of users and internal resources, and the CPU platforms available in the region and zone: Intel's Broadwell, Haswell, Skylake, and Ice Lake processors are supported for SAP NetWeaver on Google Cloud (see SAP Note 2456432 above).

### Deploying VMs and automation

Deploy VMs with the Google Cloud console, the Google Cloud CLI, Terraform, or the REST API. For detailed instructions see the overview of Linux deployment and the overview of Windows deployment for SAP NetWeaver (official URLs in Notes).

Google Cloud provides Terraform configuration files to automate deployment of infrastructure for SAP NetWeaver with Linux. They instantiate an instance of the machine type of your choice, your choice of RHEL or SLES, Persistent Disk or Hyperdisk volumes, and the XFS file system. The following configuration deploys an `n1-standard-16` VM that is running a SLES 15 SP3 operating system, with all directories required to run SAP NetWeaver.

Snippet taken from https://docs.cloud.google.com/sap/docs/netweaver-deployment-linux-tf

```hcl
  # ...
  module "sap_nw" {
  source = "https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_nw/sap_nw_module.zip"
  #
  # By default, this source file uses the latest release of the terraform module
  # for SAP on Google Cloud.  To fix your deployments to a specific release
  # of the module, comment out the source property above and uncomment the source property below.
  #
  # source = "https://storage.googleapis.com/cloudsapdeploy/terraform/YYYYMMDDHHMM/terraform/sap_nw/sap_nw_module.zip"
  #
  # ...
  #
  project_id = "example-project-123456"
  zone = "us-central1-f"
  machine_type = "n1-standard-16"
  subnetwork = "example-sub-network-sap"
  linux_image = "sles-15-sp3-sap"
  linux_image_project = "suse-sap-cloud"

  instance_name = "ex-vm-nw-lin"
  # ...
  usr_sap_size = 15
  sap_mnt_size = 15
  swap_size = 24
  # ...
  }
```

The Terraform configuration files do not support Compute Engine custom machine types. If you need one, deploy an instance based on a small predefined machine type first and, after deployment, customize the instance (see Modify compute instance configurations for SAP systems).

### Accessing VMs

The creator of a VM has full root privileges. On Linux the creator has SSH capability and can grant it to others from the console; on Windows the creator generates a username and password in the console and anyone with them can connect over RDP. In general, Compute Engine manages SSH keys for you; if you manage your own, understand the associated risks.

## Options / Props

### Persistent Disk volumes of the two-tier architecture

| Disk | Contents |
| --- | --- |
| Root disk | Operating system for the compute instance |
| Swap disk | Operating system's paging file |
| SAP NetWeaver | NetWeaver installation and the profile files |
| Data volume | Database files |
| Logs volume | Database-system logs used for maintaining data consistency, backup, and recovery operations |

### Limits and conditions stated in the guide

| Item | Value |
| --- | --- |
| Persistent disk storage per VM | For most machine types, up to 257 TB (up to 128 persistent disks, but fewer disks reduce management overhead) |
| Custom machine type | SAP cannot guarantee that a configured custom VM instance is suitable to run Business Suite workloads without first reviewing the configuration (SAP Note 2456432) |
| Bare Metal Solution servers certified for SAP | Available only in Bare Metal Solution region extensions, which are not available for every Google Cloud region |
| Egress rate | Increasing the number of vCPUs increases the network bandwidth for outgoing communications up to a limit that differs by machine type |
| Terraform resources for NetWeaver | One instance of the chosen machine type; RHEL or SLES; Persistent Disk or Hyperdisk volumes; XFS file system |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/netweaver-planning-guide (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/netweaver-deployment-linux-tf (retrieved 2026-11-30; the Terraform snippet above, CC BY 4.0, code samples Apache 2.0)
- The example image `sles-15-sp3-sap` is the source's own example; check the OS support table (netweaver-os-support.md) and use a supported image for your deployment.
- The source has no code block of its own on this part of the guide; the snippet is borrowed from the Terraform deployment guide of the same product.
- Deployment guide pages the source links but this skill does not collect: overview of Linux deployment https://docs.cloud.google.com/sap/docs/netweaver-deployment-guide-linux and overview of Windows deployment https://docs.cloud.google.com/sap/docs/netweaver-deployment-guide-windows. Deployment Manager is covered by the gcp-iac skill; the Terraform-based guide the source links is https://docs.cloud.google.com/sap/docs/netweaver-deployment-linux-tf.
- Compute Engine machine types, images, snapshots and Bare Metal Solution product documentation are covered by the gcp-compute skill; Workload Manager is covered by gcp-devops.
- The guide's Compliance and sovereign controls and SAP on Google Cloud versions content is in the sap-overview category of this skill.
- The source also shows the Google Cloud console and Windows RDP steps; they are omitted here.

## Related

- [netweaver-planning-databases-storage.md](./netweaver-planning-databases-storage.md)
- [netweaver-planning-network-security.md](./netweaver-planning-network-security.md)
- [netweaver-planning-operations-licensing.md](./netweaver-planning-operations-licensing.md)
- [netweaver-os-support.md](./netweaver-os-support.md)
- [netweaver-ha-planning-guide.md](./netweaver-ha-planning-guide.md)
- [netweaver-dr-planning.md](./netweaver-dr-planning.md)
