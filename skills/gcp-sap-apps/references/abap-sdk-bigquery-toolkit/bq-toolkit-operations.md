---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-toolkit-for-sap-operations
---

# BigQuery Toolkit for SAP: operations (dynamic chunk size, transport, validation, CSV field map)

Operational tasks for the BigQuery Toolkit for SAP (on-premises or any cloud edition v1.16) that SAP administrators and developers perform to manage replication from SAP systems to BigQuery: dynamic chunk size, transporting mass transfer settings to production, viewing settings, validating replication with record counts, and editing the field map in a CSV file. Error handling flags, structure changes, enhancement exits and advanced settings are on a sibling page.

## Signature / Usage

### Dynamic chunk size

If the byte size of a chunk exceeds the maximum byte size for HTTP requests that BigQuery accepts, you would have to reduce the chunk size manually. The dynamic chunk size feature automatically reduces the chunk size and retries replication. You might receive an error only if the chunk size reaches 1 but the byte size is still more than the BigQuery limit on bytes per HTTP request. Enable it per table in the data transfer configuration with transaction `/GOOG/BQTR_SETTINGS` (optional setting). When the chunk size is reduced, this information message is returned to the calling ABAP application in parameter `et_return`:

```text
Dynamic chunking triggered. Chunk size reduced from
INITIAL_CHUNK_SIZE_VALUE to FINAL_REDUCED_CHUNK_SIZE_VALUE
```

### Transport mass transfer settings to production

Export the settings from a development system and import them into the production system. Two separate parts can optionally be imported:

- The client key settings from the `/GOOG/CLIENT_KEY` table (accessible with `SM30`).
- The mass transfer settings (accessible with `/GOOG/BQTR_SETTINGS`).

Validate the settings in a QA or sandbox environment before you move them to production.

Export (development system): in SAP GUI run `/GOOG/SDK_IMG` (or `SPRO` > **SAP Reference IMG**), click **ABAP SDK for Google Cloud > Basic Settings > BigQuery Data Transfer: Settings Maintenance**, set **Settings Table** to **Mass Transfer**, select the mass transfer records, click **Transport Mass Transfer**, and enter the transport request number in the **Prompt for Workbench request**. For each selected record the settings from `/GOOG/BQTR_MASTR`, `/GOOG/BQTR_TABLE` and `/GOOG/BQTR_FIELD` are included. Export the client key settings by manually including the contents of the `/GOOG/CLIENT_KEY` table in the transport request.

Import (production system): import the transport request; click **ABAP SDK for Google Cloud > Basic Settings > Configure Client Key** and update the client key settings for production; open **BigQuery Data Transfer: Settings Maintenance**, verify the mass transfers, update table and field mapping values as necessary for production, and test by running your data load program that calls the toolkit.

### View the settings

In SAP GUI run `/GOOG/SDK_IMG` (or `SPRO` > **SAP Reference IMG**) and click **ABAP SDK for Google Cloud > Basic Settings > BigQuery Data Transfer: Settings Display**, or use the `/GOOG/BQTR_SETTINGS` transaction.

### Replication validation: SQL queries for record counts

With the **Extra Fields Flag** set in the mass transfer configuration, the toolkit adds `operation_flag`, `is_deleted` and `recordstamp` columns. Run these in the BigQuery **SQL Editor** page in the Google Cloud console. They require the **Extra Fields Flag**.

Count of records received during an initial load (`L` operation flag):

```sql
SELECT COUNT(*)
  FROM
      `PROJECT.DATASET.TABLE`
  WHERE operation_flag = 'L'
```

Number of records inserted in replication mode (`I` inserted, `D` deleted, `U` updated in the source table):

Adapted (not in the official docs): replaced the invalid `operation_flag = 'I' | 'D' | 'U'` with `operation_flag IN ('I', 'D', 'U')` to match the source's text that the flag is one of `I`, `D` or `U`.

```sql
SELECT COUNT(*)
  FROM
      `PROJECT.DATASET.TABLE`
  WHERE operation_flag IN ('I', 'D', 'U')
```

Current count of unique records in the target table that were not deleted from the source (comparable with the source table count; counts may not match exactly while the source table is updated or replication is active):

```text
SELECT COUNT(*)
  FROM (
    SELECT
      *,
      ROW_NUMBER() OVER (PARTITION BY KEY_FIELD_1, ..., KEY_FIELD_N ORDER BY recordstamp DESC) row_num
    FROM
      `PROJECT.DATASET.TABLE` )
  WHERE row_num = 1 AND is_deleted = false
```

### Edit the BigQuery field map in a CSV file

Export the default field mapping so that data engineers or BigQuery administrators can edit the target field values without SAP access.

Rules: do not modify values in the **SAP Data Source Name** and **SAP Field Name** columns; in the **Send Uncompressed Flag** column, to enable record compression mark the field with only an `X`, otherwise leave it blank (as written in the source). Caution: this conflicts with the toolkit overview, where setting **Send Uncompressed Flag** on a field means the field is sent uncompressed (the sources do not settle which meaning applies to the CSV column); compare the result with the field mapping in SAP after upload (step 4).

1. Open **BigQuery Data Transfer: Settings Maintenance** (as above), set **Settings Table** to **Fields**, enter the **Mass Transfer Key**, optionally a **Table Name** (blank for all fields from all tables), leave other fields blank and click **Execute**.
2. Hide all columns except SAP Data Source Name, SAP Field Name, External Data Element, External Field Name, Field Description and Send Uncompressed Flag; click **Export** and select **Spreadsheet** or **Local file** (the source recommends **Text with tabs** for easy conversion to CSV).
3. Convert to CSV format (save a spreadsheet as CSV; adjust tab-separated or other local files), for example:

```text
SAP Table,SAP Field Name,External Data Element,External Field Name,Field Description, Send Uncompressed Flag
SAP_TABLE_NAME,SAP_FIELD_NAME1,BIGQUERY_DATA_TYPE,BIGQUERY_FIELD_NAME1,BIGQUERY_FIELD_DESCRIPTION1, SEND_UNCOMPRESSED_FLAG1
SAP_TABLE_NAME,SAP_FIELD_NAME2,BIGQUERY_DATA_TYPE,BIGQUERY_FIELD_NAME2,BIGQUERY_FIELD_DESCRIPTION2, SEND_UNCOMPRESSED_FLAG2
SAP_TABLE_NAME,SAP_FIELD_NAME3,BIGQUERY_DATA_TYPE,BIGQUERY_FIELD_NAME3,BIGQUERY_FIELD_DESCRIPTION3, SEND_UNCOMPRESSED_FLAG3
```

4. Upload: in **Settings Maintenance** set **Settings Table** to **Fields**, enter the **Mass Transfer Key**, select **Upload from file**, click **Execute**, select the CSV file in the **Select File to Upload** dialog, click **Open** (click **Allow** on a security warning), click **Save**, and compare the values in the CSV file with those displayed in SAP.

## Options / Props

| Item | Value |
| --- | --- |
| Tables transported with a mass transfer | `/GOOG/BQTR_MASTR`, `/GOOG/BQTR_TABLE`, `/GOOG/BQTR_FIELD` |
| Client key table (manual transport) | `/GOOG/CLIENT_KEY` (`SM30`) |
| Dynamic chunk size message | Returned in `et_return` |
| Operation flags in replication mode | `I` inserted, `D` deleted, `U` updated in the source table |
| Operation flag in initial load mode | `L` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-toolkit-for-sap-operations (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source writes `WHERE operation_flag = 'I' | 'D' | 'U'`, which is not valid GoogleSQL; it is replaced by `IN ('I', 'D', 'U')`.
- The third SQL query is kept in a `text` fence because it contains the placeholder `KEY_FIELD_1, ..., KEY_FIELD_N`.
- Source inconsistency: this page says that in the **Send Uncompressed Flag** CSV column "to enable record compression, mark the field with only an `X`"; the overview page (`bq-toolkit-for-sap-overview`) and the configuration page say that selecting **Send Uncompressed Flag** sends the field uncompressed. Both are kept as written.
- Edition: on-premises or any cloud edition v1.16 only; not available in the SAP BTP edition (the SAP BTP URL redirects to https://docs.cloud.google.com/sap/docs/abap-sdk/btp/feature-not-available).
- Transporting settings and editing configuration tables change an SAP system; validate in a QA or sandbox system first, as the source says.
- The source also shows SAP GUI screenshots and the full click paths; they are condensed above.
- BigQuery itself is covered by the gcp-bigquery skill.

## Related

- [bq-toolkit-overview.md](./bq-toolkit-overview.md)
- [bq-toolkit-configuration.md](./bq-toolkit-configuration.md)
- [bq-toolkit-target-tables-data-types.md](./bq-toolkit-target-tables-data-types.md)
- [bq-toolkit-error-handling-exits-settings.md](./bq-toolkit-error-handling-exits-settings.md)
