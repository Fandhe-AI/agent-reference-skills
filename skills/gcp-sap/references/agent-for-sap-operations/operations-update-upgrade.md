---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/operations
---

# Updating, upgrading from other agents, and uninstalling the agent

How to upgrade to version 3.16 (latest) of Google Cloud's Agent for SAP from the legacy Backint agent and the monitoring agents for SAP HANA and SAP NetWeaver, how to check for and install updates, and how to uninstall the agent. For installation guides see category agent-for-sap-install (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-config).

## Signature / Usage

### Upgrade from the legacy Backint agent

1. Make sure no data backups are in progress or scheduled for the period overlapping the upgrade.
2. Disable automatic log backups by setting the SAP HANA parameter `enable_auto_log_backup` to `no` (SAP document: Enable and Disable Automatic Log Backup, https://help.sap.com/docs/SAP_HANA_PLATFORM/6b94445c94ae495c83a19646e7c3fd56/241c0f0020b2492fb93a69a40b1b1b9a.html).
3. Install the agent (installation guide for your scenario), then enable its Backint feature (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/configure-backint-backup-recovery); enabling it automatically detects the legacy Backint agent and disables it.
4. Create a JSON version of each existing Backint configuration text file. Replace `PATH_TO_PARAMETERS_FILE` with the path to your `PARAMETERS.txt` file; the JSON file is created in the same location if the agent has permission. The agent can interpret the text file's Backint parameters, but the source recommends using the JSON files for any configuration update:

```bash
/usr/bin/google_cloud_sap_agent configurebackint -f=PATH_TO_PARAMETERS_FILE
```

5. Enable automatic log backups again by setting `enable_auto_log_backup` to `yes`, then validate backup and recovery (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/configure-backint-backup-recovery#validate_backup_and_recovery).

During the upgrade, all installation files in the legacy agent's `backint-gcs` directory are copied to `backint-gcs-old-TIMESTAMP/` (needed to revert to the legacy agent), and `backint-gcs` is cleaned up to hold only the files needed by the agent: its configuration file, `parameters.json`, and Backint configuration files such as `PARAMETERS.txt`.

### Upgrade from the monitoring agent for SAP HANA

Installing the agent automatically detects, disables, and removes versions of the monitoring agent for SAP HANA and migrates its configuration. For reference, the old configuration is copied to:

```text
/etc/google-cloud-sap-agent/backup-of-hanamonitoring-configuration.yaml
```

If the old agent used SSL certificates, all configuration except SSL is migrated. Then, per SAP HANA instance that uses TLS/SSL: open `/etc/google-cloud-sap-agent/configuration.json`, set `enabled` to `true` in `hana_monitoring_configuration`, and in `hana_monitoring_configuration.hana_instances` set `enable_ssl` to `true`, `host_name_in_certificate` to the hostname in the TLS/SSL certificate, and `tls_root_ca_file` to the certificate path. Save, restart the agent, verify that SAP HANA monitoring metrics are collected, and uninstall the monitoring agent for SAP HANA. If connection issues occur, view the agent's logs in Logging (operations-agent-lifecycle.md) and use troubleshooting.md.

```bash
sudo systemctl restart google-cloud-sap-agent
```

### Upgrade from the monitoring agent for SAP NetWeaver

Installing the agent automatically detects versions of the monitoring agent for SAP NetWeaver and migrates their configuration.

### Check for updates

RHEL:

```bash
sudo yum check-update google-cloud-sap-agent
```

SLES:

```bash
sudo zypper list-updates -r google-cloud-sap-agent
```

Windows (as an administrator from PowerShell):

```powershell
googet latest google-cloud-sap-agent
```

### Install an update

(Recommended) update to version 3.16 (latest). RHEL:

Adapted (not in the official docs): the source adds `--nogpgcheck`, which turns off package signature verification for a package installed as root; it is removed so the package manager verifies the signature.

```bash
sudo yum update google-cloud-sap-agent
```

SLES:

Adapted (not in the official docs): the source adds `--no-gpg-checks`, which turns off package signature verification for a package installed as root; it is removed so the package manager verifies the signature.

```bash
sudo zypper update google-cloud-sap-agent
```

Windows:

```powershell
googet install google-cloud-sap-agent
```

To update to a specific version (replace `VERSION_NUMBER`, for example `3.1-606637668`; see "List all available versions" in operations-agent-lifecycle.md). RHEL, then SLES:

```bash
sudo yum install google-cloud-sap-agent-VERSION_NUMBER.x86_64
```

```bash
sudo zypper install google-cloud-sap-agent-VERSION_NUMBER.x86_64
```

### Uninstall the agent

RHEL:

```bash
sudo yum remove google-cloud-sap-agent
```

SLES:

```bash
sudo zypper remove google-cloud-sap-agent
```

Windows (as an administrator from PowerShell):

```powershell
Remove-Service -Name 'google-cloud-sap-agent'
```

## Options / Props

### Mapping of Backint configuration parameters

| Parameter name in legacy Backint agent | Parameter name in Google Cloud's Agent for SAP |
| --- | --- |
| `BUCKET` | `bucket` |
| `DISABLE_COMPRESSION` | `compress` |
| `ENCRYPTION_KEY` | `encryption_key` |
| `KMS_KEY_NAME` | `kms_key` |
| `MAX_GCS_RETRY` | `retries` |
| `PARALLEL_FACTOR` | `parallel_streams` |
| `PARALLEL_PART_SIZE` | This is not available in Google Cloud's Agent for SAP. |
| `RATE_LIMIT_MB` | `rate_limit_mb` |
| `SERVICE_ACCOUNT` | `service_account_key` |
| `THREADS` | `thread` |
| `READ_IDLE_TIMEOUT` | `file_read_timeout_ms` |
| `CHUNK_SIZE_MB` | `buffer_size_mb` |
| `HTTP_READ_TIMEOUT` | This is not available in Google Cloud's Agent for SAP. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/operations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Deprecated (https://docs.cloud.google.com/sap/docs/release-notes, retrieved 2026-11-30): "[January 11, 2024] The Cloud Storage Backint agent for SAP HANA is deprecated, and is replaced by the *Backint* feature of version 3.0 of Google Cloud's Agent for SAP."
- Deprecated (same release notes): "[June 05, 2023] Google Cloud's monitoring agent for SAP HANA is deprecated, and is replaced by the *SAP HANA monitoring metrics collection* feature of version 2.0 of Google Cloud's Agent for SAP." and "[February 14, 2023] Google Cloud's monitoring agent for SAP NetWeaver is deprecated, and is replaced by Google Cloud's Agent for SAP."
- Agent end of support (same release notes): "[September 02, 2025] Support for version 2 of Google Cloud's Agent for SAP ended on July 31, 2025." and "[September 13, 2024] Version 1 of Google Cloud's Agent for SAP has reached the end of support."
- Source inconsistency: the legacy-parameter mapping table above maps `THREADS` to `thread` (as in the source), while the Backint parameter reference in category agent-for-sap-backup (backint-parameters.md) lists the agent parameter as `threads`; the source does not reconcile the two. Check the parameter name against that reference before editing your configuration file.
- Adapted from the official docs: the source's update commands are `sudo yum --nogpgcheck update google-cloud-sap-agent` and `sudo zypper --no-gpg-checks update google-cloud-sap-agent`; the flags turn off package signature verification and are removed here. If the update fails on a signature or key error, fix the repository signing key setup instead of turning the check off.
- These commands change or remove software on a production SAP host (disabling the legacy Backint agent, disabling automatic log backups, uninstalling the agent); test them first in a non-production system.
- The Backint feature is documented in category agent-for-sap-backup (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/backint-backup-recovery).

## Related

- [operations-agent-lifecycle.md](./operations-agent-lifecycle.md)
- [troubleshooting.md](./troubleshooting.md)
- [config-commands.md](./config-commands.md)
