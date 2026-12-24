---
source: https://docs.cloud.google.com/stackdriver/docs/observability/setup-application-monitoring
---

# Set up Application Monitoring

Configure the observability scope (default log scope, metrics scope, default trace scope) of the App Hub host project or management project, grant IAM roles, and associate alerting policies with App Hub applications so that logs, metrics, traces and alerts of an application appear in one place even when stored in several projects.

## Signature / Usage

### Log scope entries for a management project without an aggregated sink

Add one `_Default/_AllLogs` view for the management project and one for each member project to a log scope, then set it as the default log scope:

```text
_Default/_AllLogs     my-folder-mp
_Default/_AllLogs     project-in-my-folder
_Default/_AllLogs     another-project-in-my-folder
```

### Set the default scopes

Snippet taken from https://docs.cloud.google.com/stackdriver/docs/observability/scopes (`OBSERVABILITY_SCOPE_ID` is `_Default`, `LOCATION` is `global`):

```bash
gcloud observability scopes update OBSERVABILITY_SCOPE_ID \
   --log-scope=LOG_SCOPE_FQN_ID\
   --trace-scope=TRACE_SCOPE_FQN_ID\
   --location=LOCATION\
   --project=PROJECT_ID
```

## Options / Props

### Required roles

| Task | Role | Granted on |
|---|---|---|
| Configure sink and scopes (aggregated log sink) | Organization Administrator (`roles/resourcemanager.organizationAdmin`) | Organization |
| Only configure scopes | Observability Editor (`roles/observability.editor`) | Host / management project |
| Only configure scopes | Logs Configuration Writer (`roles/logging.configWriter`) | Host / management project |
| Only configure scopes | Monitoring Metrics Scopes Admin (`roles/monitoring.metricsScopesAdmin`) | Host / management project and each project added to the metrics scope |
| Only configure scopes | Cloud Trace User (`roles/cloudtrace.user`) | Host / management project |
| Only configure scopes | App Hub viewer (`roles/apphub.viewer`) | Host / management project |
| Enable the Observability API | `serviceusage.services.enable` (Owner `roles/owner` or Service Usage Admin `roles/serviceusage.serviceUsageAdmin`) | Each project storing trace data |

### Roles to grant to viewers

| Role | Granted on |
|---|---|
| Logs View Accessor (`roles/logging.viewAccessor`) | Log views in the default log scope |
| Logs Viewer (`roles/logging.viewer`) | Host / management project and other projects in its default log scope (most entries of `_Default`) |
| Monitoring Editor (`roles/monitoring.editor`) or Monitoring Viewer (`roles/monitoring.viewer`) if no alerting policy creation | Host / management project |
| Cloud Trace User (`roles/cloudtrace.user`) | Host / management project and projects in the default trace scope |
| App Hub viewer (`roles/apphub.viewer`) | Host / management project |

### Alerting policy label keys

| Key | Meaning |
|---|---|
| `apphub_application_location` | Application location |
| `apphub_application_id` | Application ID |
| `apphub_service_id` or `apphub_workload_id` | Service or workload ID |

## Notes

- The target project is an App Hub host project or a management project. Each project has a single observability scope; you do not edit it directly but configure its default log scope, metrics scope and default trace scope.
- Default log scope, by situation: with an organization-level aggregated sink to a centralized log bucket, create a log view on that bucket for application logs, create a log scope with that view in the host / management project and set it as default. With a management project and no organization-level aggregated sink or nested folders, create an intercepting aggregated sink for the resource that hosts the management project, routing to the `_Default` log bucket of the management project, and make sure the log scope named `_Default` (listing the `_AllLogs` view of that bucket) is the default. Without an aggregated sink, list log views of the buckets storing the logs. An intercepting sink stops matching logs from reaching sinks in child resources, except the `_Required` sinks; try it on a disposable folder first. The source gives this recommendation for any management project, but a sink on the parent folder or organization covers all of its child projects, so with a tag-based or single-project boundary it can also intercept logs of projects that aren't members. For specific or tag-bounded projects, the centralization guide changes the `_Default` sink in each source project instead; see [centralize-log-data.md](./centralize-log-data.md).
- Source inconsistency: this page routes logs to the `_Default` bucket of the management project, while the centralization guide says not to centralize logs in a Google-managed project (`google-mpf-*`, `google-mpo-*`), such as the management project that Google Cloud creates for an app-enabled folder, because Google Cloud deletes it with its log buckets when you disable the capability. Use a standard project or a self-managed management project as the destination.
- Metrics scope: for a management project, a background task keeps it synchronized with the member projects within the metrics scope quota (default 375: the management project and up to 374 member projects); beyond the quota, the metric data of the remaining projects isn't available. See [metrics-scope-for-management-projects.md](../monitoring-concepts-metrics/metrics-scope-for-management-projects.md). For a host project, configure the metrics scope yourself and update it when the set of projects changes.
- Default trace scope: enable the Observability API (`observability.googleapis.com`) in each project storing trace data, create a trace scope in the host / management project with those projects (the member projects for a management project), and set it as default. The topology graph only shows trace data from projects in the same organization as the host / management project.
- Alerting policies get application labels in the console (Alerting > Edit > Notifications and name > Application labels) or via gcloud, Terraform or the Cloud Monitoring API using exactly the keys above; the labels are also included in alerts created by the policy. Service and workload labels are not attached automatically.
- The Organization Administrator role on the organization is a broad grant; the source offers it only for configuring an aggregated sink together with scopes. Use the narrower scope-only roles when no sink is needed.
- Sink and log bucket creation details are in other pages of this skill; IAM role grants in `gcp-foundation`.
- Source: https://docs.cloud.google.com/stackdriver/docs/observability/centralize-log-data (sinks for folders and tag-bounded projects, dedicated project; retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/stackdriver/docs/observability/setup-application-monitoring (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [scopes.md](./scopes.md)
- [centralized-observability.md](./centralized-observability.md)
- [application-monitoring.md](./application-monitoring.md)
- [application-monitoring-labels.md](./application-monitoring-labels.md)
- [application-topology.md](./application-topology.md)
