---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/configure-backint-backup-recovery
---

# Configure Backint based backup and recovery for SAP HANA

How to configure Backint in version 3.16 (latest) of Google Cloud's Agent for SAP: create the bucket, set IAM, enable the feature, configure SAP HANA `global.ini` and validate. Hosts can be Compute Engine instances, Bare Metal Solution servers or on-premises systems.

## Signature / Usage

Order (as in the source): create the bucket, then set the IAM roles ("IAM permissions" under Options / Props below) and enable access to the Cloud APIs and metadata servers ("Network access" below; a Compute Engine instance without internet access needs Private Google Access), and only then enable the Backint feature, configure it, configure `global.ini` and validate.

### Create a Cloud Storage bucket

Skip this if you already have a bucket. Replace `STORAGE_CLASS`, `LOCATION` (`ASIA`, `EU` or `US`) and `BUCKET_NAME`:

```bash
gcloud storage buckets create gs://BUCKET_NAME --default-storage-class STORAGE_CLASS --location LOCATION
```

### Enable the Backint feature

Connect to the SAP HANA host with SSH and switch to the SAP HANA system administrator (replace `SID_LC` with the SID, lowercase letters; this also sets `$SAPSYSTEMNAME`):

```bash
sudo su - SID_LCadm
```

```bash
/usr/bin/google_cloud_sap_agent installbackint
```

To install the Backint files for a host with a different SID, include the `sid` flag (lowercase SID):

```bash
/usr/bin/google_cloud_sap_agent installbackint -sid=DIFFERENT_SID_LC
```

The files are installed in `/usr/sap/SID/SYS/global/hdb/opt/backint/backint-gcs/`. The command also detects the Cloud Storage Backint Agent for SAP HANA on the host, disables it and copies its files to a recoverable directory.

### Configure the feature

Compute Engine instance or Bare Metal Solution server (recommended over editing the file):

```bash
/usr/bin/google_cloud_sap_agent configurebackint \
 -f="PATH_TO_PARAMETERS_FILE" \
 -bucket="BUCKET_NAME"
```

On-premises SAP HANA:

```bash
/usr/bin/google_cloud_sap_agent configurebackint \
 -f="PATH_TO_PARAMETERS_FILE" \
 -bucket="BUCKET_NAME" \
 -service_account_key="PATH_TO_KEY" \
 -log_to_cloud=false \
 -send_metrics_to_monitoring=false
```

`PATH_TO_PARAMETERS_FILE` is your `PARAMETERS.json`, `BUCKET_NAME` is the backup bucket and `PATH_TO_KEY` is the fully qualified path of the JSON service account key.

Alternatively edit `/usr/sap/SID/SYS/global/hdb/opt/backint/backint-gcs/parameters.json`; the default content is:

```json
{
 "bucket": "",
 "log_to_cloud": true
}
```

Set `bucket` and, if you created a service account for the agent, `service_account_key` (absolute path). For on-premises SAP HANA also set `"log_to_cloud": false` and `"send_metrics_to_monitoring": false`.

### Configure SAP HANA `global.ini`

Edit `global.ini` with SAP HANA Studio or SAP HANA Cockpit. If you rename the `parameters.json` file, create a separate configuration file for the data volume, log volume and backup catalog (each needs a unique name), or move the files to a different directory (for example a shared directory in a scale-out deployment), set the filename and its full path in the matching `*_parameter_file` parameters of `global.ini`. Example for the `[backup]` section:

```text
[backup]
log_backup_using_backint = true
catalog_backup_using_backint = true
parallel_data_backup_backint_channels = 16
catalog_backup_parameter_file = /usr/sap/SID/SYS/global/hdb/opt/backint/backint-gcs/parameters-catalog.json
data_backup_parameter_file = /usr/sap/SID/SYS/global/hdb/opt/backint/backint-gcs/parameters-data.json
log_backup_parameter_file = /usr/sap/SID/SYS/global/hdb/opt/backint/backint-gcs/parameters-log.json
```

### Validate the setup

The `status` command is supported from version 3.7 of the agent:

```bash
sudo /usr/bin/google_cloud_sap_agent status -b="BACKINT_PARAM_FILE_PATH" -f="backint"
```

A correct setup prints output that includes the following (your values differ):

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
Backint: Enabled
    Status: Fully Functional
    IAM Permissions: All granted
    Configuration:
        bucket:           my-bucket                                                           (configuration file)
        log_to_cloud:     true                                                                (default)
        parallel_streams: 16                                                                  (configuration file)
        param_file:       /usr/sap/NS1/SYS/global/hdb/opt/backint/backint-gcs/parameters.json (configuration file)
        threads:          32                                                                  (configuration file)
...
```

Validate backup and recovery with the built-in self diagnostics tool (needs at least 18 GB of free disk space):

```bash
sudo /usr/bin/google_cloud_sap_agent backint -u=IDENTIFIER -p=PATH_TO_PARAMETERS_FILE -f=diagnose
```

`IDENTIFIER` names the temporary folder created in the bucket during the diagnostics; `PATH_TO_PARAMETERS_FILE` is your `PARAMETERS.json`.

Example completed `PARAMETERS.json`:

```json
{
  "bucket": "example-bucket-backup",
  "recovery_bucket": "example-bucket-recovery",
  "parallel_streams": 8,
  "service_account_key": "path/to/key/file.json",
  "rate_limit_mb": 100,
  "log_to_cloud": true,
  "log_level": "DEBUG"
}
```

## Options / Props

### `global.ini` parameters

| Section | Parameter | Value |
|---------|-----------|-------|
| `backup` | `data_backup_parameter_file` | `/usr/sap/SID/SYS/global/hdb/opt/backint/backint-gcs/PARAMETERS_DATA.json` |
| `backup` | `parallel_data_backup_backint_channels` | Number of channels for multistreaming; consider the bucket type, required performance and disk throughput. |
| `backup` | `log_backup_using_backint` | `true` if you use a separate configuration file for the log backups. |
| `backup` | `log_backup_parameter_file` | `/usr/sap/SID/SYS/global/hdb/opt/backint/backint-gcs/PARAMETERS_LOG.json` (replace `PARAMETERS_LOG` with your file name). |
| `backup` | `catalog_backup_using_backint` | `true` if you use a separate configuration file for the backup catalog. |
| `backup` | `catalog_backup_parameter_file` | `/usr/sap/SID/SYS/global/hdb/opt/backint/backint-gcs/PARAMETERS_CATALOG.json` (replace `PARAMETERS_CATALOG` with your file name). |
| `persistence` | `basepath_logbackup` | File system directory where SAP HANA stores log backups when it cannot reach the bucket; needs enough space. |
| `persistence` | `basepath_catalogbackup` | File system directory for backup catalog backups when the bucket is unreachable; needs enough space. |

### IAM permissions

The service account of the Compute Engine instance or Bare Metal Solution server needs Storage Object Admin (`storage.objectAdmin`). For granular access, give a custom role these project-level permissions: `storage.objects.list`, `storage.objects.create`. Set bucket IAM policies with `storage.objects.get`, `storage.objects.update`, `storage.objects.delete`. For multipart uploads add `storage.multipartUploads.create` and `storage.multipartUploads.abort`.

### Network access

| Purpose | Host |
|---------|------|
| Cloud Storage | `storage.googleapis.com` |
| Metadata server | `oauth2.googleapis.com` (authentication), `169.254.169.254`, `metadata.google.internal` |

A Compute Engine instance without internet access needs Private Google Access.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/configure-backint-backup-recovery (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Prerequisites: version 3.16 (latest) of the agent installed; for Bare Metal Solution and on-premises SAP HANA a service account and key as described in the agent installation guide for Bare Metal Solution; SAP HANA installed. To enable the feature for an agent on a host that is neither a Compute Engine instance nor a Bare Metal Solution server, create an incident with SAP support in component `BC-OP-LNX-GOOGLE` so SAP and Google Cloud can evaluate your configuration.
- Source inconsistency: the `global.ini` parameter table of the source writes the data file as `PARAMETERS_DATA.json` (and the log / catalog files as `PARAMETERS_LOG.json` / `PARAMETERS_CATALOG.json`, placeholders for your file names), while its `[backup]` example uses `parameters-data.json`, `parameters-log.json` and `parameters-catalog.json`. Use the file names you actually created.
- The source also shows Console steps for creating the bucket and for granting the IAM role; they are omitted here.
- Bucket encryption options in the Console apply to objects at rest; the Backint encryption options (see the planning page) are independent of them.
- The defaults of the Backint parameters are optimized for most systems; test new values for performance in a non-production environment before editing any default (source caution).
- If the SAP HANA database uses the database isolation feature, extra configuration is needed (see the planning page). In scale-out deployments install the agent and enable Backint on each node.
- The first time a backup runs after the Backint agent was installed, the agent creates JSON versions of the text configuration files (see the agent operations guide, https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/operations#upgrade_from_backint).
- `recovery_bucket` and `recovery_folder_prefix` are incompatible with the `CHECK ACCESS USING BACKINT` argument during SAP HANA restore operations.
- Commands run as root, as `SIDadm`, and change production SAP HANA backup settings; try them in a non-production system first. The `status` and `diagnose` commands use `sudo`.
- Lifecycle: the Cloud Storage Backint agent for SAP HANA is deprecated (see the planning page).
- Cloud Storage buckets and `gcloud storage` belong to the gcp-storage skill; `roles/storage.objectAdmin` and the Cloud KMS key belong to the gcp-storage and gcp-security skills.

## Related

- [backint-parameters.md](./backint-parameters.md)
- [backint-planning.md](./backint-planning.md)
- [backint-planning-operations.md](./backint-planning-operations.md)
