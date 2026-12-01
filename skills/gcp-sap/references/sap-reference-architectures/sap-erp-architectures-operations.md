---
source: https://docs.cloud.google.com/sap/docs/architectures/sap-business-suite-on-ase-or-db2
---

# SAP S/4HANA and SAP Business Suite reference architectures: backup, monitoring, performance and deployment

Operational efficiency, performance optimization and deployment sections of the SAP S/4HANA, SAP Business Suite on SAP HANA and SAP Business Suite on SAP ASE or IBM Db2 reference architectures: backup and recovery (including IBM Db2 `db2` commands), monitoring with Google Cloud's Agent for SAP, sizing, network configuration, pre-deployment SAP Notes and deployment automation.

## Signature / Usage

### Backup and recovery for SAP HANA (S/4HANA and Suite on HANA)

- Options: Backup and DR Service (back up a discovered SAP HANA database and its logs); directly to Cloud Storage with the SAP-certified Backint feature of Google Cloud's Agent for SAP; to a disk and then upload to Cloud Storage; disk snapshots.
- Backint: from version 3.0 of Google Cloud's Agent for SAP, SAP HANA backs up to and recovers from Cloud Storage without persistent disk storage for backups; available for SAP HANA on Compute Engine instances, on-premises servers or other cloud platforms. Certification: [2031547 - Overview of SAP-certified 3rd party backup tools and associated support process](https://launchpad.support.sap.com/#/notes/2031547). Details: the SAP HANA operations guide, "Cloud Storage backups" (https://docs.cloud.google.com/sap/docs/sap-hana-operations-guide?operating_system=SUSE#cloud_storage_backups).
- Disks: native SAP HANA backup and recovery on Persistent Disk with Cloud Storage for longer-term storage. SAP HANA saves data from memory to disk at savepoints and writes a redo log entry after each committed transaction; from SAP HANA 2.0, use SAP HANA cockpit to create backups.
- Snapshots: scheduled snapshots of the disk hosting `/hanabackup` for DR, or of the data volume; take them when no changes are being made to the target volume for application consistency; snapshots are block level and incremental after the first. With version 3.0 or later of the agent, use its disk snapshot feature for SAP HANA backup and recovery.
- Recovery: tools recover to the latest point in time or a specific point in time, restore to a new system or create a copy; use them only while the database is shut down. Options: most recent state (full backup or snapshot, log backups, redo log entries still available), a point in time in the past, or a specified full backup.

### Backup and recovery for SAP ASE and IBM Db2 (Suite on ASE/Db2)

- Options: Backup and DR Service (protect the database or instance and its logs); back up to a Persistent Disk or Hyperdisk and upload to Cloud Storage; snapshots of the disk hosting `/sybasebackup` (ASE) or `/db2backup` (Db2); ASE: its flexible backup and recovery mechanisms with Persistent Disk and Hyperdisk, Cloud Storage for longer retention; snapshots can also back up and recover the ASE or Db2 data volume (take them when no changes are made to the volume; incremental after the first).
- Db2 online mode keeps the database available while the backup is created; offline mode shuts the database down.
- Single-partition Db2 database backup: sign in to the database server as the `db2DB_SID` user and run (replace `DB_SID` with the database system identifier):

```bash
db2 backup db DB_SID
```

- Multi-partition database backup: sign in as the `db2DB_SID` user and run (replace `DB_SID`); you can also use the DBA Cockpit tool provided by IBM:

```text
db2 "backup db DB_SID on ALL DBPARTITIONNUMS..."
```

- Db2 recovery depends on an accessible, up-to-date history file. Sign in as the `db2DB_SID` or the `SAP_SIDadm` user and run:

```bash
db2 RECOVER DB DB_SID
```

- To recover to a specific point in time (replace `DB_SID` and `LOCAL_TIME_ON_DB_SERVER`, the local time on your database server):

```bash
db2 RECOVER DB DB_SID to LOCAL_TIME_ON_DB_SERVER
```

### Monitoring

- To get SAP support and let SAP meet its SLAs, install Google Cloud's Agent for SAP on all Compute Engine instances that run any SAP system (the Suite on ASE/Db2 guide: on all Compute Engine instances and Bare Metal Solution servers); support prerequisites: [SAP Note 2456406 - SAP on Google Cloud Platform: Support Prerequisites](https://launchpad.support.sap.com/#/notes/2456406).
- Besides the mandatory SAP Host Agent metrics, on Linux the agent has optional features such as process monitoring metrics and Workload Manager evaluation metrics.

### Performance optimization

- Sizing: use SAP Quick Sizer for greenfield implementations (SAP Sizing page); SAP also provides T-shirt guides and migration tools. See SAP's certified SAP HANA hardware directory (S/4HANA and Suite on HANA) and [SAP Note 2456432 - SAP Applications on Google Cloud: Supported Products and Google Cloud machine types](https://launchpad.support.sap.com/#/notes/2456432). SAP and Google Cloud measure IOPS in different units; consult your SI partner to convert sizing requirements. Before migrating from SAP ECC to S/4HANA (S/4HANA guide only), SAP recommends running the `/SDF/HDB_SIZING` report ([1872170 - ABAP on HANA sizing report (S/4HANA, Suite on HANA...)](https://me.sap.com/notes/1872170)). Suite on ASE/Db2: the SAP ASE sizing document, the SAP sizing benchmark for IBM Db2, and the SAP "Guide Finder for SAP NetWeaver and ABAP Platform" for hardware requirements.
- Network: VM network capability depends on the machine family; instances support 2 to 32 Gbps, certain machine types up to 100 Gbps (requires the Google Virtual NIC (gVNIC) interface type with a Tier_1 network configuration). Multiple virtual NICs separate traffic (for example internet, internal HADR replication) but add no resilience or performance; one NIC meets SAP ASE or IBM Db2 needs. Decide on traffic separation early because you allocate NICs when you deploy VMs. Use application traffic encryption and a least-privilege firewall policy.

### Deployment

- Read before deploying (all guides): [SAP Note 2456432 - SAP Applications on Google Cloud: Supported Products and Google Cloud machine types](https://launchpad.support.sap.com/#/notes/2456432); [2446441 - Linux on Google Cloud Platform (IaaS): Adaption of your SAP License](https://me.sap.com/notes/2446441); [2456953 - Windows on Google Cloud Platform (IaaS): Adaptation of your SAP License](https://me.sap.com/notes/2456953); [1380654 - SAP support in public cloud environments](https://me.sap.com/notes/1380654); [SAP Note 2456406 - SAP on Google Cloud Platform: Support Prerequisites](https://launchpad.support.sap.com/#/notes/2456406).
- Suite on HANA also: [1774566 - SAP Business Suite - Restrictions](https://me.sap.com/notes/1774566) and [1825774 - SAP Business Suite Powered by SAP HANA - Multi-Node Support](https://me.sap.com/notes/1825774).
- Suite on ASE/Db2 also: [2537664 - SAP Adaptive Server Enterprise (ASE) 16.0 Certification Report for Google Cloud Platform](https://me.sap.com/notes/2537664); [1554717 - SYB: Planning information for SAP on ASE](https://me.sap.com/notes/1554717); [1707361 - Inst. Systems Based on NW 7.1 and Higher: UNIX Db2 for LUW](https://me.sap.com/notes/1707361); [101809 - DB6: Supported Db2 Versions and Fix Pack Levels](https://me.sap.com/notes/101809).
- Automation, S/4HANA: Guided Deployment Automation in Workload Manager (distributed or distributed HA systems; configure and deploy from the console or generate and download Terraform and Ansible code), and Terraform configurations for a centralized or distributed SAP HANA system.
- Automation, Suite on HANA: Terraform configurations for a centralized or distributed SAP NetWeaver system (the NetWeaver guides index) and for a centralized or distributed SAP HANA system.
- Automation, Suite on ASE and on Db2: Terraform configurations that deploy the infrastructure for SAP ASE or IBM Db2 with SAP NetWeaver on Linux; see the deployment guides for your scenario and the SAP NetWeaver, SAP ASE and IBM Db2 planning guides.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/architectures/sap-business-suite-on-ase-or-db2 (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/architectures/sap-s4hana-on-gcp (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/architectures/sap-business-suite-on-hana (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: in the Suite on ASE/Db2 guide the section "Back up and recover SAP ASE" begins "You can use the following options to back up and recover an IBM Db2 database"; the text is kept as the source writes it.
- Source inconsistency: in the Suite on ASE/Db2 guide the sections "Automate SAP ASE deployment" and "Automate IBM Db2 deployment" both say "For information about planning your SAP ASE deployment"; the Db2 section lists the IBM Db2 for SAP planning guide.
- The `db2 backup` and `db2 RECOVER` commands run as the Db2 user against a production SAP system (recovery needs the database in a recoverable state and an up-to-date history file); test them on a non-production system first. The source also points to the SAP document "Performing a database backup" and "Database recovery using the `RECOVER` command".
- The multi-partition backup command is tagged `text` because the source's command contains `...`.
- The SAP HANA operations guide link in the S/4HANA and Suite on HANA guides carries a Markdown-twin file suffix in the source; the page URL is https://docs.cloud.google.com/sap/docs/sap-hana-operations-guide.
- SAP Notes need an S-user login; only numbers and titles from the sources are recorded here.
- Backup and DR Service is covered by the gcp-storage skill; Workload Manager Guided Deployment Automation by gcp-devops; Terraform on Google Cloud by gcp-iac; Migration Center SAP sizing by gcp-hybrid-migration. The Agent for SAP Backint and disk snapshot features are in the agent-for-sap-backup category of this skill.

## Related

- [sap-erp-architectures-design.md](./sap-erp-architectures-design.md)
- [sap-erp-architectures-security-reliability.md](./sap-erp-architectures-security-reliability.md)
