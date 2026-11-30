---
source: https://docs.cloud.google.com/apigee/docs/api-monitoring/alerts-notifications
---

# API Monitoring alerts and notifications

Alerts notify you of unusual events such as spikes in traffic or latencies; an event that triggers an alert is an incident. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). Alerts are created in the Google Cloud console Alerting, not in the API Monitoring UI. There are metric-based and log-based alerts.

## Signature / Usage

### Metric-based alert for response code 500

In **Monitoring > Alerting > Policies** create a policy, select the metric below (Apigee hybrid v1.12 and Apigee), add filter `response_code` = `500`, then set condition type **Threshold**, trigger **Any time series violates**, position **Above threshold**, value **1**.

```text
apigee.googleapis.com/proxy/response_count
```

For Apigee hybrid v1.10 or v1.11 use the original metric instead:

```text
apigee.googleapis.com/proxyv2/response_count
```

To restrict to POST requests, add a second filter `method` = `POST`. Choose notification channels and an optional **Documentation** message, then **Create Policy**.

### Log-based alert

In Logs Explorer use **Show query**, run a query like the one below, then **Create alert**.

```text
resource.type="apigee.googleapis.com/Environment"
logName="projects/<project_id>/logs/apigee.googleapis.com%2Fanomaly_event"
```

## Options / Props

### Roles

| Role | Purpose |
|------|---------|
| `roles/monitoring.alertPolicyEditor` | Set up alerts |
| `roles/monitoring.notificationChannelEditor` | Set up notification channels |

### New metrics (Apigee and Apigee hybrid v1.12 and above)

| Metric | Description |
|---|---|
| `apigee.googleapis.com/proxy/details` | Details relevant to the proxy that is deployed to an Apigee environment. |
| `apigee.googleapis.com/proxy/request_count` | Number of requests to the Apigee proxy since the last sample was recorded. |
| `apigee.googleapis.com/proxy/response_count` | Number of responses sent by the Apigee API proxy. |
| `apigee.googleapis.com/proxy/latencies` | Distribution of latencies, which are calculated from the time the request was received by the Apigee proxy to the time the response was sent from the Apigee proxy to the client. |
| `apigee.googleapis.com/target/request_count` | Number of requests sent to the Apigee target since the last sample was recorded. |
| `apigee.googleapis.com/target/response_count` | Number of responses received from the Apigee target since the last sample was recorded. |
| `apigee.googleapis.com/target/latencies` | Distribution of latencies, which are calculated from the time the request was sent to the Apigee target to the time the response was received by the Apigee proxy. Time does not include the Apigee API proxy overhead. |

### Original metrics (Apigee hybrid v1.10 and v1.11 only)

| Metric | Description |
|---|---|
| `apigee.googleapis.com/proxyv2/details` | Details relevant to the proxy that is deployed to an Apigee environment. |
| `apigee.googleapis.com/proxyv2/request_count` | Total number of requests received by the Apigee API proxy. |
| `apigee.googleapis.com/proxyv2/response_count` | Total number of responses returned by the Apigee API proxy. |
| `apigee.googleapis.com/proxyv2/latencies_percentile` | Percentile of all API proxy responses to a request. |
| `apigee.googleapis.com/targetv2/request_count` | Total number of requests received by the Apigee API target. |
| `apigee.googleapis.com/targetv2/response_count` | Total number of responses returned by the Apigee API target. |
| `apigee.googleapis.com/targetv2/latencies_percentile` | Percentile of all API target responses to a request. |

### Filters

| Filter | Description | Metrics |
|---|---|---|
| `env` | Environment for the data. | All |
| `location` | Location for the data. | All |
| `proxy_name` | Proxy for the data. | All |
| `proxy_deployment_type` | Deployment type of the Apigee proxy | `apigee.googleapis.com/proxy/details`, `apigee.googleapis.com/proxyv2/details` |
| `runtime_version` | Runtime version for the data. | Original metrics |
| `instance_id` | Instance ID for the data. | Original metrics |
| `method` | HTTP method for the data. | All |
| `response_code` | HTTP response code for the data. | `apigee.googleapis.com/proxy/response_count`, `apigee.googleapis.com/proxyv2/response_count` |
| `fault_code` | Fault code for the data. | `apigee.googleapis.com/proxy/response_count`, `apigee.googleapis.com/proxyv2/response_count` |
| `fault_source` | Fault source for the data. To catch general errors anywhere in an API network, set `fault_source` to `proxy`. | `apigee.googleapis.com/proxy/response_count`, `apigee.googleapis.com/proxyv2/response_count` |
| `percentile` | Apigee proxy response latencies percentile. | `apigee.googleapis.com/proxyv2/latencies_percentile` |

## Notes

- Starting May 1, 2026, Cloud Monitoring will begin charging for alerting (see Pricing for alerting).
- The `/` before `anomaly_event` (the LOG_ID) must be URL-encoded as `%2F`. Replace `<project_id>` with your project ID.
- The new metrics are recommended where possible; the original metrics are still supported only for Apigee hybrid v1.10 and v1.11.
- The source also shows the Console steps for notification channels and incident details.
- Distance: Cloud Monitoring / Logging alerting itself is covered by `gcp-observability`.
- Deprecated: the Apigee deprecations page (https://docs.cloud.google.com/apigee/docs/deprecations, retrieved 2026-11-30) lists "`ProxyV2` and `TargetV2` metrics | April 17, 2024 | April 17, 2025" (deprecation date / shutdown date), so the original `proxyv2` / `targetv2` metrics above are past their shutdown date.
- Deprecated: the Apigee hybrid supported-platforms page (https://docs.cloud.google.com/apigee/docs/hybrid/supported-platforms, retrieved 2026-11-30) says "The official EOL dates for Apigee hybrid versions 1.13 and older have been reached." This covers the hybrid v1.10, v1.11 and v1.12 versions named on this page.
- Source: https://docs.cloud.google.com/apigee/docs/api-monitoring/alerts-notifications (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [api-monitoring.md](./api-monitoring.md)
- [fault-codes.md](./fault-codes.md)
