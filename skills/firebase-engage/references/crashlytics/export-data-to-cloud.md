---
source: https://firebase.google.com/docs/crashlytics/export-data-to-cloud
---

# Export Crashlytics data to Google Cloud

Choose between BigQuery and Cloud Logging for raw Crashlytics and Firebase sessions data, and what each allows.

## Signature / Usage

Filter the web logs in the Logs Explorer. Snippet taken from https://firebase.google.com/docs/crashlytics/cloud-logging-custom-alerts

```text
logName="projects/PROJECT_ID/logs/firebasetelemetry.googleapis.com%2Fevents"
severity=ERROR
```

## Options / Props

| | BigQuery | Cloud Logging |
| --- | --- | --- |
| Web apps | No direct export; use a linked dataset or a log sink from Cloud Logging | Automatic after setup |
| Mobile apps | Enable in Settings, Integrations | Enable in Settings, Integrations |
| Best for | SQL analysis, joins with other datasets, Data Studio dashboards | Log-based metrics, alerts, dashboards, correlation with backend logs |
| Further export | Not to Cloud Logging or Cloud Monitoring | To BigQuery, Cloud Storage, or Pub/Sub with log sinks |
| Price model | Storage and queries | Storage; queries are free of charge |

| Question | Approach in Cloud Logging |
| --- | --- |
| What happened on the backend during a crash? | Search with a common identifier, such as a user or request ID |
| Does a device model have more non-fatal errors? | Filter by device model and error type |
| What led to the crash? | Read the breadcrumbs and logs of the entry |
| How many users are affected? | Count unique installation IDs per exception type |
| Does a feature cause more crashes? | Filter by the custom keys that you set |

## Notes

- Both exports contain the same data in a different structure: see [BigQuery dataset schema](./bigquery-dataset-schema.md) and [Cloud Logging schema](./cloud-logging-schema.md).
- Data that reaches BigQuery through a log sink has a different schema from the direct export, so the [example queries](./bigquery-run-queries.md) and the Data Studio template do not work on it unchanged.
- Cloud Monitoring can use log-based metrics directly; no export is needed.
- The official page about working with data in Cloud Logging is merged here, because most of it repeats this overview.
- Source: https://firebase.google.com/docs/crashlytics/cloud-logging-what-can-you-do (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/crashlytics/export-data-to-cloud (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Export to BigQuery](./bigquery-export.md)
- [Export to Cloud Logging](./cloud-logging-export.md)
- [Filters and log-based metrics](./cloud-logging-filtering-and-log-based-metrics.md)
