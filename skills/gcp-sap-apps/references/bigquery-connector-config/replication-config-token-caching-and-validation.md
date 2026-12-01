---
source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-with-bq-streaming-api
---

# Token caching, testing and validating replication

Final steps of configuring the BigQuery Connector for SAP: enabling access token caching, testing the replication configuration with data provisioning, validating replication in SAP LT Replication Server and in BigQuery or Cloud Storage, and the Replication Validation tool (streaming data replication). Token caching can be used on all three replication paths, but only with the access token authentication method; the Replication Validation tool section is from the streaming data replication guide.

## Signature / Usage

### Enable token caching

Applies to the access token authentication method only. For JWT and JWT project-specific authentication the authentication guides tell you to leave **Token Caching** and **Token Refresh Seconds** blank in `/GOOG/CLIENT_KEY`, so skip this section for those methods.

For the access token method, select the **Token Caching** flag in the client key table `/GOOG/CLIENT_KEY` (https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-access-token#specify-clientkey-table). The access token is then cached in the Shared Memory of the SAP LT Replication Server application server for the duration set in **Token Refresh Seconds** of `/GOOG/CLIENT_KEY`. If **Token Refresh Seconds** is not specified or is `0`, the token is cached for the value of the `CMD_SECS_DEFLT` parameter in the advanced settings (https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations#advanced-settings).

### Clear the cached access token

After you update the roles of the service account the connector uses, the new token is retrieved only after the cached one expires. To clear it manually, enter transaction `SE38` and run the program `/GOOG/R_CLEAR_TOKEN_CACHE`.

### Test the replication configuration

1. Open the SAP LT Replication Server Cockpit (transaction `LTRC`).
2. Click the mass transfer configuration of the table replication you are testing, then **Data Provisioning**.
3. In the **Data Provisioning** panel enter the source table name, select the type of provisioning (for example **Start Load**) and click the **Execute** icon. The progress is shown on the **Participating objects** screen.

If the table does not exist in BigQuery, the connector creates it from a schema built from the table and field attributes defined in `/GOOG/SLT_SETTINGS` (CDC and streaming paths). For Cloud Storage the replication fails if the target bucket does not exist; create the bucket and folder structure manually. The duration of an initial load depends on the size of the table and its records. Messages are written to the **Application Logs** section of `LTRC`. Alternatively test with the Load Simulation tool (https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations#load-simulation-tool, streaming data replication guide).

### Validate replication

In SAP LT Replication Server (`LTRC`): the **Load Statistics** tab shows the status of the load and the **Data Transfer Monitor** tab the progress of the job; the **Application Logs** screen shows all messages returned by BigQuery (or Cloud Storage), the connector and SAP LT Replication Server. Messages from connector code start with the prefix `/GOOG/SLT`; messages returned from the BigQuery API (or the Cloud Storage JSON API) start with `/GOOG/MSG`; SAP LT Replication Server messages have no `/GOOG/` prefix.

In BigQuery (BigQuery page, **Explorer** search for the target table): **Preview** shows inserted rows and fields, **Schema** the field names and data types, **Details** the table size and total number of rows.

In Cloud Storage (file-based replication): preview the text content of the JSON file to confirm that records include the source SAP field names and the mandatory record timestamp; check object metadata (**Size**, **Creation time**, **Storage class**). Files are named `SLT\_CONNECTOR\_SAP_TABLE_NAME\_TIMESTAMP_IN_YYYYMMDDHHMMSS.json`.

### Run the Replication Validation tool (streaming data replication)

If the **Extra Fields Flag** was selected, the tool generates reports that compare the number of records in the BigQuery table with the record counts in SAP LT Replication Server statistics or the source table.

1. In the SAP GUI, enter the `/GOOG/REPLIC_VALID` transaction preceded by `/n`:

```text
/n/GOOG/REPLIC_VALID
```

2. In **Processing Options** click the **Execute Validation** radio button.
3. In **Selection Options**: **GCP Partner Identifier** **BigQuery**; **Check Type** one of Initial Load Counts, Replication Counts, Current Counts; **Check Date** if displayed; **Mass Transfer Key**; optionally **Tables Names**.
4. Click the **Execute** icon. After the check, in **Processing Options** click **Display Report** and **Execute**.

### Next steps for file-based replication to Cloud Storage

The connector's delivery cycle is complete when the JSON files are in the bucket; you own the ingestion into BigQuery. The connector delivers Newline Delimited JSON (NDJSON), which standard BigQuery tools can load. Ingest the files with BigQuery Data Transfer Service (https://docs.cloud.google.com/bigquery/docs/cloud-storage-transfer) or batch load jobs (https://docs.cloud.google.com/bigquery/docs/loading-data-cloud-storage-json), then implement deduplication logic in BigQuery, because ingestion appends data and SAP updates result in new files rather than modifying existing ones.

## Options / Props

| Message prefix | Origin |
|---|---|
| `/GOOG/SLT` | BigQuery Connector for SAP code in SAP LT Replication Server |
| `/GOOG/MSG` | Returned from the BigQuery API (Cloud Storage JSON API for file-based replication) |
| none | SAP LT Replication Server |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-with-bq-streaming-api (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-with-bq-storage-write-api (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-gcs-file-replication (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The file name pattern is copied as written in the source, including the backslashes.
- Source inconsistency: the replication configuration sources describe enabling **Token Caching** without naming an authentication method, while the JWT and JWT project-specific authentication sources (https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-jwt, https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-jwt-project-specific-sa) list **Token Caching** and **Token Refresh Seconds** as "Leave this field blank". This page follows the authentication sources for which method uses the flag.
- Token caching: for workloads not on Google Cloud, cached tokens also prevent technical issues when several SAP LT Replication Server processes request a token at the same time during huge loads; for workloads on Google Cloud using a user-managed service account (https://docs.cloud.google.com/iam/docs/service-account-types#user-created) caching can bring a significant improvement because retrieving a token involves two HTTP calls.
- The Replication Validation tool flags mismatched record counts with a red circle; a mismatch does not always indicate a problem, and a BigQuery record count moderately higher than the source count is normal (https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations#rvt-status-field, https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations#replication_validation_tool).
- To identify the most recent record when deduplicating Cloud Storage data, use the record timestamps provided by the **Extra Fields Flag**.
- Starting a load or provisioning job runs against the connected SAP source system; test with a small table first.
- For problems see the troubleshooting guide (https://docs.cloud.google.com/sap/docs/bq-connector/latest/troubleshooting) and, for support, collect diagnostic information and contact Cloud Customer Care (https://docs.cloud.google.com/sap/docs/getting-support).
- The source also shows Google Cloud console steps for checking tables and buckets; these forms are omitted.
- Boundary: BigQuery Data Transfer Service and load jobs are covered by the gcp-bigquery skill; Cloud Storage objects by gcp-storage.

## Related

- [replication-config-prerequisites-and-ltrc.md](./replication-config-prerequisites-and-ltrc.md)
- [replication-config-mass-transfer.md](./replication-config-mass-transfer.md)
