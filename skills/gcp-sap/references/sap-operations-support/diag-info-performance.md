---
source: https://docs.cloud.google.com/sap/docs/getting-support-diag-info-performance
---

# Gather diagnostic information about SAP workload performance

Gather performance diagnostic information for SAP workloads with the built-in performance diagnostic tool of Google Cloud's Agent for SAP, version 3.4 or later, and share the output with Cloud Customer Care to accelerate troubleshooting.

## Signature / Usage

Make sure you use version 3.4 or later of Google Cloud's Agent for SAP (check and update: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/operations#agent4sap-update). Invoke the tool with the `performancediagnostics` command:

```bash
sudo /usr/bin/google_cloud_sap_agent performancediagnostics \
    --type="COMMA_SEPARATED_DIAGNOSTIC_TYPES" \
    --test-bucket=STORAGE_BUCKET_NAME \
    --backint-config-file=BACKINT_CONFIG_FILE_PATH \
    --output-file-name=OUTPUT_FILE_NAME \
    --output-file-path=OUTPUT_FILE_PATH
```

Replace the following:

- `COMMA_SEPARATED_DIAGNOSTIC_TYPES`: the diagnostic types that you want to run.
- `STORAGE_BUCKET_NAME`: the name of the Cloud Storage bucket that the tool must use to run the `backup` diagnostics.
- `BACKINT_CONFIG_FILE_PATH`: the path to the required Backint configuration file (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/backint-backup-recovery#backint_configuration_file).
- `OUTPUT_FILE_NAME`: the name of the output ZIP file, which contains the diagnostic information about your SAP workload.
- `OUTPUT_FILE_PATH`: the path to the directory where the tool saves the output ZIP file; it is created if it does not exist.

Operations performed by the tool are logged in `/var/log/google-cloud-sap-agent/performancediagnostics.log` when run as `root`, or (from version 3.17) in `~/.local/state/google-cloud-sap-agent/performancediagnostics.log` when run as a non-root user. Send the generated output to Customer Care.

## Options / Props

### Supported parameters of `performancediagnostics`

| Parameter | Type | Description |
| --- | --- | --- |
| `type` | STRING | Comma-separated list of diagnostic types: `backup` runs the Backint feature's self diagnostic (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/backint-backup-recovery#self_diagnostics) and the `gsutil perfdiag` diagnostics for SAP HANA workloads; `IO` runs input/output diagnostics with the Flexible I/O tester (FIO), which stress-tests the storage systems (disks, network file system) and runs workload simulations; `all` runs all on-demand and default diagnostics. For `IO` or `all`, FIO must be installed: `sudo yum install fio` on RHEL, `sudo zypper install fio` on SLES. |
| `backint-config-file` | String | Path to your Backint configuration file for the `backup` diagnostics, for example `/usr/sap/SID/SYS/global/hdb/opt/backint/backint-gcs/PARAMETERS.json`. For `backup` you must specify at least one of `backint-config-file` or `test-bucket`. With separate configuration files for data, log, or catalog backups, specify the path for the backup type you want. |
| `test-bucket` | String | Cloud Storage bucket the tool uses to test uploads and downloads for the `backup` diagnostics, for example `mybucket`. The bucket must not have a retention policy. If you specify both `backint-config-file` and `test-bucket`, the tool uses the bucket in `test-bucket`. |
| `output-bucket` | String | Optional. Cloud Storage bucket to upload the output to, for example `mytestbucket`. The tool creates a folder named `performancediagnostics` in it. Without this parameter the output goes to the directory determined by `output-file-path`. The agent's service account needs the **Storage Object User** (`roles/storage.objectUser`) role; with the agent's Backint feature the service account already has the underlying permissions. |
| `output-file-name` | String | Optional. Name of the output ZIP file. Default `performance-diagnostics-TIMESTAMP`. |
| `output-file-path` | String | Optional. Directory for the ZIP file, created if it does not exist. From version 3.17 the default is `/var/lib/google-cloud-sap-agent/bundles/` when run as `root` and `~/.local/state/google-cloud-sap-agent/bundles/` when run as a non-root user (in earlier versions, `/tmp/google-cloud-sap-agent/`). |
| `hyper-threading` | String | Optional. Hyperthreading setting for Compute Engine bare metal machine types such as X4. Default `on`; supported values `on` and `off`. |
| `log-level` | String | Optional. Agent logging level while the diagnostics run. Default `info`; supported `debug`, `info`, `warn`, `error`. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/getting-support-diag-info-performance (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- The performance diagnostics are described in https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/planning#workload-performance-diagnostics (category `agent-for-sap-install` of this skill).
- Cloud Storage bucket retention policy and IAM role `roles/storage.objectUser` belong to the `gcp-storage` skill.

## Related

- [getting-support.md](./getting-support.md)
- [diag-info-ha-clusters.md](./diag-info-ha-clusters.md)
