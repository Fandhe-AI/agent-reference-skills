---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/troubleshooting
---

# Troubleshooting Google Cloud's Agent for SAP: installation, permissions, startup

Resolutions for issues with version 3.17 (latest) of Google Cloud's Agent for SAP: log locations, insufficient IAM permissions, access scopes, missing SAP Host Agent, failed installation, connection refused on port 18181, SLES 15 SP4 for SAP not starting, and `/usr/sap` permissions. Backint, disk snapshot, and monitoring-metric issues are in troubleshooting-backint-and-metrics.md.

## Signature / Usage

### Logging

Check the agent's log file. Linux:

```text
/var/log/google-cloud-sap-agent.log
```

Windows:

```text
C:\Program Files\Google\google-cloud-sap-agent\logs\google-cloud-sap-agent.log
```

With the Backint feature enabled also review: the SAP HANA `backup.log`, the SAP HANA `backint.log`, the agent's Backint log `/var/log/google-cloud-sap-agent/backint.log` (when run as `root`) or, from version 3.17, `~/.local/state/google-cloud-sap-agent/backint.log` (when run as a non-root user such as `SIDadm`), and the Google Cloud logs in Cloud Logging (errors related to the service account used by the agent). The agent's Backint log records when Backint was enabled, operational events, Cloud Storage communication errors, and configuration or permission issues.

### Issue: Insufficient IAM permissions

Cause: the agent's service account lacks the IAM permissions for the Cloud Monitoring API, the Workload Manager API, or (with the Backint feature) the Cloud Storage bucket. Check the status and configuration of the agent and review the **IAM Permissions** field for each feature in use:

```bash
sudo /usr/bin/google_cloud_sap_agent status
```

Note the missing roles or permissions (installation and configuration guides: install-config-on-vm, install-manage-on-vm-fleet, install-config-on-bms, configure-process-monitoring, configure-agent-health-metrics, configure-workload-manager-evaluation, configure-sap-hana-monitoring, configure-backint-backup-recovery, perform-disk-snapshot-backup-recovery under https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/). Note the agent's service account (for example `sap-example@example-project-123456.iam.gserviceaccount.com`): for Compute Engine, from the VM instance details page; for Bare Metal Solution, the account you created. In IAM & Admin add the noted roles to it. Authentication details: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/planning#authentication_access.

### Issue: Incorrect access scopes for the service account

Cause: limited access scopes on the host instance. Compute Engine recommends allowing all access scopes to all Cloud APIs and controlling access only with the service account's IAM permissions, so as a best practice set the `cloud-platform` scope, `https://www.googleapis.com/auth/cloud-platform`, and limit the service account's API access with IAM roles.

If you limit access scopes, the host instance must have these:

- `https://www.googleapis.com/auth/source.read_write`
- `https://www.googleapis.com/auth/compute`
- `https://www.googleapis.com/auth/servicecontrol`
- `https://www.googleapis.com/auth/service.management.readonly`
- `https://www.googleapis.com/auth/logging.admin`
- `https://www.googleapis.com/auth/monitoring`
- `https://www.googleapis.com/auth/trace.append`
- `https://www.googleapis.com/auth/devstorage.full_control`

If Process Monitoring or SAP HANA monitoring metrics are enabled, the host also needs write access to publish metric data: `https://www.googleapis.com/auth/monitoring.write`.

To change access scopes, stop the instance, change them, and restart it (https://docs.cloud.google.com/compute/docs/access/create-enable-service-accounts-for-instances#changeserviceaccountandscopes); no IAM role changes are needed. Then validate and review the **Cloud API Full Scopes** field:

```bash
sudo /usr/bin/google_cloud_sap_agent status
```

### Issue: Missing or incorrect SAP Host Agent

Cause: the SAP Host Agent, or its required minimum patch level, is not installed. Install the required version (SAP documentation: https://help.sap.com/saphelp_nw74/helpdata/en/21/98c443122744efae67c0352033691d/frameset.htm). Version requirements are in SAP Note [2460297 - SAP on Linux on Google Cloud Platform: Enhanced Monitoring](https://launchpad.support.sap.com/#/notes/2460297) (Linux) and SAP Note [1409604 - Virtualization on Windows: Enhanced Monitoring](https://launchpad.support.sap.com/#/notes/0001409604) (Windows).

### Issue: Installation of the agent failed

Symptom: the package manager install (`yum`, `zypper`, `googet`) fails, or you see `Package matching google-cloud-sap-agent-VERSION_NUMBER already installed. Checking for update.` Causes: you are downgrading to a non-latest version on an older RHEL for SAP such as 7.9, or the instance was created without an external IP address.

To downgrade on an older RHEL for SAP such as 7.9 (replace `VERSION_NUMBER`, for example `3.1-606637668`), RHEL:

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
sudo yum downgrade google-cloud-sap-agent-VERSION_NUMBER.x86_64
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

If the instance has no external IP address, set up a NAT gateway for outbound internet access (see the deployment guide for your SAP system, for example SAP NetWeaver: https://docs.cloud.google.com/sap/docs/netweaver-deployment-guide-linux and https://docs.cloud.google.com/sap/docs/netweaver-deployment-guide-windows; Bare Metal Solution: https://docs.cloud.google.com/bare-metal/docs/bms-setup#bms-access-internet-vm-nat).

### Issue: Connection refused error

SAP Host Agent logs show the connection refused error because the agent cannot start: it listens on port `18181`, which must be available. If another service uses port `18181`, restart or reconfigure that service to use another port.

### Issue: SLES 15 SP4 for SAP and later, the preinstalled agent is not running

The preinstalled agent does not start on its own because of an OS packaging problem. Check (an `inactive (dead)` output means it is not running):

```bash
systemctl status google-cloud-sap-agent
```

```text
google-cloud-sap-agent.service - Google Cloud Agent for SAP
 Loaded: loaded (/usr/lib/systemd/system/google-cloud-sap-agent.service; disabled; vendor preset: disabled)
 Active: inactive (dead)
```

Resolution:

Adapted (not in the official docs): `sudo systemctl daemon-reload` is added after the unit file edit so that systemd loads the changed unit before the restart.

```bash
sudo sed -i 's~ /usr/sap~ -/usr/sap~g' /usr/lib/systemd/system/google-cloud-sap-agent.service
sudo systemctl daemon-reload
sudo systemctl restart google-cloud-sap-agent
```

Verify, expecting `active (running)` output similar to the following:

```bash
systemctl status google-cloud-sap-agent
```

```text
google-cloud-sap-agent.service - Google Cloud Agent for SAP
  Loaded: loaded (/usr/lib/systemd/system/google-cloud-sap-agent.service; disabled; vendor preset: disabled)
  Active: active (running) since Wed 2023-07-12 03:07:23 UTC; 7s ago
Main PID: 6117 (google_cloud_sa)
   Tasks: 6
  Memory: 8.8M (max: 1.0G limit: 1.0G available: 1015.1M)
  CGroup: /system.slice/google-cloud-sap-agent.service
           └─ 6117 /usr/bin/google_cloud_sap_agent startdaemon
```

### Issue: System discovery fails because of no execute permission for `/usr/sap`

Symptom (warning in the agent logs): `No execute permission for /usr/sap directory, some of the discovery operations will fail. Please ensure that the root user has execute permission for /usr/sap directory.` The root user needs execute permission on `/usr/sap/`:

```bash
chmod +x /usr/sap
```

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/troubleshooting (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- SAP Notes the source lists for troubleshooting and support from SAP (an SAP S-user login is needed): [1642148 - FAQ: SAP HANA Database Backup & Recovery](https://launchpad.support.sap.com/#/notes/1642148), [2031547 - Overview of SAP-certified 3rd party backup tools and associated support process](https://launchpad.support.sap.com/#/notes/2031547), [2705632 - Support Process for Google Cloud Storage](https://launchpad.support.sap.com/#/notes/2705632).
- The limited-scope list opens a lot: `logging.admin` and `devstorage.full_control` are broad scopes, and `source.read_write` grants source repository access; the source's recommended alternative is the single `cloud-platform` scope with access limited by IAM roles on the service account.
- The RHEL repository file sets `gpgcheck=1` and `repo_gpgcheck=0` (repository metadata signatures are not checked). The sed, `chmod +x`, repository, and downgrade commands change a production SAP host as root; try them on a non-production system first.
- Adapted from the official docs: the SLES 15 SP4 resolution edits the unit file and restarts the service without `systemctl daemon-reload`; the reload is added between them.
- Cloud NAT is covered by the gcp-networking skill; access scopes and service accounts by gcp-compute and gcp-foundation.
- The Console steps of the source (VM instance details, IAM & Admin) are summarized in one sentence each.

## Related

- [troubleshooting-backint-and-metrics.md](./troubleshooting-backint-and-metrics.md)
- [operations-agent-lifecycle.md](./operations-agent-lifecycle.md)
- [getting-support-diag-info.md](./getting-support-diag-info.md)
