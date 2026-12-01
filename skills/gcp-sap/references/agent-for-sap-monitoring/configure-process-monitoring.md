---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/configure-process-monitoring
---

# Configure Process Monitoring metrics collection

How to configure Google Cloud's Agent for SAP (version 3.x) to collect Process Monitoring metrics from SAP systems on Compute Engine instances or Bare Metal Solution servers. The collection is supported only on Linux, not on Windows. Before you start, validate the agent installation; for a Bare Metal Solution server, complete the prerequisites and service account setup of the Bare Metal Solution installation guide (category agent-for-sap-install, https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-config-on-bms#configure_agent4sap).

## Signature / Usage

### Enable the collection

1. Connect to the host over SSH and open the agent's configuration file:

```text
/etc/google-cloud-sap-agent/configuration.json
```

2. In `collection_configuration`, set `collect_process_metrics` to `true`. To collect Process Monitoring metrics for SAP HANA instances, also configure `hana_metrics_config` (see Configuration parameters below). Optionally add a `cloud_properties` section to override the automatically set values. Save the file.
3. Restart the agent. From version 3.7 you don't need to restart the agent because configuration changes are applied automatically within the next 30 seconds.

```bash
sudo systemctl restart google-cloud-sap-agent
```

The source also gives configuration commands as an alternative (see config-commands.md in category agent-for-sap-operations).

### Example configuration: Compute Engine instance, `hdbuserstore` key

```json
{
  "provide_sap_host_agent_metrics": true,
  "bare_metal": false,
  "log_level": "INFO",
  "log_to_cloud": true,
  "collection_configuration": {
    "collect_workload_validation_metrics": true,
    "collect_process_metrics": true,
    "process_metrics_frequency": 30,
    "slow_process_metrics_frequency": 120,
    "hana_metrics_config": {
      "hana_db_user": "db_user_name",
      "sid": "DEH",
      "hdbuserstore_key": "user_store_key"
    }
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

### Example configuration: Compute Engine instance, Secret Manager secret

```json
{
  "provide_sap_host_agent_metrics": true,
  "bare_metal": false,
  "log_level": "INFO",
  "log_to_cloud": true,
  "collection_configuration": {
    "collect_workload_validation_metrics": true,
    "collect_process_metrics": true,
    "process_metrics_frequency": 30,
    "slow_process_metrics_frequency": 120,
    "hana_metrics_config": {
      "hana_db_user": "db_user_name",
      "sid": "DEH",
      "hana_db_password_secret_name": "db_pwd_secret_name"
    }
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

### Example configuration: Bare Metal Solution server, `hdbuserstore` key

```json
{
  "provide_sap_host_agent_metrics": true,
  "bare_metal": true,
  "log_level": "INFO",
  "log_to_cloud": true,
  "collection_configuration": {
    "collect_workload_validation_metrics": true,
    "collect_process_metrics": true,
    "process_metrics_frequency": 30,
    "slow_process_metrics_frequency": 120,
    "hana_metrics_config": {
      "hana_db_user": "db_user_name",
      "sid": "DEH",
      "hdbuserstore_key": "user_store_key"
    }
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

### Validate the setup (agent version 3.7 or later)

```bash
sudo /usr/bin/google_cloud_sap_agent status -f="process_metrics"
```

If the setup is correct, the output includes the following (your configuration might show values other than the `default` ones). If setup is missing, fix it and re-run the command.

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
Process Metrics: Enabled
    Status: Fully Functional
    IAM Permissions: All granted
    Configuration:
        collect_process_metrics:        true (configuration file)
        process_metrics_frequency:      30    (default)
        process_metrics_to_skip:        []   (default)
        slow_process_metrics_frequency: 120   (default)
...
```

### Install the custom dashboards (Google Cloud CLI)

Dashboards provided by Google Cloud: **Agent for SAP - HANA Overview** (JSON file `sap-agent-status-overview.json`) and **Agent for SAP - HANA Raw Metrics** (JSON file `sap-agent-raw-metrics.json`). Both chart SAP HANA Availability, SAP HANA HA Availability, SAP HANA HA Replication, SAP HANA Service Status, HA Cluster - Node State, and HA Cluster - Resource State for SAP Instances.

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
| Collect the metrics from the Compute Engine instance that hosts your SAP system | `roles/compute.viewer` (Compute Viewer) |
| Write the collected metrics to Cloud Monitoring | `roles/monitoring.metricWriter` (Monitoring Metric Writer) |
| Only if Secret Manager stores the SAP HANA database password | `roles/secretmanager.secretAccessor` (Secret Manager Secret Accessor) |

Permissions behind these roles: `monitoring.timeSeries.create`, `compute.instances.get`, `compute.nodeGroups.list`, `compute.nodeGroups.get`; with Secret Manager also `secretmanager.versions.access`. The SAP HANA user named in the configuration file needs the `MONITORING` role.

### Configuration parameters

| Parameter | Type | Description |
| --- | --- | --- |
| `provide_sap_host_agent_metrics` | Boolean | Collect the metrics required by the SAP Host Agent. Default `true`. Don't set to `false` unless directed by Cloud Customer Care or SAP Support. |
| `bare_metal` | Boolean | Specify `true` when the agent is installed on a Bare Metal Solution server. Default `false`. |
| `log_level` | String | `DEBUG`, `INFO`, `WARNING`, or `ERROR`. Default `INFO`. Don't change unless directed by Cloud Customer Care. |
| `log_to_cloud` | Boolean | Redirect the agent's logs to Cloud Logging. Default `true`. |
| `cloud_properties.project_id` | String | On Bare Metal Solution, the project ID of the project used with Bare Metal Solution. On Compute Engine, detected automatically. |
| `cloud_properties.instance_name` | String | The Compute Engine instance name (detected automatically at installation), or the Bare Metal Solution server name. |
| `cloud_properties.region` | String | On Bare Metal Solution, the region of the server. On a compute instance, the region of the instance by default. |
| `cloud_properties.zone` | String | On a compute instance, the zone of the instance by default. |
| `cloud_properties.image` | String | OS image name of the instance; detected automatically on a compute instance. |
| `cloud_properties.numeric_project_id` | String | Numeric ID of the project where the SAP system runs; detected automatically on a compute instance. |
| `discovery_configuration.enable_workload_discovery` | Boolean | Collect names and versions of the SAP products on the host. Default `true`. |
| `discovery_configuration.enable_discovery` | Boolean | Send the collected SAP product information to Cloud Logging. Default `true`; with `false` the agent stores it on the host. |
| `collection_configuration.collect_process_metrics` | Boolean | Enable Process Monitoring metrics collection. Default `false`. Linux only. For SAP HANA also set `hana_metrics_config`. |
| `collection_configuration.process_metrics_frequency` | Int | From version 2.6, collection frequency in seconds of the fast-changing metrics (`sap/hana/availability`, `sap/hana/ha/availability`, `sap/nw/availability`). Default `30`; the source recommends the default. |
| `collection_configuration.slow_process_metrics_frequency` | Int | Collection frequency in seconds of the slow-changing metrics. Default `120`. |
| `collection_configuration.process_metrics_to_skip` | Array | Names of Process Monitoring metrics the agent must not collect, for example `"process_metrics_to_skip": ["/sap/nw/abap/sessions", "/sap/nw/abap/rfc"]`. |
| `collection_configuration.hana_metrics_config.hana_db_user` | String | Database user that the agent uses to query SAP HANA. Default `SYSTEM`. |
| `collection_configuration.hana_metrics_config.hana_db_password` | String | Plain-text password. The source recommends `hana_db_password_secret_name` or `hdbuserstore_key` instead. |
| `collection_configuration.hana_metrics_config.hana_db_password_secret_name` | String | Name of the Secret Manager secret that holds the password. The secret and the host Compute Engine instance must be in the same Google Cloud project. The agent collects the SAP HANA related metrics only when you specify either `hana_db_password_secret_name`, `hdbuserstore_key`, or `hana_db_password`. |
| `collection_configuration.hana_metrics_config.hdbuserstore_key` | String | A Secure user store (`hdbuserstore`) key for one specific SAP HANA instance (keys with several hostnames can't be used). `hdbsql` and `hdbuserstore` must be installed on the host, and `SIDadm` must be able to query the database with the key. Supported from agent version 3.3. |
| `collection_configuration.hana_metrics_config.sid` | String | SID of the SAP HANA instance. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/configure-process-monitoring (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Authentication order for SAP HANA: `hdbuserstore_key` is preferred over `hana_db_password`, which is preferred over `hana_db_password_secret_name`. The source recommends setting only one authentication option.
- To verify an `hdbuserstore` key, the source has you run this as the `SIDadm` user: `hdbsql -U HDB_USERSTORE_KEY "SELECT * FROM DUMMY"`.
- The two plain-text-password example files in the source (Compute Engine and Bare Metal Solution) are omitted; they use a placeholder `hana_db_password` and the source recommends a Secret Manager secret or an `hdbuserstore` key instead. The Bare Metal Solution Secret Manager example and the Console dashboard-install click-path are also omitted; the Console steps are Monitoring > Dashboards > Sample library, filter `Agent for SAP`, Import.
- The agent's service account needs Secret Manager access only if you store the HANA password there. Secret Manager and KMS are covered by the gcp-security skill; `roles/monitoring.metricWriter` by gcp-observability; `roles/compute.viewer` by gcp-compute.
- Process Monitoring metrics are chargeable in Cloud Monitoring; see process-monitoring.md.

## Related

- [process-monitoring.md](./process-monitoring.md)
- [configure-sap-hana-monitoring.md](./configure-sap-hana-monitoring.md)
- [configure-workload-manager-evaluation.md](./configure-workload-manager-evaluation.md)
