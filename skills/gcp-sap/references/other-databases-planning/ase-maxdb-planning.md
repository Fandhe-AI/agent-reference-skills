---
source: https://docs.cloud.google.com/sap/docs/sap-ase-planning-guide
---

# Plan SAP ASE and SAP MaxDB on Google Cloud

Planning information for SAP Adaptive Server Enterprise (ASE) and SAP MaxDB on Google Cloud. The two source guides have the same structure; shared text appears once and product differences are listed per database. Both guides cover deployment architecture, resource requirements, supported versions and operating systems, regions and zones, persistent disks, NAT gateways and bastion hosts, security, licenses and support.

## Signature / Usage

Deploy SAP ASE with Linux with the Terraform guide (to deploy SAP ASE with Windows, contact Cloud Customer Care). For SAP MaxDB: to deploy a single-node system, contact Cloud Customer Care; for a high-availability cluster on RHEL, use the manual HA cluster configuration guide.

Snippet taken from https://docs.cloud.google.com/sap/docs/sap-ase-deployment-linux-tf

```bash
wget https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_ase/terraform/sap_ase.tf
```

Snippet taken from https://docs.cloud.google.com/sap/docs/sap-maxdb-ha-config-rhel

```console
# x_server
```

### Shared configuration guidance

- Allocate a minimum of two vCPUs.
- Both databases are certified by SAP to run on all Compute Engine machine types, including custom machine types. If the database runs on the same instance as SAP NetWeaver or Application Server Central Services (ASCS), use a machine type certified by SAP to run SAP NetWeaver ("Certified solutions and machine types", select **SAP NetWeaver**).
- Each VM has a small root persistent disk with the OS; create, attach, format and mount additional disks for the database, logs and, optionally, backups. Size each device according to your needs.
- Persistent disk types: `pd-standard` (HDD-backed, not optimized for high random IOPS), `pd-ssd`, `pd-balanced`, `pd-extreme` (higher IOPS and throughput than `pd-ssd` for larger machine types). SSD and balanced performance scales with size.
- Do not use local SSD (non-persistent) with either system: instances with local SSDs cannot be stopped and then restarted.
- Your SAP application and your database must be in the same zone.
- If the SAP workload must comply with data residency, access control, support personnel or regulatory requirements, plan for Assured Workloads.

## Options / Props

### Product differences

| Item | SAP ASE | SAP MaxDB |
| --- | --- | --- |
| Persistent disk drives | Four or five attached drives | Three or four attached drives |
| Root directory of the database instance | `sybase/[DBSID]` (Windows `ASE (D:)`) | `/sapdb/[DBSID]` (Windows `MaxDB (D:)`) |
| Data files | `/sybase/[DBSID]/sapdata` (Windows `ASE Data (E:)`) | `/sapdb/[DBSID]/sapdata` (Windows `MaxDB Data (E:)`) |
| Transaction logs | `/sybase/[DBSID]/logdir` (Windows `ASE Log (L:)`) | `/sapdb/[DBSID]/saplog` (Windows `MaxDB Log (L:)`) |
| Temporary table space | `/sybase/[DBSID]/saptmp` (Windows `ASE Temp (T:)`) | Not listed |
| Diagnostic tablespace for SAPTOOLS | `/sybase/[DBSID]/sapdiag` (Windows: not applicable) | Not listed |
| Backup drive (optional) | `/sybasebackup` (Windows `Backup (X:)`) | `/maxdbbackup` (Windows `Backup (X:)`) |
| NetWeaver directories (optional) | `/usr/sap` (Windows `SAP (S:)`), `/sapmnt` (Windows `Pagefile (P:)`) | `/usr/sap` (Windows `SAP (S:)`), `/sapmnt` (Windows `Pagefile (P:)`) |
| High availability | Always-on HADR option supported; warm standby server needed with the same disk configuration as a basic installation; the SAP ASE High Availability option with Native Cluster Managers is not supported; Pacemaker and other HA resource management software are not supported | Manual HA cluster on RHEL (see the HA guide) |
| Memory | At least 4 GB of RAM per vCPU, approximately 80% allocated to SAP ASE and the rest to the OS | Depends on query complexity, data size, parallelism and expected performance |
| Storage | See the persistent disk options and SAP's guidance "Determine the Size of a Database Device" | Use a high-performance persistent disk for the log volume and, depending on performance objectives, the data volume |
| Supported versions | SAP ASE 16.0 SP03 and SAP ASE 16.0 SP04 | SAP MaxDB 7.9.09 and newer |
| Other certified products | None listed | SAP liveCache technology with a minimal installation version of SAP LC/LCAPPS 10.0 SP 39; SAP Content Server 6.50 on Windows using Internet Information Services 10 (IIS); SAP Content Server 6.50 on Linux using Apache Web Server 2.4.xx |
| Operating systems | RHEL, SLES, Windows Server | RHEL, SLES, Windows Server (versions in the SAP Product Availability Matrix) |

### SAP ASE features not supported on Google Cloud

Real Time Data Services; Web Services; Kerberos; IPv6; SAP ASE High Availability option with Native Cluster Managers; raw disk as database devices; Kernel Process Mode; Tivoli Storage Management. The SAP ASE *always-on HADR option* is supported; do not confuse it with the unsupported *High Availability option with Native Cluster Managers*.

### Operating system licenses (both)

| Model | Detail |
| --- | --- |
| Pay-as-you-go | Included in the Compute Engine VM hourly cost; used for Google Cloud public images with SLES, RHEL and Windows Server; premium images charge for OS licenses in addition to standard VM charges |
| BYOL | Lower VM costs; migrate an existing license or purchase your own, paying up front |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-ase-planning-guide and https://docs.cloud.google.com/sap/docs/sap-maxdb-planning-guide (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the MaxDB planning guide's introduction says to contact Cloud Customer Care to deploy a single-node system, while its "What's next" section links deployment guides for Linux (https://docs.cloud.google.com/sap/docs/sap-maxdb-deployment-linux) and Windows (https://docs.cloud.google.com/sap/docs/sap-maxdb-deployment-windows). The source does not reconcile the two; those two pages are not collected in this skill, and the Customer Care statement is the one repeated on this page.
- Source inconsistency: the ASE root directory is written `sybase/[DBSID]` (no leading slash) in the source, while the data, log, temp and diagnostic paths and the ASE Terraform guide use `/sybase/[DBSID]/...`.
- The sources contain no code of their own; the snippets above are borrowed from the SAP ASE Terraform guide and the SAP MaxDB HA guide in this category. Source typo: the MaxDB guide lists "Red Hat Entrprise Linux (RHEL)".
- SAP notes (ASE): [2537664 - SAP Adaptive Server Enterprise (ASE) Certification for Google Cloud Platform](https://me.sap.com/notes/2537664) (also "SAP ASE 16.0 Certification Report for Google Cloud"); [2531326 - Product Life Cycle Policy for SAP Adaptive Server Enterprise and SAP Replication Server](https://me.sap.com/notes/2531326); [2922454 - SAP Adaptive Server Enterprise (SAP ASE) on Cloud Platforms](https://me.sap.com/notes/2922454); [2489781 - SAP ASE 16.0 SP03 Supported Operating Systems and Versions](https://me.sap.com/notes/2489781). SAP notes (MaxDB): [2456432 - SAP Applications on Google Cloud: Supported Products and Google Cloud machine types](https://launchpad.support.sap.com/#/notes/2456432); [869267 - FAQ: SAP MaxDB Log area](https://me.sap.com/notes/869267); [1173395 - FAQ: SAP MaxDB and liveCache configuration](https://me.sap.com/notes/1173395); [2074842 - Matrix of liveCache Versions for SCM 7.02 and Later](https://me.sap.com/notes/2074842). Licenses (both): [2446441 - Linux on Google Cloud Platform (IaaS): Adaption of your SAP License](https://me.sap.com/notes/2446441) and [2456953 - Windows on Google Cloud Platform (IaaS): Adaptation of your SAP License](https://me.sap.com/notes/2456953) (SAP databases require BYOL; contact SAP for more information). Support: [SAP Note 2456406 - SAP on Google Cloud Platform: Support Prerequisites](https://launchpad.support.sap.com/#/notes/2456406) (an SAP user account is required).
- Edition scope: SAP ASE planning applies to Linux deployments with Terraform; Windows deployments are by Cloud Customer Care. The ASE and MaxDB Deployment Manager deployment guides are not collected here; Deployment Manager is covered by the `gcp-iac` skill.
- Networking and security: firewalls block traffic to VMs unless rules exist (minimum privilege model; set up a bastion host and allow SSH only from it); a fully internal VM cannot be reached directly by SSH, so use a bastion host with SSH-agent forwarding (do not store the target's private key on the bastion); a single-VM NAT gateway is not highly available and cannot support high traffic throughput (one NAT gateway per network); use TLS (HTTPS) when sending backups to Cloud Storage. Plan identities: add each user as a principal, use service accounts for programs, and assign predefined roles with just enough permissions (custom roles if needed).
- Backup and recovery: general disaster recovery guidance is "How to Design a Disaster Recovery Plan" and "Disaster Recovery Cookbook". Create custom images when you modify the state of your root persistent disk and plan how to manage them.
- Pricing: use the pricing calculator; a sustained use discount of up to 30% might apply; high-CPU or high-memory machines might need additional quota.
- Support: Customer Care for Google Cloud infrastructure; SAP support for SAP product issues (transferred to `BC-OP-LNX-GOOGLE` or `BC-OP-NT-GOOGLE`). SAP Help Portal documents: SAP ASE (HADR User's Guide, Configuration Guide for UNIX, Performance and Tuning Guides) and the SAP MaxDB Library.
- Compute Engine machine types and disks belong to `gcp-compute`; IAM to `gcp-foundation`; VPC, firewall rules and Cloud NAT to `gcp-networking`; Cloud Storage backups to `gcp-storage`.
- Source inconsistency: the source says instances with local SSDs cannot be stopped and then restarted. The Compute Engine documentation (https://docs.cloud.google.com/compute/docs/disks/local-ssd, retrieved 2026-12-01) states: "When you stop or suspend an instance, Compute Engine discards the data of any Local SSD disks attached to the instance by default. When you resume the instance, all Local SSD disks attached to the instance are blank", and describes an option to preserve Local SSD data when you stop or suspend the instance (Preview). Such VMs can be stopped and restarted, but Local SSD data is lost by default; the recommendation not to use Local SSD stands. Local SSD belongs to the gcp-compute skill.

## Related

- [oracle-planning.md](./oracle-planning.md)
- [sap-ibm-db2-planning-guide.md](./sap-ibm-db2-planning-guide.md)
- ASE deployment guide (category `other-databases-deployment`): https://docs.cloud.google.com/sap/docs/sap-ase-deployment-linux-tf
- MaxDB HA guide (category `other-databases-ha`): https://docs.cloud.google.com/sap/docs/sap-maxdb-ha-config-rhel
