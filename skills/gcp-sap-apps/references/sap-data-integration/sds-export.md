---
source: https://docs.cloud.google.com/sap/docs/bigquery-sap-export-using-sds
---

# Exporting SAP data to BigQuery by using SAP Data Services

One-time or scheduled export of data from an SAP application or its underlying database (SAP HANA or any other database supported by SAP) to BigQuery with SAP Data Services (DS). The example exports SQL Anywhere database tables, and the same steps apply to other object types. The instructions are for SAP system administrators with basic experience of SAP Basis, SAP DS and Google Cloud.

## Signature / Usage

### Behavior

The export is a snapshot of the data in the source system at the time of export. You control when SAP Data Services starts an export. Any existing data in the target BigQuery table is overwritten, and after the export the BigQuery data is not kept in sync with the source system. The source system and SAP Data Services can run on or off Google Cloud. Check with SAP that the planned configuration conforms to SAP licensing requirements; they can differ for exporting from an SAP application system versus the underlying database.

### Source datastore

- SAP application layer: Project > New > Datastore (example `ECC_DS`), Datastore type SAP Applications, Application server name = instance name. Exportable objects: tables, views, hierarchies, ODP, BAPI (functions), IDocs.
- SAP HANA database: Datastore type Database, Database type SAP HANA, database version, server name, port number and credentials (example `HANA_DS`).
- Other databases (example SQL Anywhere, `SQL_ANYWHERE_DS`): Datastore type Database, Database type SQL Anywhere, database version, server name, database name and credentials. Exportable objects: tables, views, stored procedures and others.
- Target datastore (example `BQ_DS`): Datastore type Google BigQuery, default Web Service URL, Advanced options per the SAP "Datastore option descriptions"; it uses the service account key file.

### Batch job and data flow

- Project > New > Batch Job (example `JOB_SQL_ANYWHERE_BQ`); import the source table from External Metadata; add a data flow (example `DF_SQL_ANYWHERE_BQ`).
- Drag the source table (Make Source), add a Query transform, map all fields from Schema In to Schema Out, and add an XML_Map transform in Batch mode.
- If the data type of a field is Datetime, add a conversion function in the Mapping tab, replacing the field name with the following function, where FIELDNAME is the field you selected:

```text
to_date(to_char(FIELDNAME,'yyyy-mm-dd hh24:mi:ss'), 'yyyy-mm-dd
hh24:mi:ss')
```

- Generate the schema: open the XML Map transform and complete the input and output schema sections based on the data you are including in the BigQuery table; right-click the XML_Map node in Schema Out > Generate Google BigQuery Schema; the file has the .json extension.
- Create the BigQuery table (example `BQ_DATA_LOAD`) with Edit as text and the generated schema, then Refresh Object Library on the BigQuery datastore, import the table from External Metadata and connect XML_Map to it. Open the XML_Map transform and complete the input and output schema sections again for the target table, double-click the BigQuery table in the workspace and complete the options in the Target tab (see Target table options below; Mode Truncate for this load), click the Validate icon in the top toolbar, then the Back icon in the application toolbar to return to the Dataflow Editor.
- Execute: right-click the job > Execute > OK. Data is loaded into the table; "Loading" appears next to the table name until done. All data in the target table is overwritten.

### Schedule loads

Management Console > Administrator > Batch > repository > Batch Job Configuration > Add Schedule; set Schedule name, Active and the frequency; Apply.

## Options / Props

### Core solution components

| Component | Required versions | Notes |
| --- | --- | --- |
| SAP application server stack | Any ABAP-based SAP System starting with R/3 4.6C | Application and database server together are the "source system". Define an RFC user with appropriate authorization. Optional: separate table space for logging tables |
| Database (DB) system | Any DB version listed as supported in the SAP Product Availability Matrix (PAM), subject to NetWeaver stack restrictions in the PAM | |
| SAP Data Services | SAP Data Services 4.2 SP1 or higher | |
| BigQuery | N/A | Billable; use the Pricing Calculator |

### Target table options

| Option | Description |
| --- | --- |
| Make Port | No (default). Yes makes a source or target file an embedded data flow port |
| Mode | Truncate (default); replaces any existing records in the BigQuery table with the data loaded by SAP DS |
| Number of loaders | Positive integer, default 4; each loader starts one resumable load job in BigQuery. See the SAP DS Sizing Guide, SAP Quicksizer tool and SAP PAM |
| Maximum failed records per loader | 0 or a positive integer; default 0 |

### Google Cloud prerequisites

| Item | Detail |
| --- | --- |
| Project and API | A Google Cloud project with the BigQuery API enabled |
| Service account roles | BigQuery > BigQuery Data Editor and BigQuery > BigQuery Job User; create a JSON key and save it to a secure location; the key file authenticates SAP DS to BigQuery |
| Limit | Google Cloud limits the number of BigQuery load jobs per day and the limit cannot be raised; make sure the schedule does not exceed it (https://docs.cloud.google.com/bigquery/quotas) |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bigquery-sap-export-using-sds (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The fenced function is copied verbatim from the source, including the line break inside the quoted format string (the source's own wrapping); in SAP Data Services it is a single expression.
- The source also shows Google Cloud console and Designer click-paths.
- The service account key file is used when creating the target datastore; the source says to save it to a secure location. The job overwrites the target table (Mode Truncate); try it against a test dataset first.
- For close-to-real-time replication the source points to the replication guide using SAP LT Replication Server and SAP Data Services (`sds-replication-setup.md`). BigQuery itself is covered by the `gcp-bigquery` skill.

## Related

- [sds-replication-setup.md](./sds-replication-setup.md)
- [sds-replication-data-flow.md](./sds-replication-data-flow.md)
