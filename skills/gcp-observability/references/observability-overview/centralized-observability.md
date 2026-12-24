---
source: https://docs.cloud.google.com/stackdriver/docs/observability/best-practices-centralized-observability
---

# Centralized observability best practices

Govern storage and access for log, metric and trace data across folders and projects, and give teams a unified view. Log data can be centralized when it is written; metric and trace data stay in the origin project and are combined only when they are read.

## Signature / Usage

In each viewing project, set the default log scope and the default trace scope; for a standard project also configure the metrics scope.

Snippet taken from https://docs.cloud.google.com/stackdriver/docs/observability/scopes (`OBSERVABILITY_SCOPE_ID` is `_Default`, `LOCATION` is `global`):

```bash
gcloud observability scopes update OBSERVABILITY_SCOPE_ID \
   --log-scope=LOG_SCOPE_FQN_ID\
   --trace-scope=TRACE_SCOPE_FQN_ID\
   --location=LOCATION\
   --project=PROJECT_ID
```

## Options / Props

### Aggregation by telemetry type

| Telemetry type | Write-time aggregation | Views | Read-time aggregation |
|---|---|---|---|
| Log data | Supported. Required audit logs always match the `_Required` sink of the origin resource; by default other logs match its `_Default` sink and stay in the `_Default` bucket | `_AllLogs` on every bucket, custom views, and `_Default` on the `_Default` bucket | Log scope: up to 100 log views |
| Metric data | Not supported; stored in the origin project | Not supported | Metrics scope: up to 375 projects by default, up to 3,500 with a quota increase |
| Trace data | Not supported; spans are stored in the `Spans` dataset of the origin project's `_Trace` observability bucket | Only the system-created `_AllSpans` | Trace scope: up to 200 `_AllSpans` views |

### Which project to use for viewing

| Project | Metrics scope | Log scope and trace scope |
|---|---|---|
| Management project (use it if your hierarchy has one) | Synchronized automatically with the member projects; request a quota increase above 375 | You create them and set them as the defaults |
| Standard project | You configure it | You create them and set them as the defaults |

### Roles to view the data

| Data | Role | Granted on |
|---|---|---|
| Metric data | Monitoring Viewer (`roles/monitoring.viewer`) | The project where the principal views the data |
| Trace data | Cloud Trace User (`roles/cloudtrace.user`) | The viewing project and every project that stores trace data |
| Log data | See [centralize-log-data.md](./centralize-log-data.md) | The storage project's views and the viewing project |

## Notes

- Set organization policies, default settings for observability buckets and default resource settings for Cloud Logging before you create projects. They decide the location and CMEK of new buckets. You can't edit the location or encryption model of an existing bucket in place, though you might be able to reprovision a `_Trace` observability bucket.
- Choose the boundary (organization, folder or tag-based) by comparing the number of projects with the scope limits above.
- Grant roles to groups instead of individuals.
- The system creates the `_Trace` bucket when a project receives spans and the bucket doesn't exist. To aggregate more than 200 projects, create several trace scopes.
- Required audit logs are stored at no charge in their origin resource; centralizing them adds ingestion charges.
- Source: https://docs.cloud.google.com/stackdriver/docs/observability/best-practices-centralized-observability (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/stackdriver/docs/observability/scopes (command; retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/stackdriver/docs/observability/centralize-metric-data (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/stackdriver/docs/observability/centralize-trace-data (retrieved 2026-12-24)

## Related

- [centralize-log-data.md](./centralize-log-data.md)
- [scopes.md](./scopes.md)
- [setup-application-monitoring.md](./setup-application-monitoring.md)
- [metrics-scope-for-management-projects.md](../monitoring-concepts-metrics/metrics-scope-for-management-projects.md)
