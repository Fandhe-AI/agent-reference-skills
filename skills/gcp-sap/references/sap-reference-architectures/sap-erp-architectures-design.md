---
source: https://docs.cloud.google.com/sap/docs/architectures/sap-s4hana-on-gcp
---

# SAP S/4HANA and SAP Business Suite reference architectures: design

Reference architectures for evaluating Google Cloud as a platform for SAP S/4HANA on SAP HANA, SAP Business Suite on SAP HANA, and SAP Business Suite on SAP ASE or IBM Db2: deployment models, components, availability design, networking, storage, directory layouts, OS and database deployment architectures. One page covers all three guides; differences are labelled per product.

## Signature / Usage

### Deployment models (all three guides)

- Centralized: SAP application and database (SAP ASCS, PAS, WD and the database) on the same Compute Engine instance; recommended for non-production environments such as sandbox and development.
- Distributed: components on different Compute Engine instances; recommended for production or environments needing heavy transaction processing.
- Distributed with high availability: Linux clusters across zones guard against component failures in a region; start with two Compute Engine instances in separate zones for maximum redundancy, each with its own database.
- Load balancing is mandatory in a distributed environment: combine the SAP application layer with Network Load Balancers (see the internal passthrough Network Load Balancer VIP implementations section of the SAP NetWeaver HA planning guide).

### HA specifics by product

- S/4HANA and Suite on HANA: active/passive or active/active (read-enabled) Linux cluster across zones; HANA system replication can combine HA and DR. Cluster features: two host instances each with SAP HANA, synchronous SAP HANA system replication, Pacemaker, a fencing mechanism for the failed node, and automatic restart of the failed instance as the new secondary (Suite on HANA adds automatic re-registration for system replication). In active/passive, promoting the secondary for DR is manual.
- Suite on ASE: HADR SAP ASE. Cluster features: three hosts (two with a database instance, one with Fault Manager), synchronous SAP ASE replication, Pacemaker, a fencing mechanism using Fault Manager, automatic restart of the failed instance as the new secondary with automatic re-registration for SAP ASE replication. The HADR system with a DR node has three servers: primary, standby (warm) and a geographically distant DR node.
- Suite on Db2: HADR IBM Db2, two-host Pacemaker cluster using IBM's clustering solution, synchronous Db2 HADR replication, a fencing mechanism, an "internal Application Load Balancer" to route the VIP to the active node, automatic restart and re-registration for Db2 HADR. HADR lacks failure detection and automation, so Pacemaker triggers takeover and assigns the floating IP to the new primary.
- Application side: the cluster manages ASCS and the Enqueue Replication Server / Enqueue Replicator (ERS).
- S/4HANA versions: S/4HANA 1709 and earlier use ENSA1 and ERS; S/4HANA 1809 or later use ENSA2 and ERS2.
- Suite on HANA versions: SAP NetWeaver 7.51 or earlier use ENSA1 and ERS; 7.52 supports both ENSA1/ERS and ENSA2/ERS2; 7.53 or later use ENSA2 and ERS2. Differences: on ENSA1 the Enqueue Server must restart on the host running the Enqueue Replication Server to transfer lock entries, so HA clusters have at most 2 nodes; ENSA2 starts the Enqueue Server on any host and allows 2 or more nodes; application servers interact differently, but the same compute instance and load balancer reference architecture applies. Update from ENSA1 to ENSA2: [2641322 - Installation of ENSA2 and update from ENSA1 to ENSA2 when using the Red Hat HA solutions for SAP](https://me.sap.com/notes/2641322), [2641019 - Installation of ENSA2 and update from ENSA1 to ENSA2 in SUSE HA environment](https://me.sap.com/notes/2641019/E); see also [2630416 - Support for Standalone Enqueue Server 2](https://me.sap.com/notes/2630416).
- Suite on ASE/Db2: the page announces that the Enqueue Server and ERS "run on a different version" depending on the NetWeaver version but gives no list.

### Components

- Database (SAP HANA, SAP ASE or IBM Db2); Fault Manager (SAP ASE only; own host, monitors primary and standby, starts automatic failover, monitors the Replication Management Agent, replication server, applications, databases and OS).
- ASCS (Message Server and Enqueue Server; own VM in HA or on the PAS VM; Pacemaker-managed in HA), ERS (lock table replica in HA), PAS, AAS (session loss on failure, users sign in to another AAS), SAP NetWeaver gateway (OData), SAP Fiori front-end server, optional WD (Web Dispatcher).

### Design considerations

- Networking: VPCs are global; place HA instances in different zones of one region; subnets can span zones, so the cluster VIP can be in the same range as the HA instances (the floating IP is shielded by an internal Application Load Balancer for ASCS/ERS and database layers). Connect with VPC Network Peering or Shared VPC (host project with service projects); group resources by environment type (production must not share compute with non-production). Scenario 1: a single Shared VPC (simpler, lower isolation); Scenario 2: multiple Shared VPCs (more isolation and security, more complexity); a hybrid is possible, for example one Shared VPC for production and one for all non-production.
- Single points of failure: central services (Message and Enqueue Server), application server, database, Web Dispatcher (if used as frontend), shared storage such as NFS.
- Availability and continuity data points to specify: SLO, SLI, SLA, RTO, RPO; HA (redundancy) and DR (recovery on different hardware or location) are compatible but cover different situations.
- Machine types: S/4HANA and Suite on HANA: see supported machine types for SAP HANA and SAP NetWeaver; custom machine types for SAP HANA are certified, and SAP HANA instances with fewer than 64 vCPUs need a vCPU-to-memory ratio of at least 1:6.5; SAPS numbers are in [SAP Note 2456432 - SAP Applications on Google Cloud: Supported Products and Google Cloud machine types](https://launchpad.support.sap.com/#/notes/2456432); SAP's hardware directory lists certified configurations. Suite on ASE/Db2: see "VM configuration" in the SAP ASE and IBM Db2 planning guides; OS notes for ASE 16.0: [2537664 - SAP Adaptive Server Enterprise (SAP ASE) 16.0 Certification for Google Cloud Platform](https://me.sap.com/notes/2537664) and [2987324 - SAP ASE 16.0 SP04 Supported Operating Systems and Versions](https://me.sap.com/notes/2987324).
- Regions and zones: choose by user and resource location and available CPU platforms (the source names Intel Broadwell, Haswell, Skylake and Ice Lake as supported for SAP NetWeaver workloads); keep the SAP application server and the database in the same region. Global resources (images, snapshots) span regions, regional resources (regional static external IPs) work within a region, zonal resources (instances, disks) within a zone.
- Storage: Persistent Disk `pd-standard`, `pd-ssd`, `pd-balanced`, `pd-extreme`; Hyperdisk Extreme (`hyperdisk-extreme`: you provision IOPS, which sets throughput; S/4HANA and Suite on HANA: best use hosting `/hana/data` and `/hana/log`) and Hyperdisk Balanced (`hyperdisk-balanced`: best fit for most workloads and databases not needing Extreme; you provision IOPS and throughput; S/4HANA and Suite on HANA: can host `/hana/data` and `/hana/log`). Disks and Hyperdisk volumes store up to 64 TB each, are redundant and automatically encrypted; a VM gets one root disk by default. File sharing: Filestore, Google Cloud NetApp Volumes, NetApp Cloud Volumes ONTAP. Cloud Storage objects up to 5 TB; use Standard for frequent access, Nearline or Coldline for infrequent, Archive for data you do not expect to access.
- OS: confirm SAP, the OS vendor and Google Cloud all support the version; check availability from Google Cloud (otherwise bring your own image as a custom image), licensing option (on-demand or BYOS), whether integrated HA is enabled for Google Cloud, and committed use discounts for SLES for SAP and RHEL for SAP. Certified OS: RHEL and SLES for S/4HANA and Suite on HANA; RHEL, SLES and Windows Server for Suite on ASE/Db2.
- Fast Restart (SAP HANA 2.0 SP04 and later, S/4HANA and Suite on HANA): strongly recommended; automatically enabled when you deploy SAP HANA with the Terraform module `sap_hana` or `sap_hana_ha`, version `202309280828` or later (the SAP HANA checklist says instead that with the provided Terraform configuration files you create and mount the TMPFS filesystem after deployment; the sources do not reconcile this, see Notes). It preserves `MAIN` data fragments of column store tables in DRAM mapped to `tmpfs`, and on M2 and M3 memory-optimized VMs improves recovery after uncorrectable memory errors.
- Deployment architecture: scale-up and scale-out SAP HANA (scale-out: one master host, worker hosts and optional standby hosts connected at up to 32 Gbps, or up to 100 Gbps on selected machine types with high-bandwidth networking; for Suite on HANA, scale-out with multiple worker nodes to scale memory is generally not released, so use scale-up with a single worker node, optionally a worker plus a standby node for HA; see SAP Notes [1774566 - SAP Business Suite - Restrictions](https://me.sap.com/notes/1774566/E) and [1825774 - SAP Business Suite Powered by SAP HANA - Multi-Node Support](https://me.sap.com/notes/1825774/E)); SAP ASE and IBM Db2 split disk layout; two-tier (centralized) and three-tier (several NetWeaver application servers on separate VMs sharing one database VM and a shared profile file system on a shared Persistent Disk volume or a supported file sharing solution). The local backup mount (`/hanabackup`, `/sybasebackup` or `/db2backup`) must be sized equal to or greater than the data mount; local backups can be copied to Cloud Storage.

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/disks/create (gcloud 593.0.0 help):

```bash
gcloud compute disks create my-disk-1 my-disk-2 --zone=us-east1-a
```

## Options / Props

### Google Cloud services used

| Service | Role |
| --- | --- |
| VPC networking | Connects instances to each other and the internet; a VPC cannot span projects; Shared VPC connects resources of multiple projects |
| Compute Engine | Compute instances with your choice of OS and software stack |
| Persistent Disk and Hyperdisk | Block storage; PD Async Replication between two regions for Balanced and SSD Persistent Disk; Hyperdisk Extreme for higher IOPS and throughput; default encryption at rest |
| Google Cloud console | Browser-based management tool |
| Cloud Storage | Database backups with replication |
| Cloud Monitoring | Visibility into deployment, performance, uptime and health |
| IAM | Control over control-plane operations |
| Filestore | Managed NFS; for multi-zonal HA use Filestore Regional (formerly Enterprise), 99.99% availability SLA |
| NetApp Cloud Volumes ONTAP | Self-managed storage solution on a compute instance |
| Google Cloud NetApp Volumes | Managed NFS and SMB; service levels depend on region |

### Storage options by directory (Linux unless noted)

| Product | Directory | Recommended storage option |
| --- | --- | --- |
| SAP HANA (S/4HANA, Suite on HANA) | `/usr/sap` | Balanced Persistent Disk |
| SAP HANA | `/hana/data`, `/hana/log` | SSD-based Persistent Disk or Hyperdisk |
| SAP HANA | `/hana/shared`, `/hanabackup` (each marked `*`) | Balanced Persistent Disk |
| SAP ABAP instance | `/sapmnt` (marked `†` in the HANA guides and `*` in the ASE/Db2 guide), `/usr/sap` | Balanced Persistent Disk |
| SAP ASE | `/usr/sap` | Balanced Persistent Disk |
| SAP ASE | `/sybase/SAP_SID/sapdata1`, `/sybase/SAP_SID/log_dir` | SSD-based Persistent Disk or Hyperdisk |
| SAP ASE | `/sybase/SAP_SID/saptemp`, `/sybase/SAP_SID/sapdiag` | Balanced Persistent Disk |
| IBM Db2 | `/sapmnt`, `/usr/sap`, `/db2/DB_SID`, `/db2/DB_SID/db2dump`, `/db2/DB_SID/saptmp1`, `/db2backup` | Balanced Persistent Disk |
| IBM Db2 | `/db2/DB_SID/sapdata1`, `/db2/DB_SID/log_dir` | SSD-based Persistent Disk or Hyperdisk |

All data and log files of the SAP ASE database must be located under `/sybase/SAP_SID` (replace `SAP_SID` with the SAP system identifier).

### Windows directory layout (SAP ASE and IBM Db2, central server installation)

| Drive | Description | Recommended storage option |
| --- | --- | --- |
| `C:\` | Boot | Balanced Persistent Disk |
| `D:\` | Database binaries | Balanced Persistent Disk |
| `E:\` | Database data files | SSD-based Persistent Disk or Hyperdisk |
| `L:\` | Database log files | SSD-based Persistent Disk or Hyperdisk |
| `P:\` | Page file | Balanced Persistent Disk |
| `S:\` | `/usr/sap` and `/sapmnt` directories | Balanced Persistent Disk |
| `T:\` | `temp` and `saptemp` directories | Balanced Persistent Disk |
| `X:\` | Backup | Balanced Persistent Disk |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/architectures/sap-s4hana-on-gcp (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/architectures/sap-business-suite-on-hana (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/architectures/sap-business-suite-on-ase-or-db2 (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/disks/create (gcloud 593.0.0 help). The reference architecture twins contain no code for design topics; the example creates two default disks and does not set the disk type or size the SAP guides recommend.
- Source inconsistency: this guide says Fast Restart is automatically enabled with Terraform module `sap_hana` or `sap_hana_ha` version `202309280828` or later; the Checklist for SAP HANA (https://docs.cloud.google.com/sap/docs/checklist-sap-hana) says that with the provided Terraform configuration files you need to create and mount the TMPFS filesystem after the host VM and base SAP HANA system are deployed. Both are kept; manual enablement: https://docs.cloud.google.com/sap/docs/manage-hana-fast-restart-config#enable-hana-fast-restart.
- Source inconsistency: the Suite on ASE/Db2 guide says the Db2 VIP uses an "internal Application Load Balancer", while its own load balancing note links the "Internal passthrough Network Load Balancer VIP implementations" section of the NetWeaver HA planning guide; both phrasings are kept.
- Source inconsistency: the Suite on ASE/Db2 guide introduces the Enqueue Server version list ("run on a different version:") and then continues with the next diagram sentence without listing versions.
- The `*` and `†` marks next to `/hana/shared`, `/hanabackup` and `/sapmnt` refer to the source's footnotes: in distributed deployments, these directories can also be mounted as a network file system using an NFS solution such as Filestore. The Windows directory table appears once under ASE and once under Db2 with identical rows.
- Compute Engine machine types and disks are covered by the gcp-compute skill; Filestore and NetApp Volumes by gcp-storage; VPC and Shared VPC by gcp-networking; Backup and DR Service by gcp-storage; Migration Center SAP sizing by gcp-hybrid-migration.
- The source also shows many architecture diagrams, which are omitted.

## Related

- [sap-erp-architectures-security-reliability.md](./sap-erp-architectures-security-reliability.md)
- [sap-erp-architectures-operations.md](./sap-erp-architectures-operations.md)
