---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-hybrid-jobs
---

# Hybrid jobs and hybrid job triggers (concepts)

Hybrid jobs and job triggers are asynchronous API methods that scan payloads of data sent from virtually any source (other clouds, on-premises, VMs, web and mobile apps) and store the findings in Google Cloud. They combine content methods (you stream data) with storage methods (findings storage, visualization, actions).

## Signature / Usage

### Container details in a `hybridInspect` request

Container details describe the data source (`fullPath`, `rootPath`, `relativePath`, `type`, `version`, and others). They can't be set at the hybrid job or trigger level.

```text
{
  "hybridItem": {
    "item": {...},
    "findingDetails": {
      "containerDetails": {
        "fullPath": "10.0.0.20/database1/table1",
        "relativePath": "table1",
        "rootPath": "10.0.0.20/database1",
        "type": "postgres",
        "version": "9.6"
      },
      "labels": {...}
    }
  }
}
```

### Workflow

1. Write a script or workflow that sends data plus metadata.
2. Create a hybrid job resource or trigger.
3. Send a `hybridInspect` request containing an activation message and the job or trigger identifier.
4. Sensitive Data Protection inspects per the job configuration and saves results to the hybrid job resource with your metadata.
5. Optionally post-scan actions run (BigQuery, email, Pub/Sub).

## Notes

- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API stays `dlp.googleapis.com`.
- Metadata in a hybrid job or hybrid job trigger: required labels (requests for that job or trigger that don't include them are rejected); optional labels (key-value pairs attached to all findings, for example `"env"="prod"`); tabular data options (up to three column names in `hybridOptions.tableOptions.identifyingFields`, when you know the primary keys ahead of time).
- Metadata in a `hybridInspect` request applies only to that request: container details (can't be set at the job or trigger level); the required labels set on the job or trigger; optional labels attached to the findings of that request; tabular data options (fields listed at the job or trigger level are combined with those listed in the request).
- Supported actions: **Save findings to Sensitive Data Protection** and **Save findings to BigQuery** (with hybrid jobs, findings are available while the job is running; with other job types, when the job ends); **Send Pub/Sub** (a message is emitted when the job is done); **Send Email** (sent when the job is done); **Publish to Cloud Monitoring** (findings published when the job is done).
- Inspection options: content methods (stream small payloads with instructions; results are returned to you); storage methods (inspect a BigQuery database, Cloud Storage bucket or Datastore kind; a summary is saved back to the job); hybrid jobs (stream data as with content methods while gaining the storage, visualization and actions of storage inspection jobs; all inspection configuration is managed within Sensitive Data Protection).
- Tabular options apply only to requests that send tabular data such as an `item.table` or a `byteItem` format like CSV; when the columns exist in the table, their values are included with each finding.
- With the Pub/Sub, email and Cloud Monitoring actions, findings are made available when the job ends.
- If the Pub/Sub topic has configuration or permission issues, Sensitive Data Protection retries sending the notification for up to two weeks, after which it is discarded.
- A hybrid job trigger lets you create, activate and stop jobs without updating the script that sends data, because requests carry the trigger identifier.
- Typical scenarios: one-off scan of an external database; daily monitoring of a database not natively supported; scanning incoming data with controlled partitioning; network traffic monitoring with Sensitive Data Protection Filter for Envoy (a WebAssembly HTTP filter for Envoy sidecar proxies).
- The JSON snippet above is a source fragment containing `{...}` elisions, so it is shown as `text`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-hybrid-jobs (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [how-to-hybrid-jobs.md](./how-to-hybrid-jobs.md)
- [concepts-actions.md](./concepts-actions.md)
- [concepts-job-triggers.md](./concepts-job-triggers.md)
