---
source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/troubleshooting
---

# Pub/Sub schema, Avro mapping and Unicode errors; Cloud Storage permission and path errors

Causes and resolutions for errors raised when the BigQuery Connector for SAP (version 2.15, latest) replicates through Pub/Sub (CDC) or writes files to Cloud Storage.

## Signature / Usage

### `/GOOG/MSG: 400 - Invalid data in message: Message failed schema validation`

Seen during CDC replication through Pub/Sub. Cause: the source data contains characters that cannot be converted into the required UTF-8 Unicode format. Resolution:

1. Update BigQuery Connector for SAP to **version 2.12** or later.
2. In the SAP GUI, enter the `/GOOG/R_SLT_SETTINGS` transaction preceded by `/n` (the source calls it a transaction here; the configuration and other troubleshooting pages open `/GOOG/R_SLT_SETTINGS` as a report via `SE38`; see Notes):

```text
/n/GOOG/R_SLT_SETTINGS
```

3. In the **Google Cloud Partner** field, select **BigQuery via Pub/Sub** (the migration page of the same documentation names the option **BigQuery CDC via Pub/Sub**; see Notes).
4. In the **Mass Transfer ID** field, select the failing mass transfer ID and click **Display**.
5. Select the table for which replication is failing and click **Display** to autopopulate the field mappings.
6. Review the field mappings and make sure the **AVRO type** is maintained as **string** for any fields that can contain special characters.
7. Click **Save**.
8. If a Pub/Sub schema already exists for the table, delete it: the connector cannot overwrite the existing schema definition with the new field types (https://docs.cloud.google.com/pubsub/docs/delete-schema).
9. In transaction `LTRC`, restart the replication for the table.

Repeat the procedure for each table that fails replication.

### `/GOOG/MSG : 400 - Schema mismatch for table TABLE_ID. Please delete the schema from Pub/Sub and try again.`

Cause: the existing Pub/Sub schema for the table does not match the schema derived from the SAP table definition, or the time partitioning settings of the two schemas are inconsistent. Resolution: delete the existing schema for the table from Pub/Sub (https://docs.cloud.google.com/pubsub/docs/delete-schema), then rerun the replication; the system recreates the schema from the SAP table definition.

### `/GOOG/MSG : 400 - Compatibility checking failed to commit a schema revision for (schema="SCHEMA_NAME"). (reason="Revision is incompatible with previous revision: SCHEMA_NAME. Failed with error").`

Cause: Pub/Sub rejected the new schema revision because it is incompatible with the previous one. Resolution: make sure the schema changes in `/GOOG/SLT_SETTINGS` are compatible (https://docs.cloud.google.com/pubsub/docs/bigquery#schema_compatibility) with the Avro schema in Pub/Sub, and verify the Avro field mappings follow the Avro Schema Resolution (https://avro.apache.org/docs/++version++/specification/#schema-resolution).

### `/GOOG/MSG : 429 - You have exceeded your revisions per schema quota (schema="SCHEMA_NAME").`

Cause: the Pub/Sub schema exceeded the maximum allowed number of revisions. Resolution: delete unused existing schema revisions, or delete the entire schema, and then configure a new schema in `/GOOG/SLT_SETTINGS`. See "Manage Pub/Sub schema for table structure changes" (https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations#handle-pubsub-schema-changes).

### `/GOOG/MSG : 400 - Incompatible schema type for field FIELD_NAME: AVRO_TYPE vs. BQ_TYPE`

Cause: the data type mapping of a field between the Avro schema and the BigQuery target table schema is incompatible. Resolution: in `/GOOG/SLT_SETTINGS`, fix the field mappings so the Avro and BigQuery data types are compatible ("Customize the default field mapping": https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-with-bq-storage-write-api#field-mapping; schema compatibility between Avro types and BigQuery data types: https://docs.cloud.google.com/pubsub/docs/bigquery#schema_compatibility), then rerun the replication.

### `/GOOG/SLT : 461 - Unicode Conversion Issue: ERROR_TEXT`

Message as the source writes it: `/GOOG/SLT : 461 - Unicode Conversion Issue:ERROR_TEXT`. Cause: with CDC and Pub/Sub, the source data contains characters that cannot be converted into the required UTF-8 Unicode format. Resolution: identify and correct the unprocessed records.

1. Identify the data that did not replicate from the unprocessed records captured in the SLT logging table: execute `LTRC`, open the mass transfer ID of the affected replication, go to the **Expert Functions** tab, and select **View Unprocessed Logging Table Records**.
2. Examine the displayed records to validate the data.
3. Correct the corrupted or unconvertible data directly in the source SAP table.

### Replication to Cloud Storage fails due to permission error or invalid path

File-based replication to Cloud Storage fails with a `403` error, for example:

- `/GOOG/MSG : 403 - SERVICE_ACCOUNT_NAME does not have storage.objects.create access to the Google Cloud Storage object.`
- `/GOOG/MSG : 403 - SERVICE_ACCOUNT_NAME does not have storage.buckets.get access to the Google Cloud Storage bucket.`

Causes:

- Insufficient permissions: the IAM service account the connector uses lacks the roles to verify the bucket's existence or upload the JSON files.
- Missing infrastructure: the Cloud Storage URI in the **Cloud Storage URI** field of `/GOOG/SLT_SETTINGS` does not exist. The connector does not create Cloud Storage buckets or folders.

Resolution, IAM roles:

1. Verify that the service account in your Client Key configuration has these roles for the target bucket:
   - **Storage Object Creator** (`roles/storage.objectCreator`): required to upload the JSON files.
   - **Storage Viewer** (`roles/storage.viewer`): required to verify the existence of the bucket and folder structure.
   - A role that grants `storage.buckets.get` for the bucket check, such as Storage Legacy Bucket Reader (`roles/storage.legacyBucketReader`) on the target bucket, which grants `storage.buckets.get` (Storage Bucket Viewer, `roles/storage.bucketViewer`, also grants it but is in Beta); neither role above grants it.
2. If a role is missing, grant it ("Grant or revoke multiple IAM roles using the Google Cloud console": https://docs.cloud.google.com/iam/docs/manage-access-service-accounts#multiple-roles-console).
3. Restart the replication.

Resolution, Cloud Storage path:

1. In the Cloud Storage **Buckets** page of the Google Cloud console, confirm that the bucket name and the entire folder hierarchy exactly match the path entered in `/GOOG/SLT_SETTINGS`.
2. If any part of the path is missing, manually create the bucket or folders so they exactly match the **Cloud Storage URI** value ("Create a bucket": https://docs.cloud.google.com/storage/docs/creating-buckets; "Create and manage folders": https://docs.cloud.google.com/storage/docs/create-folders).
3. Restart the replication.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/troubleshooting (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the first issue above says to enter `/n/GOOG/R_SLT_SETTINGS` as a transaction, while the `418` RFC resolution in the same troubleshooting source (see the configuration-and-authorization page) opens `/GOOG/R_SLT_SETTINGS` as a report via `SE38`. Both are kept as written; if the transaction is not available, try the `SE38` route.
- Source inconsistency: this page's source names the **Google Cloud Partner** option **BigQuery via Pub/Sub**, while the migration source (https://docs.cloud.google.com/sap/docs/bq-connector/latest/migration, retrieved 2026-11-30) names it **BigQuery CDC via Pub/Sub**. Both are kept as written; use the entry shown in your system's list.
- The `/n/GOOG/R_SLT_SETTINGS` entry is the source's indented command line, shown as a fenced text block.
- Deleting a Pub/Sub schema and editing mass transfer field mappings affect a running replication; try them in a non-production environment first.
- Boundary: Pub/Sub schemas are covered by the gcp-messaging-workflows skill; IAM roles on Cloud Storage (`roles/storage.objectCreator`, `roles/storage.viewer`) and Cloud Storage buckets by gcp-storage; service accounts by gcp-foundation.
- Corrected from the official docs: the source resolves a `storage.buckets.get` 403 with Storage Object Creator and Storage Viewer, but neither role includes `storage.buckets.get` (see the `storage` IAM page of the gcp-storage skill); the list adds a role that grants it.

## Related

- [troubleshooting-http-ssl-and-data-errors.md](./troubleshooting-http-ssl-and-data-errors.md)
- [troubleshooting-operational-issues.md](./troubleshooting-operational-issues.md)
- [troubleshooting-configuration-and-authorization-errors.md](./troubleshooting-configuration-and-authorization-errors.md)
- Operations (category `bigquery-connector-operations`): https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations#handle-pubsub-schema-changes
