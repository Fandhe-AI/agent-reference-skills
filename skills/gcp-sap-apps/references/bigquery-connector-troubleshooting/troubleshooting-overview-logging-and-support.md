---
source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/troubleshooting
---

# Troubleshooting approach, logs, HTTP trace, debugging and diagnostic information for support

How to troubleshoot version 2.15 (latest) of the BigQuery Connector for SAP: where to look, which logs and prefixes to read, how to enable HTTP trace and BAdI debugging, how to reconcile record counts, and what diagnostic information to give Cloud Customer Care.

## Signature / Usage

### Troubleshooting overview

The connector sends all errors to the standard SAP LT Replication Server application logs; you can also use SAP LT Replication Server debugging. Focus areas: infrastructure (network, hardware, operating system); SAP software (source server and SAP LT Replication Server); the connector; Pub/Sub; BigQuery (API and target table); Cloud Storage.

- Determine which area and scope the issue is in, and involve the right teams early (Basis administrators, SAP LT Replication Server administrators, DBAs, Google Cloud security administrators).
- Determine the root cause and make sure what you suspect is not a symptom of a cause elsewhere; SAP systems write logs and traces to several locations.
- Check that system software meets the required minimum versions and connector prerequisites (installation prerequisites: https://docs.cloud.google.com/sap/docs/bq-connector/latest/install#prereqs; software requirements: https://docs.cloud.google.com/sap/docs/bq-connector/latest/planning#reqs-software).
- For older ECC software, make sure your SAP LT Replication Server version is compatible with the ECC version: SAP Note 2577774 - Version compatibility for source and target systems - SLT (https://launchpad.support.sap.com/#/notes/2577774).
- On the SAP source system and SAP LT Replication Server, implement all correction notes for the ABAP-based Migration and Replication Technology: SAP Note 3016862 - DMIS Note Analyzers with separated scenarios for ABAP-based Migration and Replication Technology (https://launchpad.support.sap.com/#/notes/3016862).
- With an SAP user account, read SAP Notes and Knowledge Base Articles in the SAP ONE Support Launchpad (https://launchpad.support.sap.com).

### Logs

SAP LT Replication Server application logs: run transaction `LTRC`, open your configuration and select **Application Logs**; select a table row to display error messages, or use the **Application Logs** tab of a replication to filter runtime log messages.

Message prefixes: errors before records are sent to BigQuery are prefixed `/GOOG/SLT`; errors returned from the BigQuery API, Pub/Sub API or Cloud Storage API (including HTTP errors) are prefixed `/GOOG/MSG`; any other error was issued by SAP LT Replication Server.

Google Cloud logs: in the console open Logs Explorer (https://console.cloud.google.com/logs/query) and specify a resource in the **Query** editor.

BigQuery:

```text
resource.type="bigquery_dataset"
```

Pub/Sub:

```text
resource.type="pubsub_subscription"
```

Cloud Storage:

```text
resource.type="gcs_bucket"
```

### HTTP trace and debugging

Enable the HTTP trace in transaction `SMICM` or `ST05` while troubleshooting, and disable it as soon as you are done to limit the performance impact.

To debug the connector's BAdI code (requires debugging authorization from your SAP administrator): type `/h` in the SAP GUI transaction entry field and press `Enter`; in the **Settings** menu choose **Change Debugger Profile/ Settings**; under **Debug Modes** make sure **System Debugging** is selected; set external breakpoints.

### Data reconciliation

Compare record counts at the source table, the SAP LT Replication Server load or replication statistics in `LTRC`, and the BigQuery target table, using the Replication Validation tool or your own SQL queries (see the operations guide).

### Monitoring

You can monitor several points along the data path from the SAP data source to Google Cloud: infrastructure (network, hardware and operating system); the SAP database layer; the SAP application layer; the connector; Pub/Sub; BigQuery; Cloud Storage. Details are in the operations guide (https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations#monitoring).

### Diagnostic information for Cloud Customer Care

Give these when you open a case:

1. A complete, detailed description of the problem, including the connector version and the date and time it occurred.
2. Error messages, with the screen or transaction (or a screenshot).
3. `LTRC` settings: the **Administration data** tab details for the mass transfer ID.
4. Connector configuration: `/GOOG/CLIENT_KEY` contents (for workloads on Google Cloud, "Specify access settings in `/GOOG/CLIENT_KEY`" in the access-token guide; outside Google Cloud, the JWT guide), `/GOOG/SERVIC_MAP` service mappings, `/GOOG/BQ_PARAM` parameters, the mass transfer configuration in `/GOOG/SLT_SETTINGS`, and the table and field settings of the mass transfer ID.
5. SAP system environment: whether it runs on or outside Google Cloud; SAP LT Replication Server standalone or embedded; `SAP_BASIS` component version and installed SAP product version; SAP logon language and background-mode language; for hosts outside Google Cloud, whether you authenticate with the gcloud CLI or JSON Web Tokens (JWT).
6. Logs: `LTRC` application logs (transaction `LTRC`, select the mass transfer ID, open **Application Logs**, filter by date and timestamp), `ST22` dumps if available, and `SMICM` logs if available (requires switching on the HTTP trace in `SMICM`).

Connector version: in SAP GUI run transaction `/GOOG/BQC_VERSION` (version 2.8 and later). For previous versions: transaction `SE24`, class `/GOOG/CL_GCP_CLIENT_BQ`, **Display**, **Attributes** tab, and note the **Initial value** of attribute `C_USER_AGENT` (expand the column if truncated).

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/troubleshooting (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/getting-support-diag-info (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The `getting-support-diag-info` twin is merged into this page. Contacting Customer Care: https://docs.cloud.google.com/sap/docs/getting-support.
- `/GOOG/CLIENT_KEY`, `SMICM` HTTP traces and the `STRUST` / JWT configuration can contain credentials or tokens; the source does not say how to sanitize them before sending them to support.
- SAP Note contents are not described here (S-user login required); numbers and links are as the source writes them.
- Boundary: Cloud Logging and Logs Explorer are covered by the gcp-observability skill.

## Related

- [troubleshooting-configuration-and-authorization-errors.md](./troubleshooting-configuration-and-authorization-errors.md)
- [troubleshooting-http-ssl-and-data-errors.md](./troubleshooting-http-ssl-and-data-errors.md)
- [troubleshooting-pubsub-and-cloud-storage-errors.md](./troubleshooting-pubsub-and-cloud-storage-errors.md)
- [troubleshooting-operational-issues.md](./troubleshooting-operational-issues.md)
- Operations (category `bigquery-connector-operations`): https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations#monitoring
