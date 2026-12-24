---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/configure-bare-metal-instances
---

# Configure the guest OS on Compute Engine bare metal instances

How to configure the guest operating system on Compute Engine bare metal instances (for example X4) for optimal SAP HANA performance, by running the `configureinstance` command of Google Cloud's Agent for SAP. The guide is for SAP Basis and SAP system administrators. Caution from the source: if you used an Infrastructure as code tool such as Terraform or Ansible to deploy your SAP HANA workload, you are responsible for ensuring that the state management of these tools doesn't modify the configuration updates performed by `configureinstance` (before you run any `-apply` below). To create log-based alerts later in this page you need the IAM roles described at https://docs.cloud.google.com/logging/docs/access-control#lba-permissions and the prerequisites in the "Before you begin" section of https://docs.cloud.google.com/logging/docs/alerting/log-based-alerts. Prerequisites: a Compute Engine instance on a bare metal machine type (see the bare metal machine types for SAP HANA in the SAP HANA planning guide, https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide#x4-machines-for-hana) and version 3.17 (latest) of the agent installed on it.

## Signature / Usage

### Configure the guest OS

1. Connect to the bare metal instance (SSH). To capture information about the OS configuration checks and updates the agent performs on an X4 instance, set the agent's log level to `info`:

```bash
sudo /usr/bin/google_cloud_sap_agent configure -loglevel=info
```

2. Check whether the OS is optimally configured to run SAP HANA. The output shows whether any OS configuration is needed; from version 3.11 the agent also writes a summary to `/var/log/google-cloud-sap-agent.log`:

```bash
sudo /usr/bin/google_cloud_sap_agent configureinstance -check
```

3. (Optional) Preview the OS configurations the agent would apply. The output is a CSV; it also says whether configurations are already applied and whether a change needs a reboot:

```bash
sudo /usr/bin/google_cloud_sap_agent configureinstance -describe
```

To view it as JSON:

```bash
sudo /usr/bin/google_cloud_sap_agent configureinstance -describe -format=json
```

4. If the check indicates OS configurations are required, apply them, then restart the guest OS or the bare metal instance for the configuration to take effect:

```bash
sudo /usr/bin/google_cloud_sap_agent configureinstance -apply
```

The OS packages X4 instances need to run SAP HANA are listed in `internal/onetime/configureinstance/configurex4.go` of the agent's read-only repository, https://github.com/GoogleCloudPlatform/sapagent/blob/main/internal/onetime/configureinstance/configurex4.go.

### View guest OS configuration logs

From version 3.11 the agent writes the output of `configureinstance -check` and `configureinstance -apply` to `/var/log/google-cloud-sap-agent.log`. Verify the log level is `info` or higher:

```bash
sudo /usr/bin/google_cloud_sap_agent configure -loglevel=info
```

A passing check includes `"result": "pass"`, a failing one `"result": "fail"`:

```text
{"level":"info","timestamp":"2026-01-20T22:06:54.501Z","caller":"workloadmanager/systemmetrics.go:202","msg":"Completed check of system configuration settings via ConfigureInstance.","result":"pass","pid":3365118,"context":"WorkloadManagerMetrics"}
```

```text
{"level":"info","timestamp":"2026-02-03T21:52:38.184Z","caller":"workloadmanager/systemmetrics.go:202","msg":"Completed check of system configuration settings via ConfigureInstance.","pid":43310,"context":"WorkloadManagerMetrics","result":"fail"}
```

### Monitor guest OS deviations with log-based alerts

On X4 instances the agent checks the guest OS configuration every 5 minutes and writes the output to `/var/log/google-cloud-sap-agent.log`. Send the logs to Cloud Logging (verify that `log_to_cloud` is `true` in `/etc/google-cloud-sap-agent/configuration.json`), then in Logs Explorer use these queries; the first matches all OS configuration check entries, the second only failed checks:

```text
LOG_ID("google-cloud-sap-agent")
resource.type="gce_instance"
jsonPayload.message="Completed check of system configuration settings via ConfigureInstance."
```

```text
LOG_ID("google-cloud-sap-agent")
resource.type="gce_instance"
jsonPayload.message="Completed check of system configuration settings via ConfigureInstance."
jsonPayload.result="fail"
```

Entries appear in Logging like this:

```text
Configuration Passed:
{
  "caller": "third_party/sapagent/internal/workloadmanager/systemmetrics.go:202",
  "message": "Completed check of system configuration settings via ConfigureInstance.",
  "result": "pass",
  "stack": ""
}
...
Configuration Failed:
{
  "caller": "third_party/sapagent/internal/workloadmanager/systemmetrics.go:202",
  "message": "Completed check of system configuration settings via ConfigureInstance.",
  "result": "fail",
  "stack": ""
}
```

Validate with **Run query**, then create the log-based alert as described at https://docs.cloud.google.com/logging/docs/alerting/log-based-alerts#lba-definition. You need the IAM roles described at https://docs.cloud.google.com/logging/docs/access-control#lba-permissions.

### Disable hyperthreading for an X4 instance

In some scenarios disabling hyperthreading improves performance of OLTP based SAP HANA workloads (see Hyperthreading in the SAP HANA planning guide, https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide#hyperthreading). Apply the setting, then restart the X4 instance (the restart comes after the command, as step 3 in the source):

```bash
sudo /usr/bin/google_cloud_sap_agent configureinstance -apply -hyperThreading="off"
```

Restart the X4 instance after the command above completes.

## Options / Props

### Partial sample output of `configureinstance -describe` for an X4 instance

| Series | Category | TargetFile | ParameterKey | ExpectedValue | CurrentValue | RebootRequired |
| --- | --- | --- | --- | --- | --- | --- |
| X4 | Systemd | `/etc/systemd/system.conf` | `DefaultTimeoutStartSec` | `300s` | `300s` | Yes |
| X4 | Systemd | `/etc/systemd/system.conf` | `DefaultTimeoutStopSec` | `300s` | `300s` | Yes |
| X4 | Systemd | `/etc/systemd/logind.conf` | `UserTasksMax` | `NOT_SET` | `NOT_SET` | Yes |
| X4 | Modprobe | `/etc/modprobe.d/google-x4.conf` | `blacklist idxd` | `blacklist idxd` | `blacklist idxd` | Yes |
| X4 | Modprobe | `/etc/modprobe.d/google-x4.conf` | `blacklist qat_4x` | `blacklist qat_4x` | `blacklist qat_4x` | Yes |
| X4 | Service | `saptune` | `ActiveState` | `active` | `active` | No |
| X4 | SaptuneProfile | `saptune` | `EnabledSolution` | `HANA` | `HANA` | No |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/configure-bare-metal-instances (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Version 3.17 "fixes TuneD profile path resolution for the `configureinstance` command on RHEL for SAP 10.0 and later" (What's new).
- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/whats-new (version 3.17 entry; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Caution from the source: if you used an Infrastructure as code tool such as Terraform or Ansible to deploy your SAP HANA workload, you are responsible for ensuring that the state management of these tools doesn't modify the configuration updates performed by `configureinstance`. Terraform on Google Cloud is covered by the gcp-iac skill.
- `configureinstance -apply` changes the guest OS configuration of a production SAP host, needs a restart to take effect, and `-hyperThreading="off"` restarts the instance; test on a non-production instance first.
- Monitor deviations with Workload Manager evaluation too: create and run an evaluation (https://docs.cloud.google.com/workload-manager/docs/evaluate/create-evaluation) and include the best practice **SAP General: Configure OS settings for X4 instances**; in the Scheduling section set the frequency, which the source recommends to be more than once a week if you deployed with an IaC tool (these tools periodically enforce configurations); in the Notification section select **When an issue is found** and **When an issue is fixed**. Workload Manager is covered by the gcp-devops skill; Logging alerts by gcp-observability.
- Best practices from the source: use the latest agent version; run `configureinstance` after patching or upgrading the OS or updating the agent; on X4 instances set up log-based alerts (from version 3.11 the agent runs `configureinstance -check` every 5 minutes and writes a summary to the log file).
- Bare metal Compute Engine machine types are covered by the gcp-compute skill.

## Related

- [config-commands.md](./config-commands.md)
- [operations-agent-lifecycle.md](./operations-agent-lifecycle.md)
