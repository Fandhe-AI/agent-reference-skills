---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-config-on-vm
---

# Agent for SAP configuration parameters: general, discovery, process monitoring and Workload Manager

Configuration parameters of version 3.17 (latest) of Google Cloud's Agent for SAP running on a Compute Engine instance, a Bare Metal Solution server or a VM fleet, including the parameters that control metrics collection. Backint parameters are on the Backint parameters page of the agent-for-sap-backup category; SAP HANA monitoring parameters are on the next page of this category.

## Signature / Usage

Default configuration file (Compute Engine instance; on Bare Metal Solution `bare_metal` is `true`). By default SAP Host Agent metrics and Workload Manager evaluation metrics collection are enabled; for feature-specific example files see that feature's configuration guide.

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

| Parameter | Type | Description |
|-----------|------|-------------|
| `provide_sap_host_agent_metrics` | Boolean | Collect the metrics required by the SAP Host Agent. Default `true`. Do not set `false` unless directed by Cloud Customer Care or SAP Support. |
| `bare_metal` | Boolean | `true` when installed on a Bare Metal Solution server. Default `false`. |
| `log_level` | String | `DEBUG`, `INFO`, `WARNING`, `ERROR`. Default `INFO`; do not change unless directed by Cloud Customer Care. |
| `log_to_cloud` | Boolean | Send the agent's logs to Cloud Logging. Default `true`. |
| `cloud_properties.project_id` | String | Required for Bare Metal Solution (project used with Bare Metal Solution); on Compute Engine detected automatically. |
| `cloud_properties.instance_name` | String | Name of the Compute Engine instance (detected at installation) or of the Bare Metal Solution server. |
| `cloud_properties.region` | String | Region of the Bare Metal Solution server; on a compute instance the region of the instance by default. |
| `cloud_properties.zone` | String | On a compute instance the zone of the instance by default. |
| `cloud_properties.image` | String | OS image name; detected automatically on a compute instance. |
| `cloud_properties.numeric_project_id` | String | Numeric project ID; detected automatically on a compute instance. |
| `discovery_configuration.enable_workload_discovery` | Boolean | Collect names and versions of SAP products on the host. Default `true`. |
| `discovery_configuration.enable_discovery` | Boolean | Send collected SAP product information to Cloud Logging. Default `true`; if `false` the information stays on the host. |
| `collection_configuration.collect_process_metrics` | Boolean | Enable Process Monitoring metrics. Default `false`; Linux only. For SAP HANA process metrics also set `hana_metrics_config`. |
| `collection_configuration.process_metrics_frequency` | Int | From version 2.6, seconds between fast-changing Process Monitoring metrics (`sap/hana/availability`, `sap/hana/ha/availability`, `sap/nw/availability`). Default `30` (recommended). |
| `collection_configuration.slow_process_metrics_frequency` | Int | Seconds between slow-changing Process Monitoring metrics. Default `120`. |
| `collection_configuration.process_metrics_to_skip` | Array | Process Monitoring metric names not to collect, for example `"process_metrics_to_skip": ["/sap/nw/abap/sessions", "/sap/nw/abap/rfc"]`. |
| `collection_configuration.hana_metrics_config.hana_db_user` | String | Database user the agent uses to query SAP HANA. Default `SYSTEM`. |
| `collection_configuration.hana_metrics_config.hana_db_password` | String | Plain text password; the source recommends `hana_db_password_secret_name` or `hdbuserstore_key` instead. |
| `collection_configuration.hana_metrics_config.hana_db_password_secret_name` | String | Name of the Secret Manager secret that holds the password; the secret and the host Compute Engine instance must be in the same project. The agent collects SAP HANA metrics only when one of the three authentication options is set. |
| `collection_configuration.hana_metrics_config.hdbuserstore_key` | String | `hdbuserstore` key for one specific SAP HANA instance (`hdbsql` and `hdbuserstore` installed; `SIDadm` can query with the key). From version 3.3. |
| `collection_configuration.hana_metrics_config.sid` | String | SID of the SAP HANA instance. |
| `collection_configuration.collect_workload_validation_metrics` | Boolean | Enable Workload Manager evaluation metrics; default `true` from version 3.2; Linux only. |
| `collection_configuration.workload_validation_metrics_frequency` | Int | Seconds between Workload Manager evaluation metrics. Default `300`; do not modify (might impact the entire feature); add it under `collection_configuration` if needed. |
| `collection_configuration.workload_validation_db_metrics_config.hana_db_user` | String | User for the SAP HANA evaluation queries; needs read permission on the database. |
| `collection_configuration.workload_validation_db_metrics_config.hana_db_password` | String | Password of that user. |
| `collection_configuration.workload_validation_db_metrics_config.hana_db_password_secret_name` | String | Secret Manager secret that stores the password; alternatively set `hdbuserstore_key`. |
| `collection_configuration.workload_validation_db_metrics_config.hdbuserstore_key` | String | `hdbuserstore` key; from version 3.3; lets you skip `hostname` and `port`. |
| `collection_configuration.workload_validation_db_metrics_config.sid` | String | SID of the SAP HANA instance. |
| `collection_configuration.workload_validation_db_metrics_config.hostname` | String | `localhost` or `127.0.0.1` for a local host, or the internal or external IP address of a remote host. |
| `collection_configuration.workload_validation_db_metrics_config.port` | String | Query port; for the first or only tenant database `3NN15` where `NN` is the instance number. |
| `collection_configuration.workload_validation_db_metrics_frequency` | Int | Seconds between SAP HANA database metrics for evaluation. Default `3600`; do not set a value greater than `3600`; default recommended. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-config-on-vm, https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-config-on-bms and https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-manage-on-vm-fleet (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0). The parameter tables are the same in all three pages except the differences below.
- SAP HANA authentication order of preference: if specified, `hdbuserstore_key` is preferred over `hana_db_password`, which is preferred over `hana_db_password_secret_name`; set only one option in your configuration file.
- Source inconsistency: the fleet page's default configuration file shows `"bare_metal": ,` (no value); that block is left out and the Compute Engine instance default above is used.
- Deprecated in version 3.17: the `fetch_latest_config` parameter (`collection_configuration.workload_validation_collection_definition.fetch_latest_config`) "is deprecated and should be removed from the agent configuration file if present" (What's new). The current parameter tables no longer list it; in 3.16 and earlier documentation it defaulted to `true`.
- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/whats-new (version 3.17 entry; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Difference on the VM fleet page: `cloud_properties.instance_name` reads "If your SAP system is running on a Compute Engine instance, then specify the name that compute instance. The agent automatically detects the compute instance name upon installation. If your SAP system is running on a Bare Metal Solution server, then specify the name of that server."
- Do not put plain text passwords in the configuration file if you can use Secret Manager or an `hdbuserstore` key (source recommendation). Secret Manager roles belong to the gcp-security skill.
- Linux only: Process Monitoring, Workload Manager evaluation and SAP HANA monitoring; they are not supported on Windows.

## Related

- [agent-hana-monitoring-parameters.md](./agent-hana-monitoring-parameters.md)
- [install-agent.md](./install-agent.md)
- [install-bms-configuration.md](./install-bms-configuration.md)
- [fleet-install-policies.md](./fleet-install-policies.md)
