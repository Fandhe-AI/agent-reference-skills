---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/configure-workload-manager-evaluation
---

# Configure Workload Manager evaluation metrics collection

How to configure Google Cloud's Agent for SAP to collect Workload Manager evaluation metrics from SAP systems on Compute Engine instances or Bare Metal Solution servers. Linux only. Before you start, validate the agent installation, complete the Bare Metal Solution prerequisites and service account setup if applicable (category agent-for-sap-install, https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-config-on-bms#configure_agent4sap), and make sure the Workload Manager API (`workloadmanager.googleapis.com`) is enabled for your project.

## Signature / Usage

### Update the agent first

Google Cloud recommends the latest agent version because periodic releases can add or change the metrics used for evaluation. Both commands below update to version 3.17 (latest).

#### RHEL

Adapted (not in the official docs): the source adds `--nogpgcheck`, which turns off package signature verification for a package installed as root; it is removed so the package manager verifies the signature.

```bash
sudo yum update google-cloud-sap-agent
```

#### SLES

Adapted (not in the official docs): the source adds `--no-gpg-checks`, which turns off package signature verification for a package installed as root; it is removed so the package manager verifies the signature.

```bash
sudo zypper update google-cloud-sap-agent
```

To update to a specific version instead, use the `google-cloud-sap-agent-VERSION_NUMBER` install commands in the agent-for-sap-operations category (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/operations).

### Enable the collection

From version 3.2, new installations collect the metrics by default. If you update from an earlier version you can enable the feature explicitly:

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=workload_evaluation -enable
```

To also collect the "SAP HANA Insights" and "SAP HANA Security Best Practices" metrics, open `/etc/google-cloud-sap-agent/configuration.json` (or use the configuration commands in config-commands.md of category agent-for-sap-operations), add a `workload_validation_db_metrics_config` section after `collect_workload_validation_metrics` with `hana_db_user`, `hostname`, `port`, `sid`, and either `hana_db_password_secret_name` or `hdbuserstore_key` (with `hdbuserstore_key` you skip `hostname` and `port`), then save. Optionally add `cloud_properties`. From version 3.7 changes apply within 30 seconds; before that restart the agent:

```bash
sudo systemctl restart google-cloud-sap-agent
```

### Example configuration: Compute Engine instance, `hdbuserstore` key

```json
{
  "provide_sap_host_agent_metrics": true,
  "bare_metal": false,
  "log_level": "INFO",
  "log_to_cloud": true,
  "collection_configuration": {
    "collect_workload_validation_metrics": true,
    "workload_validation_db_metrics_frequency": 3600,
    "workload_validation_db_metrics_config": {
      "hana_db_user": "system",
      "sid": "DEH",
      "hdbuserstore_key": "user_store_key"
    },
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

### Example configuration: Compute Engine instance, Secret Manager secret

```json
{
  "provide_sap_host_agent_metrics": true,
  "bare_metal": false,
  "log_level": "INFO",
  "log_to_cloud": true,
  "collection_configuration": {
    "collect_workload_validation_metrics": true,
    "workload_validation_db_metrics_frequency": 3600,
    "workload_validation_db_metrics_config": {
      "hana_db_user": "system",
      "sid": "DEH",
      "hana_db_password_secret_name": "instance-id-hana-db-password-secret",
      "hostname": "localhost",
      "port": "30015"
    },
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

### Example configuration: Bare Metal Solution server, `hdbuserstore` key

Adapted (not in the official docs): added the missing comma after `"region": "us-central1"` so the JSON is valid.

```json
{
  "provide_sap_host_agent_metrics": true,
  "bare_metal": true,
  "log_level": "INFO",
  "log_to_cloud": true,
  "collection_configuration": {
    "collect_workload_validation_metrics": true,
    "workload_validation_db_metrics_frequency": 3600,
    "workload_validation_db_metrics_config": {
      "hana_db_user": "system",
      "sid": "DEH",
      "hdbuserstore_key": "user_store_key"
    },
    "collect_process_metrics": false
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
sudo /usr/bin/google_cloud_sap_agent status -f="workload_manager,sap_discovery"
```

Expected output when the setup is correct (your values might differ from the `default` ones):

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
    System Discovery: Enabled
        Status: Fully Functional
        IAM Permissions: All granted
        Configuration:
            enable_discovery:                  true  (default)
            enable_workload_discovery:         true  (default)
            sap_instances_update_frequency:    60    (default)
            system_discovery_update_frequency: 14400 (default)
    ---
    Workload Manager Evaluation: Enabled
        Status: Fully Functional
        IAM Permissions: All granted
        Configuration:
            collect_workload_validation_metrics:      true       (default)
            config_target_environment:                PRODUCTION (default)
            fetch_latest_config:                      false      (default)
            workload_validation_db_metrics_frequency: 3600       (default)
            workload_validation_metrics_frequency:    300        (default)
    ...
```

### View the collected metrics

Set the agent's log level to `DEBUG`, then look for `workload.googleapis.com/sap/validation/` in `/var/log/google-cloud-sap-agent.log`:

```bash
sudo /usr/bin/google_cloud_sap_agent configure -loglevel=debug
```

```text
{"level":"debug","timestamp":"2024-05-31T20:13:39.439Z",..."context":"WorkloadManagerMetrics",
"metric":"workload.googleapis.com/sap/validation/system","value":1}
{"level":"debug","timestamp":"2024-05-31T20:13:39.439Z",..."context":"WorkloadManagerMetrics",
"key":"instance_name","value":"n1-hana-sles15"}
{"level":"debug","timestamp":"2024-05-31T20:13:39.439Z",..."context":"WorkloadManagerMetrics",
"key":"os","value":"sles-15-SP4"}
...
{"level":"debug","timestamp":"2024-05-31T20:13:39.439Z",..."context":"WorkloadManagerMetrics",
"metric":"workload.googleapis.com/sap/validation/corosync","value":0}
...
```

You can also view the logs in Cloud Logging (see operations-agent-lifecycle.md in category agent-for-sap-operations) or create and run an evaluation in Workload Manager (https://docs.cloud.google.com/workload-manager/docs/create-evaluation).

## Options / Props

### Required IAM roles (grant to the agent's service account, not to your user account)

| Purpose | Role |
| --- | --- |
| Collect the metrics from the Compute Engine instance that hosts your SAP system | `roles/compute.viewer` |
| Write the collected metrics to the Workload Manager data warehouse | `roles/workloadmanager.insightWriter` (Workload Manager Insights Writer) |
| Only if Secret Manager stores the SAP HANA database password | `roles/secretmanager.secretAccessor` |

Permissions: `monitoring.timeSeries.create`, `compute.zoneOperations.list`, `compute.disks.list`, `compute.nodeGroups.get`, `workloadmanager.insights.write`; with Secret Manager also `secretmanager.versions.access`. The SAP HANA user named in the configuration file needs the `MONITORING` role.

### Configuration parameters

The general parameters (`provide_sap_host_agent_metrics`, `bare_metal`, `log_level`, `log_to_cloud`, `cloud_properties.*`, `discovery_configuration.*`) are the same as in configure-process-monitoring.md. Parameters specific to this feature:

| Parameter | Type | Description |
| --- | --- | --- |
| `collection_configuration.collect_workload_validation_metrics` | Boolean | Enable Workload Manager evaluation metrics collection. Default `true` from version 3.2. Linux only. |
| `collection_configuration.workload_validation_metrics_frequency` | Int | Collection frequency in seconds. Default `300`. The source recommends not modifying it because it might impact the entire feature; add the parameter under `collection_configuration` to change it. |
| `collection_configuration.workload_validation_db_metrics_config.hana_db_user` | String | User account used to query the SAP HANA instance; needs read permission to the SAP HANA database. |
| `collection_configuration.workload_validation_db_metrics_config.hana_db_password` | String | Password of that user account. |
| `collection_configuration.workload_validation_db_metrics_config.hana_db_password_secret_name` | String | Name of the Secret Manager secret that stores the password. Alternatively use `hdbuserstore_key`. |
| `collection_configuration.workload_validation_db_metrics_config.hdbuserstore_key` | String | A Secure user store (`hdbuserstore`) key for one specific SAP HANA instance; requires `hdbsql` and `hdbuserstore` on the host and `SIDadm` able to query the database with the key. Supported from version 3.3. With it you can skip `hostname` and `port`. |
| `collection_configuration.workload_validation_db_metrics_config.sid` | String | SID of the SAP HANA instance. |
| `collection_configuration.workload_validation_db_metrics_config.hostname` | String | `localhost` or a loopback address like `127.0.0.1` for a local host; the internal or external IP address for a remote host. |
| `collection_configuration.workload_validation_db_metrics_config.port` | String | Port on which SAP HANA accepts queries; for the first or only tenant database it is `3NN15`, where `NN` is the instance number. |
| `collection_configuration.workload_validation_db_metrics_frequency` | Int | Collection frequency in seconds of the SAP HANA database metrics. Default `3600`. The source recommends the default and says not to set a frequency greater than `3600` seconds. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/configure-workload-manager-evaluation (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Deprecated in version 3.17: the `fetch_latest_config` parameter (`collection_configuration.workload_validation_collection_definition.fetch_latest_config`) "is deprecated and should be removed from the agent configuration file if present" (What's new). The current parameter tables no longer list it; in 3.16 and earlier documentation it defaulted to `true`.
- Version 3.17 also changes evaluation metrics collection. Among other enhancements and fixes, it collects the SAP HANA Autostart setting in Pacemaker HA clusters, reads `migration-threshold` and `resource-stickiness` from `SAPHana` and `SAPHanaController` resources as well as `rsc_defaults`, detects `cli-ban-` location constraints, skips backup recency collection on secondary and DR instances, and sets the row store fragmentation threshold to 60 (What's new).
- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/whats-new (version 3.17 entry; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the Bare Metal Solution examples in the source have `"region": "us-central1"` followed directly by `"image": "rhel-8"` without a comma.
- The source's plain-text-password examples and the Bare Metal Solution Secret Manager / plain-text examples are omitted; the source says to prefer a Secret Manager secret or an `hdbuserstore` key over a plain-text password. Authentication order: `hdbuserstore_key` over `hana_db_password` over `hana_db_password_secret_name`; set only one.
- Adapted from the official docs: the source's update commands are `sudo yum --nogpgcheck update google-cloud-sap-agent` and `sudo zypper --no-gpg-checks update google-cloud-sap-agent`; the flags turn off package signature verification and are removed here. If the update fails on a signature or key error, fix the repository signing key setup instead of turning the check off.
- The collection and the Workload Manager API are Linux only. Workload Manager itself is covered by the gcp-devops skill; `roles/workloadmanager.insightWriter` belongs to the Workload Manager service (gcp-devops), `roles/secretmanager.secretAccessor` to gcp-security, `roles/compute.viewer` to gcp-compute.
- The parameter table documents two separate frequencies: `workload_validation_metrics_frequency` (evaluation metrics, default 300) and `workload_validation_db_metrics_frequency` (SAP HANA database metrics, default 3600).

## Related

- [workload-manager-evaluation.md](./workload-manager-evaluation.md)
- [configure-process-monitoring.md](./configure-process-monitoring.md)
- [configure-sap-hana-monitoring.md](./configure-sap-hana-monitoring.md)
