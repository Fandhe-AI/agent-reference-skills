---
source: https://docs.cloud.google.com/application-integration/docs/cloud-logging
---

# View logs in Cloud Logging

Integration execution logs in Cloud Logging contain status, performance, integration version, request and response parameters, and trigger and task configuration. Cloud Logging is disabled by default for integrations; you enable it by editing the unpublished (`DRAFT`) version of the integration.

## Signature / Usage

### Enable Cloud Logging

Open the integration, select the `DRAFT` version (settings of a published or non-draft unpublished version cannot be modified), click **Integration summary**, and in **Log settings** turn on **Enable Cloud Logging**, choose a **Severity**, and **Save**.

### View logs

Use **Logs > View Cloud Logs**, the **Cloud Logging** column **View** link, or **View Cloud Logs** in the **Test integration** pane. Logs Explorer opens showing the last three hours for the default query:

```text
resource.type=integrations.googleapis.com/IntegrationVersion
```

### Sample queries

All integration execution logs:

```text
resource.type="integrations.googleapis.com/IntegrationVersion"
```

A specific execution ID, searching only the parent executions with that ID:

```text
resource.type="integrations.googleapis.com/IntegrationVersion"
jsonPayload.executionId="EXECUTION_ID"
```

Both parent and child executions launched from the execution ID:

```text
resource.type="integrations.googleapis.com/IntegrationVersion"
"EXECUTION_ID"
```

A specific integration (either form):

```text
resource.type="integrations.googleapis.com/IntegrationVersion"
"INTEGRATION_NAME"
```

```text
resource.type="integrations.googleapis.com/IntegrationVersion"
jsonPayload.integration="INTEGRATION_NAME"
```

Failed executions of a specific integration:

```text
resource.type="integrations.googleapis.com/IntegrationVersion"
jsonPayload.integrationExecutionDetails.integrationExecutionState="FAILED"
jsonPayload.integration="INTEGRATION_NAME"
```

Logs with a specific request parameter name (here `requestUrl`):

```text
resource.type="integrations.googleapis.com/IntegrationVersion"
"requestUrl"
```

## Options / Props

### Severity and captured execution states

| Severity | Execution statuses captured |
|---|---|
| Info | `SUCCEEDED`, `FAILED`, `PROCESSING`, `PENDING`, `SUSPENDED`, `RETRY_ON_HOLD`, `CANCELLED` |
| Error | `FAILED`, `CANCELLED` |
| Warning | `FAILED`, `CANCELLED` (currently both Error and Warning capture the same states) |

### Limitations

| Limit | Detail |
|---|---|
| Log entry size | Cloud Logging supports entries up to 256 KiB. Above that, Application Integration truncates the entry in stages until it fits (see below). |
| Local logging | If local logging is disabled, execution logs are not sent to Cloud Logging even if Cloud Logging is enabled. |

Truncation stages for an entry over 256 KiB:

1. Drop request, response and execution parameters.
2. Drop task configurations and older execution snapshots (only the latest snapshot is retained).
3. Drop all execution snapshots and replay information, truncate the cancellation reason and retain up to the last 10 truncated error messages.
4. Drop error messages if the entry still exceeds the limit.

A truncated entry carries a `REQUEST_PARAM` request parameter whose value starts with `Log size beyond 256KB` and indicates which fields were dropped or truncated. To keep request and response parameters in the entry, update the integration variables so that the value does not exceed the limit. For the full record, view the logs in Application Integration.

## Notes

- The log payload format is the `log_entries` proto: https://github.com/googleapis/googleapis/blob/master/google/cloud/integrations/v1alpha/log_entries.proto (the source links the `v1alpha` file).
- Cloud Logging pricing: https://docs.cloud.google.com/stackdriver/pricing#logging-costs (prices are not copied). General Cloud Logging is covered by `gcp-observability`.
- Source: https://docs.cloud.google.com/application-integration/docs/cloud-logging (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [integration-execution-logs.md](./integration-execution-logs.md)
