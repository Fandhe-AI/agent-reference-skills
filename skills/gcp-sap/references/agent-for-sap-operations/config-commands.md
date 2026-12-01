---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/config-commands
---

# Configuration commands for Google Cloud's Agent for SAP

Commands that modify the configuration of Google Cloud's Agent for SAP, supported from agent version 3.2, as an alternative to editing `/etc/google-cloud-sap-agent/configuration.json`. Up to version 3.6, running any configuration command also restarts the agent; from version 3.7 the updated configuration is applied automatically within 30 seconds.

## Signature / Usage

### Help commands

Print a summary help for `google_cloud_sap_agent configure`:

```bash
sudo /usr/bin/google_cloud_sap_agent configure -help
```

Print the status of the features of your agent instance:

```bash
sudo /usr/bin/google_cloud_sap_agent configure -showall
```

Print the version of your agent instance:

```bash
sudo /usr/bin/google_cloud_sap_agent version
```

### Top-level settings

Configure the agent for a Bare Metal Solution server:

```bash
sudo /usr/bin/google_cloud_sap_agent configure -setting=bare_metal -enable
```

Configure the agent for a Compute Engine instance:

```bash
sudo /usr/bin/google_cloud_sap_agent configure -setting=bare_metal -disable
```

Set the logging level (`LOG_LEVEL` is `debug`, `info`, `warn`, or `error`):

```bash
sudo /usr/bin/google_cloud_sap_agent configure -loglevel=LOG_LEVEL
```

### SAP system discovery

Collect (or stop collecting) the names and versions of the SAP products used by your SAP system:

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=workload_discovery -enable
```

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=workload_discovery -disable
```

Send (or stop sending) the discovered SAP system information to Cloud Logging, and to Workload Manager if the Workload Manager API is enabled in your project:

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=sap_discovery -enable
```

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=sap_discovery -disable
```

### SAP Host Agent metrics collection

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=host_metrics -enable
```

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=host_metrics -disable
```

### Agent health metrics collection

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=agent_metrics -enable
```

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=agent_metrics -disable
```

Frequency (seconds, not less than 5) at which the agent collects the CPU and memory usage of its daemon process and sends them to Cloud Monitoring:

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=agent_metrics -agent_metrics_frequency=FREQUENCY
```

Frequency (seconds, not less than 5) at which the agent checks its operational health and sends that information to Cloud Monitoring:

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=agent_metrics -agent_health_frequency=FREQUENCY
```

### Process Monitoring metrics collection

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=process_metrics -enable
```

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=process_metrics -disable
```

Frequency (seconds) of the fast-changing and the slow-changing metrics:

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=process_metrics -process_metrics_frequency=FREQUENCY
```

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=process_metrics -slow_process_metrics_frequency=FREQUENCY
```

Stop collecting metrics (`LIST_OF_METRICS` is comma-separated metric names), and resume collecting them:

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=process_metrics -process_metrics_to_skip="LIST_OF_METRICS" -add
```

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=process_metrics -process_metrics_to_skip="LIST_OF_METRICS" -remove
```

### Workload Manager evaluation metrics collection

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=workload_evaluation -enable
```

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=workload_evaluation -disable
```

Frequency (seconds) of the evaluation metrics and of the SAP HANA database metrics for Workload Manager evaluation. The source recommends the defaults (300 seconds for the evaluation metrics, 3600 seconds for the SAP HANA database metrics), and says not to set the database metrics frequency greater than 3600 seconds:

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=workload_evaluation -workload_evaluation_metrics_frequency=FREQUENCY
```

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=workload_evaluation -workload_evaluation_db_metrics_frequency=FREQUENCY
```

### SAP HANA monitoring metrics collection

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=hana_monitoring -enable
```

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=hana_monitoring -disable
```

Sample interval (5 seconds or longer; the source names the placeholder `SAMPLE_INTERNAL`) and query timeout (`QUERY_TIMEOUT`, seconds):

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=hana_monitoring -sample_interval_sec=SAMPLE_INTERNAL
```

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=hana_monitoring -query_timeout_sec=QUERY_TIMEOUT
```

## Options / Props

### Supported arguments of `google_cloud_sap_agent configure`

| Argument | Description |
| --- | --- |
| `-add` | Makes the agent stop collecting the Process Monitoring metrics named in `-process_metrics_to_skip`. |
| `-disable` | Disables the specified feature or parameter of the agent. |
| `-enable` | Enables the specified feature or parameter of the agent. |
| `-f`=`FEATURE_NAME` or `-feature`=`FEATURE_NAME` | STRING. The agent feature to configure: `host_metrics`, `process_metrics`, `agent_metrics`, `hana_monitoring`, `workload_evaluation`, `sap_discovery`. The source's own examples (above) also use `workload_discovery`, which is missing from this list in the source. |
| `-h` or `-help` | Displays help information for the command. |
| `-loglevel`=`LOG_LEVEL` | STRING. `debug`, `info`, `warn`, or `error`. |
| `-process_metrics_to_skip`="`LIST_OF_METRICS`" | STRING. Process Monitoring metrics the agent must stop collecting, comma-separated; use with `-add` and `-remove`. |
| `-process_metrics_frequency`=`FREQUENCY` | INT. Frequency of the fast-changing Process Monitoring metrics. Default `30` seconds. |
| `-slow_process_metrics_frequency`=`FREQUENCY` | INT. Frequency of the slow-changing Process Monitoring metrics. Default `120` seconds. |
| `-query_timeout_sec`=`TIMEOUT` | INT. Query timeout, in seconds, for SAP HANA monitoring metrics collection. |
| `-remove` | Makes the agent resume collecting metrics you stopped with `-process_metrics_to_skip`. |
| `-sample_interval_sec`=`INTERVAL` | INT. Seconds between agent queries of your SAP HANA instance for SAP HANA monitoring metrics. |
| `-setting`=`SETTING` | STRING. The agent setting to configure. |
| `-showall` | Prints the status of the features of your agent instance. |
| `-workload_evaluation_metrics_frequency`=`FREQUENCY` | INT. Frequency at which the agent collects the Workload Manager evaluation metrics. |
| `-workload_evaluation_db_metrics_frequency`=`FREQUENCY` | INT. Frequency at which the agent collects the SAP HANA database metrics for Workload Manager evaluation. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/config-commands (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Agent restart limit: you can restart the agent up to 3 times in 60 seconds. While you can keep running configuration commands in that window, auto-restarts beyond the limit fail with `Could not restart the agent`; after running all commands, restart the agent manually (operations-agent-lifecycle.md).
- These commands run as root on a production SAP host and can restart the agent (up to version 3.6) or change what it collects; try them on a non-production system first.
- The `-slow_process_metrics_frequency` argument appears twice in the source's table, with the same name; the second row (without a stated default) describes it as "Sets the collection frequency of the slow-changing Process Monitoring metrics, in seconds", so it is listed once above.

## Related

- [configure-agent-health-metrics.md](./configure-agent-health-metrics.md)
- [operations-agent-lifecycle.md](./operations-agent-lifecycle.md)
- [configure-bare-metal-instances.md](./configure-bare-metal-instances.md)
