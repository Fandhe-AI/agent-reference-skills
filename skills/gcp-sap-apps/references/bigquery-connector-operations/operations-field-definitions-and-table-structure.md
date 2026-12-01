---
source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations
---

# Edit field definitions in CSV, table structure changes and Pub/Sub schema revisions

How to export, edit and upload the default field definitions as CSV outside SAP LT Replication Server, and how to change the structure of an SAP source table (add or delete a column, change a column data type) while an `LTRC` replication is running, including the Pub/Sub schema revision limit for CDC replication.

## Signature / Usage

### Edit field definitions in a CSV file

Rules: do not modify the **SAP Table Name** and **SAP Field Name** columns; in **Send Uncompressed Flag** mark a field with only `X` to send it uncompressed (record compression off for that field: an empty field is sent with its initial value instead of being omitted), otherwise leave it blank (not applicable for file-based replication to Cloud Storage). The source of this page words the flag the other way round; see Notes.

1. Run `/GOOG/SLT_SETTINGS`. On **SLT Settings Maintenance** set **Google Cloud Partner** to your replication option, **Settings Table** to **Fields**, **Mass Transfer Key** to the mass transfer, and **Table Name** blank (all tables) or a table name; leave other fields blank. Click **Execute**.
2. Hide all columns except SAP Table Name, SAP Field Name, Avro Type (CDC through Pub/Sub), External Data Element, External Field Name, Field Description (not for Cloud Storage) and Send Uncompressed Flag (not for Cloud Storage).
3. Click **Export**, select **Spreadsheet** or **Local file** (the source recommends **Text with tabs** for easy CSV conversion), and click the **Checkmark** icon.
4. Convert to CSV (save a spreadsheet as CSV; modify other formats). Example from the source:

```text
SAP Table,SAP Field Name,AVRO Type,External Data Element,External Field Name,Field Description, Send Uncompressed Flag
SAP_TABLE_NAME,SAP_FIELD_NAME1,AVRO_TYPE,EXTERNAL_DATA_ELEMENT,EXTERNAL_FIELD_NAME,FIELD_DESCRIPTION, SEND_UNCOMPRESSED_FLAG
SAP_TABLE_NAME,SAP_FIELD_NAME2,AVRO_TYPE,BIGQUERY_DATA_TYPE,BIGQUERY_FIELD_NAME2,BIGQUERY_FIELD_DESCRIPTION2, SEND_UNCOMPRESSED_FLAG2
SAP_TABLE_NAME,SAP_FIELD_NAME3,AVRO_TYPE,BIGQUERY_DATA_TYPE,BIGQUERY_FIELD_NAME3,BIGQUERY_FIELD_DESCRIPTION3, SEND_UNCOMPRESSED_FLAG3
```

5. Upload: run `/GOOG/SLT_SETTINGS`, set **Settings Table** to **Fields**, set **Mass Transfer Key**, select **Upload from file**, click **Execute**, select the CSV in **Select File to Upload**, click **Open** (click **Allow** on a security warning), click **Save**, and compare the CSV values with those displayed by SAP LT Replication Server.

### Add a column to a source table

1. Add the column to the source table; the replication status changes to `Load/Replication blocked`.
2. In your SLT system, reset the replication status in `LTRC` (SAP Note 2204955 - SLT tables are in status 'Load /Replication blocked': https://launchpad.support.sap.com/#/notes/2204955).
3. Add, update or delete an entry in the source table.
4. Validate the replication result in BigQuery.

### Delete a column from a source table

1. In `LTRC`, suspend the replication.
2. Delete the column in the source table; the existing SLT triggers are deleted or become inconsistent.
3. For CDC replication through Pub/Sub, manually delete the column from the target Pub/Sub schema by creating a new revision (https://docs.cloud.google.com/pubsub/docs/commit-schema-revision#console).
4. In BigQuery, delete the column from the target table (https://docs.cloud.google.com/bigquery/docs/managing-table-schemas#delete_a_column).
5. In `LTRC`, resume the replication.
6. Recreate the SLT triggers (SAP Note 2254376 - SLT trigger(s) in an inconsistent state: https://launchpad.support.sap.com/#/notes/0002254376).
7. If the status is `Load /Replication blocked`, reset it in `LTRC` (SAP Note 2204955).
8. Clear the logs, if any.
9. Add, update or delete an entry in the source table, then validate the result in BigQuery.

### Change the data type of an existing column

A change is compatible when the old and new SAP types map to the same BigQuery type and therefore the same Pub/Sub Avro type; for example `INT1` to `INT2` (both map to BigQuery `INTEGER`, Avro `int`).

Compatible: change the type in the source system (triggers are deleted or become inconsistent); recreate the SLT triggers (SAP Note 2254376); reset `Load /Replication blocked` in `LTRC` if needed (SAP Note 2204955); clear the logs; add, update or delete a source entry; validate in BigQuery.

Non-compatible:

1. In `LTRC`, stop the replication.
2. For CDC through Pub/Sub, delete the target schema, BigQuery subscription and Pub/Sub topic in Pub/Sub.
3. In BigQuery, delete the target table.
4. Change the data type in the source system.
5. In `LTRC`, start the replication.

### Manage the Pub/Sub schema for table structure changes

Each structure change creates a new Pub/Sub schema revision, and it might take a few minutes to take effect with no data loss. Pub/Sub allows a maximum of 20 schema revisions per topic. At the limit, the SLT logs show errors such as `/GOOG/MSG : 429 - You have exceeded your revisions per schema quota (schema = SCHEMA_NAME)` and `Cannot create more schema revisions`, the replication status for affected tables might change to "Load/Replication blocked", and Pub/Sub reports that the schema cannot be updated. Then either delete unused old revisions (https://docs.cloud.google.com/pubsub/docs/delete-schema-revision), or create a new schema: stop replication in `LTRC`; update the **Pub/Sub Schema** field in the table attributes with a new schema name; start replication in `LTRC` (the connector creates the new schema from the source table definition); after verification delete the old schema.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: this page's source says to mark the **Send Uncompressed Flag** column with `X` "to enable record compression", while the troubleshooting page says "disable record compression by selecting the Send Uncompressed Flag" (https://docs.cloud.google.com/sap/docs/bq-connector/latest/troubleshooting, retrieved 2026-11-30). Corrected from the official docs: the body follows the troubleshooting page and the mass transfer configuration page of the bigquery-connector-config category, where selecting the flag sends empty fields with their initial values (no compression).
- Stopping and starting replication reloads the records into BigQuery (source note, for both the non-compatible type change and the new-schema procedure).
- These steps change a running SLT replication and delete Pub/Sub and BigQuery objects; try them in a non-production system first. SAP Note contents are not described here because they need an S-user login.
- Related blog post cited by the source: https://medium.com/google-cloud/bigquery-connector-for-sap-handle-table-structure-changes-like-a-pro-b17dd151ce69.
- Boundary: BigQuery table schemas are covered by the gcp-bigquery skill; Pub/Sub schemas, topics and subscriptions by gcp-messaging-workflows.

## Related

- [operations-error-handling-and-enhancements.md](./operations-error-handling-and-enhancements.md)
- [operations-utilities-create-table-and-field-conversion.md](./operations-utilities-create-table-and-field-conversion.md)
- Troubleshooting (category `bigquery-connector-troubleshooting`): https://docs.cloud.google.com/sap/docs/bq-connector/latest/troubleshooting
- Config (category `bigquery-connector-config`): https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-with-bq-storage-write-api#field-mapping
