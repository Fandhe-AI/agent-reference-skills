---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/metrics-enable
---

# Apigee hybrid metrics collection and configuration (v1.17)

Applies to Apigee hybrid v1.17. Apigee hybrid collects operational metrics to monitor the health of hybrid services and to set up alerts. Apigee uses Open Telemetry for metrics collection; the collected metrics are sent to Cloud Operations (Cloud Monitoring), where you can view, search and analyze metrics and manage alerts. Metrics collection is enabled by default. This page covers the overrides configuration that sends metrics to Cloud Operations for GKE and how to disable collection.

## Signature / Usage

### Required configuration

The following overrides file settings configure metrics collection:

```yaml
gcp:
  region: $GCP_REGION
  projectID: $GCP_PROJECT_ID

metrics:
  serviceAccountPath: $SERVICE_ACCOUNT_PATH
```

Example:

```yaml
gcp:
  region: us-central1
  projectID: acme-project

metrics:
  serviceAccountPath: ./service-accounts/metrics-sa.json
```

### Disable metrics collection

Add the following configuration to your overrides and apply it to the cluster:

```yaml
metrics:
  enabled: false
```

## Options / Props

| Placeholder | Description |
|-------------|-------------|
| `$GCP_REGION` | The Google Cloud region where `apigee-logger` and `apigee-metrics` push their data. |
| `$GCP_PROJECT_ID` | The project where `apigee-logger` and `apigee-metrics` push their data. |
| `$SERVICE_ACCOUNT_PATH` | Path on your filesystem to the Google Cloud service account key file downloaded during the Apigee hybrid installation procedure. The service account associated with the key must have the **Monitoring Metrics Writer** role. |

## Notes

- One Open Telemetry pod runs per node (it can run on any pod in the node). The Open Telemetry collector scrapes application metrics data from all hybrid services and sends it to Cloud Operations. Application metrics data is made available on a port as an internal Kubernetes service; in the Monitoring Metrics Explorer you can select metrics such as read request count, read request latency, write request count and write request latency.
- The service account key file is a credential: the source stores it at `serviceAccountPath` in the overrides; keep it out of source control. See `metrics.serviceAccountPath` in the Configuration property reference: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/config-prop-ref#metrics-serviceaccountpath
- To use your own metrics system (Prometheus or Grafana) in parallel with or instead of the default, the source points to the Apigee Community article "Bring your own Prometheus (and Grafana) to monitor Apigee hybrid".
- Merged pages: `metrics-enable` and `metrics-collection` (overview). The collection architecture diagram is not reproduced.
- Cloud Monitoring itself is covered by `gcp-observability`.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/metrics-enable (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/metrics-collection (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [metrics-view.md](./metrics-view.md)
- [cluster-monitoring-guidelines.md](./cluster-monitoring-guidelines.md)
- [data-collection.md](./data-collection.md)
