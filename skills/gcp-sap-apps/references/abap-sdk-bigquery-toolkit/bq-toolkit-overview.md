---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-toolkit-for-sap-overview
---

# BigQuery Toolkit for SAP: overview and performance planning

The BigQuery Toolkit for SAP lets you programmatically access BigQuery resources within your SAP environment using ABAP, without writing boilerplate code for table definition synchronization, data type mapping, data chunking and error handling. Unlike BigQuery Connector for SAP, which requires an SAP Landscape Transformation Replication Server, the toolkit can be used within any SAP ERP system where ABAP is supported. It uses the BigQuery streaming API, which supports append-only operations for streaming data to BigQuery. This page covers on-premises or any cloud edition v1.16 of ABAP SDK for Google Cloud.

## Signature / Usage

The BigQuery Toolkit for SAP is shipped as a subpackage of the on-premises or any cloud edition of ABAP SDK for Google Cloud; install the SDK in your SAP environment to use it. The toolkit is only available with the on-premises or any cloud edition.

### Data replication from SAP to BigQuery

The BigQuery Data Transfer module replicates data from SAP to BigQuery for analysis and reporting.

Data transfer configurations:

1. In Google Cloud, the cloud administrator configures BigQuery and grants necessary IAM permissions.
2. In the SAP system, the SAP system administrator configures ABAP SDK for Google Cloud to allow communication with Google Cloud.
3. In the SAP system, the SAP system administrator configures the BigQuery Data Transfer module to manage the data transfer settings and BigQuery resource details, stored in `/GOOG/BQTR_MASTER`, `/GOOG/BQTR_TABLE`, `/GOOG/BQTR_FIELD` and `/GOOG/BQTR_PARAMS` (names as this source page writes them; the configuration and operations pages call the mass transfer table `/GOOG/BQTR_MASTR` and the advanced settings table `/GOOG/BQ_PARAM`).

When the ABAP code runs, the BigQuery data load class reads the configurations from these tables.

Data replication flow: ABAP developers write custom ABAP code that reads data from standard or custom SAP tables; uses the data load class `/GOOG/CL_BQTR_DATA_LOAD` (which uses the configuration tables and the `/GOOG/CL_BIGQUERY_V2` class for table definition sync and data replication) to replicate selected data; implements follow-on business logic; and handles errors and exceptions.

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

### Supported sources and usage modes

The module loads data from ABAP dictionary objects such as tables, dictionary views, CDS views, CDS entities, or from any data objects with a flat structure type. Use it:

- As a plug-in within SAP enhancement frameworks such as Business Add-Ins (BAdIs), user exits, and routines (for example in Business Warehouse (BW) routines to send the data processed by a BW Data Transfer Process (DTP)).
- For batch loading data from a custom ABAP program.

## Options / Props

### Performance tuning in your SAP workload

| Option | Description |
| --- | --- |
| Run on Google Cloud | Run your SAP workload, the source system, on Google Cloud |
| Dataset region | If the SAP workload is on Google Cloud, create the BigQuery dataset in the same region as the SAP workload |
| Not on Google Cloud | Create the BigQuery dataset in the Google Cloud region closest to your SAP workload and connect to Google Cloud by using Cloud Interconnect |
| Sizing | Size your SAP server system optimally for your workload |
| Parallelism | Implement parallel processing to call the BigQuery Data Transfer module in multiple parallel threads to increase throughput |

Performance also depends on network infrastructure, source systems, data volume and change rate, and other components (firewalls, security policies, load balancers). You are responsible for performance testing the toolkit in your own environment.

### Data transfer chunk size

| Item | Value |
| --- | --- |
| Default chunk size | 10,000 records (recommended) |
| Maximum chunk size | 50,000 records |
| Larger chunk | Possible when source records contain very few fields or very small values |
| Low chunk size | For `MSEG`, `ACDOCA` and `MATDOC` without dynamic chunk size, you might need a chunk size as low as 2,000 |
| Where to set | `/GOOG/BQTR_SETTINGS` transaction, **Chunk Size** field on the **Table Attributes** screen |
| Errors | If the byte size of a chunk exceeds the BigQuery limit on HTTP request size you might receive a `quotaExceeded` or an `invalid` error; reduce the chunk size or enable dynamic chunk size |

### Record compression

By default the toolkit compresses records: when record compression is enabled at table level (the default), all fields that are empty in the source record are omitted from the records sent to BigQuery, and are initialized with `null` in the target table. The **Send Uncompressed Flag** can be set at table level and field level:

| Send Uncompressed Flag at table level | Send Uncompressed Flag at field level | Record compression behavior |
| --- | --- | --- |
| Yes | No | All fields are sent as uncompressed |
| Yes | Yes | All fields are sent as uncompressed |
| No | Yes | Only the selected fields at the field level are sent as uncompressed |
| No | No | All fields are sent as compressed |

When uncompressed data is sent, empty fields retain the value they were initialized with in the source table, except date and timestamp fields:

| Field type | Initialization value |
| --- | --- |
| Date | `DATE 1970-01-01` |
| Timestamp | `TIMESTAMP 1970-01-01 00:00:00 UTC` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-toolkit-for-sap-overview (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-toolkit-for-sap-replication (the overview twin has no code).
- Edition: on-premises or any cloud edition v1.16 only; not available in the SAP BTP edition (the SAP BTP URL redirects to https://docs.cloud.google.com/sap/docs/abap-sdk/btp/feature-not-available).
- For better performance the source recommends not selecting **Send Uncompressed Flag** at table level; if you need uncompressed data for only specific fields, select it at field level.
- Source inconsistency: the data transfer configuration list names the table `/GOOG/BQTR_MASTER`, while the other pages of the source name the mass transfer table `/GOOG/BQTR_MASTR`.
- BigQuery Connector for SAP (SLT based) is described in the bq-connector guides: https://docs.cloud.google.com/sap/docs/bq-connector/latest/planning. BigQuery streaming API: https://docs.cloud.google.com/bigquery/streaming-data-into-bigquery. BigQuery itself is covered by the gcp-bigquery skill.
- Community: open-source generation tools for applications within SAP S/4HANA systems that use Embedded BW are at https://github.com/googlecloudplatform/abap-sdk-bigquery-toolkit-samples.
- Support: the toolkit is supported by Google Cloud for installation, configuration, operation and maintenance. For issues from SAP-managed components or third-party software, Google Cloud Customer Care makes its best effort to identify the root cause; contact the respective vendor to resolve them. See https://docs.cloud.google.com/sap/docs/getting-support and https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/getting-support-diag-info.
- Cloud Interconnect is covered by the gcp-networking skill.

## Related

- [bq-toolkit-target-tables-data-types.md](./bq-toolkit-target-tables-data-types.md)
- [bq-toolkit-configuration.md](./bq-toolkit-configuration.md)
- [bq-toolkit-replication.md](./bq-toolkit-replication.md)
- [bq-toolkit-operations.md](./bq-toolkit-operations.md)
- [bq-toolkit-error-handling-exits-settings.md](./bq-toolkit-error-handling-exits-settings.md)
- [bq-toolkit-troubleshooting.md](./bq-toolkit-troubleshooting.md)
