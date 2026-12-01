---
source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations
---

# Transport mass transfer settings, update the connector, view settings and version

How to move mass transfer settings from a development system to production, update the BigQuery Connector for SAP (delivered as SAP transports) and the Google Cloud CLI on the SAP LT Replication Server host, and display the connector settings and version.

## Signature / Usage

### Export mass transfer settings from a development system

Settings have three optional parts: the advanced replication settings (transaction `LTRS`), the client key settings in table `/GOOG/CLIENT_KEY` (transaction `SM30`), and the connector mass transfer settings (transaction `/GOOG/SLT_SETTINGS`). Validate the settings in a QA or sandbox environment before moving them to production.

1. Export the advanced replication settings: run `LTRS`, select the mass transfer records, choose **File** > **Export All Settings**, select a destination in the **Export Settings** dialog and click **Save** (a compressed CSV file on your workstation).
2. Export the connector mass transfer settings: run `/GOOG/SLT_SETTINGS`:

```text
/n/GOOG/SLT_SETTINGS
```

   In **Settings Table** select **Mass Transfer**, select the mass transfer records, click **Transport Mass Transfer**, enter the transport request number in **Prompt for Workbench request** and click **Continue**. For each selected record the settings of `/GOOG/BQ_MASTR`, `/GOOG/BQ_TABLE` and `/GOOG/BQ_FIELD` are included in the transport.
3. Export the client key settings by manually including the contents of table `/GOOG/CLIENT_KEY` in the transport request.
4. Save the files to your local workstation.

### Import mass transfer settings into a production system

1. Create an SAP LT Replication Server replication configuration for the mass transfer settings.
2. Import the advanced replication settings: run `LTRS`, select the mass transfer created in step 1, choose **File** > **Import All Settings**, select the compressed file in **Choose File** and click **Open**.
3. Import the transport request that contains the mass transfer settings.
4. Run `SM30` and update the client key settings as necessary for production.
5. Run `/GOOG/SLT_SETTINGS` and verify the correct mass transfers are displayed in the **Mass Transfers** screen.
6. In the **Mass Transfer ID** column, replace the development mass transfer ID with the ID of the replication configuration created in step 1.
7. In the **Tables** and **Fields** screens, update other table and field mapping values as necessary for production.
8. Test the configuration by starting an initial load or replication.

### Update the BigQuery Connector for SAP

Google Cloud delivers new releases as SAP transports. SAP administrators update as follows:

1. Deactivate the configuration in SAP LT Replication Server.
2. Import the new SAP transport request.
3. After validating the successful import and object activation, activate the configuration in SAP LT Replication Server.

### View settings and version

- Display the mass transfer settings: execute transaction `/GOOG/SLT_SETT_DISP`.
- Display the installed connector version: execute transaction `/GOOG/BQC_VERSION`.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Keep the SAP LT Replication Server host's Google Cloud CLI updated; see https://docs.cloud.google.com/sdk/docs/components (Managing gcloud CLI components). Cloud CLI management itself is covered by the gcp-cli skill.
- Connector release information: https://docs.cloud.google.com/sap/docs/bq-connector/whats-new.
- The twin shows the `/n/GOOG/SLT_SETTINGS` entry as a plain code block twice (export and import); it is given once here.
- The source gives no key-protection steps for the `/GOOG/CLIENT_KEY` contents that you include in a transport request.
- The update steps deactivate and reactivate the SAP LT Replication Server configuration, which affects a running SAP system; try them in a non-production system first.
- Migrating from streaming data replication to CDC replication through Pub/Sub requires connector version 2.9 or later; see the migration page.

## Related

- [migration-streaming-to-cdc-replication.md](./migration-streaming-to-cdc-replication.md)
- [operations-monitoring.md](./operations-monitoring.md)
- Config (category `bigquery-connector-config`): https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-with-bq-storage-write-api
