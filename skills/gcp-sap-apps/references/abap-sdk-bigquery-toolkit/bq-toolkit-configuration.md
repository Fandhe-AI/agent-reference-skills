---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-toolkit-for-sap-configuration
---

# BigQuery Toolkit for SAP: installation and configuration

How to install and configure the BigQuery Toolkit for SAP (on-premises or any cloud edition v1.16 of ABAP SDK for Google Cloud): enable the BigQuery API, set up authentication, create a BigQuery dataset, and configure the BigQuery Data Transfer module with a mass transfer configuration (what to replicate, field mapping, performance settings).

## Signature / Usage

### Install, enable the API, authenticate

- When you install version 1.9 of the on-premises or any cloud edition of ABAP SDK for Google Cloud, the BigQuery Toolkit for SAP is installed by default. If you are already using version 1.8 or earlier, update your SDK to the latest version to get the toolkit. Before you update to version 1.16 or later, remove any `cl_http_utility=>escape_url` calls on SDK path or query parameters (the SDK now encodes them, and double encoding causes HTTP 400 or 404 errors). If you use RFC destinations, also grant `S_RFC_ADM` with `ACTVT = 03` on each configured RFC destination to the dialog and background users who call Google Cloud APIs.
- Enable the BigQuery API in your Google Cloud project.
- The toolkit uses the same authentication method you set up for the SDK. The service account configured in the ABAP SDK for Google Cloud client key configuration must have the roles **BigQuery Data Editor** and **BigQuery Job User**. Make a note of the client key; you use it when configuring the BigQuery Data Transfer module.
- Create a BigQuery dataset (the **Dataset ID** must be a unique name; your user account needs the proper BigQuery IAM permissions, https://docs.cloud.google.com/bigquery/docs/datasets#required_permissions).

### Open the mass transfer settings

In SAP GUI run transaction `/GOOG/SDK_IMG` (alternatively `SPRO`, then **SAP Reference IMG**), click **ABAP SDK for Google Cloud > Basic Settings > BigQuery Data Transfer: Settings Maintenance**, select **Settings Table** = **Mass Transfers** (leave **Mass Transfer Key** blank for a new configuration) and click **Execute**. You can reach the screen directly with `/n/GOOG/BQTR_SETTINGS`.

The configuration has three levels, each saved to a custom configuration table:

1. Mass transfer (general attributes), table `/GOOG/BQTR_MASTR`.
2. Table attributes (optional), table `/GOOG/BQTR_TABLE`.
3. Field mapping, table `/GOOG/BQTR_FIELD`.

Each **Save** populates **Changed By**, **Changed On** and **Changed At**; **Display Table** and **Display Fields** open the next level.

### Customize the default field mapping

If the source table has timestamp fields or booleans, change the default data type mapping. In the **External Data Element** column pick the BigQuery data type; in **Temporary Field Name** override field names (when the **Custom Names** flag is set); in **Field Description** edit descriptions. You can also export the field map for external editing as a CSV file (note: the operations page says an `X` in the **Send Uncompressed Flag** column enables record compression, whereas selecting the flag in the field mapping sends the field uncompressed; see Notes):

```text
SAP Table,SAP Field Name,External Data Element,External Field Name,Field Description, Send Uncompressed Flag
SAP_TABLE_NAME,SAP_FIELD_NAME1,BIGQUERY_DATA_TYPE,BIGQUERY_FIELD_NAME1,BIGQUERY_FIELD_DESCRIPTION1, SEND_UNCOMPRESSED_FLAG1
SAP_TABLE_NAME,SAP_FIELD_NAME2,BIGQUERY_DATA_TYPE,BIGQUERY_FIELD_NAME2,BIGQUERY_FIELD_DESCRIPTION2, SEND_UNCOMPRESSED_FLAG2
SAP_TABLE_NAME,SAP_FIELD_NAME3,BIGQUERY_DATA_TYPE,BIGQUERY_FIELD_NAME3,BIGQUERY_FIELD_DESCRIPTION3, SEND_UNCOMPRESSED_FLAG3
```

After all changes (and any uploaded external edits) confirm that **Is Setting Active Flag** is selected; otherwise the toolkit creates target tables with the default values. Then click **Save**.

### Change record compression at field level

To replicate some empty fields with their initial values while still using record compression, select **Send Uncompressed Flag** for those fields in the **BigQuery Data Transfer Settings Maintenance - Fields** screen and click **Save**.

## Options / Props

### Mass transfer attributes (`/GOOG/BQTR_MASTR`, required)

| Field | Description |
| --- | --- |
| **Mass Transfer Key** | Name for this transfer; becomes the primary key of the mass transfer |
| **Use Custom Names Flag** | Use the labels or short descriptions of the source fields as the names of the target fields in BigQuery |
| **Extra Fields Flag** | Store the type of change that triggered an insert and enable validation of record counts between the source table, SAP server statistics and the BigQuery table; adds columns to the BigQuery schema |
| **Break at First Error Flag** | Stop sending data when a record with a data error is encountered; checked by default; recommended to leave checked |
| **Dynamic Chunk Size Flag** | Optional; automatically reduce the chunk size when the byte size of a chunk exceeds the maximum byte size for HTTP requests that BigQuery accepts |
| **Skip Invalid Records Flag** | When a record with a data error is encountered, skip the record and continue inserting; recommended to leave unchecked |
| **Google Cloud Key Name** | Name of the corresponding client key configuration; the toolkit retrieves the Google Cloud project identifier from it |
| **BigQuery Dataset** | Name of the target BigQuery dataset that you created |
| **Is Setting Active Flag** | Enables the mass transfer configuration |

### Table attributes (`/GOOG/BQTR_TABLE`, optional)

| Field | Description |
| --- | --- |
| **SAP Data Source Name** | Name of the source SAP dictionary object (tables, dictionary views, CDS views, CDS entities). For CDS views it is the name of the underlying SQL view defined in the DDL source of the CDS view; for standard SAP tables, dictionary views and CDS view entities it is the object's own name |
| **External Table Name** | Name of the target BigQuery table; the toolkit creates the table with this name if it does not exist (BigQuery table naming: https://docs.cloud.google.com/bigquery/docs/tables#table_naming) |
| **Send Uncompressed Flag** | Send uncompressed data for all fields of the table; for better performance do not select it. To keep initial values for only specific fields, select it at field level instead |
| **Chunk Size** | Optional maximum number of records per chunk; default 10,000 (recommended), maximum 50,000. If records have many fields and chunk errors occur, reduce it or enable dynamic chunk size |
| **Partition Type** | Optional; increment of time for partitioning: `HOUR`, `DAY`, `MONTH` or `YEAR` |
| **Partition Field** | Optional; name of a field in the target BigQuery table that contains a timestamp to use for partitioning; requires **Partition Type** |
| **Is Setting Active Flag** | Enables the table attributes; if not checked, the toolkit creates the BigQuery table with the name of the SAP source table, the default chunk size and no partitioning |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-toolkit-for-sap-configuration (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config (update cautions, v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-toolkit-for-sap-operations (the configuration twin has no code).
- Edition: on-premises or any cloud edition v1.16 only; not available in the SAP BTP edition (the SAP BTP URL redirects to https://docs.cloud.google.com/sap/docs/abap-sdk/btp/feature-not-available).
- Source inconsistency: the operations page (`bq-toolkit-for-sap-operations`) says an `X` in the **Send Uncompressed Flag** CSV column enables record compression; this page and the overview say selecting **Send Uncompressed Flag** sends the field uncompressed. Both are kept as written.
- Source inconsistency: the page says "version 1.9" installs the toolkit by default and "version 1.8 or earlier" must be updated, while the BigQuery AI and ML SDK page says "version 1.9 or earlier" must be updated for that SDK.
- The source names the roles by display name (**BigQuery Data Editor**, **BigQuery Job User**) only; BigQuery IAM roles are covered by the gcp-bigquery skill.
- The source shows the Google Cloud console steps for creating a dataset and SAP GUI screenshots; only the dataset requirement is kept. These steps change configuration tables in an SAP system; try them in a non-production system first.
- Enable APIs: https://docs.cloud.google.com/endpoints/docs/openapi/enable-api. Client key and authentication: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication (other category of this skill).

## Related

- [bq-toolkit-overview.md](./bq-toolkit-overview.md)
- [bq-toolkit-target-tables-data-types.md](./bq-toolkit-target-tables-data-types.md)
- [bq-toolkit-replication.md](./bq-toolkit-replication.md)
- [bq-toolkit-operations.md](./bq-toolkit-operations.md)
- [bq-toolkit-troubleshooting.md](./bq-toolkit-troubleshooting.md)
