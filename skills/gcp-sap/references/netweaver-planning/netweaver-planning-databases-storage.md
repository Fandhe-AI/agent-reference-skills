---
source: https://docs.cloud.google.com/sap/docs/netweaver-planning-guide
---

# SAP NetWeaver on Google Cloud planning guide: databases and storage

Which database management systems run with SAP NetWeaver on Google Cloud, how SQL Server must be configured, and the storage options (Persistent Disk, Hyperdisk, file sharing, Local SSD, Cloud Storage) for an SAP NetWeaver system.

## Signature / Usage

### Supported databases

You can use SAP HANA on Linux; SAP ASE on Linux or Windows; SAP MaxDB on Linux or Windows; IBM Db2 on Linux or Windows; Microsoft SQL Server Enterprise on Windows; Oracle Database 19c or later on Oracle Linux; and Oracle Database on Bare Metal Solution servers with operating systems that Bare Metal Solution supports for Oracle.

- SAP HANA is certified on RHEL for SAP Solutions, SLES, and SLES for SAP. For machine types and operating systems see the SAP HANA planning guide; for operations see the SAP HANA operations guide.
- SAP ASE is supported on SLES, RHEL and Windows Server. To deploy SAP ASE with Linux, see the Terraform-based guide (`sap-ase-deployment-linux-tf`); to deploy SAP ASE with Windows, contact Cloud Customer Care.
- SAP MaxDB is supported on SLES, RHEL and Windows Server. To deploy SAP MaxDB with Linux, contact Cloud Customer Care.
- IBM Db2 is supported on SLES, RHEL and Windows Server. Deployment guides: automated VM deployment for IBM Db2 on Linux (`sap-ibm-db2-deployment-guide-tf`) and manual VM deployment for IBM Db2 on Linux and Windows (`sap-ibm-db2-deployment-guide`).
- Oracle Database: SAP has certified Oracle Database 19c or later running on Oracle Linux; see Plan Oracle Database implementation for SAP NetWeaver. For a highly available SAP Central Services instance with Oracle Database see the Linux HA clustering software section of the HA planning guide. SAP on Oracle is supported on Bare Metal Solution servers in a regional extension co-located with select Google Cloud regions (see the SAP NetWeaver on Bare Metal Solution planning guide).

### Microsoft SQL Server

Ways to install SQL Server:

- Use a public image provided by Google with SQL Server Enterprise. The SQL Server in Windows Server image is a premium image, which means the image cost is bundled with the machine type cost.
- Download the SQL Server DVD from SAP and use the SAP-specific script `SQL4SAP.bat`, which installs SQL Server with the correct settings.
- Download the SQL Server DVD from SAP or Microsoft and use the standard Microsoft `setup.exe` so that you can customize your setup.

SQL Server must use the SAP collation `SQL_Latin1_General_CP850_BIN2`. If you install through Microsoft, select the SAP collation on the **Collation** tab during the **Server Configuration** step. If SQL Server is already configured you can update the collation, but you must recreate the databases afterwards (see the SAP NetWeaver on Windows Deployment Guide, section "Configure SQL Server").

### Database backup and recovery

Plan how to restore the system to operating condition. For general DR guidance see How to Design a Disaster Recovery Plan and the Disaster Recovery Cookbook. SAP HANA backup and recovery is in the SAP HANA operations guide; for SAP ASE, SAP MaxDB and IBM Db2, the source links the SAP documentation. As an alternative to native disaster recovery options, for cross-region active-passive DR you can use PD Async Replication, which provides asynchronous replication of data between two Google Cloud regions.

### Persistent Disk and Hyperdisk

By default each VM has a small root persistent disk with the operating system; add disks for the other components. For SAP NetWeaver you can use these types:

- Persistent Disk types: Standard (`pd-standard`), Balanced (`pd-balanced`), Performance or SSD (`pd-ssd`), and Extreme (`pd-extreme`).
- Hyperdisk types: Hyperdisk Balanced (`hyperdisk-balanced`) and Hyperdisk Extreme (`hyperdisk-extreme`).

The performance of SSD and Balanced Persistent Disk volumes scales automatically with size, so you adjust performance by resizing or adding volumes. The performance of Extreme Persistent Disk volumes is not affected by size. When the volumes are of the same type, the performance they provide to the VM is cumulative, so you can estimate the overall performance by adding the numbers of each volume. The source's example: two Balanced volumes (one 180 IOPS for read and write at 8.4 MB per second, the other 1,500 IOPS at 70 MB per second) together provide 1,680 IOPS and 78.4 MB per second.

Persistent Disk and Hyperdisk volumes are located independently from your VMs, so you can detach or move the disks to keep your data after you delete the VMs.

The following command creates two disks in a zone.

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/disks/create (gcloud 593.0.0 help)

```bash
gcloud compute disks create my-disk-1 my-disk-2 --zone=us-east1-a
```

### Persistent disks deployed by the deployment templates

If you deploy the host VM by using the Terraform configuration files that Google Cloud provides for SAP NetWeaver, the deployment automation attaches two or three Persistent Disk or Hyperdisk volumes for the required SAP NetWeaver volumes or drives, depending on whether you use Windows Server or Linux.

### File sharing, Local SSD and Cloud Storage

- File sharing solutions: Filestore, NetApp Cloud Volumes ONTAP and Google Cloud NetApp Volumes. See File sharing solutions for SAP on Google Cloud (`filers-for-sap`).
- Local SSD (non-persistent): do not use it as part of an SAP NetWeaver system. VM instances with local SSDs attached cannot be stopped and then restarted.
- Cloud Storage: an object can be up to 5 terabytes; a bucket can store any number of objects. It is common practice to store backup files there (for example SAP HANA backups) and to use it as part of a migration process. Choose the class by access frequency: Standard for access multiple times a month, Nearline or Coldline for infrequent access, Archive for data you do not expect to access. Start with the frequently accessed tier and age backup data to infrequent-access tiers.

## Options / Props

### Disk types for SAP NetWeaver

| Type | Name | Notes from the guide |
| --- | --- | --- |
| Persistent Disk | `pd-standard` | Backed by HDD; efficient for sequential read-write, not optimized for high random IOPS |
| Persistent Disk | `pd-balanced` | SSD-backed; supports PD Async Replication |
| Persistent Disk | `pd-ssd` | SSD-backed; higher performance than Balanced; supports PD Async Replication |
| Persistent Disk | `pd-extreme` | SSD-backed; usable with SAP applications, but Hyperdisk is recommended instead for greater performance |
| Hyperdisk | `hyperdisk-balanced` | Select performance by provisioning IOPS and throughput |
| Hyperdisk | `hyperdisk-extreme` | Higher maximum IOPS and throughput than Persistent Disk types; select performance by provisioning IOPS, which also determines throughput |

### Cloud Storage classes by access pattern

| Access | Class |
| --- | --- |
| Frequent (multiple times a month) | Standard |
| Infrequent | Nearline or Coldline |
| Archival | Archive |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/netweaver-planning-guide (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/disks/create (gcloud 593.0.0 help; Snippet taken from there because the source page has no code block)
- Disk size, machine type memory, and network usage are calculated in gigabytes (GB), where 1 GB is 2^30^ bytes (a gibibyte, GiB), as the source states.
- Persistent Disk and Hyperdisk size and performance limits, machine type support and Cloud Storage details are covered by the gcp-compute and gcp-storage skills.
- The source also shows a Google Cloud console path for viewing attached disks; it is omitted here.
- Source inconsistency: the source says "VM instances with local SSDs attached cannot be stopped and then restarted". The Compute Engine documentation (https://docs.cloud.google.com/compute/docs/disks/local-ssd, retrieved 2026-12-01) states: "When you stop or suspend an instance, Compute Engine discards the data of any Local SSD disks attached to the instance by default. When you resume the instance, all Local SSD disks attached to the instance are blank", and describes an option to preserve Local SSD data when you stop or suspend the instance (Preview). Such VMs can be stopped and restarted, but Local SSD data is lost by default; the recommendation not to use Local SSD in an SAP NetWeaver system stands. Local SSD belongs to the gcp-compute skill.

## Related

- [netweaver-planning-overview.md](./netweaver-planning-overview.md)
- [netweaver-planning-network-security.md](./netweaver-planning-network-security.md)
- [netweaver-planning-operations-licensing.md](./netweaver-planning-operations-licensing.md)
- [netweaver-dr-planning.md](./netweaver-dr-planning.md)
