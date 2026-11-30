---
source: https://docs.cloud.google.com/migration-center/docs/import-data-tables
---

# Manual import: data tables and file uploads

Migration Center lets you upload tables that you fill in manually from provided CSV templates, which is useful when your infrastructure has a limited number of assets. This page also covers how to choose a manual import method, the REST import-job sequence (API `v1alpha1`), reviewing an upload, and deleting a file import job.

## Signature / Usage

### Upload the tables with the API

The source uses the `v1alpha1` endpoint, kept as written. The `migrationcenter` `v1` Discovery document (bundled with google-api-python-client v2.202.0) has the same `importJobs` methods (`create`, `get`, `validate`, `run`) and `importDataFiles` methods (`create`, `get`, `list`) under `https://migrationcenter.googleapis.com/v1/`; `v1alpha1` is a pre-GA version.

Create an import job:

```text
POST https://migrationcenter.googleapis.com/v1alpha1/projects/PROJECT_ID/locations/REGION/importJobs?importJobId=IMPORT_JOB_ID

{
  "asset_source": "projects/PROJECT_ID/locations/REGION/sources/SOURCE_ID"
}
```

Optional: confirm that the import job was created:

```text
GET https://migrationcenter.googleapis.com/v1alpha1/projects/PROJECT_ID/locations/REGION/importJobs/IMPORT_JOB_ID
```

Create an import data file attached to the import job (`IMPORT_JOB_FORMAT` is `IMPORT_JOB_FORMAT_MANUAL_CSV` for these templates):

```text
POST https://migrationcenter.googleapis.com/v1alpha1/projects/PROJECT_ID/locations/REGION/importJobs/IMPORT_JOB_ID/importDataFiles?import_data_file_id=DATA_FILE_ID

{
  "format": "IMPORT_JOB_FORMAT"
}
```

Get the data file, then copy the URL from the `signedUrl` field of the response:

```text
GET https://migrationcenter.googleapis.com/v1alpha1/projects/PROJECT_ID/locations/REGION/importJobs/IMPORT_JOB_ID/importDataFiles/DATA_FILE_ID
```

Upload a file to the copied URL:

Adapted (not in the official docs): `curl -X` is added in front of the source's `PUT ...` line so it runs as a shell command.

```bash
curl -X PUT -H 'Content-Type: application/octet-stream' --upload-file UPLOAD_FILE_PATH 'COPIED_URL'
```

Optional: repeat the data file steps for more files under the same import job, and list all data files of the job:

```text
GET https://migrationcenter.googleapis.com/v1alpha1/projects/PROJECT_ID/locations/REGION/importJobs/IMPORT_JOB_ID/importDataFiles
```

Validate the import job:

```text
POST https://migrationcenter.googleapis.com/v1alpha1/projects/PROJECT_ID/locations/REGION/importJobs/IMPORT_JOB_ID:validate
```

Get the import job and view the validation report. If the state is `READY`, continue; otherwise fix the job or specific files, which might require deleting files or uploading new ones. Then run the import job:

```text
POST https://migrationcenter.googleapis.com/v1alpha1/projects/PROJECT_ID/locations/REGION/importJobs/IMPORT_JOB_ID:run
```

Get the import job and view the execution report. If the state is `COMPLETED`, the job was executed successfully; if it failed in a terminal state, the execution report includes the errors, and you create a new import job with the required changes.

```text
GET https://migrationcenter.googleapis.com/v1alpha1/projects/PROJECT_ID/locations/REGION/importJobs/IMPORT_JOB_ID
```

## Options / Props

### Choose an import method

| Import data from | Recommended method | Description |
|------------------|--------------------|-------------|
| Servers and VMs | Manual table upload | Upload data that can't be collected by the discovery client or `mcdc` CLI, using the data templates below. |
| VMware vCenter | RVTools file upload | Use RVTools version 4.3.1 or later to export VM data to an XLSX or CSV file, then import it (see import-data-rvtools.md). |
| Databases | Database discovery scripts | Import data from Microsoft SQL Server, MySQL, or PostgreSQL databases (see discover-and-import-databases.md). |

### Available data templates

| File name | Data type | Description |
|-----------|-----------|-------------|
| `vmInfo.csv` | Machine information | Information about individual assets, including CPU, memory, and other configuration parameters. Required every time you create a new import. |
| `perfInfo.csv` | Performance data | Optional: performance data for your assets in a time-series format. |
| `diskInfo.csv` | Disk data | Optional: information about disks and their utilization. |
| `tagInfo.csv` | System tags | Optional: key-value attributes for your Amazon Web Services (AWS) assets, formatted as `"tag:KEY" : "VALUE"`, for example `"tag:Name" : "AWS-example"`. |

The templates are downloaded from `https://storage.googleapis.com/mc-release/mc-templates/<file name>` (for example `vmInfo.csv`).

### `vmInfo` file

| Column | Expected type | Description |
|--------|---------------|-------------|
| MachineId | string | The virtual machine unique identifier. |
| MachineName | string | The virtual machine display name. |
| PrimaryIPAddress | string | The IP address of the machine. |
| PrimaryMACAddress | string | The MAC address of the machine. This is used only to identify the machine. |
| PublicIPAddress | string | The public IP address of the machine. |
| IpAddressListSemiColonDelimited | List of messages | The list of allocated or assigned network addresses. |
| TotalDiskAllocatedGiB | int64 | The total capacity of the disk. |
| TotalDiskUsedGiB | int64 | The total amount of used space in the disk. |
| MachineTypeLabel | string | The AWS or Azure machine type label. |
| AllocatedProcessorCoreCount | int64 | Number of CPU cores in the virtual machine. |
| MemoryGiB | int32 | The amount of memory of the virtual machine. |
| HostingLocation | string | The location of the machine in AWS or Azure format. |
| OsType | string | The OS of the machine. |
| OsName | string | The OS of the machine. |
| OsVersion | string | The version of the OS of the machine. |
| MachineStatus | string | The power state of the machine. |
| ProvisioningState | string | The provisioning state, for Azure VMs only. |
| CreateDate | Timestamp | The creation timestamp of the machine. |
| IsPhysical | string | If the machine is a physical or virtual machine. |
| Source | message | The details of the source for AWS or Azure machines. |

### `diskInfo` file

| Column | Expected type | Description |
|--------|---------------|-------------|
| MachineId | string | The virtual machine unique identifier. |
| DiskLabel | string | The disk label. |
| SizeInGib | int64 | The total capacity of the disk. |
| UsedInGib | int64 | The total amount of used space in the disk. |
| StorageTypeLabel | string | The disk label type (for example BIOS or GPT). |

### `perfInfo` file

| Column | Expected type | Description |
|--------|---------------|-------------|
| MachineId | string | The virtual machine unique identifier. |
| TimeStamp | — | The timestamp when the sample was collected. |
| CpuUtilizationPercentage | float | The percentage of total CPU capacity used. It must be in the interval 0-100. |
| MemoryUtilizationPercentage | float | The percentage of system memory used. It must be in the interval 0-100. |
| UtilizedMemoryBytes | float | The total memory used in bytes. |
| DiskReadOperationsPerSec | float | The average IOPS sampled over a short window. |
| DiskWriteOperationsPerSec | float | The average IOPS sampled over a short window. |
| NetworkBytesPerSecSent | float | The average network egress in B/s, sampled over a short window. |
| NetworkBytesPerSecReceived | float | The average network ingress in B/s, sampled over a short window. |

### `tagInfo` file

| Column | Expected type | Description |
|--------|---------------|-------------|
| Key | string | The attribute key. |
| Value | string | The attribute value. |

### Upload statuses

| Status | Meaning |
|--------|---------|
| Completed | The import of your file was successful. |
| Ready | Your file passed validation, and is ready to be imported. |
| Pending | Your file is waiting for another file to finish processing. |
| Running | Your file is processing. |
| Validating | Your file is in the validation stage. |
| Failed validation | Your file contains some errors. Fix the errors and then try to upload your file again. |
| Failed | Your file couldn't be imported. |

## Notes

- Limits: the maximum size for a file upload is 100 Mb (the source writes "100 Mb" here and "100 MB" on the groups page). Regardless of the import method, you can create a maximum of 100,000 assets per project (see Migration Center quotas and limits: https://docs.cloud.google.com/migration-center/docs/quotas).
- Console flow: **Data import** > **Add data** > **Upload files**, enter a file upload name, choose **Manually populated CSV templates** as the file format, select the files, **Upload files**, then **Import data** and **Confirm** if validation succeeds. The API steps above are the alternative.
- Adapted from the official docs: the source writes the upload as `PUT -H 'Content-Type: application/octet-stream' --upload-file UPLOAD_FILE_PATH 'COPIED_URL'`, which is not a complete shell command; the example adds `curl -X` in front. Keep the signed URL in single quotes, as the source does. The create-data-file URL in the source uses the query parameter `import_data_file_id`, while the Discovery document for `migrationcenter` v1alpha1 names it `importDataFileId`; both are kept as the source writes them.
- Review an upload: Migration Center validates the files, then creates new assets or updates existing ones. In the console, **Data import** > **File uploads** tab > click the import job to see the **Status** of each file; click a file that shows a warning or error to see the complete list of errors, the assets and data fields that cause them, and a description. Errors might prevent Migration Center from creating or updating assets; to fix, edit your files and create a new file import job. Error messages: https://docs.cloud.google.com/migration-center/docs/troubleshooting/file-import-errors
- Delete a file import job: in the **File uploads** tab, select the job, click **Delete**, then **Confirm**. Deleting a file import job also reverts all of the changes on the assets done by that file import job. Try it in a disposable project first.
- Template note: the `tagInfo.csv` template is described for AWS assets; the `HostingLocation` and `MachineTypeLabel` columns refer to AWS or Azure formats.
- Source: https://docs.cloud.google.com/migration-center/docs/import-data-tables (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/manual-import-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/manage-file-uploads (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [import-data-rvtools.md](./import-data-rvtools.md)
- [discover-and-import-databases.md](./discover-and-import-databases.md)
- [view-assets.md](./view-assets.md)
