---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/configure-sap-hana-monitoring
---

# SAP HANA monitoring: queries, tenants, HA nodes, parameters

Procedures for custom and disabled queries, tenant-specific monitoring of multi-tenant SAP HANA databases, node-specific monitoring of SAP HANA HA systems (tenant and node features need Google Cloud's Agent for SAP 3.7 or later), and the configuration parameters of the SAP HANA monitoring feature. Linux only.

## Signature / Usage

### Define a custom SQL query

The agent runs SQL queries on your SAP HANA instances; in addition to the default queries you can define custom queries.

1. Connect over SSH and open `/etc/google-cloud-sap-agent/configuration.json`.
2. Define the query under `hana_monitoring_configuration.queries` (format and examples: monitoring-sap-hana.md) and set its `enabled` parameter to `true`.
3. In version 3.7, for SAP HANA HA systems deployed as Active/Active (Read Enabled), you can set where the query runs with `run_on`: `"run_on": "PRIMARY"`, `"run_on": "SECONDARY"`, or `"run_on": "ALL"`.
4. Save. From version 3.7 the change applies within 30 seconds; otherwise restart the agent:

```bash
sudo systemctl restart google-cloud-sap-agent
```

### Disable a SQL query

To disable a built-in or default query, include this under `hana_monitoring_configuration.queries` (replace `QUERY_NAME` with the default query's name, see monitoring-sap-hana-default-queries.md). To disable a custom query, set its `enabled` parameter to `false`. Save, then restart the agent if needed (as above).

```json
{
"name": "default_QUERY_NAME",
"enabled": false
}
```

### Tenant-specific monitoring for a multi-tenant SAP HANA database (agent 3.7 or later)

In `hana_monitoring_configuration.hana_instances`, for each defined SAP HANA instance use `queries_to_run.query_name` to run specific queries or `queries_to_run.run_all` to run all queries:

```text
 "hana_monitoring_configuration": {
   "enabled": true,
   ...
   "hana_instances": [
     {
       "name": "TENANT_DB_1_NAME",
       "sid": "SID",
       ...
       "queries_to_run": {
         "query_name": ["QUERY_NAME_1", "QUERY_NAME_2", ...]
       }
     },
     {
       "name": "TENANT_DB_2_NAME",
       "sid": "SID",
       ...
       "queries_to_run": {
         "run_all": true
       }
     }
     ...
   ]
 }
```

The new configuration takes effect within 30 seconds, or you can restart the agent manually (operations-agent-lifecycle.md in category agent-for-sap-operations).

### Node-specific monitoring for an SAP HANA HA system (agent 3.7 or later)

For HA systems deployed as Active/Active (Read Enabled), set `run_on` (`PRIMARY`, `SECONDARY`, `ALL`) on each query in `hana_monitoring_configuration.queries`, and in `hana_monitoring_configuration.hana_instances` set `instance_num` and `is_local` for each instance. The two `INSTANCE_NAME` entries are placeholders for the names of your two instances:

Adapted (not in the official docs): added the missing comma after `"instance_num": "11"` so the fragment is valid JSON.

```text
 "hana_monitoring_configuration": {
   "enabled": true,
   ...
   "hana_instances": [
     {
        "name": "INSTANCE_NAME",
        "sid": "SID",
        "instance_num": "10",
        "is_local": true,
        "hdbuserstore_key": "USER_STORE_KEY"
     },
     {
        "name": "INSTANCE_NAME",
        "sid": "SID",
        "instance_num": "11",
        "is_local": true,
        "hdbuserstore_key": "USER_STORE_KEY"
     },
     ...
   ],
   ...
   "queries": [
     {
        "name": "QUERY_NAME_1",
        "enabled": true,
        "run_on": "PRIMARY",
        ...
     },
     {
        "name": "QUERY_NAME_2",
        "enabled": true,
        "run_on": "SECONDARY",
        ...
     },
     {
        "name": "QUERY_NAME_3",
        "enabled": true,
        "run_on": "ALL",
        ...
     }
     ...
   ]
 }
```

## Options / Props

### Configuration parameters

The general parameters (`provide_sap_host_agent_metrics`, `bare_metal`, `log_level`, `log_to_cloud`, `cloud_properties.*`, `discovery_configuration.*`) are the same as in configure-process-monitoring.md. Parameters specific to SAP HANA monitoring:

| Parameter | Type | Description |
| --- | --- | --- |
| `hana_monitoring_configuration.enabled` | Boolean | Optional. Specify `true` to collect SAP HANA monitoring metrics. Default `false`. The child parameters apply only with `true`. |
| `hana_monitoring_configuration.sample_interval_sec` | Int | Optional. Seconds between agent queries to your SAP HANA instances. Default 300. Each query can override it with its own `sample_interval_sec`. Sample intervals must be 5 seconds or longer. |
| `hana_monitoring_configuration.query_timeout_sec` | Int | Optional. Timeout of each query to the SAP HANA instances. Default 300 seconds. |
| `hana_monitoring_configuration.execution_threads` | Int | Optional. Number of threads used to send queries; each query runs on its own thread. Default 10. |
| `hana_monitoring_configuration.send_query_response_time` | Boolean | Optional. `true` to capture the response time of every SAP HANA monitoring query. |
| `hana_monitoring_configuration.hana_instances.name` | String | Name identifier for your SAP HANA instance. |
| `hana_monitoring_configuration.hana_instances.sid` | String | SID of your SAP HANA instance, added as a label to all metrics from querying it. |
| `hana_monitoring_configuration.hana_instances.host` | String | `localhost` or a loopback IP address like `127.0.0.1` for a local host; the internal or external IP address for a remote host. |
| `hana_monitoring_configuration.hana_instances.port` | String | Port on which the instance accepts queries; for the first or only tenant database it is `3NN15`, where `NN` is the instance number. |
| `hana_monitoring_configuration.hana_instances.user` | String | User account used to query the instance. It must be able to read the monitoring views; otherwise the metrics based on monitoring views contain no data. |
| `hana_monitoring_configuration.hana_instances.password` | String | Optional. Plain-text password. Specify one of: `password`; (recommended) `secret_name` for a Secret Manager secret; (recommended) `hdbuserstore_key`. Order of preference: `hdbuserstore_key`, then `password`, then `secret_name`; set only one. |
| `hana_monitoring_configuration.hana_instances.secret_name` | String | Optional. Name of the Secret Manager secret that stores the user's password. |
| `hana_monitoring_configuration.hana_instances.hdbuserstore_key` | String | A Secure user store (`hdbuserstore`) key for one specific SAP HANA instance (not keys with several hostnames). `hdbsql` and `hdbuserstore` must be installed on the host; `SIDadm` must be able to query the database with the key. Supported from version 3.3. With it, skip `host` and `port`. |
| `hana_monitoring_configuration.hana_instances.is_local` | Boolean | For HA systems, `true` tells the agent the instance is on the same Compute Engine instance as the agent, so it can check at runtime whether it is the primary or secondary. Default `false`, which runs all enabled queries on the instance. Supported from version 3.7. |
| `hana_monitoring_configuration.hana_instances.instance_num` | String | Instance number of your SAP HANA instance, required for discovery. Supported from version 3.7. |
| `hana_monitoring_configuration.hana_instances.queries_to_run.run_all` | Boolean | Optional. `true` runs all enabled default and custom queries on the instance. Default `false`. |
| `hana_monitoring_configuration.hana_instances.queries_to_run.query_name` | Array of strings | Optional. The queries to run on the instance, for tenant-specific monitoring. |
| `hana_monitoring_configuration.hana_instances.enable_ssl` | Boolean | Optional. Whether SSL is enabled in your SAP HANA instance. Default `false`. |
| `hana_monitoring_configuration.hana_instances.host_name_in_certificate` | String | With `enable_ssl: true`, the hostname set in the SSL certificate. |
| `hana_monitoring_configuration.hana_instances.tls_root_ca_file` | String | With `enable_ssl: true`, the path of your security certificate. |
| `hana_monitoring_configuration.queries.enabled` | Boolean | Optional. `true` enables the SQL query for all your SAP HANA instances. |
| `hana_monitoring_configuration.queries.name` | String | Unique name of each custom query, used to build the metric's default URL in Monitoring. |
| `hana_monitoring_configuration.queries.run_on` | String | Optional. For HA systems: `PRIMARY`, `SECONDARY`, or `ALL`. Supported from version 3.7. To run on the secondary node the HA system must be deployed as Active/Active (Read Enabled). |
| `hana_monitoring_configuration.queries.sql` | String | The SQL statement the agent issues; it must conform to the SQL syntax defined by SAP in the SAP HANA SQL and System Views Reference. |
| `hana_monitoring_configuration.queries.sample_interval_sec` | Int | Optional. Sample interval for this query, overriding the global one; 5 seconds or longer. |
| `hana_monitoring_configuration.queries.columns.name` | String | Unique name of each column, used to build the metric's default URL in Monitoring. |
| `hana_monitoring_configuration.queries.columns.metric_type` | String | `METRIC_LABEL`, `METRIC_GAUGE`, or `METRIC_CUMULATIVE`. `METRIC_LABEL` columns are appended as labels to all `METRIC_GAUGE` and `METRIC_CUMULATIVE` metrics sent to Monitoring. |
| `hana_monitoring_configuration.queries.columns.value_type` | String | `VALUE_BOOL`, `VALUE_INT64`, `VALUE_STRING`, or `VALUE_DOUBLE`, a data type supported by the metric type (https://docs.cloud.google.com/monitoring/api/v3/kinds-and-types#kind-type-combos). |
| `hana_monitoring_configuration.queries.columns.name_override` | String | Optional. Path shown in the metric URL instead of the query and column names. Default URL: `workload.googleapis.com/sap/hanamonitoring/QUERY_NAME/COLUMN_NAME`; with override: `workload.googleapis.com/sap/hanamonitoring/CUSTOM_PATH`. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/configure-sap-hana-monitoring (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: in the steps for custom queries and node-specific monitoring the source writes "To run a query on the primary node, include `"run_on": "SECONDARY"`" and "... `"run_on": "ALL"`"; the parameter table defines `SECONDARY` as the secondary node and `ALL` as both nodes.
- Corrected from the official docs: the source's procedures write the section as `hana_monitoring_configuring.hana_instances` / `hana_monitoring_configuring.queries`, while its examples and parameter table use `hana_monitoring_configuration` (the JSON key). This page uses `hana_monitoring_configuration` throughout.
- Corrected from the official docs: the node-specific fragment in the source has no comma after `"instance_num": "11"`; the comma is added here. Source inconsistency: the parameter table's example in the source shows `"name": "HANA_TENANT_1,` without a closing quote (not reproduced on this page).
- The default queries have no per-query sample interval; see monitoring-sap-hana.md for custom query guidelines and error handling.
- Corrected from the official docs: the source's parameter table gives `queries_to_run.query_name` the type String, while its configuration example sets it to an array (`["QUERY_NAME_1", "QUERY_NAME_2", ...]`); the table says array of strings.

## Related

- [configure-sap-hana-monitoring.md](./configure-sap-hana-monitoring.md)
- [monitoring-sap-hana.md](./monitoring-sap-hana.md)
- [monitoring-sap-hana-default-queries.md](./monitoring-sap-hana-default-queries.md)
