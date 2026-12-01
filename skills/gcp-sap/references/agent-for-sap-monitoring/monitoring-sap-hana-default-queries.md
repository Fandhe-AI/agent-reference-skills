---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/monitoring-sap-hana
---

# SAP HANA monitoring: default query reference

The built-in default queries of Google Cloud's Agent for SAP (version 3.x) return the SAP HANA information listed below and send it to Cloud Monitoring as SAP HANA monitoring metrics. If you don't need the metrics of a default query, you can disable it. The queries run on Linux only.

## Signature / Usage

To disable a built-in default query, include this under `hana_monitoring_configuration.queries` in `/etc/google-cloud-sap-agent/configuration.json` (replace `QUERY_NAME` with the name of the default query). Snippet taken from https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/configure-sap-hana-monitoring:

```json
{
"name": "default_QUERY_NAME",
"enabled": false
}
```

## Options / Props

Metric names are relative to `workload.googleapis.com/sap/hanamonitoring/`. Every query sends the metric(s) listed; the descriptions are in monitoring-sap-hana.md.

| Query | SAP HANA system view | Agent version | Metrics sent |
| --- | --- | --- | --- |
| `column_queries` | `M_CS_ALL_COLUMNS` | — | `column/memory/total_size` |
| `component_queries` | `M_SERVICE_COMPONENT_MEMORY` | — | `component/memory/total_used_size` |
| `connection_query` | `M_CONNECTIONS` | — | `system/connection/total` |
| `cpu_queries` | `M_HOST_RESOURCE_UTILIZATION` | — | `host/cpu/usage_time` |
| `alert_query` | `STATISTICS_CURRENT_ALERTS` of the `_SYS_STATISTICS` schema | — | `system/alert/total` |
| `host_queries` | `M_HOST_RESOURCE_UTILIZATION` | — | `host/memory/total_size`, `host/memory/total_used_size`, `host/swap_space/total_size`, `host/swap_space/total_used_size`, `host/instance_memory/total_used_size`, `host/instance_memory/total_peak_used_size`, `host/instance_memory/total_allocated_size`, `host/instance_code/total_size`, `host/instance_shared_memory/total_allocated_size` |
| `replication_query` | `M_SERVICE_REPLICATION` | — | `system/replication_data_latency/total_time` (no metric if the deployment runs a single node) |
| `rowstore_query` | `M_RS_TABLES` | — | `rowstore/memory/total_size` |
| `schema_type_queries` | `M_CS_TABLES` | — | `schema/memory/total_size`, `schema/record/total` |
| `schema_queries` | `M_CS_TABLES` | — | `schema/memory/estimated_max_total_size`, `schema/record/last_compressed_total`, `schema/read/total_count`, `schema/write/total_count`, `schema/merge/total_count` |
| `service_queries` | `M_SERVICE_MEMORY` | — | `service/memory/total_used_size`, `service/logical_memory/total_size`, `service/physical_memory/total_size`, `service/code/total_size`, `service/stack/total_size`, `service/heap_memory/total_allocated_size`, `service/heap_memory/total_used_size`, `service/shared_memory/total_allocated_size`, `service/shared_memory/total_used_size`, `service/compactor/total_allocated_size`, `service/compactors/total_freeable_size`, `service/memory/allocation_limit`, `service/memory/effective_allocation_limit` |
| `transaction_query` | `M_WORKLOAD` | — | `system/transaction/total_count` |
| `blocked_transaction_query` | `M_DATABASES`, `M_SERVICES`, `M_BLOCKED_TRANSACTIONS` | 3.5 | `transactions/blocked` |
| `data_backup_state_query` | `M_BACKUP_CATALOG` | 3.5 | `backups/data` |
| `log_backup_state_query` | `M_BACKUP_CATALOG` | 3.5 | `backups/log` |
| `data_snapshot_state_queries` | `M_BACKUP_CATALOG` | 3.6 | `backups/snapshot` |
| `data_backup_catalog_queries` | `M_BACKUP_CATALOG`, `M_BACKUP_CATALOG_FILES` | 3.7 | `backups/data/catalog` (10 most recent data backups) |
| `log_backup_catalog_queries` | `M_BACKUP_CATALOG`, `M_BACKUP_CATALOG_FILES` | 3.7 | `backups/log/catalog` |
| `latest_data_backup_queries` | `M_BACKUP_CATALOG`, `M_BACKUP_CATALOG_FILES` | 3.7 | `backups/data/duration_s`, `backups/data/size_mb`, `backups/data/throughput_mb_s` |
| `latest_log_backup_queries` | `M_BACKUP_CATALOG`, `M_BACKUP_CATALOG_FILES` | 3.7 | `backups/log/duration_s`, `backups/log/size_mb`, `backups/log/throughput_mb_s` |
| `backup_catalog_size_queries` | `M_BACKUP_CATALOG`, `M_BACKUP_CATALOG_FILES` | 3.7 | `backups/catalog/size_mb` |
| `oldest_backup_catalog_date_queries` | `M_BACKUP_CATALOG` | 3.7 | `backups/catalog/retention_days` |
| `memory_unloads_query` | `M_CS_UNLOADS` | 3.5 | `memory/unloads` |
| `avg_write_time_queries` | `M_VOLUMES`, `M_VOLUME_IO_DETAILED_STATISTICS` | 3.5 | `disk/writetime` |
| `avg_read_time_queries` | `M_VOLUMES`, `M_VOLUME_IO_DETAILED_STATISTICS` | 3.5 | `disk/readtime` |
| `fast_restart_enabled_queries` | `M_PERSISTENT_MEMORY_VOLUMES` | 3.8 | `fast_restart_enabled` |
| `logshipping_max_retention_size_queries` | `M_INIFILE_CONTENTS` | 3.8 | `logshipping_max_retention_size` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/monitoring-sap-hana (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the source describes `log_backup_state_query` as returning "the total number of blocked transactions", while its metric (`backups/log`) is the state of the last 20 log backups. Source inconsistency: the intro of `log_backup_catalog_queries` says "10 most recent" log backups, while the metric table says the 20 most recent.
- Default queries use the global `sample_interval_sec` (default 300 seconds) and cannot be modified, only disabled.

## Related

- [monitoring-sap-hana.md](./monitoring-sap-hana.md)
- [configure-sap-hana-monitoring-queries.md](./configure-sap-hana-monitoring-queries.md)
