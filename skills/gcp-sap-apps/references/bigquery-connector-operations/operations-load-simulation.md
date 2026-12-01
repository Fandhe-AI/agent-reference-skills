---
source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations
---

# Load Simulation tool

A support tool that simulates replication of SAP data into BigQuery by calling the connector's BAdI directly (transaction `/GOOG/LOAD_SIMULATE`, program `/GOOG/R_LOAD_SIMULATION`). It is supported for streaming data replication to BigQuery only, not for CDC replication through Pub/Sub or file-based replication to Cloud Storage.

## Signature / Usage

The tool is part of the transport Google Cloud provides for the connector. Because it does not use the underlying SLT framework, SLT triggers are not affected. Do not use it for data replication in production environments. Use a sample mass transfer configuration created with `/GOOG/SLT_SETTINGS`, not your production dataset and BigQuery tables.

Use cases: reproduce and troubleshoot network connectivity, authorization or authentication issues; generate enhanced logs of BigQuery API calls; provide logs to Cloud Customer Care; measure time taken by each replication step; determine an optimal chunk size for SAP tables when SAP LT Replication Server is in an embedded architecture.

Embedded architecture: run it with standard SAP tables such as `MARA` and `T001`. Standalone architecture: run it with the sample table `/GOOG/TEST_REPL` provided with the connector (reading source tables from a remote system is not supported).

### Prerequisites

- The connector is installed and configured (install and streaming configuration guides).
- Intended users have access to the custom transaction `/GOOG/LOAD_SIMULATE` (see the SAP roles and authorizations step in the streaming configuration guide).

### Run the tool

1. In the SAP GUI, enter the `/GOOG/LOAD_SIMULATE` transaction preceded by `/n`:

```text
/n/GOOG/LOAD_SIMULATE
```

2. Click the **Execute** icon. The **SLT Load Simulation** screen displays.
3. In **Processing Options**, make sure **Execute Simulation** is selected.
4. In **Selection Options**, enter the values from the first table below (**Google Cloud Partner** = **BigQuery**).
5. Click the **Execute** icon to run the simulation.
6. When it completes, select the **Display Report** radio button in **Processing Options**.
7. In **Selection Options**, enter **Google Cloud Partner** (**BigQuery**), **Mass Transfer Key**, **Table Name**, optionally a **Report Date** range, and optionally the **Last Execution Only** flag to see the last report with the current one.
8. Click the **Execute** icon to display the report.

To schedule it as a background job on SAP LT Replication Server, use program name `/GOOG/R_LOAD_SIMULATION` (SAP: Scheduling Background Jobs).

## Options / Props

### Selection options

| Field | Description |
|---|---|
| Mass Transfer Key | Mass transfer key of the sample mass transfer configuration |
| Table Name | Source SAP table named in the sample mass transfer configuration |
| Where Condition | Optional data selection condition, up to 255 characters, for example `MATNR GE '000000000400000001' AND MATNR LE '000000000600000001'` for table `MARA` |
| Cycle Count | Number of processing cycles; must be greater than 1; useful to compare reports across cycles |
| Record Count per cycle | Records sent to BigQuery in each cycle; must be greater than 1 |
| Portion size | Number of records out of **Records Count per cycle** that SAP LT Replication Server sends to the connector's BAdI in each portion |
| Exact Records Count | Send exactly **Record Count per cycle** records per cycle; if the table has too few records the tool duplicates existing records only for insertion into BigQuery, not into the source table |
| Use SLT Target Structure | Use the structure of the SLT logging table to get source table fields; if not set, fields are read directly from the source table |
| Detailed Log | Log all defined methods of the connector; if not set, only important methods are logged |
| Clear Previous Results | Clear earlier log records for the same mass transfer and SAP table; if not set, logs are appended |

### Simulation report columns

| Name | Description |
|---|---|
| Transfer Key | Mass transfer key |
| SAP Table | SAP table being replicated |
| Execution Start Timestamp / Completion Timestamp | Start and completion of a connector method |
| Job Number | Unique number generated for each run |
| Cycle Numb | Sequence number of the processing cycle |
| Portion Numb | Sequence number of the portion; the BAdI is called for each portion |
| Class Name / Method Name | Connector class and method; methods are logged in sequence (all with **Detailed Log**, otherwise only important ones) |
| Invoked by Method | Last method that invoked the current method |
| Duration | Total time for the method |
| Recs Count | Records passed to the method (only methods to which records are passed) |
| URI Method / URI String | HTTP method and URL if the ABAP method makes a BigQuery API call |
| Token Source | Source of the authentication token (only if token caching is activated in `/GOOG/CLIENT_KEY`): `A` static attribute value from a specific process; `M` shared memory value shared across processes; `L` new value with memory lock (a new token is generated if there is a memory lock and the cached token cannot be read); `N` new value without memory lock (a new token is generated if a token expires or is not found in memory) |
| Expiration Time | Token expiration time (only with token caching in `/GOOG/CLIENT_KEY`) |
| Token Value | Value of the authentication token used to access BigQuery |
| Return code | `0` for success, otherwise the connector error code (see the troubleshooting guide) |
| Error Text / Error Description | Error title and details |
| Payload size | HTTP payload size to the BigQuery Insert API; if the method fails and the payload is greater than 10 MB, adjust the chunk size to decrease it |
| Information text | Messages raised by the BAdI, for example when dynamic chunking is triggered |
| Status | Status of the method execution; on failure see the troubleshooting guide |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The Token Source and Return code cells hold list items that the source's table flattens into one cell; they are left inline here for that reason.
- The report shows the authentication **Token Value** in clear text; treat saved report output and logs sent to Cloud Customer Care as sensitive.
- Boundary: BigQuery API quotas and request limits are covered by the gcp-bigquery skill.

## Related

- [operations-utilities-create-table-and-field-conversion.md](./operations-utilities-create-table-and-field-conversion.md)
- [operations-dynamic-chunk-size-and-advanced-settings.md](./operations-dynamic-chunk-size-and-advanced-settings.md)
- Troubleshooting (category `bigquery-connector-troubleshooting`): https://docs.cloud.google.com/sap/docs/bq-connector/latest/troubleshooting
