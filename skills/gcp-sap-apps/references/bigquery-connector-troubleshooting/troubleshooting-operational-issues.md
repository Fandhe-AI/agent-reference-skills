---
source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/troubleshooting
---

# Common operational issues: rate limits, missing or extra records, schema mismatch, invalid data, SE16 differences, NULL fields

Causes and resolutions for issues that occur after the initial setup of the BigQuery Connector for SAP (version 2.15, latest), plus the table update rate-limit error.

## Signature / Usage

### `403 - Exceeded rate limits: too many table update operations for this table.`

BigQuery table updates are temporarily blocked because you hit the BigQuery rate limit (https://docs.cloud.google.com/sap/docs/bq-connector/latest/planning#bq-quotas). Cause: usually multiple replication mass transfer IDs for the same table in your SAP SLT system. If they define the table differently (for example field types or descriptions), they race to change the table definition, and the continuous conflicting attempts exceed the limit. Resolution: make the field names, types, descriptions and partitioning settings exactly the same across all mass transfer IDs that replicate into the target BigQuery table. See "Troubleshoot quota and limit errors" (https://docs.cloud.google.com/bigquery/docs/troubleshoot-quotas).

### `Too many API requests per user per method for this user_method (TableService.getTable)`

The replication job failed with a BigQuery API quota limit error. Cause: for streaming data replication to BigQuery (https://docs.cloud.google.com/sap/docs/bq-connector/latest/overview#streaming-api-insert-only), the connector performs `tables.get` calls to verify table existence and retrieve schema definitions; in high-volume scenarios these can exceed the quota for the `tables.get` method. Resolution: enable table schema caching to reduce the `tables.get` calls ("Table schema caching": https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations#table-schema-caching).

### Missing records in BigQuery after SAP LT Replication Server DMIS upgrade

After upgrading to SAP LT Replication Server **DMIS 2018 SP12-SP13** or **DMIS 2020 SP08-SP09**, records can be missing:

- Records are missing in the target BigQuery table, but the SAP LT Replication Server application log shows no errors.
- With no errors, SAP LT Replication Server does not retain and retrigger the missing entries.
- Cloud Logging and SAP HTTP trace files might show `503 service unavailable` errors, which are not logged in the SAP LT Replication Server application log.

Cause: in those DMIS versions the generated code lacks the necessary error handling logic. Resolution: follow SAP Note 3631963 - Missing records in the target when using BAdi scenario (https://me.sap.com/notes/0003631963); if the note is not available in your environment, contact SAP (https://docs.cloud.google.com/sap/docs/getting-support-from-sap) to obtain it. The issue is in SAP LT Replication Server's internal handling and needs no action or fix from Google Cloud.

The source says only that `503 service unavailable` errors appear in Cloud Logging and in SAP HTTP trace files; it does not say which log resource holds them. The query below is the general BigQuery log query from the source's "BigQuery logs" section (not specific to 503) and is a starting point only; also check the SAP HTTP trace files:

```text
resource.type="bigquery_dataset"
```

### `503 - Service is unavailable Please retry`

Replication is interrupted and the application logs show `503 - Service is unavailable Please retry`. Cause: a temporary issue with the BigQuery service. Resolution: no manual intervention; SAP LT Replication Server automatically retries sending records that fail with this error. See "BigQuery error messages" (https://docs.cloud.google.com/bigquery/docs/error-messages#errortable).

### Empty source tables in SAP are not created in the BigQuery dataset

Cause: for empty source tables, SAP SLT prevents creation of the target table in BigQuery. Resolution: use the Create Table tool (streaming to BigQuery only; not supported for CDC via Pub/Sub or file-based replication to Cloud Storage; see the utilities page in category `bigquery-connector-operations`) ("Create Table tool": https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations#create-table-tool).

### Incorrect number of writes in BigQuery

The number of records written to BigQuery is higher than the number in the SAP LT Replication Server logs. Causes include transitory connection issues that make SAP LT Replication Server send records more than once, and the BigQuery table accepting only inserts, so each change to a source record becomes a separate entry in the target table. Resolution: if the difference is not extreme and BigQuery does not have fewer records than the source table, this is expected behavior. To reconcile accurately, query the BigQuery table as in "SQL queries for record counts" (https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations#query-record-counts). See also "Special considerations for ABAP sources/targets on HANA" (https://blogs.sap.com/2016/05/25/special-considerations-for-abap-sourcestargets-on-hana/).

### `/GOOG/MSG : 400 - Schema mismatch for table TABLE_NAME`

Full message: `/GOOG/MSG : 400 - Schema mismatch for table TABLE_NAME. Please delete the table from BigQuery and try again.` Cause: one of these changes was entered for an existing BigQuery table, and none can be applied to an existing table: deletion of a field; renaming of a field; change in the data type of a field; change in the partition type of a table. Resolution: to change these attributes, delete the existing table and reload the records into a new table. If the change was a mistake, back it out in SAP LT Replication Server. See "BigQuery replication configurations" (https://docs.cloud.google.com/sap/docs/bq-connector/latest/planning#bq-replication-config).

### Error messages related to invalid data

Application log message: `/GOOG/MSG/: DESCRIPTION_OF_INVALID_DATA error occurred in FIELD_NAME in record RECORD_KEYS`. Issued by BigQuery for each record with a field holding invalid data. Causes:

- The field data is not compatible with the BigQuery data type, for example a string in a field of type `DATE`, `INTEGER` or `BOOLEAN`, or an invalid date (`00/00/0000`) in a `DATE` field.
- An incorrect target data type is maintained in the field mappings in `/GOOG/SLT_SETTINGS`.

Resolution: analyze `DESCRIPTION_OF_INVALID_DATA`. `RECORD_KEYS` holds the contents of the first five fields of the record (all fields if the table has five or fewer) to identify the record. Correct incompatible data in the source table, or, for a data type mismatch, specify an appropriate data type in `/GOOG/SLT_SETTINGS` ("Data type mapping": https://docs.cloud.google.com/sap/docs/bq-connector/latest/planning#data-type-mapping).

### Field value in `SE16` / `SE16N` differs from BigQuery (or is blank)

Discrepancies: a field value shown in `SE16` or `SE16N` differs from BigQuery, or appears blank while BigQuery has a value.

Causes:

- Standard SLT behavior with SAP compatibility views: in SAP S/4HANA, tables such as `MARD`, `MARC`, `MBEW` and `MBEWH` have compatibility views (https://help.sap.com/doc/9d634180094347038e7b8c96661dc36b/3.0.11/en-US/Compatibility_Views_and_SAP_LT_Replication_Server.pdf) whose values in `SE16` / `SE16N` are calculated by joining several underlying tables. SLT does not replicate the view; it replicates each underlying table separately.
- Unconverted values sent from the database: SLT extracts the unconverted database values and sends them following your data conversion logic or the default mapping rules (https://docs.cloud.google.com/sap/docs/bq-connector/latest/planning#data-type-mapping). For example, unconverted material numbers usually have leading zeros that the conversion removes before `SE16N` displays them.

Resolution for compatibility views:

1. In the SAP GUI, execute transaction `LTRS`.
2. Select the mass transfer settings for BigQuery replication.
3. Go to **Advanced Replication Settings > Table Settings**.
4. Select the table that uses compatibility views (add it if not listed).
5. In **Processing Settings**, enter **View for Initial Load** and **View for Replication**: the compatibility view value for the table from `SE16` or `SE16N`.
6. Save the settings.

Alternatively, replicate all underlying tables of the compatibility view and join them in BigQuery with the same join conditions as the view.

To find a table's compatibility view: in `SE16` or `SE16N`, enter `DD02L` in **Search in Table**, press **Enter**, enter the table name in **Table Name** or **TABNAME**, and click **Execute**; the column **View Name** or **VIEWREF** shows the view, if any. SAP reference: SAP Note 2595627 - Accessing table from SE16/SE16N shows different results to SAP HANA database (https://launchpad.support.sap.com/#/notes/2595627).

Resolution for unconverted values: in `SE16N`, enter the table name in **Table Name**, press **Enter**, locate the row with the blank or different value, double-click it, and read the column **Value Unconverted** in the detailed view.

### Cannot maintain compatibility views in `LTRS` after upgrading SLT or the SAP source system

Cause: SAP switched the Change Data Capture (CDC) mechanism to a different value after the upgrade. Resolution: follow SAP Note 3169933 - What is report IUUC_REPL_SWITCH_REC_MCHNSM ? - SLT (https://me.sap.com/notes/3169933).

### `Failed to create proxy table TARGET_TABLE_NAME for object SOURCE_TABLE_NAME`

Seen when transferring data from SAP HANA to BigQuery. Cause: the number of characters in one or more fields of the source table exceeds the 30-character restriction set by SLT. Resolution: if key fields exceed 30 characters, the table cannot be loaded or replicated (a known SLT limitation); if other fields exceed 30 characters, create a view that maps the long field names to shorter ones. SAP reference: SAP Note 1768805 - SAP Landscape Transformation Replication Server (SLT): Non ABAP-based Sources (https://me.sap.com/notes/1768805/E).

### `NULL` fields found in replicated data in BigQuery

Cause: the **Send Uncompressed Flag** is disabled in the connector settings (the default). The connector then omits empty fields from the source records sent to BigQuery, and BigQuery initializes the omitted fields as `NULL`. Resolution: disable record compression by selecting **Send Uncompressed Flag** (the operations page describes marking the field with an `X` in this column as what "enable[s] record compression"; see Notes). This can negatively affect replication performance; for best performance avoid disabling compression at table level, and if only some fields need uncompressed data, enable the flag at field level. See "Record compression" (https://docs.cloud.google.com/sap/docs/bq-connector/latest/planning#record_compression).

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/troubleshooting (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sap/docs/bq-connector/latest/troubleshooting ("BigQuery logs" section); the operational-issues section of the source has no code block. The source does not say which resource type to query for the 503 entries.
- Source inconsistency: this page's source says to "disable record compression by selecting the Send Uncompressed Flag", while the operations page of the same documentation says "to enable record compression, mark the field with only an `X`" in the **Send Uncompressed Flag** column (https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations, retrieved 2026-11-30). The two sentences describe the same flag with opposite wording; both are kept as written, and no source settles it. Compare the effect on the NULL behavior described above when you set the flag.
- Deleting a BigQuery table and reloading, and changing `LTRS` table settings, change a running replication; try them in a non-production environment first.
- SAP Note contents are not described here (S-user login required); numbers and links are as the source writes them.
- Boundary: BigQuery quotas, tables and partitioning are covered by the gcp-bigquery skill; Cloud Logging by gcp-observability.

## Related

- [troubleshooting-overview-logging-and-support.md](./troubleshooting-overview-logging-and-support.md)
- [troubleshooting-http-ssl-and-data-errors.md](./troubleshooting-http-ssl-and-data-errors.md)
- [troubleshooting-pubsub-and-cloud-storage-errors.md](./troubleshooting-pubsub-and-cloud-storage-errors.md)
- Operations (category `bigquery-connector-operations`): https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations
- Support: https://docs.cloud.google.com/sap/docs/getting-support
