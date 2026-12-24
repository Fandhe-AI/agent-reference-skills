---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-toolkit-for-sap-overview
---

# BigQuery Toolkit for SAP: target table properties, field names and data type mapping

When you configure replication in the BigQuery Data Transfer module (on-premises or any cloud edition v1.16), you can specify settings that apply when the toolkit creates the target table in BigQuery: table name, the default naming option for fields, extra fields to capture record changes and enable record count queries, and table partitioning. By default the toolkit uses the field names and data types of the SAP source table; before the target table is created you can customize field names or change the BigQuery data type.

## Signature / Usage

### Edit the field map outside the SAP system

Before you create a target BigQuery table you can save the default data types, names and descriptions of the target fields to a spreadsheet or text file, so that BigQuery data engineers or administrators can edit them without access to your SAP server. After editing, convert the file to CSV and upload it by using the custom transaction `/GOOG/BQTR_SETTINGS`:

1. Create a spreadsheet or text file with the default field mappings.
2. Edit the values.
3. Convert the file to CSV format.
4. In the **BigQuery Data Transfer: Settings Maintenance** screen, upload the CSV file.

CSV layout (the operations page says an `X` in the **Send Uncompressed Flag** column enables record compression, whereas the flag in the field mapping sends the field uncompressed; see Notes):

```text
SAP Table,SAP Field Name,External Data Element,External Field Name,Field Description, Send Uncompressed Flag
SAP_TABLE_NAME,SAP_FIELD_NAME1,BIGQUERY_DATA_TYPE,BIGQUERY_FIELD_NAME1,BIGQUERY_FIELD_DESCRIPTION1, SEND_UNCOMPRESSED_FLAG1
SAP_TABLE_NAME,SAP_FIELD_NAME2,BIGQUERY_DATA_TYPE,BIGQUERY_FIELD_NAME2,BIGQUERY_FIELD_DESCRIPTION2, SEND_UNCOMPRESSED_FLAG2
SAP_TABLE_NAME,SAP_FIELD_NAME3,BIGQUERY_DATA_TYPE,BIGQUERY_FIELD_NAME3,BIGQUERY_FIELD_DESCRIPTION3, SEND_UNCOMPRESSED_FLAG3
```

### Default naming options for fields

By default the toolkit uses the names of the source fields. To use the labels and descriptions of the source fields instead, specify the **Custom Names** flag in the table creation attributes of the mass transfer configuration in `/GOOG/BQTR_SETTINGS` (stored in the `/GOOG/BQTR_MASTR` configuration table). The names the toolkit will use are shown in the **External Field Name** column of the field mapping screen. The toolkit creates them from the *medium* field label of each source field; if no medium label is specified, the *short description* is used; if that is not specified either, the shortest specified label is used; if nothing is specified, the name of the source field is used. Before the table is created you can edit the names in the **Temporary Field Name** column (stored in `/GOOG/BQTR_FIELD`); leaving it blank makes the toolkit use the name of the source field. On **Save** the toolkit validates the value and applies BigQuery naming conventions; pressing **Enter** validates without saving.

The BigQuery naming convention for fields uses only lowercase letters, numbers and underscores; for example `FIELD-@#!*123` becomes `field_123`.

### Table partitioning

Tables can be partitioned by a timestamp field in the source table (*time-unit column-partitioned* table) or by the time at which records are inserted (*ingestion-time partitioned* table). Enable partitioning by specifying a partition type in the **Partition Type** field in `/GOOG/BQTR_TABLE`. To use a source timestamp, name the source field in **Partition Field**; to use the BigQuery insertion time, leave **Partition Field** blank and the toolkit creates a field in the target table to store the insertion time.

## Options / Props

### Extra fields added by the **Extra Fields Flag**

Specify **Extra Fields Flag** in `/GOOG/BQTR_SETTINGS` (stored in `/GOOG/BQTR_MASTR`) to capture the type of change that triggered replication and to query record counts.

| Field name | Data type | Description |
| --- | --- | --- |
| `operation_flag` | `STRING` | Type of change in the source table that triggered the load or replication. Records inserted in replication mode have `I`, `U` or `D`; records inserted in initial load mode have `L` |
| `is_deleted` | `BOOLEAN` | When `true`, the source record was deleted from the source table; use it to exclude deleted source records when counting |
| `recordstamp` | `TIMESTAMP` | The time when the toolkit sent the record to BigQuery; to count unique records, query only the most recently inserted instance of each record |

### Partition types

| Setting | Values |
| --- | --- |
| **Partition Type** | Granularity by hour, day, month or year (`HOUR`, `DAY`, `MONTH`, `YEAR` per the configuration page) |
| **Partition Field** | Name of the source field holding a timestamp; blank for ingestion-time partitioning |

### Data types that need manual handling

| SAP data | Default BigQuery type | Change to |
| --- | --- | --- |
| Booleans (SAP `CHAR`) | `STRING` | `BOOLEAN` |
| Timestamps (SAP `P` or `DEC`) | `NUMERIC` | `TIMESTAMP` or `TIMESTAMP (LONG)` |
| SAP type kind `X` (hexadecimal, `RAW` / `RAWSTRING` / `LRAW`) | `STRING` | `BYTES` if needed. For integers represented by `X` where the data type is one of `INT1`, `INT2`, `INT4`, `INT8`, the toolkit assigns `INTEGER` |
| SAP type kind `y` (byte string, `RAW` / `RAWSTRING` / `LRAW`) | `STRING` | `BYTES` if needed |

Change the type in the **External Data Element** column of the field mapping screen in `/GOOG/BQTR_SETTINGS` before the table is created (stored in `/GOOG/BQTR_FIELD`).

### Default data type mapping

| SAP type kind | SAP data type | BigQuery data type | Notes |
| --- | --- | --- | --- |
| `b` (1 byte integer), `s` (2 byte integer), `I` (4 byte Integer), `8` (8 byte integer) | `INT1`, `INT2`, `INT4`, `INT8` | `INTEGER` | |
| `F` (float) | `FLTP` | `FLOAT` | |
| `P` (packed) | `CURR`, `DEC`, `QUAN` | `NUMERIC` | By default the SAP type kind `P` is mapped to `NUMERIC` and converted to a number in the external format |
| `a` (decimal floating number, 16 places) | `DECFLOAT16` | `NUMERIC` | |
| `e` (decimal floating number, 16 places) | `DECFLOAT34` | `NUMERIC` | |
| `N` (numeric) | `NUMC` | `STRING` | |
| `X` (hexadecimal), `y` (byte string) | `RAW`, `RAWSTRING`, `LRAW` | `STRING` | If the SAP type kind is `X` but the data-type name covers pattern `'INT*'` (`INT1`, `INT2`, `INT4`), a source data element is replaced with a new data element `TYPINT8` with `TYPEKIND '8'`, which is mapped to `INTEGER` |
| `C` (character), `g` (character string), `?` (csequence), `&` (clike) | `CHARSTRING` | `STRING` | |
| `D` (date) | `DATS` | `DATE` | |
| `T` (time) | `TIMS` | `TIME` | |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-toolkit-for-sap-overview (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-toolkit-for-sap-operations (the overview twin has no code).
- Edition: on-premises or any cloud edition v1.16 only; not available in the SAP BTP edition (the SAP BTP URL redirects to https://docs.cloud.google.com/sap/docs/abap-sdk/btp/feature-not-available).
- `LRAW` limitation: the toolkit maps `LRAW` fields to `STRING` by default but does not support replication for tables where an `LRAW` column is part of the primary key. This is a standard limitation inherited from SAP Embedded BW, which prohibits `RAW` and `LRAW` types in key fields or indexes (https://help.sap.com/docs/SAP_BW4HANA/107a6e8a38b74ede94c833ca3b7b6f51/eda398dc0f6d49ff9acef7a27246704a.html?version=2021.06).
- Primary keys: the toolkit does not automatically create primary key constraints in BigQuery from the SAP table definition because it replicates into staging tables. To maintain data integrity for reporting, the source suggests a Change Data Capture (CDC) pattern with BigQuery `MERGE` statements (https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/data-manipulation-language#merge_statement) from the staging table into a target table with informational (non-enforced) primary keys (https://docs.cloud.google.com/bigquery/docs/primary-foreign-keys).
- Source inconsistency: the source calls the `X` type kind data "hexadecimal" and says the default mapping applies "in the source BigQuery table", where the target BigQuery table is meant. The source says the **Custom Names** flag is stored in `/GOOG/BQTR_MASTR`; the overview page also names `/GOOG/BQTR_MASTER` elsewhere.
- Source inconsistency: the operations page (`bq-toolkit-for-sap-operations`) says an `X` in the **Send Uncompressed Flag** CSV column enables record compression; the overview and configuration pages say selecting **Send Uncompressed Flag** sends the field uncompressed. Both are kept as written.
- BigQuery column names: https://docs.cloud.google.com/bigquery/docs/schemas#column_names. BigQuery itself is covered by the gcp-bigquery skill.
- The source also shows SAP GUI screenshots and click paths; they are not reproduced.

## Related

- [bq-toolkit-overview.md](./bq-toolkit-overview.md)
- [bq-toolkit-configuration.md](./bq-toolkit-configuration.md)
- [bq-toolkit-operations.md](./bq-toolkit-operations.md)
