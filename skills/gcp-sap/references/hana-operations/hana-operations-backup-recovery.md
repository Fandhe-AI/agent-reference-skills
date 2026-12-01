---
source: https://docs.cloud.google.com/sap/docs/sap-hana-operations-guide
---

# SAP HANA operations: backup and recovery with Backint

Backup and recovery options for SAP HANA on Google Cloud (Persistent Disk, disk snapshots, Cloud Storage, Backint feature of Google Cloud's Agent for SAP) and the SAP HANA SQL statements to trigger data, delta and log backups, query the backup catalog and recover a database with Backint.

## Signature / Usage

### Backup options

SAP HANA has built-in backup and recovery features; Cloud Storage can be the backup destination, and with the Backint feature of Google Cloud's Agent for SAP you can use Cloud Storage directly for backups and recoveries, for both on-premises and cloud installations (SAP-certified; `https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/backint-backup-recovery`). For SAP HANA on bare metal instances such as X4, see "Backup and recovery for SAP HANA on bare metal instances" (`https://docs.cloud.google.com/sap/docs/backup-recovery-for-hana-on-bare-metal-instances`). The guide assumes familiarity with SAP notes 1642148 (FAQ: SAP HANA Database Backup & Recovery), 1821207 (Determining required recovery files), 1869119 (Checking backups using `hdbbackupcheck`), 1873247 (Checking recoverability with `hdbbackupdiag --check`) and 1651055 (Scheduling SAP HANA Database Backups in Linux), each at `https://launchpad.support.sap.com/#/notes/<number>`.

- Persistent Disk and Cloud Storage: with the Terraform deployment you have a `/hanabackup` directory on a Balanced Persistent Disk. Create online backups there with SAP HANA Studio, SAP HANA Cockpit, ABAP transaction `DB13` or SQL statements, then upload the completed backup to a Cloud Storage bucket.
- Disk snapshots: standard disk snapshots are incremental; each stores only changed blocks. You can store snapshots of the `/hanabackup` volume for a point-in-time backup of data and log volumes.
- Cloud Storage as the backup destination: high durability and availability; objects up to 5 TB; buckets store any number of objects; an upload or copy reports success only if object redundancy is achieved. Start with the frequently accessed tier and age backups into infrequent tiers. Compared with tape, backups are automatically offsite and restores are faster.

### Triggering data and delta backups with Backint

Use SAP HANA Studio, SAP HANA Cockpit, SAP HANA SQL or the DBA Cockpit. SQL to create a full backup of the system database:

```text
BACKUP DATA USING BACKINT ('BACKUP_NAME');
```

A full backup of a tenant database (replace `TENANT_SID` with the SID of the tenant database):

```text
BACKUP DATA FOR TENANT_SID USING BACKINT ('BACKUP_NAME');
```

Differential and incremental backups (`BACKUP_TYPE` is `DIFFERENTIAL` or `INCREMENTAL`):

```text
BACKUP DATA BACKUP_TYPE USING BACKINT ('BACKUP_NAME');
BACKUP DATA BACKUP_TYPE FOR TENANT_SID USING BACKINT ('BACKUP_NAME');
```

### Triggering log backups

1. Create a full database backup.
2. In the SAP HANA `global.ini` file, set the parameter `catalog_backup_using_backint` to `yes`.
3. To send the log backups themselves to Cloud Storage through Backint, also set `log_backup_using_backint` to `true` in the `[backup]` section of `global.ini` (see the `agent-for-sap-backup` category, `backint-configure.md`).

The log mode of the SAP HANA system must be `normal` (the default). If the log mode is `overwrite`, the database disables the creation of log backups.

### Querying the backup catalog

To query the backup catalog for information about backups of a tenant database, take the tenant database offline, then on the system database run:

```text
BACKUP COMPLETE LIST DATA FOR TENANT_SID;
```

Or, for a specific point in time:

```text
BACKUP LIST DATA FOR TENANT_SID UNTIL TIMESTAMP 'YYYY-MM-DD';
```

The statement creates the `strategyOutput.xml` file in `/usr/sap/SID/HDBINSTANCE_NUMBER/HOST_NAME/trace/DB_TENANT_SID`.

### Recovering a database

Recovery with a multi-streamed data backup uses the same number of channels that were used when the backup was created. SAP HANA provides the `RECOVER DATA` and `RECOVER DATABASE` SQL statements. Both restore from the Cloud Storage bucket specified for the `bucket` parameter in your `PARAMETERS.json` file, unless you specified a bucket for the `recover_bucket` parameter. Recover a tenant database by backup file name:

```text
RECOVER DATA FOR TENANT_SID USING BACKINT('BACKUP_NAME') CLEAR LOG;
```

By backup ID (replace `BACKUP_ID` with the ID of the required backup):

```text
RECOVER DATA FOR TENANT_SID USING BACKUP_ID BACKUP_ID CLEAR LOG;
```

By backup ID when you need the backup of the SAP HANA backup catalog stored in your Cloud Storage bucket:

```text
RECOVER DATA FOR TENANT_SID USING BACKUP_ID BACKUP_ID USING CATALOG BACKINT CLEAR LOG;
```

To a specific point in time or log position:

```text
RECOVER DATABASE FOR TENANT_SID UNTIL TIMESTAMP 'YYYY-MM-DD HH:MM:SS' CHECK ACCESS USING BACKINT;
```

Using a backup from an external database (`SOURCE_TENANT_SID` is the SID of the source tenant database, `SOURCE_SID` the SID of the SAP system where it exists):

```text
RECOVER DATABASE FOR TENANT_SID UNTIL TIMESTAMP 'YYYY-MM-DD HH:MM:SS' CLEAR LOG USING SOURCE 'SOURCE_TENANT_SID@SOURCE_SID' USING CATALOG BACKINT CHECK ACCESS USING BACKINT
```

If the SAP HANA backup catalog is not available in the backup stored in your bucket, follow SAP Note 3227931 - Recover a HANA DB From Backint Without a HANA Backup Catalog (`https://launchpad.support.sap.com/#/notes/3227931`).

### Managing identity and access to backups

Access to backups in Cloud Storage or Compute Engine is controlled by IAM, with an audit trail of permission authorization, removal and delegation. To grant a principal access to your backups in Cloud Storage, in the console open **IAM & Admin**, specify the user and assign the role **Storage** > **Storage Object Creator**.

## Options / Props

### Cloud Storage options for backups

| Data read/write frequency | Recommended Cloud Storage option |
| --- | --- |
| Frequent reads or writes | Standard storage class for databases in use, as they might frequently write and read backup files. |
| Infrequent reads or writes | Nearline or Coldline for infrequently accessed data such as archived backups kept under your retention policy. Nearline for data accessed at most once a month; Coldline for data with a very low probability of access, such as once a year at most. |
| Archival data | Archive for long-term archival data you do not intend to access more than once a year, for example backups retained for regulatory requirements. Consider replacing a tape-based backup solution with Archive. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-operations-guide (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- `RECOVER DATA`, `RECOVER DATABASE ... CLEAR LOG` and taking a tenant offline change a production SAP HANA database: practice them on a non-production system first. Granting **Storage Object Creator** gives write access to your backup bucket; the source names only this role (roles for `storage` belong to `gcp-storage`).
- Corrected from the official docs: the source says that for log backups "set the parameter `catalog_backup_using_backint` to `yes`". `catalog_backup_using_backint` controls whether the backup catalog is written through Backint, while `log_backup_using_backint` controls the log backups; the Agent for SAP page (`https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/configure-backint-backup-recovery`, retrieved 2026-12-01) lists them as separate `global.ini` parameters (log: "If you're using a separate configuration file for the SAP HANA backup log volume, then specify the value `true`"; catalog: "... for the SAP HANA backup catalog ..."). Step 3 is added for that reason; step 2 is kept as the source states it.
- The SQL fences in the source have no language tag; they are shown as `text`.
- Backint configuration (PARAMETERS.json, `bucket`, `recover_bucket`) is covered by the Agent for SAP backup pages in the `agent-for-sap-backup` category (`https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/backint-backup-recovery`).
- Cloud Storage storage classes, pricing and IAM belong to `gcp-storage`; Backup and DR belongs to `gcp-storage`.

## Related

- [hana-operations-file-backups.md](./hana-operations-file-backups.md)
- [hana-operations-disk-settings.md](./hana-operations-disk-settings.md)
- [hana-operations-admin.md](./hana-operations-admin.md)
