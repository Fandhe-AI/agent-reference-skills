---
source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations
---

# Error handling in source data (SKIP and BREAK flags), enhancement exits and BAdI

How the `SKIP` and `BREAK` flags control behavior when BigQuery finds data errors in a chunk, plus the ABAP enhancement exits and the Cloud Storage output-format BAdI `/GOOG/BADI_GCS_TRANSFORM_DATA`. The flags apply to replication to BigQuery.

## Signature / Usage

Upon receiving a chunk, the BigQuery streaming API checks for data errors before inserting any records. Both flags are specified in the `/GOOG/SLT_SETTINGS` transaction when you configure replication and stored in the `/GOOG/BQ_MASTR` configuration table:

```text
/n/GOOG/SLT_SETTINGS
```

### The `SKIP` flag (Skip Invalid Records)

With `SKIP`, the BigQuery API discards only the record with the error and inserts the other records of the chunk. Without it (the default), BigQuery discards the entire chunk. Best for development and QA; not recommended for production.

### The `BREAK` flag (Break at First Error Flag)

With `BREAK` (the default; enabled when you create a new mass transfer key), the connector stops sending records and terminates the replication job when notified of a data error. Without it, the connector sends the next chunk and the job continues. Recommended in production.

### Customize the output format for file-based replication to Cloud Storage

By default the connector serializes SAP change data into Newline Delimited JSON (NDJSON). To accommodate formats such as CSV, AVRO, Parquet or ORC, implement the BAdI `/GOOG/BADI_GCS_TRANSFORM_DATA` with interface `/GOOG/IF_GCS_TRANSFORM_DATA` (enhancement spot `/GOOG/ES_BQGCS_TRANSFORMER`). With a custom transformation the default NDJSON transformation is skipped and the custom-formatted file is uploaded directly to the Cloud Storage bucket. The BAdI does not apply to streaming data replication or CDC replication through Pub/Sub.

1. Implement method `SKIP_DEFAULT`: set exporting parameter `EV_CONTENT_TYPE` to the Content-Type of the target format (https://docs.cloud.google.com/storage/docs/metadata#content-type), `EV_FILE_EXTENSION` to the file extension uploaded to Cloud Storage, and changing parameter `CV_SKIP_DEFAULT` to `'X'` (`abap_true`) so the custom implementation is called.
2. Implement method `TRANSFORM_DATA` with the transformation logic per data chunk: read the chunk with importing parameter `IT_DATA` and set exporting parameter `EV_DATA` to the transformed data as a string.

## Options / Props

### `SKIP` and `BREAK` interactions

| `SKIP` flag | `BREAK` flag | Behavior |
|---|---|---|
| FALSE | TRUE | Default and recommended. BigQuery discards the current chunk without inserting any of its records; the connector sends no more chunks of the current portion and tells SAP LT Replication Server to terminate the replication job. The connector relies on SAP LT Replication Server to handle errors and retry; failed records stay in its logging tables until successfully sent. If the error originates in the data (for example non-unicode characters), fix the data in the source system before retrying. |
| FALSE | FALSE | BigQuery discards the current chunk; the connector sends the remaining chunks of the portion and retrieves the next portion, and does not terminate the job. Can result in unrecoverable data loss. |
| TRUE | TRUE | BigQuery discards only the record with the error and inserts the rest of the chunk; the connector sends no more chunks of the current portion and terminates the job. Can result in unrecoverable data loss. |
| TRUE | FALSE | BigQuery discards only the record with the error and inserts the rest of the chunk; the connector sends the remaining chunks and the next portion and does not terminate the job. Can result in unrecoverable data loss. |

### Enhancement exits

| Function | Class | Method | Spot | Option |
|---|---|---|---|---|
| Update the handling of control characters in Pub/Sub and Cloud Storage | `/GOOG/CL_GCP_JSON_UTIL` | `ESCAPE_CONTROL_CHARS_AND_REPLACE` | `/GOOG/ES_GCP_JSON_UTIL` | `/GOOG/REPLACE_CNTRL_CHARS` |
| Update the encoding logic before standard adoption | `/GOOG/CL_GCP_CLIENT_PUBSUB_SLT` | `SERIALIZE_TABLE_ROWS` | `/GOOG/ES_GCP_CLIENT_BQCPS_SLT` | `/GOOG/PRE_ENCODING_REPLACE` |
| Update the encoding logic after standard adoption | `/GOOG/CL_GCP_CLIENT_PUBSUB_SLT` | `SERIALIZE_TABLE_ROWS` | `/GOOG/ES_GCP_CLIENT_BQCPS_SLT` | `/GOOG/POST_ENCODING_REPLACE` |
| Update the mapping for a field, such as external field name and data type | `/GOOG/CL_IUUC_REPL_RUNTIME` | `CREATE_FLD_MAPPINGS` | `/GOOG/ES_IUUC_REPL_RUNTIME` | `/GOOG/UPDATE_FIELD_MAPPING` |
| Update the field table mapping by adding or removing fields | `/GOOG/CL_IUUC_REPL_RUNTIME` | `CREATE_FLD_MAPPINGS` | `/GOOG/ES_IUUC_REPL_RUNTIME` | `/GOOG/UPDATE_FIELD_MAPPINGS` |
| Change the value of a source field before conversion to a target field | `/GOOG/CL_IUUC_REPL_RUNTIME_BQ` | `FILL_TARGET_RECORDS` | `/GOOG/ES_IUUC_REPL_RUNTIME_BQ` | `/GOOG/CHANGE_SOURCE_FIELD` |
| Change the value of the target field after conversion | `/GOOG/CL_IUUC_REPL_RUNTIME_BQ` | `FILL_TARGET_RECORDS` | `/GOOG/ES_IUUC_REPL_RUNTIME_BQ` | `/GOOG/FILL_TARGET_FIELD` |
| Add a field to the target table that does not exist in the source table | `/GOOG/CL_IUUC_REPL_RUNTIME_BQ` | `FILL_TARGET_RECORDS` | `/GOOG/ES_IUUC_REPL_RUNTIME_BQ` | `/GOOG/FILL_EXTRA_FIELD` |
| Prepare a BigQuery schema field before the table is created | `/GOOG/CL_GCP_CLIENT_BQ` | `PREP_BQ_TABLE_SCHEMA` | `/GOOG/ES_GCP_CLIENT_BQ` | `/GOOG/PREPARE_SCHEMA_FIELD` |
| Collect logging data after HTTP calls to the Pub/Sub API on HTTP errors originating on the Pub/Sub server side | `/GOOG/CL_GCP_CLIENT_PUBSUB_SLT` | `PUBLISH_DATA_CHUNKS` | `/GOOG/ES_GCP_CLIENT_BQCPS_SLT` | `/GOOG/LOG_INSERT_ERROR` |
| Collect logging data after HTTP calls to the BigQuery API on HTTP errors originating on the BigQuery server side | `/GOOG/CL_GCP_CLIENT_BQ_SLT` | `INSERT_TABLEDATA` | `/GOOG/ES_GCP_CLIENT_BQ_SLT` | `/GOOG/LOG_INSERT_ERROR` |
| Collect logging data after HTTP calls to the Cloud Storage API on HTTP errors originating on Cloud Storage | `/GOOG/CL_GCP_CLIENT_CS_SLT` | `UPLOAD_TABLE_DATA` | `/GOOG/ES_GCP_CLIENT_BQGCS_SLT` | `/GOOG/LOG_INSERT_ERROR` |
| Collect logging data on HTTP errors originating on the SAP client side | `/GOOG/CL_GCP_HTTP_CLIENT` | `RECEIVE_HTTP_RESPONSE` | `/GOOG/ES_GCP_HTTP_CLIENT` | `/GOOG/RECEIVE_HTTP_RESPONSE` |
| Collect logging data after HTTP calls to the BigQuery API on HTTP errors originating on the BigQuery server side (second entry in the source) | `/GOOG/CL_GCP_CLIENT_BQ_SLT` | `INSERT_TABLEDATA` | `/GOOG/ES_GCP_CLIENT_BQ_SLT` | `/GOOG/LOG_RETURN_STATUS` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations (the `/GOOG/SLT_SETTINGS` entry step of "Advanced settings"); the source gives no other code block for the flags.
- Setting `SKIP` and `BREAK` to non-recommended values can result in data loss that you cannot recover (source warning). Keep the recommended defaults (`SKIP` FALSE, `BREAK` TRUE) in production.
- You assume responsibility for custom code in enhancement exits and BAdI implementations; test it thoroughly in a non-production environment first. Google Cloud does not provide support for custom features (source note).
- The source gives no ABAP code for the BAdI methods; only the parameters above are specified.
- Boundary: BigQuery streaming and chunk errors are covered by the gcp-bigquery skill; Cloud Storage objects and content types by gcp-storage.

## Related

- [operations-dynamic-chunk-size-and-advanced-settings.md](./operations-dynamic-chunk-size-and-advanced-settings.md)
- [operations-field-definitions-and-table-structure.md](./operations-field-definitions-and-table-structure.md)
- Troubleshooting (category `bigquery-connector-troubleshooting`): https://docs.cloud.google.com/sap/docs/bq-connector/latest/troubleshooting
