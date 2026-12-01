---
source: https://docs.cloud.google.com/sap/docs/bigquery-replication-from-sap-apps
---

# Replicating SAP data to BigQuery through SAP LT Replication Server and SAP Data Services: data flow, loads and scheduling

Builds the SAP Data Services replication job with an initial-load and a delta-load data flow, runs the loads and schedules delta loads. It continues `sds-replication-setup.md`; the datastores and BigQuery tables must already exist.

## Signature / Usage

### Global variable and job

- Tools > Variables > Global Variables > Insert: name `$INITLOAD`, data type Int, value 0.
- Project > New > Batch Job (example `JOB_SRS_DS_BQ_REPLICATION`).
- In the job add a Conditional named `InitialOrDelta` with the If statement `$INITLOAD = 1`.

### Initial load

- In the Then pane add a Script (example `InitialLoadCDCMarker`) containing `print('Beginning Initial Load');` and `begin_initial_load();`.
- Add a data flow (example `DF_SRS_DS_InitialLoad`) connected to the script. In it: source ODP objects from the source datastore with the Initial Load option set to Yes in the Source tab; a Query transform; an XML_Map transform in Batch mode; the imported BigQuery initial-load table as target.
- Connect the Query transform to the XML_Map transform and the XML_Map transform to the imported table. Open the XML_Map transform and complete the input and output schema sections based on the data you are including in the BigQuery table. Double-click the BigQuery table in the workspace and complete the options in the Target tab (see Target table options below). Click the Validate icon in the top toolbar, then the Back icon in the application toolbar to return to the Conditional Editor.
- If the data type of a field is Datetime, add a conversion function in the Mapping tab of the Schema Out field, replacing the field name with the following function, where FIELDNAME is the name of the selected field:

```text
to_date(to_char(FIELDNAME,'yyyy-mm-dd hh24:mi:ss'), 'yyyy-mm-dd hh24:mi:ss')
```

### Delta load

- In the Else section add a Script (example `MarkBeginCDCLoad`) containing `print('Beginning Delta Load');` and a data flow (example `DF_SRS_DS_DeltaLoad`) connected to it.
- In the delta data flow set Initial Load to No on the ODP objects, add a Query transform and map all fields to Schema Out.
- Enable the timestamp: add a new output column `DL_TIMESTAMP` of data type datetime to the Query node and use the mapping function `to_date(to_char(sysdate(),'yyyy-mm-dd hh24:mi:ss'), 'yyyy-mm-dd hh24:mi:ss')`.
- Connect the Query transform to an XML_Map transform and to the imported delta-load BigQuery table. Open the XML_Map transform and complete the input and output schema sections based on the data you are including in the BigQuery table. Double-click the BigQuery table in the workspace and complete the options in the Target tab (see Target table options below). Click the Validate icon in the top toolbar, then the Back icon in the application toolbar to return to the Conditional editor.

### Run the loads

1. For an initial load, right-click the replication job, Execute, and on the Global Variable tab change `$INITLOAD` to 1. The initial load overwrites any data in the target table.
2. After loading, all source changes are recorded in the SAP LT Replication Server delta queue. For a delta load, execute the job with `$INITLOAD` set to 0.
3. Check completion in the Google Cloud console: the BigQuery table shows "Loading" while data is still loading.

### Schedule delta loads

In the SAP Data Services Management Console: Administrator > Batch > your repository > Batch Job Configuration tab > Add Schedule; fill Schedule name, check Active, set the frequency; expand Global Variables and check that `$INITLOAD` is 0; Apply.

## Options / Props

### Target table options

| Option | Initial load | Delta load |
| --- | --- | --- |
| Make Port | No (default). Yes makes a source or target file an embedded data flow port | No (default) |
| Mode | Truncate (default); replaces any existing records in the BigQuery table | Append; preserves existing records |
| Number of loaders | Positive integer, default 4; each loader starts one resumable load job in BigQuery. See the SAP DS Sizing Guide, SAP Quicksizer tool and SAP PAM | Positive integer; generally delta loads need fewer loaders than the initial load |
| Maximum failed records per loader | 0 or a positive integer; default 0 | Same |

### Change tracking columns

| Column | Meaning |
| --- | --- |
| `DI_SEQUENCE_NUMBER` | Order of changed-data operations |
| `DI_OPERATION_TYPE` | Type of change: D=delete, U=update, I=insert |
| `DL_TIMESTAMP` | Timestamp of each delta load execution (added by you) |

### Limit

| Limit | Detail |
| --- | --- |
| BigQuery load jobs per day | Google Cloud limits the number of BigQuery load jobs per day, and the limit cannot be raised. Make sure the delta schedule does not exceed it (Quotas and limits, https://docs.cloud.google.com/bigquery/quotas) |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bigquery-replication-from-sap-apps (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The fenced `to_date` function is the source's indented block (a single line); the delta-load `sysdate()` function and the `print` / `begin_initial_load` statements are list items in the source, so they are kept inline.
- The source also shows the Designer and Management Console click-paths and screenshots.
- Setting `$INITLOAD` to 1 truncates the initial-load table (Mode Truncate); run it against a test dataset first.
- For ideas on consolidating initial and delta data in BigQuery the source points to "Performing large-scale mutations in BigQuery" (Google Cloud blog) and the BigQuery Data Manipulation Language documentation. BigQuery itself is covered by the `gcp-bigquery` skill.

## Related

- [sds-replication-setup.md](./sds-replication-setup.md)
- [sds-export.md](./sds-export.md)
