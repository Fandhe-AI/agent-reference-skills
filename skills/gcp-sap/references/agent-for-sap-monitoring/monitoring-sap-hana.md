---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/monitoring-sap-hana
---

# Monitoring SAP HANA with Google Cloud's Agent for SAP

On Linux, Google Cloud's Agent for SAP (version 3.x) can monitor SAP HANA instances and the underlying infrastructure by running SQL queries on them and sending the results to Cloud Monitoring as SAP HANA monitoring metrics. You enable the collection after installing the agent on Compute Engine instances. The collection is supported only on Linux, not on Windows. Collected metrics can be charted in dashboards and used for alerts in Cloud Monitoring.

## Signature / Usage

### Query definition: two custom queries

Custom queries go in the `queries` section under `hana_monitoring_configuration` in the agent's configuration file. The agent treats the columns of a query as an ordered list: the SQL statement must use all columns in the query definition, the column order in the SQL must match the definition, and the query needs `enabled: true`. Example custom queries to use as models (the source shows the two objects together in one block):

```text
{
  "name": "custom_memory_utilization",
  "enabled": true,
  "sql": "SELECT IFNULL(SUM(TOTAL_MEMORY_USED_SIZE), 0) AS mem_used, IFNULL(SUM(PHYSICAL_MEMORY_SIZE), 0) AS resident_mem_used FROM M_SERVICE_MEMORY;",
  "columns": [
    {
      "name": "mem_used",
      "metric_type": "METRIC_GAUGE",
      "value_type": "VALUE_INT64"
    },
    {
      "name": "resident_mem_used",
      "metric_type": "METRIC_GAUGE",
      "value_type": "VALUE_INT64"
    }
  ]
}
{
  "name": "custom_total_memory_usage",
  "enabled": true,
  "sql": "SELECT IFNULL(SUM(MEMORY_SIZE_IN_TOTAL), 0) AS table_mem_used FROM M_CS_TABLES;",
  "columns": [
    {
      "name": "table_mem_used",
      "metric_type": "METRIC_GAUGE",
      "value_type": "VALUE_INT64"
    }
  ]
}
```

## Options / Props

### SSL/TLS parameters (per SAP HANA instance in the agent's configuration file)

| Parameter | Value |
| --- | --- |
| `enable_ssl` | `true` when the SAP HANA instance uses TLS/SSL for its SQL interface. |
| `host_name_in_certificate` | The hostname as specified in the TLS/SSL certificate. |
| `tls_root_ca_file` | The path where the TLS/SSL certificate is stored. |

If SAP HANA is also configured to validate certificates, the agent can be configured for certificate validation with paths and passwords for a keystore and truststore; the source does not name those parameters. The documented SSL parameters are described in configure-sap-hana-monitoring-queries.md.

### Installation architectures

| Architecture | Description |
| --- | --- |
| Remote collection from a central Compute Engine instance | The agent runs on a different Compute Engine instance than the instances that run SAP HANA. |
| Local collection on Compute Engine instance | The agent is installed on the same instance as SAP HANA. Use this if firewall rules restrict access to your environment. |
| Hybrid collection | The agent on the instance that hosts one SAP HANA instance also monitors an SAP HANA instance on another compute instance. If you monitor SAP HANA instances in multiple projects, install at least one agent in each project that contains a monitored SAP HANA instance. |
| High availability | For SAP HANA in a high-availability cluster, install the agent on a host that is not a node in that cluster so that failover doesn't affect it. Configure monitoring against the floating IP address so the agent collects metrics only from the currently active node. |

The agent can also monitor SAP HANA instances on-premises or on another cloud platform, as long as the hosts have access to Google Cloud APIs with an appropriately configured service account.

### SAP HANA monitoring metrics

The metric strings must be prefixed with `workload.googleapis.com/`. A `METRIC_CUMULATIVE` metric is sent to Monitoring only from the second time the agent runs its query. Each metric comes from a default query; see monitoring-sap-hana-default-queries.md for the query and the SAP HANA system view.

| Metric | Metric type | Default query | Description |
| --- | --- | --- | --- |
| `sap/hanamonitoring/column/memory/total_size` | `METRIC_GAUGE` | `column_queries` | Sum of the `MEMORY_SIZE_IN_MAIN` and `MEMORY_SIZE_IN_DELTA` columns. |
| `sap/hanamonitoring/component/memory/total_used_size` | `METRIC_GAUGE` | `component_queries` | Service-specific memory usage by logical component. |
| `sap/hanamonitoring/system/connection/total` | `METRIC_GAUGE` | `connection_query` | Number of idle and running connections of the system. |
| `sap/hanamonitoring/host/cpu/usage_time` | `METRIC_CUMULATIVE` | `cpu_queries` | CPU time spent in milliseconds. |
| `sap/hanamonitoring/system/alert/total` | `METRIC_GAUGE` | `alert_query` | Number of current alerts from the system statistics: "1", "2", "3", "4", or "5". |
| `sap/hanamonitoring/host/memory/total_size` | `METRIC_GAUGE` | `host_queries` | Physical memory on the host. |
| `sap/hanamonitoring/host/memory/total_used_size` | `METRIC_GAUGE` | `host_queries` | Used physical memory on the host. |
| `sap/hanamonitoring/host/swap_space/total_size` | `METRIC_GAUGE` | `host_queries` | Total swap memory on the host. |
| `sap/hanamonitoring/host/swap_space/total_used_size` | `METRIC_GAUGE` | `host_queries` | Used swap memory on the host. |
| `sap/hanamonitoring/host/instance_memory/total_used_size` | `METRIC_GAUGE` | `host_queries` | Memory from the memory pool currently in actual use by SAP HANA processes. |
| `sap/hanamonitoring/host/instance_memory/total_peak_used_size` | `METRIC_GAUGE` | `host_queries` | Peak memory from the memory pool in use by SAP HANA processes since start of the instance (sample based value). |
| `sap/hanamonitoring/host/instance_memory/total_allocated_size` | `METRIC_GAUGE` | `host_queries` | Size of the memory pool for all SAP HANA processes. |
| `sap/hanamonitoring/host/instance_code/total_size` | `METRIC_GAUGE` | `host_queries` | Code size, including shared libraries of SAP HANA processes. |
| `sap/hanamonitoring/host/instance_shared_memory/total_allocated_size` | `METRIC_GAUGE` | `host_queries` | Shared memory size of SAP HANA processes. |
| `sap/hanamonitoring/system/replication_data_latency/total_time` | `METRIC_GAUGE` | `replication_query` | Data replication latency of the SAP HANA high-availability system. Not fetched if the deployment runs only a single node. |
| `sap/hanamonitoring/rowstore/memory/total_size` | `METRIC_GAUGE` | `rowstore_query` | Rowstore memory size, both the fixed and variable parts. |
| `sap/hanamonitoring/schema/memory/total_size` | `METRIC_GAUGE` | `schema_type_queries` | Total memory size as the sum of memory size in the main, delta, and history parts. |
| `sap/hanamonitoring/schema/record/total` | `METRIC_GAUGE` | `schema_type_queries` | Record count. |
| `sap/hanamonitoring/schema/memory/estimated_max_total_size` | `METRIC_GAUGE` | `schema_queries` | Estimated maximum memory consumption, in total, for the fully loaded table. Data for open transactions is not included. |
| `sap/hanamonitoring/schema/record/last_compressed_total` | `METRIC_GAUGE` | `schema_queries` | Number of entries in main during the last optimize compression run. |
| `sap/hanamonitoring/schema/read/total_count` | `METRIC_CUMULATIVE` | `schema_queries` | Number of read accesses on the table or partition. Not the number of `SELECT` statements; a `SELECT` might involve several read accesses. |
| `sap/hanamonitoring/schema/write/total_count` | `METRIC_CUMULATIVE` | `schema_queries` | Number of write accesses on the table or partition. Not the number of DML and DDL statements. |
| `sap/hanamonitoring/schema/merge/total_count` | `METRIC_CUMULATIVE` | `schema_queries` | Number of delta merges done on the table or partition. |
| `sap/hanamonitoring/service/memory/total_used_size` | `METRIC_GAUGE` | `service_queries` | Memory in use from the memory pool. |
| `sap/hanamonitoring/service/logical_memory/total_size` | `METRIC_GAUGE` | `service_queries` | Virtual memory size from the operating system perspective. |
| `sap/hanamonitoring/service/physical_memory/total_size` | `METRIC_GAUGE` | `service_queries` | Physical resident memory size from the operating system perspective. |
| `sap/hanamonitoring/service/code/total_size` | `METRIC_GAUGE` | `service_queries` | Code size, including shared libraries. |
| `sap/hanamonitoring/service/stack/total_size` | `METRIC_GAUGE` | `service_queries` | Stack size. |
| `sap/hanamonitoring/service/heap_memory/total_allocated_size` | `METRIC_GAUGE` | `service_queries` | Heap part of the memory pool. |
| `sap/hanamonitoring/service/heap_memory/total_used_size` | `METRIC_GAUGE` | `service_queries` | Pool heap memory that is in use. |
| `sap/hanamonitoring/service/shared_memory/total_allocated_size` | `METRIC_GAUGE` | `service_queries` | Shared memory part of the memory pool. |
| `sap/hanamonitoring/service/shared_memory/total_used_size` | `METRIC_GAUGE` | `service_queries` | Pool shared memory that is in use. |
| `sap/hanamonitoring/service/compactor/total_allocated_size` | `METRIC_GAUGE` | `service_queries` | Part of the memory pool that can potentially (if unpinned) be freed during a memory shortage. |
| `sap/hanamonitoring/service/compactors/total_freeable_size` | `METRIC_GAUGE` | `service_queries` | Memory that can be freed during a memory shortage. |
| `sap/hanamonitoring/service/memory/allocation_limit` | `METRIC_GAUGE` | `service_queries` | Maximum memory pool size (configurable value). |
| `sap/hanamonitoring/service/memory/effective_allocation_limit` | `METRIC_GAUGE` | `service_queries` | Effective maximum memory pool size, considering the pool sizes of other processes (computed value). |
| `sap/hanamonitoring/system/transaction/total_count` | `METRIC_CUMULATIVE` | `transaction_query` | Number of update, commit, and rollback transactions. |
| `sap/hanamonitoring/transactions/blocked` | `METRIC_GAUGE` | `blocked_transaction_query` | Number of blocked transactions, grouped by database name, host, lock type, and service name. Supported from version 3.5. |
| `sap/hanamonitoring/backups/data` | `METRIC_GAUGE` | `data_backup_state_query` | State of the last complete data backup: `0` executed unsuccessfully, `1` executed successfully. Labels: `backup_id`, `entry_type_name` (for example `complete data backup`). Supported from version 3.5. |
| `sap/hanamonitoring/backups/snapshot` | `METRIC_GAUGE` | `data_snapshot_state_queries` | State of the last complete disk snapshot based data backup: `0` unsuccessfully, `1` successfully. Labels: `backup_id`, `entry_type_name` (for example `complete data snapshot`). Supported from version 3.6. |
| `sap/hanamonitoring/backups/log` | `METRIC_GAUGE` | `log_backup_state_query` | State of the last 20 log backups. Supported from version 3.5. |
| `sap/hanamonitoring/memory/unloads` | `METRIC_GAUGE` | `memory_unloads_query` | Total number of table unloads that occurred due to low memory. Supported from version 3.5. |
| `sap/hanamonitoring/disk/writetime` | `METRIC_GAUGE` | `avg_write_time_queries` | Average write time for SAP HANA data and log volumes. Supported from version 3.5. |
| `sap/hanamonitoring/disk/readtime` | `METRIC_GAUGE` | `avg_read_time_queries` | Average read time for SAP HANA data volumes. Supported from version 3.5. |
| `sap/hanamonitoring/backups/data/catalog` | `METRIC_GAUGE` | `data_backup_catalog_queries` | Creation duration (seconds), size (MB), throughput (MBps), backup state, backup comment, and backup path for the 10 most recent data backups. Supported from version 3.7. |
| `sap/hanamonitoring/backups/log/catalog` | `METRIC_GAUGE` | `log_backup_catalog_queries` | The same details for the 20 most recent log backups. Supported from version 3.7. |
| `sap/hanamonitoring/backups/data/duration_s` | `METRIC_LABEL` | `latest_data_backup_queries` | Creation duration (seconds) of the latest data backup. Supported from version 3.7. |
| `sap/hanamonitoring/backups/data/size_mb` | `METRIC_LABEL` | `latest_data_backup_queries` | Size (MB) of the latest data backup. Supported from version 3.7. |
| `sap/hanamonitoring/backups/data/throughput_mb_s` | `METRIC_LABEL` | `latest_data_backup_queries` | Throughput (MBps) while creating the latest data backup. Supported from version 3.7. |
| `sap/hanamonitoring/backups/log/duration_s` | `METRIC_LABEL` | `latest_log_backup_queries` | Creation duration (seconds) of the latest log backup. Supported from version 3.7. |
| `sap/hanamonitoring/backups/log/size_mb` | `METRIC_LABEL` | `latest_log_backup_queries` | Size (MB) of the latest log backup. Supported from version 3.7. |
| `sap/hanamonitoring/backups/log/throughput_mb_s` | `METRIC_LABEL` | `latest_log_backup_queries` | Throughput (MBps) while creating the latest log backup. Supported from version 3.7. |
| `sap/hanamonitoring/backups/catalog/size_mb` | `METRIC_LABEL` | `backup_catalog_size_queries` | Size (MB) of the SAP HANA backup catalog. Supported from version 3.7. |
| `sap/hanamonitoring/backups/catalog/retention_days` | `METRIC_GAUGE` | `oldest_backup_catalog_date_queries` | Days since the oldest entry was created in the backup catalog. Supported from version 3.7. |
| `sap/hanamonitoring/QUERY_NAME/time_taken_ms` | `METRIC_GAUGE` | any query | Query response time in milliseconds, emitted for all SAP HANA monitoring metrics when `hana_monitoring_configuration.send_query_response_time` is enabled. Labels: `sid`, `instance_name`. Supported from version 3.7. |
| `sap/hanamonitoring/fast_restart_enabled` | `METRIC_GAUGE` | `fast_restart_enabled_queries` | Whether the SAP HANA Fast Restart Option is enabled: `TRUE` or `FALSE`. Supported from version 3.8. |
| `sap/hanamonitoring/logshipping_max_retention_size` | `METRIC_GAUGE` | `logshipping_max_retention_size_queries` | Value of the `logshipping_max_retention_size` parameter in your SAP HANA replication configuration, collected from the primary instance. Label `logshipping_max_retention_size_source` is `global.ini` or `indexserver.ini`. Supported from version 3.8. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/monitoring-sap-hana (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Queries: default queries are built in and cannot be modified, only disabled; their frequency is the global `sample_interval_sec` (default 300 seconds), and you cannot set an interval for an individual default query. For custom queries you can set `sample_interval_sec` per query, which overrides the global value; sample intervals must be 5 seconds or longer. The SQL syntax is defined by SAP in the SAP HANA SQL and System Views Reference (https://help.sap.com/viewer/4fe29514fd584807ac9f2a04f6754767/2.0.02).
- Cost: SAP HANA monitoring metrics are chargeable metrics in Cloud Monitoring, priced by ingested volume; they are slow-changing and collected every 5 minutes by default once enabled, and a shorter sample interval can increase cost. See https://cloud.google.com/stackdriver/pricing#monitoring-costs (prices not copied).
- Custom query design: Cloud Monitoring works best for summary or aggregate data, not high-cardinality data points; use `SUM`, `AVG`, `COUNT`, `MIN`, or `MAX` to limit the records returned.
- Error handling: the agent does not validate the SQL of custom queries. On a SQL exception or a mismatch between configured columns and the returned results it writes an error to the log, keeps running the query, and stops it after two consecutive failures. To resume, restart the agent (operations-agent-lifecycle.md in category agent-for-sap-operations).
- From version 3.7: for multi-tenant SAP HANA systems you can run specific queries per tenant (by default the agent runs all queries on all defined instances); for HA systems deployed as Active/Active (Read Enabled) you can run queries on the primary node, the secondary node, or both (default is the primary node). Steps are in configure-sap-hana-monitoring-queries.md.
- Release-note deprecation (https://docs.cloud.google.com/sap/docs/release-notes, retrieved 2026-11-30): "[June 05, 2023] Google Cloud's monitoring agent for SAP HANA is deprecated, and is replaced by the *SAP HANA monitoring metrics collection* feature of version 2.0 of Google Cloud's Agent for SAP." Also "[February 14, 2023] Google Cloud's monitoring agent for SAP NetWeaver is deprecated, and is replaced by Google Cloud's Agent for SAP." and "[March 01, 2021] Version 1.0 of the Google Cloud monitoring agent for SAP HANA is deprecated. For new installations, use the Google Cloud monitoring agent for SAP HANA V2.0."
- The source also shows architecture diagrams (omitted).
- Cloud Monitoring itself is covered by the gcp-observability skill.

- Source inconsistency: the High availability row advises installing the agent on a host that is not a node in the HA cluster, while the `is_local` parameter (configure-sap-hana-monitoring-queries.md) is documented for an instance on the same Compute Engine instance as the agent, which implies an agent on a cluster node. The source does not reconcile the two; `is_local: true` applies only when the agent runs on a cluster node.

## Related

- [monitoring-sap-hana-default-queries.md](./monitoring-sap-hana-default-queries.md)
- [configure-sap-hana-monitoring.md](./configure-sap-hana-monitoring.md)
- [configure-sap-hana-monitoring-queries.md](./configure-sap-hana-monitoring-queries.md)
- [process-monitoring.md](./process-monitoring.md)
