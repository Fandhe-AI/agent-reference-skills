---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/monitoring-logging
---

# Kf logs: application, access and audit logs (Kf 2.11)

Kf provides several types of logs, all queried in Cloud Logging (Logs Explorer): application logs written to `stdout` / `stderr`, access logs from the Istio sidecar, and Kubernetes audit logs.

## Signature / Usage

### Application logs

All logs written to standard output `stdout` and standard error `stderr` are uploaded to Cloud Logging. GKE stores container output in the logs `stdout` and `stderr`; the source names the log `user-container`, which its sample log entry shows as the `container_name` resource label (see Notes).

Adapted (not in the official docs): `log_name="projects/YOUR_PROJECT_ID/logs/user-container"` is replaced by `(log_id("stdout") OR log_id("stderr"))`, and the `(e.g. us-central1-a)` example after `GCP_COMPUTE_ZONE` is moved to the Notes.

```text
resource.type="k8s_container"
(log_id("stdout") OR log_id("stderr"))
resource.labels.project_id=YOUR_PROJECT_ID
resource.labels.location=GCP_COMPUTE_ZONE
resource.labels.cluster_name=YOUR_CLUSTER_NAME
resource.labels.namespace_name=YOUR_KF_SPACE_NAME
resource.labels.pod_name:YOUR_KF_APP_NAME
```

The App Pod also runs the Istio sidecar. To show only the App container, add `resource.labels.container_name="user-container"`; that container name is taken from the source's sample access log entry and is not confirmed for application log entries.

### Access logs

Provided through Istio sidecar injection and stored under the log name `server-accesslog-stackdriver`.

Adapted (not in the official docs): the `(e.g. us-central1-a)` example after `GCP_COMPUTE_ZONE` is moved to the Notes.

```text
resource.type="k8s_container"
log_name="projects/YOUR_PROJECT_ID/logs/server-accesslog-stackdriver"
resource.labels.project_id=YOUR_PROJECT_ID
resource.labels.location=GCP_COMPUTE_ZONE
resource.labels.cluster_name=YOUR_CLUSTER_NAME
resource.labels.namespace_name=YOUR_KF_SPACE_NAME
resource.labels.pod_name:YOUR_KF_APP_NAME
```

### Audit logs

A chronological record of calls made to the Kubernetes API server, useful for investigating suspicious API requests, collecting statistics or creating alerts for unwanted API calls.

Adapted (not in the official docs): the resource type is `k8s_cluster` instead of `k8s_container`, and the `(e.g. us-central1-a)` example after `GCP_COMPUTE_ZONE` is moved to the Notes.

```text
resource.type="k8s_cluster"
log_name="projects/YOUR_PROJECT_ID/logs/cloudaudit.googleapis.com%2Factivity"
resource.labels.project_id=YOUR_PROJECT_ID
resource.labels.location=GCP_COMPUTE_ZONE
resource.labels.cluster_name=YOUR_CLUSTER_NAME
protoPayload.request.metadata.name=YOUR_APP_NAME
protoPayload.methodName:"deployments."
```

## Options / Props

| Log | Log name | Source |
|---|---|---|
| Application logs | `stdout`, `stderr` (container `user-container`) | `stdout` and `stderr` of the app |
| Access logs | `server-accesslog-stackdriver` | Istio sidecar injection |
| Audit logs | `cloudaudit.googleapis.com%2Factivity` | Kubernetes API server calls (GKE audit logging) |

## Notes

- To give developers and other team members access to logs, follow the Cloud Logging access control instructions; the role `roles/logging.viewer` provides read-only access to logs.
- Logs Router can route the logs to supported destinations.
- Omitted: the sample access log entry, a long JSON document with masked values (`***`) that is not valid JSON; it shows `httpRequest`, `resource`, and `labels` fields such as `source_canonical_service`, `request_id`, `response_flag`, `upstream_cluster` and `service_authentication_policy`.
- Corrected from the official docs: the audit log query is written with `resource.type="k8s_container"`; the Kubernetes API server audit logs (`cloudaudit.googleapis.com/activity`) are on the `k8s_cluster` resource type, as in the Cloud Logging query library ("Kubernetes cluster deployment": `resource.type="k8s_cluster" AND log_id("cloudaudit.googleapis.com/activity") AND protoPayload.methodName:"deployments"`, https://docs.cloud.google.com/logging/docs/view/query-library, `gcp-observability`).
- Adapted from the official docs: the source writes `resource.labels.location=GCP_COMPUTE_ZONE (e.g. us-central1-a)` in each query; the example is removed from the queries because statements given without an operator are joined with an implicit `AND` and a bare value is a global restriction matched against every field (https://docs.cloud.google.com/logging/docs/view/logging-query-language, `gcp-observability`), so `(e.g. us-central1-a)` would become another search term. Replace `GCP_COMPUTE_ZONE` with the cluster location, for example `us-central1-a`.
- Cloud Logging and Logs Router are covered by the `gcp-observability` skill; this page covers only the Kf log names and queries.
- Corrected from the official docs: "stored under the log name `user-container`" and `log_name="projects/YOUR_PROJECT_ID/logs/user-container"` — https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/monitoring-logging. GKE writes container output to the logs `stdout` and `stderr`: the Cloud Logging query library lists "Stdout container logs across all pods and containers in a cluster" as `resource.type="k8s_container" AND log_id("stdout")` and container error logs with `log_id("stderr")` (https://docs.cloud.google.com/logging/docs/view/query-library, `gcp-observability`), and the log entry data model gives `projects/my-project/logs/stdout` as a log name (https://docs.cloud.google.com/logging/docs/log-entry-data-model). In the source's sample access log entry, `user-container` is the `container_name` label of the `k8s_container` resource, not a log name.
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/monitoring-logging (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [run-task.md](./run-task.md)
- [troubleshooting.md](./troubleshooting.md)
