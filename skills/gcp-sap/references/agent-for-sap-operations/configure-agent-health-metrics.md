---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/configure-agent-health-metrics
---

# Configure agent health metrics collection

How to configure Google Cloud's Agent for SAP to collect health metrics (CPU and memory usage and operational health) of the agent's daemon process on a Compute Engine instance or Bare Metal Solution server. Linux only, not supported on Windows. Before you start, validate the agent installation and, for Bare Metal Solution, complete the prerequisites and service account setup (category agent-for-sap-install, https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-config-on-bms#configure_agent4sap).

## Signature / Usage

### Enable by command

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=agent_metrics -enable
```

Optionally change the frequency (default 60 seconds, not less than 5) of the CPU and memory collection, and of the operational health check:

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=agent_metrics -agent_metrics_frequency=FREQUENCY
```

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=agent_metrics -agent_health_frequency=FREQUENCY
```

### Enable by editing the configuration file

Open the agent's configuration file (the source calls it "the Backint configuration file" in this step, but gives the agent's path):

```text
/etc/google-cloud-sap-agent/configuration.json
```

In the `collection_configuration` section include:

```text
"collect_agent_metrics": true
```

Optionally change the frequencies (not less than 5 seconds):

```text
"agent_metrics_frequency": FREQUENCY
```

```text
"agent_health_frequency": FREQUENCY
```

Save the file. From version 3.7 the change applies within the next 30 seconds; before that, restart the agent:

```bash
sudo systemctl restart google-cloud-sap-agent
```

### Example configuration: Compute Engine instance

```json
{
  "provide_sap_host_agent_metrics": true,
  "bare_metal": false,
  "log_level": "INFO",
  "log_to_cloud": true,
  "collection_configuration": {
    "collect_workload_validation_metrics": true,
    "collect_process_metrics": false,
    "collect_agent_metrics": true,
    "agent_metrics_frequency": 60,
    "agent_health_frequency": 60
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

### Example configuration: Bare Metal Solution server

```json
{
  "provide_sap_host_agent_metrics": true,
  "bare_metal": true,
  "log_level": "INFO",
  "log_to_cloud": true,
  "collection_configuration": {
    "collect_workload_validation_metrics": true,
    "collect_process_metrics": false,
    "collect_agent_metrics": true,
"agent_metrics_frequency": 60,
"agent_health_frequency": 60
  },
  "cloud_properties": {
    "project_id": "my-project",
    "instance_name": "bms-machine-1",
    "region": "us-central1",
    "image": "rhel-8"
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

### Required IAM role (grant to the agent's service account, not to your user account)

| Purpose | Role |
| --- | --- |
| Write the collected metrics to Cloud Monitoring | `roles/monitoring.metricWriter` (Monitoring Metric Writer); permission `monitoring.timeSeries.create` |

### Configuration parameters

| Parameter | Type | Description |
| --- | --- | --- |
| `collection_configuration.collect_agent_metrics` | Boolean | Optional. `true` makes the agent collect and send to Cloud Monitoring the CPU and memory usage of its daemon process and its operational health. Default `false`. |
| `collection_configuration.agent_metrics_frequency` | Int | Optional. Frequency in seconds of the CPU and memory collection, captured by the `sap/agent/cpu/utilization` and `sap/agent/memory/utilization` metrics. Default `60`; not less than 5. |
| `collection_configuration.agent_health_frequency` | Int | Optional. Frequency in seconds of the operational health check, captured by the `sap/agent/health` metric. Default `60`; not less than 5. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/configure-agent-health-metrics (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The `monitoring.metricWriter` role belongs to the gcp-observability skill. The same settings are available as configuration commands in config-commands.md.
- The two example files are verbatim, including the unindented `agent_metrics_frequency` / `agent_health_frequency` lines in the Bare Metal Solution file (JSON is not whitespace sensitive).

## Related

- [config-commands.md](./config-commands.md)
- [operations-agent-lifecycle.md](./operations-agent-lifecycle.md)
