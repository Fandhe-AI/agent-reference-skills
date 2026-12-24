---
source: https://docs.cloud.google.com/stackdriver/docs/observability/centralize-log-data
---

# Centralize log data

Route log entries from many projects to one dedicated project with log sinks (write-time aggregation), then query them through a log scope (read-time aggregation).

## Signature / Usage

### Create a folder-level aggregated sink

Snippet taken from https://docs.cloud.google.com/logging/docs/export/aggregated_sinks (for an intercepting sink, also pass `--intercept-children`; its destination must be a project):

```bash
gcloud logging sinks create SINK_NAME \
  SINK_DESTINATION  --include-children \
  --folder=FOLDER_ID --log-filter="INCLUSION_FILTER"
```

After you create the sink, grant its service account permission to write to the destination.

### Recommended steps

1. Choose a dedicated project whose lifecycle you manage.
2. Route log entries to it. For a folder, use an aggregated sink with an empty inclusion filter, child resources included and interception enabled. If the dedicated project is in that folder, add an exclusion filter for it. For specific or tag-bounded projects, change the destination of the `_Default` sink in each source project. This routes only non-required logs. To centralize required logs as well, either remove the exclusions from that `_Default` sink or create a custom sink in the source project whose inclusion filter matches the filter of its `_Required` sink.
3. In the dedicated project, keep operational logs in the `_Default` bucket; the `_Default` sink there needs no change.
4. If you centralize required audit logs, in the dedicated project create a custom bucket (for example `CentralizedAudit`) and a custom sink whose inclusion filter matches the filter of the `_Required` sink. Exclude the dedicated project's own required logs, unless you want the required logs of all projects in that one bucket.
5. In the viewing project, create a log scope that lists the `_AllLogs` view of the central `_Default` bucket, and set it as the default log scope. For required logs, create another log scope with the `_AllLogs` views of the `_Required` and `CentralizedAudit` buckets.

## Options / Props

### Dedicated project

| Project | Recommendation |
|---|---|
| Standard project | Recommended when you don't use a self-managed management project |
| Self-managed management project | Recommended when it governs the boundary; you create the project and a capability configuration designates it |
| Google-managed project (`google-mpf-*`, `google-mpo-*`) | Don't use. Google Cloud deletes it, with its log buckets and configuration, when you disable the capability or delete the capability configuration |

### Route to a project or to a log bucket

| | Project (recommended) | Log bucket in another project |
|---|---|---|
| Intercepting aggregated sink | Supported; the destination must be a project | Not supported |
| Log-based alerting in the destination project | Works for incoming project-originated logs that are routed to a log bucket there | Not available; the entries bypass the Log Router of that project |
| Log-based metrics in the destination project | Project-scoped and bucket-scoped user-defined metrics; system-defined metrics are incremented | Bucket-scoped only |
| Coupling | Source sinks name only the project ID | Source sinks name the project, location and bucket |
| Limits | Destination sinks can't forward to another project; exclusion filters are needed to avoid unintended storage | The service account of each source sink needs bucket permissions such as `roles/logging.bucketWriter` |

### Roles to view the logs

| Role | Granted on |
|---|---|
| Logs View Accessor (`roles/logging.viewAccessor`) | The log views, or the storage project with an IAM condition |
| Logs Viewer (`roles/logging.viewer`) | The viewing project, to select log scopes; it gives no access to logs in a separate storage project |

## Notes

- Routing entries from child resources applies to all descendant projects and folders. You can't exclude a child folder; use sinks in each project instead.
- The `_Default` sink excludes required logs. The `_Required` sink matches only entries that originate in its own project, so incoming required logs need the custom sink.
- Include `Audit` in the name of the bucket for required logs, in any capitalization. A separate bucket lets you set its access, retention and CMEK independently.
- You can't change the location or encryption model of an existing log bucket. To control them for the `_Default` bucket, configure the default resource settings for Cloud Logging before you create the project.
- The system-created log scope `_Default` lists only its own project. A log scope can list at most 100 log views.
- An intercepting sink stops matching entries from reaching sinks in child resources, except the `_Required` sinks. Try it on a disposable folder first; see [aggregated-sinks-overview.md](../logging-routing-sinks/aggregated-sinks-overview.md).
- Source: https://docs.cloud.google.com/logging/docs/export/aggregated_sinks (command; retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/stackdriver/docs/observability/centralize-log-data (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [centralized-observability.md](./centralized-observability.md)
- [scopes.md](./scopes.md)
- [central-log-storage.md](../logging-routing-sinks/central-log-storage.md)
- [log-views-overview.md](../logging-buckets-views/log-views-overview.md)
