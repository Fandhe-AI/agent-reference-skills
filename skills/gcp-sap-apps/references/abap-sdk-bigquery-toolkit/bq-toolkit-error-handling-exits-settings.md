---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-toolkit-for-sap-operations
---

# BigQuery Toolkit for SAP: source data errors, structure changes, enhancement exits and advanced settings

How the BigQuery Toolkit for SAP (on-premises or any cloud edition v1.16) reacts to data errors (`SKIP` and `BREAK` flags), how to handle changes to SAP dictionary objects, the enhancement points available to ABAP developers, and the system-level advanced settings parameters.

## Signature / Usage

### Handling errors in the source data

When the BigQuery streaming API receives a chunk of records from the toolkit it checks for data errors before inserting any record. Control the behavior with two flags in the mass transfer settings (`/GOOG/BQTR_SETTINGS`, stored in `/GOOG/BQTR_MASTR`): `Skip Invalid Records` (`SKIP`) and `Break at First Error Flag` (`BREAK`). Errors are returned to the calling application in `ev_error_code` and `et_return` of `REPLICATE_DATA`:

```abap
lo_bq_data_load->replicate_data(
  EXPORTING
    it_content       = ITAB_DATA
    IS_HEADER_INFO   = WA_HEADER
  IMPORTING
    ev_error_code    = data(lv_error_code)
    et_return        = data(lt_return) ).
```

- `SKIP` specified: BigQuery discards (skips) only the record with the error and continues inserting the other records of the chunk. Not specified (default): BigQuery discards the entire chunk. `SKIP` is best for development and QA environments and not recommended for production.
- `BREAK` specified (default; enabled by default when you create a new mass transfer key): the toolkit stops sending records and terminates the replication job when BigQuery reports a data error. Not specified: the toolkit continues by sending the next chunk. `BREAK` is recommended in production.

### SAP dictionary object structure changes

Add a column: (1) stop your custom data replication application that uses `/GOOG/CL_BQTR_DATA_LOAD`; (2) add the column to the dictionary object in SAP; (3) optionally update the field level mapping in `/GOOG/BQTR_SETTINGS`; (4) restart the application; (5) validate the replication result in BigQuery.

Delete a column: (1) stop the application; (2) delete the column from the dictionary object; (3) in BigQuery delete the column from the target table (https://docs.cloud.google.com/bigquery/docs/managing-table-schemas#delete_a_column); (4) optionally update the field level mapping; (5) restart the application; (6) validate in BigQuery.

Change the data type of an existing column: a data type is compatible when the existing and new SAP data types map to the same BigQuery data type (for example `INT1` to `INT2`, both `INTEGER`).

- Compatible type: (1) optionally stop the application; (2) change the data type in the source system; (3) optionally update the field level mapping; (4) restart the application if you stopped it; (5) validate in BigQuery.
- Non-compatible type: (1) stop the application; (2) in BigQuery delete the target table; (3) change the data type in the source system; (4) optionally update the field level mapping; (5) start the application, and if needed start an initial load of existing data.

### Advanced settings

In SAP GUI run `/GOOG/SDK_IMG` (or `SPRO` > **SAP Reference IMG**), click **ABAP SDK for Google Cloud > Basic Settings > BigQuery Data Transfer: Settings Maintenance**, select **Settings Table** = **Parameters**, click **Execute**, **Insert Row**, enter **Parameter Name** (the description is filled automatically) and **Parameter Value**, and click **Save**. The record is stored in the `/GOOG/BQ_PARAM` configuration table. Advanced settings apply at system level and are common for all mass transfer keys; without changes the toolkit uses the default settings.

## Options / Props

### `SKIP` and `BREAK` interactions

| `SKIP` flag | `BREAK` flag | Behavior |
| --- | --- | --- |
| FALSE | TRUE | BigQuery discards the current chunk without inserting any of its records. The toolkit sends no more chunks of the current portion and terminates the replication job. This is the default and recommended setting |
| FALSE | FALSE | BigQuery discards the current chunk without inserting any of its records. The toolkit sends any remaining chunks of the current portion and retrieves the next portion; it does not terminate the replication job |
| TRUE | TRUE | BigQuery discards only the record that contains the error and inserts the rest of the chunk. The toolkit sends no more chunks of the current portion and terminates the replication job |
| TRUE | FALSE | BigQuery discards only the record that contains the error and inserts the rest of the chunk. The toolkit sends any remaining chunks of the current portion and retrieves the next portion; it does not terminate the replication job |

### Enhancement exits: classes

| Function | Class | Method | Spot | Option |
| --- | --- | --- | --- | --- |
| Update the mapping for a field, such as the external field name, and the data type | `/GOOG/CL_BQTR_DATA_LOAD_BASE` | `CREATE_FLD_MAPPINGS` | `/GOOG/ES_BQTR_DATA_LOAD_BASE` | `/GOOG/UPDATE_FIELD_MAPPING` |
| Update the mapping for the field table by adding or removing fields | `/GOOG/CL_BQTR_DATA_LOAD_BASE` | `CREATE_FLD_MAPPINGS` | `/GOOG/ES_BQTR_DATA_LOAD_BASE` | `/GOOG/UPDATE_FIELD_MAPPINGS` |
| Change the value of a source field before the field is converted to a target field | `/GOOG/CL_BQTR_DATA_LOAD` | `FILL_TARGET_RECORDS` | `/GOOG/ES_BQTR_DATA_LOAD` | `/GOOG/CHANGE_SOURCE_FIELD` |
| After a source field is converted to a target field in the target table, change the value of the target field | `/GOOG/CL_BQTR_DATA_LOAD` | `FILL_TARGET_RECORDS` | `/GOOG/ES_BQTR_DATA_LOAD` | `/GOOG/FILL_TARGET_FIELD` |
| Add a field to the target table that does not exist in the source table during the source-to-target table conversion | `/GOOG/CL_BQTR_DATA_LOAD` | `FILL_TARGET_RECORDS` | `/GOOG/ES_BQTR_DATA_LOAD` | `/GOOG/FILL_EXTRA_FIELD` |
| Prepare a BigQuery schema field before the BigQuery table is created | `/GOOG/CL_BQTR_CLIENT_BQ_BASE` | `PREP_BQ_TABLE_SCHEMA` | `/GOOG/ES_BQTR_CLIENT_BQ` | `/GOOG/PREPARE_SCHEMA_FIELD` |
| For HTTP errors originating on the BigQuery server side, collect logging data after the HTTP calls to the BigQuery API | `/GOOG/CL_BQTR_CLIENT_BQ_REPL` | `INSERT_TABLEDATA` | `/GOOG/ES_BQTR_CLIENT_BQ_REPL` | `/GOOG/LOG_INSERT_ERROR` |

### Enhancement exits: reports

| Function | Report | Method | Spot | Option |
| --- | --- | --- | --- | --- |
| Add authority checks to the BigQuery Data Transfer settings program | `/GOOG/R_BQTR_SETTINGS` | `AUTHORITY_CHECK` | `/GOOG/ES_BQTR_SETTINGS` | `/GOOG/AUTHORITY_CHECK` |

### Advanced settings parameters

| Parameter name | Description | Default value | Valid value |
| --- | --- | --- | --- |
| `CHUNK_SIZE_DEF` | The default chunk size the toolkit supports; used if a chunk size is not maintained in the settings | 10,000 | Must be within the BigQuery quota limits (https://docs.cloud.google.com/bigquery/quotas) |
| `PERC_REDUC_DEF` | The chunk size percentage reduction; if dynamic chunk size is enabled, the chunk size is reduced by this percentage until an ideal chunk size is reached and the chunk transfers successfully | 50 | 1 to 99 |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-toolkit-for-sap-operations (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-toolkit-for-sap-replication (the operations twin has no ABAP code; this block shows the error parameters returned to the caller).
- Edition: on-premises or any cloud edition v1.16 only; not available in the SAP BTP edition (the SAP BTP URL redirects to https://docs.cloud.google.com/sap/docs/abap-sdk/btp/feature-not-available).
- Enhancement exits: you are responsible for any custom code written within the implementation of these enhancement points. The source strongly recommends testing it thoroughly in a non-production environment before deploying to production; Google Cloud does not provide support for custom features.
- Advanced settings: modify the parameters only after a comprehensive analysis of the impact of new values on performance; you are responsible for ensuring the new values do not cause failures or performance issues. Do not modify the advanced settings when an initial load is in progress.
- Source inconsistency: the advanced settings steps name the configuration table `/GOOG/BQ_PARAM`, while the overview page names the parameter table `/GOOG/BQTR_PARAMS`.
- Structure changes stop and restart the replication application and can delete a BigQuery table (non-compatible data type change) or a column; run them in a non-production system first, as the source recommends validating in BigQuery after each change.
- BigQuery itself is covered by the gcp-bigquery skill.

## Related

- [bq-toolkit-operations.md](./bq-toolkit-operations.md)
- [bq-toolkit-replication.md](./bq-toolkit-replication.md)
- [bq-toolkit-configuration.md](./bq-toolkit-configuration.md)
- [bq-toolkit-troubleshooting.md](./bq-toolkit-troubleshooting.md)
