---
source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-with-bq-storage-write-api
---

# Mass transfer configuration with /GOOG/SLT_SETTINGS

Creating the mass transfer configuration in the custom transaction `/GOOG/SLT_SETTINGS` for the three replication paths of the BigQuery Connector for SAP: general attributes (`/GOOG/BQ_MASTR`), table attributes (`/GOOG/BQ_TABLE`) including the Pub/Sub attributes of CDC replication, and the field mapping (`/GOOG/BQ_FIELD`). Prerequisites and the `LTRC` configuration are in [replication-config-prerequisites-and-ltrc.md](./replication-config-prerequisites-and-ltrc.md).

## Signature / Usage

### Select the initial mass transfer options

1. In the SAP GUI, enter the `/GOOG/SLT_SETTINGS` transaction preceded by `/n`:

```text
/n/GOOG/SLT_SETTINGS
```

2. In the **Google Cloud Partner** drop-down select the value for your path (table below).
3. In the **Settings Table** drop-down of the launch screen select **Mass Transfers**. For a new mass transfer leave **Mass Transfer Key** blank.
4. Click the **Execute** icon. The **Settings Maintenance - Mass Transfers** screen (BigQuery or Cloud Storage) displays.

### Specify the general attributes

Click **Append Row** and fill the fields of the first table below. Click **Save**: a record is appended to `/GOOG/BQ_MASTR` and **Changed By**, **Changed On** and **Changed At** are populated. Click **Display Table** to show the new record followed by the table attribute entry panel.

### Specify the table attributes

Click **Append row**, fill the fields of the second table below, then **Save**. The record is stored in `/GOOG/BQ_TABLE`. Click **Display Fields** to verify; the field mapping (or field definitions) panel follows.

If **Is Setting Active Flag** is not selected for the table attributes, the connector creates the BigQuery table with the name of the SAP source table, the default chunk size and no partitioning.

### Customize the default field mapping

Change the default data types for timestamps, booleans and hexadecimal values so that the target reflects the source; you can edit in the SAP GUI or export the mapping to a spreadsheet or text file for editing without access to SAP LT Replication Server (see "Edit field mapping in a CSV file", https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations#edit-field-definitions-in-csv).

1. In the **Fields** page of `/GOOG/SLT_SETTINGS`, display the default field mappings of the mass transfer.
2. CDC replication through Pub/Sub only: edit the target Avro type in the **AVRO type** column (click the **Avro type** field of the row, select the type, confirm, **Save**).
3. Edit the target data types in the **External Data Element** column (click the field of the row, select the type in the dialog, confirm, **Save**), as in the conversion table below.
4. If the **Custom Names** flag is specified, edit the target field names in **Temporary Field Name**; values override the names shown in **External Field Name**.
5. Edit the target field descriptions in **Field Description** (BigQuery paths).
6. After all changes and externally edited values are uploaded, confirm **Is Setting Active Flag** is selected; if not, the connector creates target tables (or JSON files) with default values. **Save**. The changes are stored in `/GOOG/BQ_FIELD`.

### Change record compression at field level (streaming data replication)

By default the connector compresses records by omitting empty fields, which are initialized with `null` in BigQuery. To replicate some empty fields with their initial values while keeping compression, in the **Fields** page select **Send Uncompressed Flag** for those fields and **Save**.

## Options / Props

### Google Cloud Partner value by path

| Replication path | Value |
|---|---|
| Streaming data replication | **BigQuery** |
| CDC replication through Pub/Sub | **BigQuery CDC via Pub/Sub** |
| File-based replication to Cloud Storage | **Cloud Storage** |

### General attributes (`/GOOG/BQ_MASTR`)

| Field | Applies to | Description |
|---|---|---|
| Mass Transfer Key | all | Name of the transfer; becomes the primary key of the mass transfer |
| Mass Transfer ID | all | Three-digit ID generated when the `LTRC` replication configuration was created |
| Use Custom Names Flag | all | Use the labels or short descriptions of the source fields as target field names (BigQuery column names or JSON field names); see Default naming options for fields in the planning guide |
| Extra Fields Flag | streaming, CDC | Stores the type of change that triggered an insert and enables validation of record counts between the source table, SAP LT Replication Server statistics and the BigQuery table; adds columns to the BigQuery schema |
| Extra Fields Flag | Cloud Storage | Enabled by default and cannot be deselected; ensures the timestamps required for downstream deduplication in BigQuery are always captured in the JSON files |
| Break at First Error Flag | streaming, CDC | Stops sending data when a record with a data error is encountered; checked by default, recommended to leave checked (https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations#break-flag) |
| Dynamic Chunk Size Flag | all | Optional; automatically reduces the chunk size when the byte size of a chunk exceeds the maximum byte size for HTTP requests accepted by BigQuery (streaming), Pub/Sub (CDC) or Cloud Storage (https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations#dynamic-chunk-size) |
| Skip Invalid Records Flag | streaming, CDC | Skips a record with a data error and continues inserting; recommended to leave unchecked (https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations#skip-flag) |
| Google Cloud Key Name | all | Name of the client key in `/GOOG/CLIENT_KEY`; the Google Cloud Project Identifier is retrieved from it automatically |
| BigQuery Dataset | streaming, CDC | Target BigQuery dataset for the replicated SAP data |
| Is Setting Active Flag | all | Enables the mass transfer configuration |

### Table attributes (`/GOOG/BQ_TABLE`)

| Field | Applies to | Description |
|---|---|---|
| SAP Table Name | all | Source SAP table |
| External Table Name | streaming | Target BigQuery table; created with this name if it does not exist (BigQuery table naming: https://docs.cloud.google.com/bigquery/docs/tables#table_naming) |
| External Table Name | CDC | Target BigQuery table; if it does not exist the connector creates it in line with the SAP table definition and defines primary keys to enable `UPSERT` or `DELETE`; composite primary keys of up to 16 columns |
| Send Uncompressed Flag | streaming | Sends uncompressed data for all fields of the table; empty fields keep the values they are initialized with in the source; not recommended for performance, use the field-level flag instead |
| Send Uncompressed Flag | CDC | Skip it; record compression is not supported |
| Chunk Size | streaming | Optional; default 10,000 records; can be increased up to 50,000, the maximum BigQuery allows |
| Chunk Size | CDC | Optional; default 1,000 records, the maximum number Pub/Sub allows |
| Chunk Size | Cloud Storage | Optional; default 50,000 records |
| Partition Type | streaming, CDC | Optional; increment of time for partitioning: `HOUR`, `DAY`, `MONTH` or `YEAR` |
| Partition Field | streaming, CDC | Optional; field of the target table that contains a timestamp for partitioning; requires **Partition Type** |
| Cloud Storage URI | Cloud Storage | Full path of the target bucket and folder: `BUCKET_NAME/FOLDER_NAME` or `gs://BUCKET_NAME/FOLDER_NAME`; must not exceed 255 characters |
| Is Setting Active Flag | all | Enables the table attributes |

### Pub/Sub attributes (CDC replication through Pub/Sub)

| Field | Description |
|---|---|
| Repl CPS | Replication Cloud Pub/Sub; enables CDC replication. If cleared the connector uses streaming data replication and the Pub/Sub fields are disabled |
| Pub/Sub Schema | Name of the Pub/Sub schema; the connector creates it, or updates an existing Avro schema, to match the SAP table definition |
| Pub/Sub Topic | Name of the topic where messages are published; created automatically |
| Pub/Sub Subscription | Name of the BigQuery subscription that consumes the topic and writes to BigQuery; created automatically and linked to the topic |
| Dead Letter Queue | Name of the manually created dead-letter topic that receives messages Pub/Sub fails to write to BigQuery |
| Act. CDC | Activate CDC. The system validates that the BigQuery table has primary keys and creates them from the SAP table definition if missing; incompatible changes such as a primary key deleted from the SAP source are flagged |
| Cache Val | Cache Validation; optimizes initial loads: Google Cloud pipeline validations run at intervals and results are cached, with data sent directly to Pub/Sub (https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations#cache-validations). Do not select it for replication mode |

### Default data type changes

| Data | Change | Applies to |
|---|---|---|
| Timestamps | `NUMERIC` to `TIMESTAMP` or `TIMESTAMP (LONG)` | all (External Data Element) |
| Booleans | `STRING` to `BOOLEAN` | all; CDC also in the **AVRO type** column |
| Hexadecimals | `STRING` to `BYTES` | all; CDC also in the **AVRO type** column |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-with-bq-storage-write-api (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-with-bq-streaming-api (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-gcs-file-replication (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The CDC guide's dynamic chunk size step refers to the "maximum byte size for HTTP requests that Pub/Sub accepts"; the streaming guide refers to BigQuery and the Cloud Storage guide to Cloud Storage.
- Not configuring a dead-letter topic can result in data loss that you cannot recover (source warning).
- For SAP source tables with large records and many fields (for example `MSEG`, `ACDOCA`, `MATDOC`) a lower chunk size might be needed; chunk errors can also be handled with dynamic chunk size (see the planning guide).
- For CDC replication through Pub/Sub, the record compression feature is not supported; the source gives no Send Uncompressed Flag step for Cloud Storage.
- Changing the `Break at First Error Flag` or `Skip Invalid Records Flag` changes whether bad records are dropped or stop the transfer; keep the recommended defaults unless you accept data loss.
- The source also shows SAP GUI screens and the Google Cloud console BigQuery dataset page; these forms are omitted.
- Boundary: BigQuery tables, partitioning and primary keys are covered by the gcp-bigquery skill; Pub/Sub topics, schemas and subscriptions by gcp-messaging-workflows.

## Related

- [replication-config-prerequisites-and-ltrc.md](./replication-config-prerequisites-and-ltrc.md)
- [replication-config-token-caching-and-validation.md](./replication-config-token-caching-and-validation.md)
