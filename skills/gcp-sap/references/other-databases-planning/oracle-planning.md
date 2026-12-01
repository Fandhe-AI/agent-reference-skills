---
source: https://docs.cloud.google.com/sap/docs/oracle-planning
---

# Plan Oracle Database implementation for SAP NetWeaver

Planning details for Oracle Database 19c or later, on Oracle Linux, that supports SAP NetWeaver based applications running on Google Cloud: licenses, deployment architecture, resource requirements, supported database versions and operating systems, and deployment considerations. The deployment steps are in the Oracle Database single-node deployment guide.

## Signature / Usage

Preinstallation package for Oracle Database 19c on Oracle Linux (from the deployment guide; run it as root, for example after `sudo -i`, because the guide shows the command without `sudo`):

Snippet taken from https://docs.cloud.google.com/sap/docs/oracle-deployment-single-node

```bash
yum install oracle-database-preinstall-19c
```

### Licenses

Bring your own license (BYOL) for Oracle Database 19c or later, and purchase Oracle Linux Premier Support. Running Oracle Database 19c with SAP NetWeaver based products: see the SAP notes under Notes.

### Deployment architecture

A conventional single-node Oracle Database instance for SAP NetWeaver comprises a Compute Engine instance that runs your Oracle Database plus Persistent Disk or Hyperdisk volumes (the source strongly recommends Hyperdisk volumes) for the drives below. Optionally add a NAT gateway (internet connectivity without direct inbound connectivity) and a bastion host for SSH to other instances on a private subnet. For additional devices see the SAP documentation "SAP on Oracle".

With an XFS file system:

| Drive contents | Linux directory |
| --- | --- |
| Oracle installation | `/oracle/DB_SID`, `/oracle/DB_SID/origlogA`, `/oracle/DB_SID/origlogB`, `/oracle/DB_SID/sapdata1`, `/oracle/DB_SID/sapdata2` |
| Oracle mirror | `/oracle/DB_SID/mirrlogA`, `/oracle/DB_SID/mirrlogB`, `/oracle/DB_SID/sapreorg`, `/oracle/DB_SID/saptrace`, `/oracle/DB_SID/saparch`, `/oracle/DB_SID/sapbackup`, `/oracle/DB_SID/sapcheck`, `/oracle/DB_SID/sapdata3`, `/oracle/DB_SID/sapdata4`, `/oracle/DB_SID/sapprof` |
| Backup of offline redolog file | `/oracle/DB_SID/oraarch` |
| SAP NetWeaver installation | `/usr/sap` |
| SAP NetWeaver directory containing mount points for shared file systems | `/sapmnt` |

With Oracle Automatic Storage Management (ASM):

| Drive contents | Linux directory |
| --- | --- |
| Oracle installation | `/oracle` |
| Oracle ASM disks | See Oracle's "Identifying storage requirements for Oracle Automatic Storage Management" and "ASM - Scalability and Limits" (Oracle account required) for redundancy level, disk group layout and disk sizes |
| SAP NetWeaver installation | `/usr/sap` |
| SAP NetWeaver directory containing mount points for shared file systems | `/sapmnt` |

### Compute and storage configuration

SAP has certified all Compute Engine machine types, including custom machine types. If Oracle Database runs on the same instance as SAP NetWeaver or Application Server Central Services (ASCS), you must use a machine type certified by SAP for SAP NetWeaver ("Certified solutions and machine types", select **SAP NetWeaver**). Allocate a minimum of 2 vCPUs; scale vCPUs and block storage until performance objectives are met. Memory depends on query complexity, data size, parallelism and the performance you expect. Provision additional disks for data, logs and optionally backups; for mission-critical workloads the source strongly recommends Hyperdisk.

### Block storage types for SAP NetWeaver

- **Hyperdisk Balanced** (`hyperdisk-balanced`): you provision IOPS and throughput.
- **Hyperdisk Extreme** (`hyperdisk-extreme`): higher maximum IOPS and throughput than Persistent Disk types; you provision IOPS, which also determines throughput.
- **SSD Persistent Disk** (`pd-ssd`): performance scales with size; supports PD Async Replication for cross-region active-passive disaster recovery.

## Options / Props

### Supported Oracle Database versions and features (SAP-certified)

| Item | Requirement |
| --- | --- |
| Version | Oracle Database 19c or later |
| Character set | Unicode |
| File system | Validated by Oracle; Oracle ASM can be used, but Oracle recommends a file system for the Oracle database |
| Support | Premier Support subscription for your Oracle Database |
| Not supported | Real Application Clusters (RAC) and Pacemaker based high-availability (HA) solutions |

### Supported operating systems

| Item | Requirement |
| --- | --- |
| Operating system | Oracle Linux 9 or Oracle Linux 8 with kernel UEK 7: `5.15.0-1.43.4.2.el9uek.x86_64` or later (Oracle Linux 9) / `5.15.0-202.135.2.el8uek.x86_64` or later (Oracle Linux 8) |
| Images | Available from Compute Engine ("Oracle Linux" in OS details) |
| Support | Oracle Linux Premier Support purchased |
| Consistency | All components of the SAP system (database, application servers, closely coupled auxiliary systems) run the same Oracle Linux version |
| Updates | Instances must reach the Unbreakable Linux Network (ULN) directly over HTTPS or through a ULN proxy |
| Oracle Linux 9.5 | Minimum Oracle Database version 19.26 |
| SAP Central Services HA | The instance that runs Oracle Database (or any closely coupled auxiliary system) must use a supported OS; an instance that runs ASCS or ERS can use any SAP-certified OS if it does not host the Oracle Database or any Oracle software |

### Regions and zones

Choose locations close to your users and internal resources, check the CPU platforms available (Intel Broadwell, Haswell, Skylake and Ice Lake processors are supported for SAP NetWeaver workloads on Google Cloud), and ensure that your SAP Application Server and your database are in the same region.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/oracle-planning (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The source contains no code of its own; the snippet above is borrowed from the deployment guide in this category.
- SAP notes: [3408032 - Oracle Linux: operating system support process](https://me.sap.com/notes/3408032); [2799900 - Central Technical Note for Oracle Database 19c](https://me.sap.com/notes/2799900) (also for resource requirements); [3559536](https://me.sap.com/notes/3559536) (supported versions and features); [3074643 - OLNX: FAQ: if Pacemaker for Oracle Linux is supported in SAP Environment](https://me.sap.com/notes/3074643); [2456432 - SAP Applications on Google Cloud: Supported Products and Google Cloud machine types](https://launchpad.support.sap.com/#/notes/2456432); [SAP Note 2456406 - SAP on Google Cloud Platform: Support Prerequisites](https://launchpad.support.sap.com/#/notes/2456406) (an SAP user account is required).
- Pricing and quotas: use the pricing calculator; if you plan high-CPU or high-memory machines you might need additional quota ("Allocation quotas"). You might achieve a sustained use discount of up to 30% for Compute Engine instances. If the workload must comply with data residency, access control, support personnel or regulatory requirements, plan for Assured Workloads (see the compliance and sovereign controls guide).
- Disk sizes and memory are calculated in gigabytes (GB), where 1 GB is 2^30 bytes (a gibibyte, GiB). Persistent Disk and Hyperdisk volumes are independent of the instances, so you can detach or move them to keep data after instances are deleted.
- Networking and security: by default all traffic to VMs is blocked by the firewall unless you create rules; the source recommends the minimum privilege model and always setting up a bastion host and allowing SSH only from it; it recommends custom subnetworks and firewall rules instead of the default network; add rules for the ports outlined by SAP. A single-instance NAT gateway must not be considered highly available (one NAT gateway per network); use SSH-agent forwarding instead of storing the target's private key on the bastion; use TLS (HTTPS) when sending backups to Cloud Storage (data at rest is encrypted automatically; you can specify your own encryption keys); Cloud VPN tunnels are billed at a static monthly rate plus standard egress charges.
- Identity: add each user as a principal, create service accounts for programs, grant predefined roles with just enough permissions, and use custom roles if you need more granular control; follow "Verify every access attempt explicitly" in the Well-Architected Framework. IAM is covered by the `gcp-foundation` skill; Compute Engine machine types, disks and Hyperdisk by `gcp-compute`; VPC, firewall rules, Cloud NAT and Cloud VPN by `gcp-networking`; Cloud Storage backups by `gcp-storage`; disaster recovery planning by `gcp-architecture`.
- Support: for Google Cloud infrastructure issues contact Customer Care; for SAP product issues log a request with SAP support, which transfers infrastructure issues to `BC-OP-LNX-GOOGLE` or `BC-OP-NT-GOOGLE`.
- The source also shows illustrative diagrams and the Console location of disks; they are omitted.

## Related

- [sap-ibm-db2-planning-guide.md](./sap-ibm-db2-planning-guide.md)
- [ase-maxdb-planning.md](./ase-maxdb-planning.md)
- Deployment guide (category `other-databases-deployment`): https://docs.cloud.google.com/sap/docs/oracle-deployment-single-node
