---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/configure-sap-hana-monitoring
---

# Configure SAP HANA monitoring metrics collection

How to configure Google Cloud's Agent for SAP (version 3.x) to collect SAP HANA monitoring metrics from SAP HANA systems on Compute Engine instances or Bare Metal Solution servers. Linux only. Before you start, validate the agent installation and, for Bare Metal Solution, complete the prerequisites and service account setup (category agent-for-sap-install, https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-config-on-bms#configure_agent4sap).

## Signature / Usage

### Enable the collection

1. Connect over SSH and open the agent's configuration file:

```text
/etc/google-cloud-sap-agent/configuration.json
```

2. In `hana_monitoring_configuration`, set `enabled` to `true` and list the SAP HANA instances to monitor in `hana_instances`. Optionally define custom queries and disable built-in queries (configure-sap-hana-monitoring-queries.md). Optionally add `cloud_properties`. Save the file.
3. Restart the agent. From version 3.7 configuration changes are applied automatically within the next 30 seconds.

```bash
sudo systemctl restart google-cloud-sap-agent
```

### Example configuration: Compute Engine instance, Secret Manager secret

The example includes a custom query named `custom_query` and disables the built-in `default_host_queries`. The source gives the same file with `hdbuserstore_key` (and `host` / `port` omitted) or with a plain-text `password`, and for Bare Metal Solution with `"bare_metal": true` plus a `cloud_properties` section (`project_id`, `instance_name`, `region`, `image`).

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
    "enabled": true,
    "sample_interval_sec": 60,
    "query_timeout_sec": 30,
    "execution_threads": 20,
    "hana_instances": [
      {
        "name": "local",
        "sid": "DEH",
        "host": "localhost",
        "port": "30015",
        "user": "system",
        "secret_name": "password-secret-name"
      },
      {
        "name": "remote",
        "sid": "DEH",
        "host": "10.123.0.12",
        "port": "30015",
        "user": "system",
        "secret_name": "password-secret-name"
      }
    ],
    "queries": [
      {
        "name": "custom_query",
        "enabled": true,
        "sql": "SELECT * FROM MyTable;",
        "columns": [
          {
            "name": "string",
            "metric_type": "METRIC_LABEL",
            "value_type": "VALUE_STRING"
          },
          {
            "name": "bool",
            "metric_type": "METRIC_GAUGE",
            "value_type": "VALUE_BOOL"
          },
          {
            "name": "int",
            "metric_type": "METRIC_GAUGE",
            "value_type": "VALUE_INT64"
          },
          {
            "name": "double",
            "metric_type": "METRIC_GAUGE",
            "value_type": "VALUE_DOUBLE"
          }
        ]
      },
      {
        "name": "default_host_queries",
        "enabled": false
      }
    ]
  }
}
```

### Validate the setup (agent version 3.7 or later)

```bash
sudo /usr/bin/google_cloud_sap_agent status -f="hana_monitoring"
```

If the setup is correct the output includes the following (values might differ from the `default` ones):

```text
 Agent Status:
    ...
    Systemd Service Enabled: True
    Systemd Service Running: True
    Cloud API Full Scopes: True
    Configuration File: /etc/google-cloud-sap-agent/configuration.json
    Configuration Valid: True
...
---
HANA Monitoring Metrics: Enabled
    Status: Fully Functional
    IAM Permissions: All granted
    Configuration:
        connection_timeout:       120   (default)
        enabled:                  true  (configuration file)
        execution_threads:        10    (default)
        max_connect_retries:      1     (default)
        query_timeout_sec:        300   (default)
        sample_interval_sec:      300   (default)
        send_query_response_time: false (default)
...
```

### Install the custom dashboards (Google Cloud CLI)

Dashboards: **Agent for SAP - Detailed HANA Overview** (`agent-for-sap-hana-detailed-overview.json`) and **Agent for SAP - HANA performance** (`agent-for-sap-hana-performance.json`).

```bash
git clone https://github.com/GoogleCloudPlatform/monitoring-dashboard-samples/
```

```bash
gcloud monitoring dashboards create --config-from-file=CONFIG_FROM_FILE
```

Replace `CONFIG_FROM_FILE` with the path to the dashboard JSON file, located at `monitoring-dashboard-samples/dashboards/google-cloud-agent-for-sap`.

## Options / Props

### Required IAM roles (grant to the agent's service account, not to your user account)

| Purpose | Role |
| --- | --- |
| Collect the metrics from the Compute Engine instance that hosts your SAP system | `roles/compute.viewer` |
| Write the collected metrics to Cloud Monitoring | `roles/monitoring.metricWriter` |
| Only if Secret Manager stores the SAP HANA database password | `roles/secretmanager.secretAccessor` |

Permissions: `monitoring.timeSeries.create`, `compute.nodeGroups.get`, `compute.nodeGroups.list`; with Secret Manager also `secretmanager.versions.access`. The SAP HANA user named in the configuration file needs the `MONITORING` role.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/configure-sap-hana-monitoring (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The configuration parameters table and the procedures to define a custom query, disable a query, and set up tenant-specific and node-specific monitoring are in configure-sap-hana-monitoring-queries.md.
- Authentication order for SAP HANA: `hdbuserstore_key` over `password` over `secret_name`; set only one. The source's plain-text `password` examples are omitted; the source recommends a Secret Manager secret or an `hdbuserstore` key instead. The Console dashboard-install click-path is omitted (Monitoring > Dashboards > Sample library, filter `Agent for SAP`, Import).
- The collection is chargeable in Cloud Monitoring (see monitoring-sap-hana.md). `roles/monitoring.metricWriter` belongs to gcp-observability, `roles/secretmanager.secretAccessor` to gcp-security, `roles/compute.viewer` to gcp-compute.

## Related

- [configure-sap-hana-monitoring-queries.md](./configure-sap-hana-monitoring-queries.md)
- [monitoring-sap-hana.md](./monitoring-sap-hana.md)
- [monitoring-sap-hana-default-queries.md](./monitoring-sap-hana-default-queries.md)
- [configure-process-monitoring.md](./configure-process-monitoring.md)
