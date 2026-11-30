---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/metrics-view
---

# View Apigee hybrid metrics in Cloud Operations (v1.17)

Applies to Apigee hybrid v1.17. Hybrid automatically populates Cloud Operations metrics once metrics collection is enabled. Metric names use the domain name prefix `apigee.googleapis.com/`, and you can filter and group the data by labels in Metrics Explorer or in custom dashboards.

## Signature / Usage

### Metric naming

The domain name prefix of metrics created by hybrid:

```text
apigee.googleapis.com/
```

For example, `/proxy/request_count` (total number of requests received by an API proxy) is named in Cloud Operations:

```text
apigee.googleapis.com/proxy/request_count
```

### Viewing metrics and creating a dashboard

Open the Monitoring Metrics Explorer, find and select the metric (see Available metrics), apply filters and click **Save**. To build a dashboard, create one under **Dashboards** (for example named "Hybrid Proxy Request Traffic") and add a chart per metric. The source shows these Console steps.

## Options / Props

### Proxy, target and server traffic metrics

| Metric name | Use |
|-------------|-----|
| `/proxy/request_count` | Number of requests to the Apigee proxy since the last sample was recorded. Available for Apigee hybrid v1.12 and higher. |
| `/proxy/response_count` | Number of responses sent by the Apigee API proxy. Available for Apigee hybrid v1.12 and higher. |
| `/proxy/latencies` | Distribution of latencies, from the time the request was received by the Apigee proxy to the time the response was sent from the proxy to the client. Available for Apigee hybrid v1.12 and higher. |
| `/proxyv2/request_count` | The total number of API proxy requests received. |
| `/proxyv2/response_count` | The total number of API proxy responses received. |
| `/proxyv2/latencies_percentile` | Percentile of all API policy responses to a request. |
| `/target/request_count` | Number of requests sent to the Apigee target since the last sample was recorded. Available for Apigee hybrid v1.12 and higher. |
| `/target/response_count` | Number of responses received from the Apigee target since the last sample was recorded. Available for Apigee hybrid v1.12 and higher. |
| `/target/latencies` | Distribution of latencies, from the time the request was sent to the Apigee target to the time the response was received by the Apigee proxy. Does not include the Apigee API proxy overhead. Available for Apigee hybrid v1.12 and higher. |
| `/targetv2/request_count` | The total number of requests sent to the proxy's target. |
| `/targetv2/response_count` | The total number of responses received from the proxy's target. |
| `/server/fault_count` | Total number of faults for the server application (for example `apigee-runtime` or `apigee-synchronizer`). Use the `pod_name` label to filter by application. |
| `/server/nio` | Gauge metric, filterable by the label `state`. Labels such as `accepted`, `accepted_total`, `close_failed`, `close_success`, `conn_pending`, `connected`, `connected_total`, `max_conn` and `timeouts` relate to socket and connection operations; the remaining labels pertain to other system operations. |
| `/server/num_threads` | The number of active non-daemon threads in the server. |
| `/server/request_count` | Total number of requests received by the server application. Use the `pod_name` label to filter by application. |
| `/server/response_count` | Total number of responses sent by the server application. Use the `pod_name` label to filter by application. |
| `/server/latencies` | Latency in millisecs introduced by the server application. Use the `pod_name` label to filter by application. |
| `/upstream/request_count` | Requests sent by the server application to its upstream application (for `apigee-synchronizer`, the control plane is upstream). |
| `/upstream/response_count` | Responses received by the server application from its upstream application. |
| `/upstream/latencies` | The latency incurred at the upstream server application in milliseconds. |

### Cassandra metrics (name excluding domain)

| Metric name | Use |
|-------------|-----|
| `/cassandra/process_max_fds` | Maximum number of open file descriptors. |
| `/cassandra/process_open_fds` | Open file descriptors. |
| `/cassandra/jvm_memory_pool_bytes_max` | JVM maximum memory usage for the pool. |
| `/cassandra/jvm_memory_pool_bytes_init` | JVM initial memory usage for the pool. |
| `/cassandra/jvm_memory_bytes_max` | JVM heap maximum memory usage. |
| `/cassandra/process_cpu_seconds_total` | User and system CPU time spent in seconds. |
| `/cassandra/jvm_memory_bytes_used` | JVM heap memory usage. |
| `/cassandra/compaction_pendingtasks` | Outstanding compactions for Cassandra sstables. |
| `/cassandra/jvm_memory_bytes_init` | JVM heap initial memory usage. |
| `/cassandra/jvm_memory_pool_bytes_used` | JVM pool memory usage. |
| `/cassandra/jvm_memory_pool_bytes_committed` | JVM pool committed memory usage. |
| `/cassandra/clientrequest_latency` | Read request latency in the 75th percentile range in microseconds. |
| `/cassandra/jvm_memory_bytes_committed` | JVM heap committed memory usage. |

### Recommended Cassandra metrics

| Monitor | Metric | Labels and filters |
|---------|--------|--------------------|
| Request rate | `apigee.googleapis.com/cassandra/clientrequest_latency` | Resource labels: `project_id`, `location`, `cluster_name`, `namespace_name`, `pod_name`, `container_name`. Metric labels: `scope`, `unit`. Read rate: `metric.scope == 'Read'` and `metric.unit == 'OneMinuteRate'`. Write rate: `metric.scope == 'Write'` and `metric.unit == 'OneMinuteRate'`. |
| Request latency (same metric, different filters) | `apigee.googleapis.com/cassandra/clientrequest_latency` | Read: `metric.scope == 'Read'` and `metric.unit == '99thPercentile'` or `'95thPercentile'` or `'75thPercentile'`. Write: `metric.scope == 'Write'` with the same `metric.unit` values. |
| Pod CPU request utilization (only available in GKE) | `kubernetes.io/container/cpu/request_utilization` (GKE on Google Cloud); `kubernetes.io/anthos/container/cpu/request_utilization` (Google Distributed Cloud) | Resource labels: `project_id`, `location`, `cluster_name`, `namespace_name`, `pod_name`, `container_name`. |
| Data volume utilization (only available in GKE) | `kubernetes.io/pod/volume/utilization` (GKE on Google Cloud); `kubernetes.io/anthos/pod/volume/utilization` (Google Distributed Cloud) | Resource labels: `project_id`, `location`, `cluster_name`, `namespace_name`, `pod_name`. Metric label: `volume_name`. |

### Scaling the Cassandra cluster: thresholds

If read or write requests consistently show 99th percentile latency (or latency trends upward continuously) with corresponding spikes in CPU request utilization and request rates, the Cassandra cluster can be considered under stress and you may want to scale it up.

| Metric | Threshold | Trigger duration |
|--------|-----------|------------------|
| `kubernetes.io/pod/volume/utilization` | 85% | 5min |
| `kubernetes.io/container/cpu/request_utilization` | 85% | 3min |
| `Read request Latency 99thPercentile` | 5s | 3min |
| `Write request Latency 99thPercentile` | 5s | 3min |

## Notes

- Metrics for the Apigee ingress gateway are not supported. See Known issues: https://docs.cloud.google.com/apigee/docs/release/known-issues
- Metrics collection must be enabled first (see [metrics-enable.md](./metrics-enable.md)).
- Source inconsistency: the source still lists `/proxyv2/*` and `/targetv2/*` metrics; the Apigee deprecations page lists "ProxyV2 and TargetV2 metrics" as deprecated April 17, 2024 with shutdown April 17, 2025 (https://docs.cloud.google.com/apigee/docs/deprecations, retrieved 2026-11-30).
- Cassandra scaling is covered at https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/cassandra-scaling. Cloud Monitoring and the Kubernetes system metrics are covered by `gcp-observability`.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/metrics-view (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [metrics-enable.md](./metrics-enable.md)
- [cluster-monitoring-guidelines.md](./cluster-monitoring-guidelines.md)
