---
source: https://docs.cloud.google.com/sap/docs/netweaver-deployment-windows-manual
---

# SAP NetWeaver manual VM deployment: set up the database and the Cloud Logging agent

Points to the database deployment guides for the SAP-certified databases, covers the SAP collation change for the Google-provided SQL Server image on Windows, and recommends installing the Cloud Logging agent.

## Signature / Usage

### Set up the database

If you haven't deployed your database on Google Cloud, follow the setup instructions in both the Google Cloud deployment guide for your database and the database vendor's documentation. Guides exist for SAP HANA, SAP ASE, SAP MaxDB, IBM Db2 and, on Linux, Oracle Database (https://docs.cloud.google.com/sap/docs/oracle-all-guides), plus the Windows SQL Server guide (https://docs.cloud.google.com/compute/docs/instances/sql-server/creating-sql-server-instances). Conditions: Oracle Database needs an SAP-certified version of Oracle Linux, the same Oracle Linux version on all components of the SAP system; SQL Server with SAP NetWeaver on Linux is supported only in 3-tier architectures; SAP HANA with SAP NetWeaver on Windows is supported only in 3-tier architectures. When SAP NetWeaver and the database server run on different compute instances (3-tier), define firewall rules that allow communication between the instances.

### Windows: configure the Google Cloud SQL Server image

If you used the Google-provided Windows image that contains SQL Server (Enterprise), change the collation to the SAP collation (`SQL_Latin1_General_CP850_BIN2`) so SQL Server is compatible with SAP systems; the image's default collation is `SQL_Latin1_General_CP1_CI_AS`. To change it after the VM is deployed:

1. Connect to your Windows instance by RDP or remote PowerShell.
2. Sign in to Windows as an admin and stop the `MSSQLSERVER` service.
3. Go to the directory that contains the binaries for your SQL Server instance, for example `C:\Program Files\Microsoft SQL Server\MSSQL11.MSSQLSERVER\MSSQL\Binn`.
4. From an elevated command prompt, change the collation:

```text
sqlservr -m -T4022 -T3659 -s"[SQL_SERVER_INSTANCE_NAME]" -q"SQL_Latin1_General_CP850_BIN2"
```

5. Restart the SQL Server service `MSSQLSERVER` after the collation is changed.
6. Confirm the change in the most recent SQL Server `ERRORLOG` or the server's collation properties.

### Install the Cloud Logging agent

The Cloud Logging agent provides Google Cloud system-activity logging, including operating system events and, with SAP HANA, SAP HANA events. It is optional but recommended. Installation for Linux and Windows: https://docs.cloud.google.com/logging/docs/agent/installation#joint-install. See the SAP NetWeaver on Google Cloud operations guide (https://docs.cloud.google.com/sap/docs/netweaver-operations-guide#use_stackdriver_logging).

## Options / Props

| Parameter | Description |
| --- | --- |
| `-m` | Starts the SQL Server instance in single-user mode. |
| `-T4022` | Trace flag that forces SQL Server to skip any stored startup procedures. |
| `-T3659` | Trace flag that allows all errors to be logged to the SQL Server logs. |
| `-s` | Name of the SQL Server instance to start; replace `[SQL_SERVER_INSTANCE_NAME]` with your instance name. |
| `-q` | Rebuilds all databases and objects to the specified SAP collation, without reinstalling the instance or rebuilding system databases. |

| Item | Linux | Windows |
| --- | --- | --- |
| SAP HANA | HANA guides listed | When SAP NetWeaver runs on Windows, SAP HANA is supported only in 3-tier architectures |
| Windows SQL Server | When SAP NetWeaver runs on Linux, Windows SQL Server is supported only in 3-tier architectures | SQL Server guide listed |
| Oracle Database | Guides exist; use an SAP-certified Oracle Linux, and run the same Oracle Linux version on all components (database, app servers, closely-coupled auxiliary systems) | Not listed |

## Notes

- The collation change rebuilds all databases and objects; run it on a new VM or a non-production instance first. For SQL Server configuration for SAP see Upgrade to and Installation of SQL Server 2016 in an SAP Environment (https://help.sap.com/viewer/upgrade_sql2016) and SAP Note [2201060 - Setting up Microsoft SQL Server 2016](https://launchpad.support.sap.com/#/notes/2201060).
- Database guides: https://docs.cloud.google.com/sap/docs/sap-hana-guides, https://docs.cloud.google.com/sap/docs/sap-ase-guides, https://docs.cloud.google.com/sap/docs/sap-maxdb-guides, https://docs.cloud.google.com/sap/docs/sap-ibm-db2-guides.
- Cloud Logging is covered by the `gcp-observability` skill.
- Source: https://docs.cloud.google.com/sap/docs/netweaver-deployment-windows-manual (Windows, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/netweaver-deployment-linux-manual (Linux, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [netweaver-deployment-manual-disks-os.md](./netweaver-deployment-manual-disks-os.md)
- [netweaver-deployment-manual-agent-for-sap.md](./netweaver-deployment-manual-agent-for-sap.md)
