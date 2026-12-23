---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/getting-support-diag-info
---

# Diagnostic information for support

For problems with version 3.17 (latest) of Google Cloud's Agent for SAP, give Cloud Customer Care: a complete and detailed description of the problem (including the agent version and the date and time of the problem), the agent's support bundle, the most recent data collected by the agent, the agent's configuration file, and the agent's log file.

## Signature / Usage

### Check the agent version

RHEL (connect to the host Compute Engine instance or Bare Metal Solution server over SSH):

```bash
yum info google-cloud-sap-agent
```

SLES:

```bash
zypper info google-cloud-sap-agent
```

Windows (RDP, as an administrator from PowerShell):

```powershell
googet installed google-cloud-sap-agent
```

### Generate the support bundle (Linux)

The support bundle is available from agent version 2.1. Run on your compute instance (optional parts are in brackets, so this is a syntax template, not a command to paste as is):

```text
sudo /usr/bin/google_cloud_sap_agent supportbundle --sid="SID" --instance-numbers="INSTANCE_NUMBERS" --hostname="HOST_NAME" [--pacemaker-diagnosis="BOOLEAN_VALUE"] [--result-bucket="BUCKET_NAME"] [--support-bundle-path="SUPPORT_BUNDLE_PATH"] [--metrics] [--timestamp="TIMESTAMP"] [-before-duration=BEFORE_DURATION] [-after-duration=AFTER_DURATION]
```

With `--metrics` the bundle (agent 3.8 or later) is organized into folders of JSON files, for example:

```text
supportbundle/
|--- process_metrics/
  |--- pm_sap_control_cpu_utilization.json
  |--- pm_sap_control_memory_utilization.json
|--- hana_monitoring_metrics/
  |--- hm_sap_hanamonitoring_disk_readtime.json
  |--- hm_sap_hanamonitoring_disk_writetime.json
|--- sap_events/
  |--- se_HA_Availability.json
  |--- se_HA_Replication.json
```

### View the most recent data collected by the agent

Linux:

```bash
curl http://localhost:18181/
```

Windows (as an administrator from PowerShell):

Adapted (not in the official docs): removed the surrounding double quotes that this source puts around the expression, which would make PowerShell print the text instead of running it; this matches the form in the agent operations page.

```powershell
(Invoke-WebRequest -Uri 'http://localhost:18181').RawContent
```

### Configuration and log file locations

Linux configuration file (remove credentials such as the SAP HANA database username and passwords before sending it):

```text
/etc/google-cloud-sap-agent/configuration.json
```

Windows configuration file:

```text
C:\Program Files\Google\google-cloud-sap-agent\conf\configuration.json
```

Linux log file:

```text
/var/log/google-cloud-sap-agent.log
```

Windows log file:

```text
C:\Program Files\Google\google-cloud-sap-agent\logs\google-cloud-sap-agent.log
```

## Options / Props

### `supportbundle` placeholders

| Placeholder | Description |
| --- | --- |
| `SID` | Your SAP system ID. |
| `INSTANCE_NUMBERS` | SAP instance numbers to generate the bundle for. Separate several with a space, for example `00 11 22`; two or more numbers produce one combined bundle. |
| `HOST_NAME` | The name of the host on which you run the command. |
| `BOOLEAN_VALUE` | `true` or `false`: whether the Pacemaker-related diagnosis is performed. Default `false`. |
| `BUCKET_NAME` | Cloud Storage bucket to upload the output to (from agent version 3.4, with the `result-bucket` option). The agent's service account needs the `storage.objects.create` permission. |
| `SUPPORT_BUNDLE_PATH` | Directory where the agent generates the support bundle; option supported from version 3.16. From version 3.17 the default is `/var/lib/google-cloud-sap-agent/bundles/` as `root` and `~/.local/state/google-cloud-sap-agent/bundles/` as a non-root user (in earlier versions, `/tmp/google-cloud-sap-agent/`). |
| `TIMESTAMP` | `YYYY-MM-DD HH:MM:SS` around which to collect SAP event occurrences and metric value changes. Default: the time you run the command. |
| `BEFORE_DURATION` | Seconds before `timestamp` to search. Default 3600. |
| `AFTER_DURATION` | Seconds after `timestamp` to search. Default 1800. |

### What the support bundle contains

| Content | Condition |
| --- | --- |
| The agent's log and configuration files; from version 3.0 also those of the Backint and disk snapshot features | Always |
| SAP HANA traces and topology files for the given hostname and SID | Always |
| Cloud Storage Backint agent for SAP HANA configuration file and logs | Always |
| RHEL HA cluster: `sosreport` output (or `crm_report` if it fails) in the `pacemaker-TIMESTAMP` subdirectory of the support bundle directory (default from version 3.17: `/var/lib/google-cloud-sap-agent/bundles/` for `root`, `~/.local/state/google-cloud-sap-agent/bundles/` for non-root users; earlier versions: `/tmp/google-cloud-sap-agent/`) | `pacemaker-diagnosis="true"` |
| SUSE HA cluster: `hb_report` and `supportconfig` output (or `hb_report` and `crm_report` if they fail) in the `pacemaker-TIMESTAMP` subdirectory of the support bundle directory (default from version 3.17: `/var/lib/google-cloud-sap-agent/bundles/` for `root`, `~/.local/state/google-cloud-sap-agent/bundles/` for non-root users; earlier versions: `/tmp/google-cloud-sap-agent/`) | `pacemaker-diagnosis=true` |
| `/var/log/messages` | Always |
| `sapdiscovery.json` with the SAP products and components on the instance | Agent 3.8 or later, by default; needs `"log_to_cloud": true` and the `logging.logEntries.list` permission for the service account |
| Occurrences of predefined SAP events (from Cloud Logging) | `--metrics`, agent 3.8 or later; needs `"log_to_cloud": true` and `logging.logEntries.list` |
| Changes in values of Process Monitoring and SAP HANA monitoring metrics (from Cloud Monitoring) | `--metrics`, agent 3.8 or later; needs `"send_metrics_to_monitoring": true` and the permissions `monitoring.metricDescriptors.get`, `monitoring.metricDescriptors.list`, `monitoring.monitoredResourceDescriptors.get`, `monitoring.monitoredResourceDescriptors.list`, and `monitoring.timeSeries.list` |

## Notes

- Adapted from the official docs: this source writes the PowerShell expression inside double quotes (`"(Invoke-WebRequest -Uri 'http://localhost:18181').RawContent"`), while the agent operations page's source writes it unquoted; the unquoted form is used here.
- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/getting-support-diag-info (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- From version 3.17 the default log directory of one-time execution commands run as a non-root user (such as `SIDadm`) is `~/.local/state/google-cloud-sap-agent/`; commands run as `root` still log to `/var/log/google-cloud-sap-agent/`.
- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/whats-new (version 3.17 entry; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- The bundle contains logs, configuration files, SAP HANA traces and `/var/log/messages`; review them for sensitive data before you upload them to a Cloud Storage bucket or attach them to a support case. `--pacemaker-diagnosis` runs diagnostic utilities on a production HA cluster; try it on a non-production system first.
- `storage.objects.create` is a Cloud Storage permission (gcp-storage skill); `logging.logEntries.list` and the `monitoring.*` permissions belong to gcp-observability. Predefined SAP event types are at https://docs.cloud.google.com/sap/docs/show-sap-events-on-dashboard#supported_sap_event_types.
- The source's Backint and disk snapshot features are in category agent-for-sap-backup (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/backint-backup-recovery).
- The agent's local metrics endpoint listens on port 18181 (see troubleshooting.md).

## Related

- [troubleshooting.md](./troubleshooting.md)
- [operations-agent-lifecycle.md](./operations-agent-lifecycle.md)
