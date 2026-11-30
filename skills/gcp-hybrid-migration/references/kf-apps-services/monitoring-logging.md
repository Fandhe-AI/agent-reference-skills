---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/monitoring-logging
---

# Kf logs: application, access and audit logs (Kf 2.11)

Kf provides several types of logs, all queried in Cloud Logging (Logs Explorer): application logs written to `stdout` / `stderr`, access logs from the Istio sidecar, and Kubernetes audit logs.

## Signature / Usage

### Application logs

All logs written to standard output `stdout` and standard error `stderr` are uploaded to Cloud Logging under the log name `user-container`.

```text
resource.type="k8s_container"
log_name="projects/YOUR_PROJECT_ID/logs/user-container"
resource.labels.project_id=YOUR_PROJECT_ID
resource.labels.location=GCP_COMPUTE_ZONE (e.g. us-central1-a)
resource.labels.cluster_name=YOUR_CLUSTER_NAME
resource.labels.namespace_name=YOUR_KF_SPACE_NAME
resource.labels.pod_name:YOUR_KF_APP_NAME
```

### Access logs

Provided through Istio sidecar injection and stored under the log name `server-accesslog-stackdriver`.

```text
resource.type="k8s_container"
log_name="projects/YOUR_PROJECT_ID/logs/server-accesslog-stackdriver"
resource.labels.project_id=YOUR_PROJECT_ID
resource.labels.location=GCP_COMPUTE_ZONE (e.g. us-central1-a)
resource.labels.cluster_name=YOUR_CLUSTER_NAME
resource.labels.namespace_name=YOUR_KF_SPACE_NAME
resource.labels.pod_name:YOUR_KF_APP_NAME
```

### Audit logs

A chronological record of calls made to the Kubernetes API server, useful for investigating suspicious API requests, collecting statistics or creating alerts for unwanted API calls.

```text
resource.type="k8s_container"
log_name="projects/YOUR_PROJECT_ID/logs/cloudaudit.googleapis.com%2Factivity"
resource.labels.project_id=YOUR_PROJECT_ID
resource.labels.location=GCP_COMPUTE_ZONE (e.g. us-central1-a)
resource.labels.cluster_name=YOUR_CLUSTER_NAME
protoPayload.request.metadata.name=YOUR_APP_NAME
protoPayload.methodName:"deployments."
```

## Options / Props

| Log | Log name | Source |
|---|---|---|
| Application logs | `user-container` | `stdout` and `stderr` of the app |
| Access logs | `server-accesslog-stackdriver` | Istio sidecar injection |
| Audit logs | `cloudaudit.googleapis.com%2Factivity` | Kubernetes API server calls (GKE audit logging) |

## Notes

- To give developers and other team members access to logs, follow the Cloud Logging access control instructions; the role `roles/logging.viewer` provides read-only access to logs.
- Logs Router can route the logs to supported destinations.
- Omitted: the sample access log entry, a long JSON document with masked values (`***`) that is not valid JSON; it shows `httpRequest`, `resource`, and `labels` fields such as `source_canonical_service`, `request_id`, `response_flag`, `upstream_cluster` and `service_authentication_policy`.
- Cloud Logging and Logs Router are covered by the `gcp-observability` skill; this page covers only the Kf log names and queries.
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/monitoring-logging (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [run-task.md](./run-task.md)
- [troubleshooting.md](./troubleshooting.md)
