---
source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/planning
---

# Planning: target table, field and data type properties

Properties you define in the `/GOOG/SLT_SETTINGS` transaction for the targets of the BigQuery Connector for SAP: BigQuery table properties (naming, extra fields, partitioning), field names and the default SAP-to-BigQuery data type mapping (with the Pub/Sub Avro step for CDC replication), and the Cloud Storage bucket and JSON conversion properties.

## Signature / Usage

### BigQuery table properties

When you configure replication in `/GOOG/SLT_SETTINGS` you can set the table name, the default naming option for fields, extra fields to capture record changes and enable record count queries, and table partitioning.

Default naming for fields: by default the connector uses the names of the source fields. Specify the **Custom Names** flag in the table creation attributes of the mass transfer to use the labels and descriptions instead (stored in the `/GOOG/BQ_MASTR` configuration table). Names are modified to conform to the BigQuery naming convention. Before a table is created you can edit field names in the field mapping screen; with the flag set, the names the connector will use appear in the **External Field Name** column. They are built from the *medium* field label of each source field; if none, the *short description*; if none, the shortest specified label; if nothing is specified, the name of the source field.

Extra fields: specify the **Extra Fields Flag** in `/GOOG/SLT_SETTINGS` to capture the type of change that triggered replication and to query record counts for comparison with SAP LT Replication Server or source table counts. The setting is stored in `/GOOG/BQ_MASTR`; the added columns are in the first table below (example queries: https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations#query-replicated-records, #query-loaded-records, #query-total-records).

Table partitioning: tables can be partitioned by a timestamp field of the source table (time-unit column-partitioned) or by insertion time (ingestion-time partitioned). Enable it with the **Partition Type** field in `/GOOG/BQ_TABLE` (granularity hour, day, month or year). For a source timestamp, enter the field name in **Partition Field**. For ingestion time leave **Partition Field** blank; the connector creates a field in the target table to store the insertion time.

### Field properties (BigQuery)

By default the field names and data types of the SAP source table are used. Before the table is created you can customize field names or change the BigQuery data type. Edit the generated name in the **Temporary Field Name** column of the field definitions screen; if you leave it blank the source field name is used. On **Save** the connector validates the value, applies BigQuery naming conventions and saves to `/GOOG/BQ_FIELD`; pressing **Enter** validates without saving.

To let BigQuery data engineers edit names, data types and descriptions without SAP access, save the default definitions to a spreadsheet or text file, edit, convert to comma-separated values (CSV) and upload the CSV with `/GOOG/SLT_SETTINGS` (https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations#edit-field-definitions-in-csv).

The BigQuery naming convention uses only lowercase letters, numbers and underscores and is applied to any value used as a target field name. For example `FIELD-@#!*123` becomes `field_123` (https://docs.cloud.google.com/bigquery/docs/schemas#column_names).

### Data type mapping

The connector assigns BigQuery types from the *SAP type kind* or *SAP data type* of the source field. For CDC replication through Pub/Sub, SAP types are first converted to Pub/Sub Avro types when sending to the topic, then Pub/Sub assigns the final BigQuery types when streaming through the BigQuery subscription; the Avro types and the BigQuery types must be compatible (https://docs.cloud.google.com/pubsub/docs/bigquery#schema_compatibility). Before the table is created you can change the defaults in the field mapping screen (stored in `/GOOG/BQ_FIELD`).

Types that need handling (BigQuery target; the Cloud Storage target is analogous, see below):

- Booleans: SAP uses `CHAR`, mapped to `STRING` by default. Change boolean fields from `STRING` to `BOOLEAN` before the table is created.
- Timestamps: SAP uses `P` (packed decimal) or `DEC`, mapped to `NUMERIC` by default. Change timestamp fields to `TIMESTAMP` or `TIMESTAMP (LONG)` before the table is created.
- `X` SAP type kind: hexadecimal, `RAW`, `RAWSTRING` or `LRAW`, mapped to `STRING` by default; change to `BYTES` if needed. When `X` represents an integer (`INT1`, `INT2`, `INT4`, `INT8`) the connector assigns `INTEGER`.
- `y` SAP type kind: byte string, `RAW`, `RAWSTRING` or `LRAW`, mapped to `STRING` by default; change to `BYTES` if needed.
- `LRAW`: stored in BigQuery as `Base64` encoded strings. For CDC replication through Pub/Sub the connector converts `LRAW` fields to `UTF-8` before sending to Pub/Sub but still stores `Base64` in BigQuery; the conversion considers only the initial bytes indicated by the preceding length column (`INT2` or `INT4`), as in SAP standards (https://help.sap.com/doc/saphelp_snc70/7.0/en-US/cf/21f2e5446011d189700000e8322d00/content.htm?no_cache=true).

### Cloud Storage target (file-based replication)

Bucket and folder: the destination is a Cloud Storage URI in the format `BUCKET_NAME/FOLDER_NAME` or `gs://BUCKET_NAME/FOLDER_NAME`. The full path to the target bucket and folders must not exceed 255 characters.

Field definitions: by default the SAP field names and types are the field definitions of the JSON files; customize names in **Temporary Field Name** (blank uses the source field name; **Save** validates and saves to `/GOOG/BQ_FIELD`) or via CSV as above. Booleans must be changed manually to `BOOLEAN` and timestamps to `TIMESTAMP` before the files are delivered. `X` and `y` type kinds map to `STRING` by default (change to `BYTES` if needed; integers represented by `X` map to `INTEGER`); `LRAW` is stored as `Base64` encoded strings in the JSON files. Details: https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-gcs-file-replication#field-definitions.

Snippet taken from https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-with-bq-streaming-api (the transaction is entered preceded by `/n`):

```text
/n/GOOG/SLT_SETTINGS
```

## Options / Props

### Extra fields added by the Extra Fields Flag

| Field name | Data type | Description |
|---|---|---|
| `operation_flag` | `STRING` | Type of change in the source table that triggered the load or replication of the record. Records inserted in replication mode have `I`, `U` or `D`; records inserted in initial load mode have `L` |
| `is_deleted` | `BOOLEAN` | When `true`, the source record was deleted from the source table; use it to count only records that have not been deleted |
| `recordstamp` | `TIMESTAMP` | Time at which SAP LT Replication Server sent the record to BigQuery; to count unique records query only the most recently inserted instance of each record |

### Default data type mapping to BigQuery

| SAP type kind | SAP data type | BigQuery data type | Pub/Sub Avro data type | Notes |
|---|---|---|---|---|
| `b` (1 byte integer) `s` (2 byte integer) `I` (4 byte Integer) `8` (8 byte integer) | `INT1` `INT2` `INT4` `INT8` | `INTEGER` | `INT` | |
| `F` (float) | `FLTP` | `FLOAT` | `FLOAT` | |
| `P` (packed) | `CURR` `DEC` `QUAN` | `NUMERIC` | `DOUBLE` | By default `P` is mapped to `NUMERIC` and converted to a number in the external format |
| `a` (decimal floating number, 16 places) | `DECFLOAT16` | `NUMERIC` | `DOUBLE` | |
| `e` (decimal floating number, 16 places) | `DECFLOAT34` | `NUMERIC` | `DOUBLE` | |
| `N` (numeric) | `NUMC` | `STRING` | `STRING` | |
| `X` (hexadecimal) `y` (byte string) | `RAW` `RAWSTRING` `LRAW` | `STRING` | `STRING` | If the type kind is `X` but the data-type name covers pattern `'INT*'` (`INT1`, `INT2`, `INT4`), the source data element is replaced with a new data element `TYPINT8` with `TYPEKIND '8'`, mapped to `INTEGER` |
| `C` (character) `g` (character string) `?` (csequence) `&` (clike) | `CHARSTRING` | `STRING` | `STRING` | |
| `D` (date) | `DATS` | `DATE` | `STRING` | |
| `T` (time) | `TIMS` | `TIME` | `STRING` | |

### Default data type conversion to JSON (Cloud Storage)

| SAP type kind | SAP data type | JSON representation | Notes |
|---|---|---|---|
| `b` (1 byte integer) `s` (2 byte integer) `I` (4 byte Integer) `8` (8 byte integer) | `INT1` `INT2` `INT4` `INT8` | `INTEGER` | |
| `F` (float) | `FLTP` | `FLOAT` | |
| `P` (packed) | `CURR` `DEC` `QUAN` | `NUMERIC` | By default `P` is converted to a numeric value in the JSON files |
| `a` (decimal floating number, 16 places) | `DECFLOAT16` | `NUMERIC` | |
| `e` (decimal floating number, 16 places) | `DECFLOAT34` | `NUMERIC` | |
| `N` (numeric) | `NUMC` | `STRING` | |
| `X` (hexadecimal) `y` (byte string) | `RAW` `RAWSTRING` `LRAW` | `STRING` | If the type kind is `X` but the data-type name covers pattern `'INT*'` (`INT1`, `INT2`, `INT4`), the source data element is replaced with `TYPINT8` with `TYPEKIND '8'`, so the field is converted to a numeric value in the JSON files |
| `C` (character) `g` (character string) `?` (csequence) `&` (clike) | `CHARSTRING` | `STRING` | |
| `D` (date) | `DATS` | `DATE` | |
| `T` (time) | `TIMS` | `TIME` | |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/planning (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-with-bq-streaming-api (the planning source contains no fenced code).
- The source says the `X` and `y` kinds map to `STRING` "in the source BigQuery table" (and "in the target JSON files" for Cloud Storage); the intended target is the target BigQuery table.
- Customizing target field names with **Custom Names** in a Cloud Storage replication is described in https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-gcs-file-replication#field-definitions.
- Boundary: BigQuery tables, partitioning, schemas and column naming are covered by the gcp-bigquery skill; Pub/Sub Avro schema compatibility by gcp-messaging-workflows.

## Related

- [planning-performance.md](./planning-performance.md)
- [planning-transactions-language-licensing.md](./planning-transactions-language-licensing.md)
- [overview-and-installation.md](./overview-and-installation.md)
