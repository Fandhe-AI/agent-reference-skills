---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-config-on-vm
---

# Install and validate Google Cloud's Agent for SAP (Compute Engine instance and Bare Metal Solution server)

Install version 3.16 (latest) of Google Cloud's Agent for SAP on a Compute Engine instance (including X4 or C3 series) or on a Bare Metal Solution server, and validate it. The agent is required for SAP support of SAP systems on Google Cloud (SAP NetWeaver, SAP HANA, SAP ASE, SAP MaxDB and others). On a Compute Engine instance it combines monitoring data from Cloud Monitoring and the Compute Engine APIs and provides it to the SAP Host Agent; on a Bare Metal Solution server it gathers data from Cloud Monitoring and the server. For a Compute Engine X4 instance use the Compute Engine instance guide, not the Bare Metal Solution one.

## Signature / Usage

Prerequisites (do first, as in the source): set the IAM roles on the instance's service account ("IAM roles for the service account" under Options / Props below), check the Cloud API access scopes ("Minimum Cloud API access scopes" below) and, for an instance without an external IP address, enable Private Google Access on its subnet (see Notes). Then install the agent.

### Install on Linux (Compute Engine instance or Bare Metal Solution server)

On Linux the agent is installed with `yum` (RHEL) or `zypper` (SLES); the command downloads the latest version, creates the `systemd` service `google-cloud-sap-agent`, then enables and starts it. Replace `VERSION_NUMBER` with the version you want, such as `3.1-606637668` (list versions in the agent operations guide). The "Recommended" install of the latest version and the "specific version" install use the same blocks in the source.

#### RHEL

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

#### SLES 15

```bash
sudo zypper addrepo --refresh https://packages.cloud.google.com/yum/repos/google-cloud-sap-agent-sles15-x86_64 google-cloud-sap-agent
sudo zypper install google-cloud-sap-agent-VERSION_NUMBER.x86_64
```

#### SLES 12

```bash
sudo zypper addrepo --refresh https://packages.cloud.google.com/yum/repos/google-cloud-sap-agent-sles12-x86_64 google-cloud-sap-agent
sudo zypper install google-cloud-sap-agent-VERSION_NUMBER.x86_64
```

### Install on Windows (Compute Engine instance only)

Use RDP, then run from PowerShell as an administrator. `googet` creates a Windows service named `google-cloud-sap-agent` and a scheduled task that runs every minute to restart the service if needed.

```text
googet addrepo google-cloud-sap-agent https://packages.cloud.google.com/yuck/repos/google-cloud-sap-agent-windows
googet install google-cloud-sap-agent
```

### Validate the installation

Linux:

```bash
systemctl status google-cloud-sap-agent
```

The output contains `active (running)`:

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

Windows (PowerShell as administrator); the status shows `Running`:

```text
$(Get-Service -Name 'google-cloud-sap-agent' -ErrorAction Ignore).Status
```

On SLES images (Compute Engine instance guide) update to the latest agent version with:

```bash
sudo zypper remove google-cloud-sap-agent
sudo zypper addrepo -p 98 --refresh https://packages.cloud.google.com/yum/repos/google-cloud-sap-agent-sles15-\$basearch google-cloud-sap-agent
sudo zypper install google-cloud-sap-agent
```

### Verify that SAP Host Agent is receiving metrics

In your SAP system enter transaction `ST06` and check the overview pane fields.

## Options / Props

### IAM roles for the service account (Compute Engine instance)

Grant these roles to the service account (not to your user account) on your project:

| Role | Purpose |
|------|---------|
| Compute Viewer (`roles/compute.viewer`) | Collect metrics from the Compute Engine instances that host your SAP workload. |
| Monitoring Viewer (`roles/monitoring.viewer`) | Read the collected metrics from Cloud Monitoring. |
| Workload Manager Insights Writer (`roles/workloadmanager.insightWriter`) | Write the collected metrics to the Workload Manager data warehouse. |

Permissions required to collect metrics: `compute.instances.get`, `compute.instances.list`, `monitoring.metricDescriptors.get`, `monitoring.metricDescriptors.list`, `monitoring.timeSeries.create`, `workloadmanager.insights.write`.

### Minimum Cloud API access scopes (if you limit access)

| Scope | Setting |
|-------|---------|
| Cloud Platform | Enabled |
| Compute Engine | Read Only |
| Stackdriver Monitoring API | Read Only |

### ST06 fields

| Field | Expected value |
|-------|----------------|
| Cloud Provider | `Google Cloud Platform` |
| Enhanced Monitoring Access | `TRUE` |
| Enhanced Monitoring Details | `ACTIVE` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-config-on-vm and https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-config-on-bms (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

| Item | Compute Engine instance | Bare Metal Solution server |
|------|-------------------------|----------------------------|
| Operating systems | Linux and Windows | Linux (RHEL `yum`, SLES `zypper`) |
| Packaged agent | RHEL all "for SAP" images; SLES 15 SP4 for SAP and later | Same |
| Service account | Instance service account with the roles above | Create a service account and key (see the Bare Metal Solution configuration page); minimum role Workload Manager Insights Writer |
| `bare_metal` | `false` (default) | `true` |
| Certified OS list | See the supported operating systems section of the planning guide | https://docs.cloud.google.com/sap/docs/netweaver-on-bms-planning#netweaver-cert-table-oss |

- Corrected from the official docs: this page's source lists the permission `workloadmanager.insights.writer` for metric collection, while the planning page of the agent (and the Workload Manager Insights Writer role in the gcp-devops skill's IAM reference) list `workloadmanager.insights.write`. The permission is copied here as the install source writes it; no primary source in this skill settles which is intended. The list above uses `workloadmanager.insights.write`.
- Windows warning: do not manually stop the Windows service or delete the scheduled task.
- Fleet installation with VM Extension Manager is described on its own page; the CLI route is `yum` / `zypper` / `googet`.
- The SLES image note: the SLES for SAP images are updated once a quarter, so the bundled agent may not be the latest; the commands above update it. The first line removes the packaged agent: run them on a non-production instance first.
- If the agent is not running, restart it (agent operations guide, https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/operations#agent4sap-restart). Downgrading: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/operations#agent4sap-downgrade.
- A compute instance without an external IP address needs Private Google Access on its subnet so the agent can reach Google APIs. Compute Engine recommends allowing all access scopes to all Cloud APIs and controlling access only with the instance service account's IAM permissions.
- Features that need extra configuration (Linux only, not Windows): Process Monitoring metrics, Workload Manager evaluation metrics, SAP HANA monitoring metrics, Backint based backup and recovery, and disk snapshot based backup and recovery (not listed for Bare Metal Solution).
- Lifecycle: "[September 02, 2025] Support for version 2 of Google Cloud's Agent for SAP ended on July 31, 2025." and "[September 13, 2024] Version 1 of Google Cloud's Agent for SAP has reached the end of support." (https://docs.cloud.google.com/sap/docs/release-notes, retrieved 2026-11-30)
- Troubleshooting: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/troubleshooting; support: https://docs.cloud.google.com/sap/docs/getting-support.
- Package repository URLs are copied as the source writes them (`/yum/` repos for SLES, `/yuck/` for Windows). Installing a package repository and package runs as root on a production host; test on a non-production host first. Bare Metal Solution product docs belong to the gcp-compute skill; IAM roles `roles/compute.viewer` to gcp-compute and `roles/monitoring.viewer` to gcp-observability.

## Related

- [install-bms-configuration.md](./install-bms-configuration.md)
- [agent-configuration-parameters.md](./agent-configuration-parameters.md)
- [fleet-install-policies.md](./fleet-install-policies.md)
- [agent-planning-features.md](./agent-planning-features.md)
