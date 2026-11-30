---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/cluster-monitoring-guidelines
---

# Apigee hybrid cluster monitoring guidelines (v1.17)

Applies to Apigee hybrid v1.17; intended for hybrid cluster administrators and org admins. Hybrid clusters provide SLI (Service Level Indicator) metrics. Monitoring falls into four groups: Traffic, Database, Apigee control plane and Infrastructure. API traffic monitoring is the same for Apigee (X) and Apigee hybrid clusters: Apigee users have the API traffic SLI metrics (Proxy, Target, Policy) in the org's Google Cloud project.

## Signature / Usage

Every SLI metric is identified by a Cloud Monitoring resource type. Three are common to all hybrid metrics: `k8s_container` (system level metrics), `Proxy` (Apigee API proxy metrics) and `Target` (Apigee API target metrics). Resource-type labels (for `k8s_container`: `cluster_name`, `pod_name`, `container_name`) combine with metric labels to monitor health and performance. Metric names carry the `apigee.googleapis.com/` prefix:

```text
apigee.googleapis.com/proxy/request_count
```

## Options / Props

### Alert thresholds

| Level | Meaning |
|-------|---------|
| Healthy | Value is less than the warning threshold. |
| Concerning | Value greater than the warning threshold, but less than the Critical threshold. |
| Critical | Value > Critical threshold. |

Threshold values vary greatly with traffic patterns and SLO/SLA agreements; determine them from Cloud Monitoring dashboards built with the PromQL below or from Apigee analytics, and tune them on an on-going basis.

### Traffic

| Metric | Resource type | Filter / Group by | Aggregator | Alert consideration and threshold | Cloud Monitoring dashboard PromQL |
|--------|---------------|-------------------|------------|-----------------------------------|-----------------------------------|
| `proxy/request_count` (request rate) | `Proxy` | Group by `method` and all Proxy resource type labels | sum | Abnormal request_count spike/drop alerts; threshold None | `sum by (method) ( rate({"apigee.googleapis.com/proxy/request_count", monitored_resource="apigee.googleapis.com/Proxy"}[1m]) )` |
| `target/request_count` (request rate) | `Target` | Group by `method` and all Target resource type labels | sum | Abnormal request_count spike/drop alerts; threshold None | `sum by (method, type, endpoint) ( rate({"apigee.googleapis.com/target/request_count", monitored_resource="apigee.googleapis.com/Target"}[1m]) )` |
| `proxy/response_count` (error rate) | `Proxy` | Filter `response_code != 200`; group by `method`, `response_code`, `fault_code`, `fault_source`, `apigee_fault` and Proxy labels | sum | Proxy response error ratio (total response errors / total response count). Threshold depends on the SLO; for example for production, notify if the proxy response 500 error ratio is 5% for 5 mins. | `sum by (method, response_code, fault_code, fault_source, apigee_fault) ( rate({"apigee.googleapis.com/proxy/response_count", monitored_resource="apigee.googleapis.com/Proxy", response_code!="200"}[1m]) )` |
| `target/response_count` (error rate) | `Target` | Filter `response_code != 200`; group by `method` and Target labels | sum | Target response error ratio. For example for production, notify if the ratio is 5% for 3 mins. | `sum by (method, type, endpoint, response_code) ( rate({"apigee.googleapis.com/target/response_count", monitored_resource="apigee.googleapis.com/Target", response_code!="200"}[1m]) )` |
| `proxy/latencies` | `Proxy` | Group by `method` and Proxy labels | p99 | High p99 latency; for example for production, notify if proxy p99 is 5 seconds for 5 mins. | `histogram_quantile( 0.99, sum by (le, method) ( rate({"apigee.googleapis.com/proxy/latencies/bucket", monitored_resource="apigee.googleapis.com/Proxy"}[1m]) ) )` |
| `target/latencies` | `Target` | Group by `method`, percentile and Target labels | p99 | High p99 latency; for example for production, notify if target p99 is 5 seconds for 5 mins. Does not include the proxy overhead. | `histogram_quantile( 0.99, sum by (le, method) ( rate({"apigee.googleapis.com/target/latencies/bucket", monitored_resource="apigee.googleapis.com/Target"}[1m]) ) )` |

### Database (Cassandra), resource type `k8s_container`, aggregator sum

| Metric | Filter | Alert consideration and threshold | Cloud Monitoring dashboard PromQL |
|--------|--------|-----------------------------------|-----------------------------------|
| Read request rate (`cassandra/clientrequest_latency`, scope Read, unit OneMinuteRate) | `scope = Read` and `unit = OneMinuteRate` | Potential problems or significant change in client query patterns; threshold None | `sum by (scope, unit) ( avg_over_time({"apigee.googleapis.com/cassandra/clientrequest_latency", monitored_resource="k8s_container", scope="Read", unit="OneMinuteRate" }[1m]) )` |
| Write request rate (`cassandra/clientrequest_latency`, scope Write, unit OneMinuteRate) | `scope = Write` and `unit = OneMinuteRate` | Same as read; threshold None | `sum by (scope, unit) ( avg_over_time({"apigee.googleapis.com/cassandra/clientrequest_latency", monitored_resource="k8s_container", scope="Write", unit="OneMinuteRate" }[1m]) )` |
| Read request latency (`cassandra/clientrequest_latency`) | `scope = Read` and `unit = 99thPercentile` | 99th percentile trending upwards continuously; for example in production notify if read latency 99thPercentile is 5 seconds for 3 minutes | `sum by (scope, unit) ( avg_over_time({"apigee.googleapis.com/cassandra/clientrequest_latency", monitored_resource="k8s_container", scope="Read", unit="99thPercentile" }[1m]) )` |
| Write request latency (`cassandra/clientrequest_latency`) | `scope = Write` and `unit = 99thPercentile` | Same; for example 5 seconds for 3 minutes | `sum by (scope, unit) ( avg_over_time({"apigee.googleapis.com/cassandra/clientrequest_latency", monitored_resource="k8s_container", scope="Write", unit="99thPercentile" }[1m]) )` |

### Apigee control plane (Synchronizer), resource type `k8s_container`, aggregator sum

| Metric | Filter / Group by | Alert consideration and threshold | Cloud Monitoring dashboard PromQL |
|--------|-------------------|-----------------------------------|-----------------------------------|
| `upstream/request_count` | Filter `container_name = apigee-synchronizer` and `type = CONTRACT`; group by `method`, `type`, `container_name` and `k8s_container` labels | Abnormal request_count spike or drop; threshold None | `sum by (method, type, container_name) ( rate({"apigee.googleapis.com/upstream/request_count", monitored_resource="k8s_container", container_name="apigee-synchronizer", type="CONTRACT" }[1m]) )` |
| `upstream/response_count` | The source lists `method`, `response_type`, `container_name` and `k8s_container` labels | Non-200 response codes from the control plane need investigation; for example in production notify if the Synchronizer sees more than one `response_code` error every three min | `sum by (method, response_code, type, container_name) ( rate({"apigee.googleapis.com/upstream/response_count", monitored_resource="k8s_container", container_name="apigee-synchronizer", response_code!="200", type="CONTRACT" }[1m]) )` |

### Infrastructure: services and containers

| Service | Container name |
|---------|----------------|
| Cassandra | `apigee-cassandra` |
| Message Processor (MP) | `apigee-runtime` |
| Synchronizer | `apigee-synchronizer` |
| Telemetry | `apigee-prometheus-app` `apigee-prometheus-proxy` `apigee-prometheus-agg` `apigee-stackdriver-exporter` |

| Metric | Filter / Group by | Alert consideration and threshold | Cloud Monitoring dashboard PromQL |
|--------|-------------------|-----------------------------------|-----------------------------------|
| `kubernetes.io/container/restart_count` (resource type `k8s_container`, aggregator sum) | Filter `namespace_name = apigee` and `container_name =~ .*cassandra.*`; group by `cluster_name`, `namespace_name`, `pod_name`, `container_name` and labels | Frequent restarts need root-cause investigation (for example `OOMKilled`, data disk full, configuration issues). For example in production notify if a container restarts more often than 5 times within 30 minutes. | `sum by (cluster_name, namespace_name, pod_name, container_name) ( rate({"kubernetes.io/container/restart_count", monitored_resource="k8s_container", container_name=~".*cassandra.*", namespace_name="apigee" }[1m]) )` |

`apigee` is the default Apigee namespace; if you installed Apigee hybrid in another namespace, use it in place of `apigee` in the `namespace_name` filter and PromQL.

## Notes

- Snippet taken from https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/metrics-view
- The source's PromQL queries are shown in table cells and are kept as inline code.
- Corrected from the official docs: the `upstream/response_count` PromQL had no comma between `response_code!="200"` and `type="CONTRACT"`, which is invalid PromQL; the comma is added.
- Corrected from the official docs: the Cassandra read and write request rate rows named the metric *cassandra/clientrequest_rate*, and the write row filtered `scope = Read`. The PromQL of both rows reads `clientrequest_latency` (write: `scope="Write"`), and the metrics-view page lists no `clientrequest_rate`; it gives the request rate as `apigee.googleapis.com/cassandra/clientrequest_latency` with `metric.scope == 'Read'` or `metric.scope == 'Write'` and `metric.unit == 'OneMinuteRate'` (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/metrics-view). The rows now use that metric and the write filter `scope = Write`.
- Suspected errors left as written: the `upstream/response_count` section names the metric `upstream/request_count`; the Cassandra SLI link points to the v1.8 metrics page.
- Example Google Cloud operations alert policy PromQL for the proxy 500 error ratio (alert when above 5): `100 * ( sum by (method, org, apigee_fault, location, resource_container, env, proxy_name, fault_code, fault_source) ({"apigee.googleapis.com/proxy/response_count", monitored_resource="apigee.googleapis.com/Proxy", response_code="500"}) / sum by (method, org, apigee_fault, location, resource_container, env, proxy_name, fault_code, fault_source) ({"apigee.googleapis.com/proxy/response_count", monitored_resource="apigee.googleapis.com/Proxy"}) ) > 5`
- Cloud Monitoring (Metrics Explorer, PromQL alerting) is covered by `gcp-observability`.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/cluster-monitoring-guidelines (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [metrics-view.md](./metrics-view.md)
- [metrics-enable.md](./metrics-enable.md)
- [automated-issue-surfacing.md](./automated-issue-surfacing.md)
