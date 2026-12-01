---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-config-on-vm
---

# Agent for SAP configuration parameters: SAP HANA monitoring

`hana_monitoring_configuration` parameters of version 3.16 (latest) of Google Cloud's Agent for SAP, which control SAP HANA monitoring metrics collection (Linux only; disabled by default). The same table appears in the Compute Engine instance, Bare Metal Solution and VM fleet guides.

## Signature / Usage

The default configuration file shows the SAP HANA monitoring section switched off (`"enabled": false`); the child parameters below apply only when you specify `hana_monitoring_configuration.enabled: true`.

```json
{
  "provide_sap_host_agent_metrics": true,
  "bare_metal": false,
  "log_level": "INFO",
  "log_to_cloud": true,
  "collection_configuration": {
    "collect_workload_validation_metrics": true,
    "collect_process_metrics": false
  },
  "discovery_configuration": {
    "enable_discovery": true,
    "enable_workload_discovery": true
  },
  "hana_monitoring_configuration": {
    "enabled": false
  }
}
```

## Options / Props

### Global settings

| Parameter | Type | Description |
|-----------|------|-------------|
| `hana_monitoring_configuration.enabled` | Boolean | Optional. Collect SAP HANA monitoring metrics. Default `false`. |
| `hana_monitoring_configuration.sample_interval_sec` | Int | Optional. Seconds between queries to the SAP HANA instances. Default `300`; must be 5 seconds or longer; can be overridden per query. |
| `hana_monitoring_configuration.query_timeout_sec` | Int | Optional. Timeout for each query. Default `300`. |
| `hana_monitoring_configuration.execution_threads` | Int | Optional. Threads sending queries; each query runs on its own thread. Default `10`. |
| `hana_monitoring_configuration.send_query_response_time` | Boolean | Optional. Capture the response time of every SAP HANA monitoring query. |

### `hana_instances`

| Parameter | Type | Description |
|-----------|------|-------------|
| `hana_instances.name` | String | Name identifier for the SAP HANA instance. |
| `hana_instances.sid` | String | SID; added as a label to all resulting metrics. |
| `hana_instances.host` | String | `localhost` or `127.0.0.1` for a local machine, or the internal or external IP address of a remote machine. |
| `hana_instances.port` | String | Query port; for the first or only tenant database `3NN15` where `NN` is the instance number. |
| `hana_instances.user` | String | User that queries the instance; needs the privilege to read the monitoring views, otherwise metrics from the monitoring views contain no data. |
| `hana_instances.password` | String | Optional. Plain text password. Choose exactly one of: `password`, `secret_name` (recommended, Secret Manager) or `hdbuserstore_key` (recommended). |
| `hana_instances.secret_name` | String | Optional. Secret Manager secret that stores the password. |
| `hana_instances.hdbuserstore_key` | String | `hdbuserstore` key for one specific SAP HANA instance (`hdbsql`, `hdbuserstore` installed; `SIDadm` can query with the key). From version 3.3; lets you skip `host` and `port`. |
| `hana_instances.is_local` | Boolean | For HA systems: `true` tells the agent the instance is on the same Compute Engine instance as the agent, so it checks at runtime whether it is primary or secondary (needed for `queries.run_on`). Default `false` (run all enabled queries on that instance). From version 3.7. |
| `hana_instances.instance_num` | String | Instance number, required for discovery. From version 3.7. |
| `hana_instances.queries_to_run.run_all` | Boolean | Optional. Run all enabled default and custom queries on the instance. Default `false`. |
| `hana_instances.queries_to_run.query_name` | Array of strings | Optional. Queries to run on the instance, used for tenant-specific monitoring of multi-tenant databases. |
| `hana_instances.enable_ssl` | Boolean | Optional. SSL enabled in the SAP HANA instance. Default `false`. |
| `hana_instances.host_name_in_certificate` | String | Required with `enable_ssl: true`: hostname in the SSL certificate. |
| `hana_instances.tls_root_ca_file` | String | Required with `enable_ssl: true`: path of the security certificate. |

### `queries`

| Parameter | Type | Description |
|-----------|------|-------------|
| `queries.enabled` | Boolean | Optional. Enable the SQL query for all SAP HANA instances. |
| `queries.name` | String | Unique name of each custom query (used to build the default metric URL). |
| `queries.run_on` | String | Optional. `PRIMARY`, `SECONDARY` or `ALL` for HA systems (`ALL` runs on both nodes). From version 3.7. To run on the secondary node, the HA system must use Active/Active (Read Enabled). |
| `queries.sql` | String | SQL statement; must conform to the SAP HANA SQL and System Views Reference syntax. |
| `queries.sample_interval_sec` | Int | Optional. Per-query interval overriding the global one; 5 seconds or longer. |
| `queries.columns.name` | String | Unique name of each column (used to build the metric URL). |
| `queries.columns.metric_type` | String | `METRIC_LABEL`, `METRIC_GAUGE` or `METRIC_CUMULATIVE`. `METRIC_LABEL` values are appended as labels to all `METRIC_GAUGE` and `METRIC_CUMULATIVE` metrics. |
| `queries.columns.value_type` | String | `VALUE_BOOL`, `VALUE_INT64`, `VALUE_STRING` or `VALUE_DOUBLE`; must be supported by the metric type (Cloud Monitoring kinds and types). |
| `queries.columns.name_override` | String | Optional. Replaces the query and column names in the metric URL: default `workload.googleapis.com/sap/hanamonitoring/QUERY_NAME/COLUMN_NAME`, custom `workload.googleapis.com/sap/hanamonitoring/CUSTOM_PATH`. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-config-on-vm, https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-config-on-bms and https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-manage-on-vm-fleet (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The default configuration block is the page's only fenced block in the source; the multi-tenant `queries_to_run` example in the source is shown inline in the table cell and contains unbalanced quotes (`"HANA_TENANT_1, `), so it is not reproduced. Example from the source: two queries run on `HANA_TENANT_1` and all queries on `HANA_TENANT_2`.
- Authentication order of preference: `hdbuserstore_key`, then `password`, then `secret_name`; set only one option.
- SAP HANA monitoring metrics are collected every 5 minutes by default and sent to Cloud Monitoring; see the SAP HANA monitoring configuration guide (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/configure-sap-hana-monitoring).
- Plain text passwords in the configuration file should be avoided; use Secret Manager (gcp-security skill) or `hdbuserstore`.
- Cloud Monitoring kinds and types belong to the gcp-observability skill.
- Corrected from the official docs: the source's parameter table gives `queries_to_run.query_name` the type String, while its configuration example sets it to an array (`["QUERY_NAME_1", "QUERY_NAME_2", ...]`); the table says array of strings.

## Related

- [agent-configuration-parameters.md](./agent-configuration-parameters.md)
- [install-agent.md](./install-agent.md)
