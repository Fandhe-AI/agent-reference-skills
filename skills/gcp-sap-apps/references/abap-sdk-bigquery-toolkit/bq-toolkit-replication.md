---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-toolkit-for-sap-replication
---

# BigQuery Toolkit for SAP: call the data replication method

For replication of SAP data into BigQuery you use the data load class `/GOOG/CL_BQTR_DATA_LOAD` within your SAP applications such as custom ABAP programs, user exits, Business Add-Ins (BAdIs) and enhancements (on-premises or any cloud edition v1.16). Your SAP application passes the data to be replicated as input to the class.

## Signature / Usage

Instantiate the data load class by passing the mass transfer key and the name of the dictionary object configured in the BigQuery Data Transfer configuration, then call `REPLICATE_DATA`:

```abap
DATA(lo_bq_data_load) =
  NEW /GOOG/CL_BQTR_DATA_LOAD( IV_MASS_TR_KEY = 'MASS_TRANSFER_KEY'
                               IV_DATA_SOURCE = 'DATA_SOURCE'
                               IV_CDC_FRAMEWORK = 'CDC_FRAMEWORK'
                               IV_FLDNM_MANDT = 'MANDT_FIELDNAME'
                               IV_MANDT_VALUE = 'MANDT_VALUE'
 ).
"Write Logic to populate ITAB_DATA, WA_HEADER

"Replicate Data to BigQuery
lo_bq_data_load->replicate_data(
  EXPORTING
    it_content       = ITAB_DATA
    IS_HEADER_INFO   = WA_HEADER
  IMPORTING
    ev_error_code    = data(lv_error_code)
    et_return        = data(lt_return) ).
```

When you call the method the BigQuery Data Transfer module:

- Syncs the BigQuery table definition with the SAP dictionary object definition based on the table and field settings maintained in the configuration.
- Maps the data in `ITAB_DATA` from SAP format to BigQuery format based on field level settings (default data mapping rules are used if none are maintained).
- Calls the BigQuery API `InsertAllTabledata` method to load data into the target table.

If all steps succeed, `ev_error_code` returns `0`; on an error it returns a non-zero value and the error message is populated in `et_return`. As an application developer you handle errors, including saving them for later analysis and retrying the loading of records that failed replication.

## Options / Props

### Parameters

| Placeholder / parameter | Description |
| --- | --- |
| `MASS_TRANSFER_KEY` (`IV_MASS_TR_KEY`) | The mass transfer key configured in the BigQuery Data Transfer configuration |
| `DATA_SOURCE` (`IV_DATA_SOURCE`) | The name of the SAP dictionary object such as table, dictionary view, or CDS view |
| `CDC_FRAMEWORK` (`IV_CDC_FRAMEWORK`) | Optional. The Change Data Capture (CDC) framework used by the calling program; supported values are `ODQ` and `SLT` |
| `MANDT_FIELDNAME` (`IV_FLDNM_MANDT`) | Optional. Name of the SAP client field to append to the BigQuery table definition; for dictionary objects such as CDS entities that don't have the client field in their definition |
| `MANDT_VALUE` (`IV_MANDT_VALUE`) | Optional. Value of the SAP client field to populate in BigQuery; can be used only when `IV_FLDNM_MANDT` is also populated |
| `ITAB_DATA` (`it_content`) | An internal table of type `DATA_SOURCE`, populated with the data to replicate |
| `WA_HEADER` (`IS_HEADER_INFO`) | A flat structure with header information about the replication; used to determine the `operation_flag` when `CDC_FRAMEWORK` is `SLT` |

### `operation_flag` derivation

| `CDC_FRAMEWORK` | Source of the value | Mapping |
| --- | --- | --- |
| `ODQ` | Column `ODQ_CHANGEMODE` in the payload passed in the input | `C` sets `I`; `U` sets `U`; `D` sets `D`; all other values set `L` |
| `SLT` | Column `OPERATION` from `WA_HEADER` | `I` sets `I`; `U` sets `U`; `D` sets `D`; all other values set `L` |
| Not passed, or any other value | — | `L` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-toolkit-for-sap-replication (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Edition: on-premises or any cloud edition v1.16 only; not available in the SAP BTP edition (the SAP BTP URL redirects to https://docs.cloud.google.com/sap/docs/abap-sdk/btp/feature-not-available).
- The toolkit has built-in logic to determine the operation flag (insert, update, delete) based on the CDC framework. Flag meanings and the extra columns: see the target tables page.
- The code block in the source is an indented block; the uniform 4-space indentation was removed.
- The toolkit loads data into BigQuery staging tables with the streaming API (append-only); `MERGE` based CDC into a target table is suggested in the source on the target tables page.

## Related

- [bq-toolkit-overview.md](./bq-toolkit-overview.md)
- [bq-toolkit-target-tables-data-types.md](./bq-toolkit-target-tables-data-types.md)
- [bq-toolkit-configuration.md](./bq-toolkit-configuration.md)
- [bq-toolkit-error-handling-exits-settings.md](./bq-toolkit-error-handling-exits-settings.md)
- [bq-toolkit-troubleshooting.md](./bq-toolkit-troubleshooting.md)
