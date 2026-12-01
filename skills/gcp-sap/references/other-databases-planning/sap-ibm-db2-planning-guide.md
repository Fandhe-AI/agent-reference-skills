---
source: https://docs.cloud.google.com/sap/docs/sap-ibm-db2-planning-guide
---

# Plan an IBM Db2 system for SAP applications

Planning information for an IBM Db2 Advanced Enterprise Server Edition (AESE) system that supports SAP applications on Google Cloud: deployment architecture, resource requirements, supported Db2 versions, features and operating systems, deployment considerations, Terraform automation, high-availability clusters (Pacemaker HADR for versions later than 11.5, TSAMP legacy solution), licenses and support.

## Signature / Usage

Terraform automation downloads Google Cloud's `sap_db2.tf` configuration file, which provisions a Compute Engine instance based on the machine type of your choice, your choice of RHEL or SLES, Compute Engine persistent disks and Google Cloud's Agent for SAP.

Snippet taken from https://docs.cloud.google.com/sap/docs/sap-ibm-db2-deployment-guide-tf

```bash
wget https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_db2/terraform/sap_db2.tf
```

### Deployment architecture

An IBM Db2 installation with a single-partition database comprises one Compute Engine VM running Db2 and one or more persistent disk drives for the root disk and the volumes below. Optionally add a NAT gateway (and bastion host), a backup volume for warm backups and a storage volume for log archives.

| Volume | Path |
| --- | --- |
| Database id volume | `/db2/<DBSID>/` |
| Instance volume (home directory of user `db2<dbsid>`, the Db2 instance data for `<DBSID>` and the Db2 software) | `/db2/db2<dbsid>` |
| Log volume (at least the online database log files) | `/db2/<DBSID>/log_dir` |
| Dump/diagnostic volume (diagnostic log files, dump files, further service engineer information) | `/db2/<DBSID>/db2dump` |
| Data volume (tablespaces with container-type database managed space (DMS) FILE or Db2 automatic storage) | `/db2/<DBSID>/sapdata<n>` or `/db2/<DBSID>/sapdata/sapdata<n>` |
| Temporary tablespace volume | `/db2/<DBSID>/saptmp<n>` or `/db2/<DBSID>/saptmp/saptmp<n>` |

### Compute and storage configuration

IBM Db2 is certified to run on all Compute Engine machine types, including custom types; in most cases use a machine type with two or more virtual CPUs (minimum two vCPUs). If Db2 runs on the same instance as SAP NetWeaver or ASCS, use a machine type certified by SAP for SAP NetWeaver. The VM should have at least 4 GB of RAM per vCPU, of which approximately 80% should be allocated to IBM Db2 and the rest to the OS. Create, attach, format and mount additional disks for the database, logs and stored procedures. Persistent disk types: `pd-standard`, `pd-ssd`, `pd-balanced`, `pd-extreme`; performance of SSD and balanced disks scales with size. Do not use local SSD with an IBM Db2 system (instances with local SSDs cannot be stopped and then restarted).

### High-availability IBM Db2 clusters

#### Versions later than 11.5 (recommended)

For IBM Db2 **11.5.8 or later**, configure a two-host HADR Pacemaker cluster with the clustering solution provided by IBM for Db2. Components: SAP NetWeaver installed as a distributed system; an IBM Db2 integrated Pacemaker software stack; an IBM Db2 HADR pair; a Pacemaker-managed HA cluster; and a virtual IP (VIP) implementation with Network Load Balancer (see the IBM documents "Installing the Pacemaker cluster software stack", "Creating an HADR Db2 instance on a Pacemaker-managed Linux cluster" and "Configure VIP for two-node Db2 HADR Pacemaker cluster with Network Load Balancer on Google Cloud"; and the SAP document "Configuring the HADR pair").

Support for this solution: contact Cloud Customer Care for the internal Application Load Balancer or the fencing agent provided by Google Cloud; for any other issue, such as Pacemaker, contact IBM support.

#### Version 11.5 or earlier (legacy solution)

The HA cluster is configured and managed by IBM Tivoli System Automation for Multiplatforms (TSAMP) and uses the IBM Db2 HADR function for replication. Applications connect to the primary server through a floating IP address that TSAMP reassigns to the standby server on failover. HADR supports up to three standby servers; on Google Cloud the host VMs must be in the same region but can be in different zones. Deploy each host VM in a different zone for the highest availability, or in a single zone if necessary. SAP supports Db2 HA clusters on Google Cloud only on RHEL or SLES, and you use the latest TSAMP version supported by your Db2 version and OS. Follow both the SAP document "IBM Db2 high availability solution: IBM Tivoli System Automation for Multiplatforms" and Google Cloud's IBM Db2 for SAP High-Availability Cluster Deployment Guide.

Cluster setup tools: the SAP cluster setup tool `sapdb2cluster.sh` (recommended by SAP; the Google Cloud deployment instructions modify it so that it skips creating the default `IBM.ServiceIP` resource class, because its gratuitous ARP requests are not supported in VPC networks on Google Cloud) or the IBM `db2haicu` utility (configure the HADR relationship first; allows more customization). A helper script from Google Cloud must be downloaded to the host VMs so the cluster can call the Google Cloud API commands that start, stop and monitor the TSAMP floating IP resource.

## Options / Props

### Supported IBM Db2 versions, features and operating systems

| Item | Requirement |
| --- | --- |
| Versions | Only SAP-certified IBM Db2 software fix pack (FP) levels; other levels are not allowed |
| Not supported | Multi-partition Db2 databases; IBM Db2 pureScale feature |
| Operating systems | SLES 12 SP2 or later; RHEL 7.4 or later; Windows Server 2016 or later |
| Same-host deployment | Use a machine type certified for SAP NetWeaver if Db2 runs with NetWeaver or ASCS |
| Zone | The SAP application and the database must be in the same zone |

### Floating IP address implementations for a Db2 HA cluster

| Implementation | Use | Address requirement |
| --- | --- | --- |
| Static route | Recommended for multi-zone clusters (a single-zone failure does not take down Db2) | Outside the IP ranges of the existing VPC subnets where the VMs reside, and no conflict with external IP addresses in your extended network |
| Alias IP | Single-zone clusters, if your network does not support static routes or you need to avoid IP overlay or complex routing; not recommended for multi-zone because reallocation might not be guaranteed in a zonal failure | Reserve an IP address from the subnetwork IP range |

### Network tiebreaker

IBM Db2 HA clusters commonly ping a network gateway as the default network tiebreaker. Network gateways on Google Cloud do not respond to ICMP, so use another highly available pingable IP address, for example the virtual IP address of your SAP Central Services instance or the Google DNS, `8.8.8.8`. If the tiebreaker cannot respond to ICMP during setup, the setup fails.

### Licenses

| Item | Detail |
| --- | --- |
| IBM Db2 | Bring your own license (BYOL); obtain licenses from SAP or IBM |
| OS | Pay-as-you-go (included in the VM hourly cost; premium images for RHEL, SLES and Windows Server charge for OS licenses in addition to standard VM charges) or BYOL (lower VM costs, migrate or purchase your own license) |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-ibm-db2-planning-guide (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the VIP for the recommended HADR solution is described as "a virtual IP (VIP) implementation by using Network Load Balancer" and the IBM document is titled "Configure VIP for two-node Db2 HADR Pacemaker cluster with Network Load Balancer on Google Cloud", while the same source says the solution "utilizes internal Application Load Balancer" and that Cloud Customer Care supports the "internal Application Load Balancer". The source does not reconcile them; check the IBM document for the load balancer type before you deploy.
- Source inconsistency: the HA versions overlap. The recommended solution is headed "versions later than 11.5" but its text says "11.5.8 or later", and the legacy solution is "11.5 or earlier"; the source does not say which solution applies to 11.5.1 through 11.5.7 or how 11.5.8 relates to "later than 11.5".
- The source contains no code of its own; the snippet above is borrowed from the Terraform deployment guide in this category.
- Corrected from the official docs: the temporary tablespace path is written `/db2/ <DBSID>/saptmp/saptmp<n>` (with a space after `/db2/`) in the source; the space is removed to match the other paths on the same list.
- SAP notes: [2456432 - SAP Applications on Google Cloud: Supported Products and Google Cloud machine types](https://launchpad.support.sap.com/#/notes/2456432); [1707361 - Inst. Systems Based on NW 7.1 and Higher: UNIX Db2 for LUW](https://launchpad.support.sap.com/#/notes/1707361); [101809 - DB6: Supported Db2 Versions and Fix Pack Levels](https://launchpad.support.sap.com/#/notes/101809); [3100287 - DB6: Db2 Support for Pacemaker Cluster Software](https://me.sap.com/notes/3100287); [3100330 - DB6: Using Db2 HADR with Pacemaker Cluster Software](https://me.sap.com/notes/3100330); [SAP Note 1555903](https://launchpad.support.sap.com/#/notes/1555903) (IBM Db2 features SAP supports); [1568539](https://launchpad.support.sap.com/#/notes/1568539) (SAP supports Automatic Client Reroute (ACR) if all requirements and limitations of the method are accounted for; SAP recommends floating IP addresses); [960843](https://launchpad.support.sap.com/#/notes/960843) (latest cluster setup tool); [1168456 - DB6: Support Process and End of Support Dates for IBM DB2 LUW](https://launchpad.support.sap.com/#/notes/1168456); [1260217 - DB6: Software Components Contained in DB2 License from SAP](https://launchpad.support.sap.com/#/notes/1260217); [816773 - DB6: Installing the Application-Specific Db2 License from SAP](https://me.sap.com/notes/816773); [SAP Note 2456406 - SAP on Google Cloud Platform: Support Prerequisites](https://launchpad.support.sap.com/#/notes/2456406) (an SAP user account is required).
- The legacy solution's deployment guide is Deployment Manager-based and is not collected here; Deployment Manager is covered by the `gcp-iac` skill. Official URL: https://docs.cloud.google.com/sap/docs/sap-ibm-db2-ha-deployment-guide
- Pricing and quotas: use the pricing calculator; high-CPU or high-memory machines might need additional quota (Allocation quotas); a sustained use discount of up to 30% might apply. If the SAP workload must comply with data residency, access control, support personnel or regulatory requirements, plan for Assured Workloads (see the compliance and sovereign controls guide).
- Networking and security: firewalls block all traffic to VMs unless you create rules (minimum privilege model; always set up a bastion host and allow SSH only from it; add custom subnetworks and firewall rules instead of relying on the default network; allow the ports outlined by SAP). Use SSH-agent forwarding instead of storing the target VM's private key on the bastion host; a single-VM NAT gateway should not be considered highly available (one per network). Use TLS (HTTPS) when sending backups to Cloud Storage; Cloud VPN tunnels are billed at a static monthly rate plus standard egress charges.
- Backup and recovery for Db2 with SAP: SAP documents "Backup and Recovery" and "Enabling Recoverability of the IBM Db2 for Linux, UNIX, and Windows Database"; general disaster recovery: "How to Design a Disaster Recovery Plan" and "Disaster Recovery Cookbook".
- IAM is covered by `gcp-foundation`; machine types, disks and Hyperdisk by `gcp-compute`; VPC, routes, firewall rules, Cloud NAT and Cloud VPN by `gcp-networking`; Cloud Storage backups by `gcp-storage`; disaster recovery planning by `gcp-architecture`.
- Support: Customer Care for Google Cloud infrastructure; SAP support for SAP product issues (infrastructure issues transfer to `BC-OP-LNX-GOOGLE` or `BC-OP-NT-GOOGLE`).
- The source also shows diagrams of multi-zone (static route) and single-zone (alias IP) HA deployments; they are omitted.
- Source inconsistency: the source says instances with local SSDs cannot be stopped and then restarted. The Compute Engine documentation (https://docs.cloud.google.com/compute/docs/disks/local-ssd, retrieved 2026-12-01) states: "When you stop or suspend an instance, Compute Engine discards the data of any Local SSD disks attached to the instance by default. When you resume the instance, all Local SSD disks attached to the instance are blank", and describes an option to preserve Local SSD data when you stop or suspend the instance (Preview). Such VMs can be stopped and restarted, but Local SSD data is lost by default; the recommendation not to use Local SSD stands. Local SSD belongs to the gcp-compute skill.

## Related

- [oracle-planning.md](./oracle-planning.md)
- [ase-maxdb-planning.md](./ase-maxdb-planning.md)
- Deployment guides (category `other-databases-deployment`): https://docs.cloud.google.com/sap/docs/sap-ibm-db2-deployment-guide and https://docs.cloud.google.com/sap/docs/sap-ibm-db2-deployment-guide-tf
