---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/view-logs
---

# View Ray cluster logs and metrics

Tracking logs from Ray clusters on Gemini Enterprise Agent Platform go to both Cloud Logging and the open-source Ray dashboard. Metrics go to Cloud Monitoring (Prometheus target `Ray`) and can be exported to Grafana. A head node interactive shell is available for debugging.

## Signature / Usage

### Cloud Logging queries (Logs Explorer)

All Ray logs:

```text
resource.labels.task_name="ray-cluster-logs"
```

Narrow to one cluster (replace `CLUSTER_NAME` with the Ray cluster name):

```text
labels."ml.googleapis.com/ray_cluster_id"=CLUSTER_NAME
```

### Disable log export

```text
vertex_ray.create_ray_cluster(..., enable_logging=False, ...)
```

### Disable metrics collection

```text
vertex_ray.create_ray_cluster(..., enable_metrics_collection=False, ...)
```

## Notes

- Where to look: in the Ray OSS dashboard (Ray on Agent Platform page, the cluster's **more actions** menu, the Ray OSS dashboard link, the **Logs** view, then click each node to see its log files); in Logs Explorer (run the queries above; to narrow to one log file such as `raylet.out`, click the log name under **Log fields** > **Log name**; to group similar entries, expand an entry, click the `tailed_path` value in the `jsonPayload` and **Show matching entries**). Cluster names are listed per region under **Gemini Enterprise Agent Platform** > **Ray on Agent Platform**.
- Metrics in Cloud Monitoring: in Metrics Explorer, under **Active Resources** select **Prometheus Target**, then **Ray**, and select the metrics (for example CPU utilization percentage), a filter (for example cluster) and an aggregation method (unaggregated shows each Ray process's CPU utilization). Or import a Grafana dashboard (all you need is a Grafana dashboard JSON file; OSS Ray provides the default one). To use your own Grafana server, follow the Managed Service for Prometheus "Query using Grafana" guidance and configure and authenticate the new data source with the data source syncer.
- Head node interactive shell: select the cluster, then in **Access links** click **Head node interactive shell**.
- Previously Ray on Vertex AI. Ray logging to Cloud Logging is enabled by default; you can still view Ray log files on the Ray dashboard when it is disabled. Ray metrics collection is enabled by default.
- Metrics use Google Cloud Managed Service for Prometheus; see its pricing, cost controls and data storage pages.
- Use the head node interactive shell only for debugging or advanced operations not supported in other ways; it is not recommended for normal operations such as running workloads. See https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/monitor-debug-interactive-shell.
- The two `create_ray_cluster(...)` fragments use `...` elision as in the source, so they are tagged `text`.
- The source also shows Console click-paths and screenshots.
- Cloud Logging and Cloud Monitoring are covered by the `gcp-observability` skill.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/view-logs (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [ray-develop-application.md](./ray-develop-application.md)
- [ray-delete-cluster.md](./ray-delete-cluster.md)
