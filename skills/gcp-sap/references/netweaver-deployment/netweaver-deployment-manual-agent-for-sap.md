---
source: https://docs.cloud.google.com/sap/docs/netweaver-deployment-linux-manual
---

# SAP NetWeaver manual VM deployment: Agent for SAP, SAP installation and validation

Installs Google Cloud's Agent for SAP on the VM (required for SAP support of SAP systems on Google Cloud, including SAP NetWeaver, SAP HANA, SAP ASE and SAP MaxDB), points to the SAP NetWeaver installation and SAP Host Agent requirements, and validates the agent and the metrics that reach the SAP Host Agent. For SAP Host Agent metrics, the agent combines monitoring data from Cloud Monitoring and the Compute Engine APIs and provides it to the SAP Host Agent.

If you use these "for SAP" OS images from Google Cloud, the agent is packaged with them: RHEL, all "for SAP" images; SLES, SLES 15 SP4 for SAP and later versions. Supported operating systems: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/planning#supported_operating_systems.

## Signature / Usage

### Prerequisites for the agent

Grant these IAM roles to the service account (not to your user account) on your project, or equivalent permissions through custom or other predefined roles:

- Collect metrics from the Compute Engine instances that host your SAP workload: Compute Viewer (`roles/compute.viewer`).
- Read the collected metrics from Cloud Monitoring: Monitoring Viewer (`roles/monitoring.viewer`).
- Write the collected metrics to Cloud Monitoring: Monitoring Metric Writer (`roles/monitoring.metricWriter`, grants `monitoring.timeSeries.create`).
- Write the collected metrics to the Workload Manager data warehouse: Workload Manager Insights Writer (`roles/workloadmanager.insightWriter`).

Permissions required to collect the metrics from the host instance and write them to Cloud Monitoring and the Workload Manager data warehouse: `compute.instances.get`, `compute.instances.list`, `monitoring.metricDescriptors.get`, `monitoring.metricDescriptors.list`, `monitoring.timeSeries.create`, `workloadmanager.insights.write`.

API access: Compute Engine recommends allowing all access scopes to all Cloud APIs and using only the IAM permissions of the instance service account. If you limit access to the Cloud APIs, the agent requires at least **Cloud Platform** Enabled, **Compute Engine** Read Only, and **Stackdriver Monitoring API** Read Only on the host instance. If the instance has no external IP address, enable Private Google Access on its subnet so the agent can reach Google APIs and services.

### Install the agent on Linux

Connect by SSH and run the command for your OS. The source recommends installing version 3.16 (latest) of the agent, but every command block below contains `VERSION_NUMBER`: you must replace it with a real version before you run the block (for example `3.1-606637668`, or the version you want from the list at https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/operations#list_all_available_versions_of_the_agent). The source gives no command that installs the latest version without a version number. Downgrade steps: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/operations#agent4sap-downgrade.

RHEL:

```bash
sudo tee /etc/yum.repos.d/google-cloud-sap-agent.repo << EOM
[google-cloud-sap-agent]
name=Google Cloud Agent for SAP
baseurl=https://packages.cloud.google.com/yum/repos/google-cloud-sap-agent-el$(cat /etc/redhat-release | cut -d . -f 1 | tr -d -c 0-9)-x86_64
enabled=1
gpgcheck=1
repo_gpgcheck=0
gpgkey=https://packages.cloud.google.com/yum/doc/yum-key.gpg https://packages.cloud.google.com/yum/doc/rpm-package-key.gpg
EOM
sudo yum install google-cloud-sap-agent-VERSION_NUMBER.x86_64
```

SLES 15:

```bash
sudo zypper addrepo --refresh https://packages.cloud.google.com/yum/repos/google-cloud-sap-agent-sles15-x86_64 google-cloud-sap-agent
sudo zypper install google-cloud-sap-agent-VERSION_NUMBER.x86_64
```

SLES 12:

```bash
sudo zypper addrepo --refresh https://packages.cloud.google.com/yum/repos/google-cloud-sap-agent-sles12-x86_64 google-cloud-sap-agent
sudo zypper install google-cloud-sap-agent-VERSION_NUMBER.x86_64
```

### Install the agent on Windows

Use RDP to connect to the compute instance and, as an administrator, run from PowerShell:

```powershell
googet addrepo google-cloud-sap-agent https://packages.cloud.google.com/yuck/repos/google-cloud-sap-agent-windows
googet install google-cloud-sap-agent
```

### Install SAP NetWeaver

See the SAP help portal and the SAP NetWeaver Master Guide (https://help.sap.com/viewer/p/SAP_NETWEAVER_750, https://help.sap.com/doc/18cb1a50b9924bc3b94c2988cc8c51d9/7.5/en-US/mg_nw_75.pdf). Important: SWPM chooses the disk drive with the most free space as an installation suggestion for each component. On Google Cloud do not accept the defaults; assign the disks to their proper roles in the SWPM dialog boxes. After installing: update the SAP kernel to the minimum supported patch level (Linux: SAP note [2446441 - Linux on Google Cloud Platform (IaaS): Adaption of your SAP License](https://me.sap.com/notes/2446441); Windows: SAP note [2456953 - Windows on Google Cloud Platform (IaaS): Adaptation of your SAP License](https://me.sap.com/notes/2456953)) and install your permanent SAP NetWeaver license (SAP Licensing Procedure, https://help.sap.com/viewer/0643d547dfad4ce497bd7da1264fce77/7.5.6/en-US/fbde4502adef496988fe13d459d66b8b.html).

SAP Host Agent: run at least the minimum version required for Google Cloud. Linux: SAP note [2460297 - SAP on Linux on Google Cloud Platform: Enhanced Monitoring](https://me.sap.com/notes/2460297); Windows: SAP note [1409604 - Virtualization on Windows: Enhanced Monitoring](https://me.sap.com/notes/1409604). To update it regularly, see SAP note [1473974 - Using the SAP Host Agent Auto Upgrade Feature](https://me.sap.com/notes/1473974).

### Validate the agent

Linux: connect by SSH and run the following; the output contains `active (running)` when the agent works:

```bash
systemctl status google-cloud-sap-agent
```

Windows: connect by RDP and, as an administrator, run the following in PowerShell; the status shows `Running` when the agent runs:

```powershell
$(Get-Service -Name 'google-cloud-sap-agent' -ErrorAction Ignore).Status
```

If the agent isn't running, restart it (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/operations#agent4sap-restart). To verify metrics reach the SAP Host Agent, enter transaction `ST06` in your SAP system and check **Cloud Provider** `Google Cloud Platform`, **Enhanced Monitoring Access** `TRUE` and **Enhanced Monitoring Details** `ACTIVE`.

## Options / Props

| Item | Linux | Windows |
| --- | --- | --- |
| Packaged with the OS image | RHEL: all "for SAP" images; SLES: SLES 15 SP4 for SAP and later | The Windows guide repeats the RHEL / SLES statement |
| Package manager | `yum` (RHEL), `zypper` (SLES 15, SLES 12) | `googet` |
| Service check | `systemctl status google-cloud-sap-agent` | `Get-Service -Name 'google-cloud-sap-agent'` |
| SAP Host Agent note | 2460297 | 1409604 |
| SAP license / kernel note | 2446441 | 2456953 |

## Notes

- Corrected from the official docs: the source lists the permission `workloadmanager.insights.writer`; the published Google Cloud IAM page for Workload Manager lists `workloadmanager.insights.write` (and `roles/workloadmanager.insightWriter`). The list above uses `workloadmanager.insights.write`.
- Corrected from the official docs: the source lists only Compute Viewer, Monitoring Viewer and Workload Manager Insights Writer, but then requires the permission `monitoring.timeSeries.create` "to write them to Cloud Monitoring"; none of those three roles grants it. The Monitoring Metric Writer role (`roles/monitoring.metricWriter`) is added, as the Agent for SAP planning and monitoring pages of this skill list it (`agent-planning-access.md`, `configure-agent-health-metrics.md`: "Write the collected metrics to Cloud Monitoring: `roles/monitoring.metricWriter`; permission `monitoring.timeSeries.create`"). Monitoring roles belong to `gcp-observability`.
- The source's "(Recommended) To install version 3.16 (latest) of the agent" and "To install a specific version of the agent" tabs show the same commands with `VERSION_NUMBER`; they are shown once. The source gives no unversioned "latest" install command.
- Agent versions: "[September 02, 2025] Support for version 2 of Google Cloud's Agent for SAP ended on July 31, 2025." and "[September 13, 2024] Version 1 of Google Cloud's Agent for SAP has reached the end of support." (https://docs.cloud.google.com/sap/docs/release-notes, retrieved 2026-11-30).
- `Get-Service`, the `googet` repository URL (`/yuck/repos/`) and the `yum` / `zypper` repository URLs are kept exactly as the source writes them.
- Troubleshooting: for 3-tier communication problems create a firewall rule that allows traffic between VMs on your subnetwork; for SSH problems open port `22` on the network (see SSH from the browser known issues, https://docs.cloud.google.com/compute/docs/ssh-in-browser#known_issues); for the agent see the troubleshooting guide (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/troubleshooting).
- Evaluate your SAP NetWeaver workload with Workload Manager: it scans SAP NetWeaver workloads against best practices from SAP, Google Cloud and OS vendors (https://docs.cloud.google.com/workload-manager/docs/reference/best-practices, https://docs.cloud.google.com/workload-manager/docs/create-evaluation). Workload Manager and its IAM roles are covered by the `gcp-devops` skill; `roles/compute.viewer` by `gcp-compute`; `roles/monitoring.viewer` by `gcp-observability`.
- Windows version of the agent install differs: it connects through RDP and installs with `googet`; the Windows guide has no `systemctl` step.
- Source: https://docs.cloud.google.com/sap/docs/netweaver-deployment-linux-manual (Linux, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/netweaver-deployment-windows-manual (Windows, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [netweaver-deployment-manual-database.md](./netweaver-deployment-manual-database.md)
- [netweaver-deployment-linux-tf.md](./netweaver-deployment-linux-tf.md)
