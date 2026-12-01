---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/operations
---

# Operating Google Cloud's Agent for SAP: status, versions, metrics, restart, logs

Operational procedures for version 3.16 (latest) of Google Cloud's Agent for SAP on Compute Engine instances and Bare Metal Solution servers: verify that the agent runs, check and list versions, verify and view metrics, restart, disable or enable, and view logs. Updating, upgrading from other agents, and uninstalling are in operations-update-upgrade.md.

## Signature / Usage

### Agent lifecycle (as the source describes it)

- Install the agent on each Compute Engine instance or Bare Metal Solution server that hosts SAP systems. It runs as a Linux service or a Windows service.
- On Compute Engine instances the agent combines monitoring data from Monitoring and the Compute Engine APIs. On Bare Metal Solution servers, for collection of only SAP Host Agent metrics, the agent does not access the Google Cloud APIs.
- The SAP Host Agent polls the agent for its cached data over HTTP, aggregates the SAP Host Agent metrics, and stores them in the SAP NetWeaver database. The SAP transaction `ST06` or the `saposcol` command line interface displays them.

### Verify that the agent is running

Linux (SSH to the server or instance); the output contains `active (running)`:

```bash
systemctl status google-cloud-sap-agent
```

```text
google-cloud-sap-agent.service - Google Cloud Agent for SAP
Loaded: loaded (/usr/lib/systemd/system/google-cloud-sap-agent.service; enabled; vendor preset: disabled)
Active:  active (running)  since Fri 2022-12-02 07:21:42 UTC; 4 days ago
Main PID: 1337673 (google-cloud-sa)
Tasks: 9 (limit: 100427)
Memory: 22.4 M (max: 1.0G limit: 1.0G)
CGroup: /system.slice/google-cloud-sap-agent.service
       └─1337673 /usr/bin/google-cloud-sap-agent
```

Windows (RDP, as an administrator from PowerShell); the status shows `Running`:

```powershell
$(Get-Service -Name 'google-cloud-sap-agent' -ErrorAction Ignore).Status
```

### Check the version and list versions

RHEL, SLES, and Windows (the same commands as in getting-support-diag-info.md):

```bash
yum info google-cloud-sap-agent
```

```bash
zypper info google-cloud-sap-agent
```

```powershell
googet installed google-cloud-sap-agent
```

List all available versions (only for installations done using the `google-cloud-sap-agent` RPM repository):

```bash
sudo yum list --showduplicates google-cloud-sap-agent
```

```bash
sudo zypper search -s -t package -r google-cloud-sap-agent google-cloud-sap-agent
```

### Verify that SAP Host Agent is receiving metrics

In your SAP system enter transaction `ST06` and check in the overview pane: **Cloud Provider** `Google Cloud Platform`, **Enhanced Monitoring Access** `TRUE`, **Enhanced Monitoring Details** `ACTIVE`.

### View the SAP Host Agent metrics

Linux (an XML output with information about your system means metrics are available):

```bash
curl http://localhost:18181
```

```text
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
  <metrics>
  <metric category="cpu" context="vm" type="double" unit="Percent" last-refresh="1670422670" refresh-interval="60">
  <name>VM Processing Power Consumption</name>
  <value>0.0</value>
  </metric>
```

Windows (as an administrator from PowerShell):

```powershell
(Invoke-WebRequest -Uri 'http://localhost:18181').RawContent
```

### View the other metrics

To check Process Monitoring or SAP HANA monitoring metrics in Cloud Monitoring: go to Metrics explorer, select the **Configuration** tab, expand **Select a metric**, choose the **VM instance** resource and the **sap** metric category, select `metric: workload.googleapis.com/sap/service/active` or any of the new metrics, and click **Apply**. Missing metrics were not collected during the searched timeframe and are excluded from the filtered list.

### Restart the agent

Up to version 3.6 you need to restart the agent after updating its configuration or when it stops working. From version 3.7 configuration changes are picked up automatically within 30 seconds.

Linux:

```bash
sudo systemctl restart google-cloud-sap-agent
```

Windows (as an administrator from PowerShell):

```powershell
Restart-Service -Name 'google-cloud-sap-agent' -Force
```

### Disable or enable the agent

For proper monitoring the agent's `systemd` service must run at all times. To disable or stop the agent on Linux:

```bash
sudo /usr/bin/google_cloud_sap_agent service -disable
```

To enable and start the service:

```bash
sudo /usr/bin/google_cloud_sap_agent service -enable
```

Both actions are logged in `/var/log/google-cloud-sap-agent/service.log`.

### View the agent's logs in Cloud Logging

By default the agent's logs are redirected to Cloud Logging. In Logs Explorer, in the **Query** pane, select **Global** from the **Resources** menu, click **Apply**, enter `google-cloud-sap-agent` in the query editor, and click **Run query**; use the filters to narrow to one instance or server.

To disable the default redirection of the metrics-collection logs, set `log_to_cloud` to `false` in `/etc/google-cloud-sap-agent/configuration.json`, save, and restart the agent:

```text
/etc/google-cloud-sap-agent/configuration.json
```

To disable the redirection of the Backint-related logs, set the `log_to_cloud` parameter to `false` in the Backint configuration file (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/backint-backup-recovery#backint_configuration_file).

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/operations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Restarting, disabling, or stopping the agent on a production SAP host interrupts monitoring (and, if the Backint feature is in use, its backup operations); try these on a non-production system first.
- The log filter, Metrics explorer, and `log_to_cloud` apply to Cloud Logging and Cloud Monitoring, which are covered by the gcp-observability skill.
- The source's Console click-paths are summarized in one sentence each.

## Related

- [operations-update-upgrade.md](./operations-update-upgrade.md)
- [config-commands.md](./config-commands.md)
- [getting-support-diag-info.md](./getting-support-diag-info.md)
- [troubleshooting.md](./troubleshooting.md)
