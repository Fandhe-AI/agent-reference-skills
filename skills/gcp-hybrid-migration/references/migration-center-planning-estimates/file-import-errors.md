---
source: https://docs.cloud.google.com/migration-center/docs/troubleshooting/file-import-errors
---

# Troubleshoot Manual File Import Errors

Reference for the errors you might find with Migration Center manual file import (vmInfo, diskInfo, perfInfo and tagInfo files), the error messages, and how the import behaves for each case.

## Signature / Usage

The source uses the `v1alpha1` endpoint, kept as written. The `migrationcenter` `v1` Discovery document (bundled with google-api-python-client v2.202.0) has the same `importJobs` methods (`create`, `get`, `validate`, `run`) and `importDataFiles` methods (`create`, `get`, `list`) under `https://migrationcenter.googleapis.com/v1/`; `v1alpha1` is a pre-GA version.

Validate an import job through the REST API (`v1alpha1`, as the manual import guide writes it) and then read the import job to see the validation report:

```text
POST https://migrationcenter.googleapis.com/v1alpha1/projects/PROJECT_ID/locations/REGION/importJobs/IMPORT_JOB_ID:validate
```

## Options / Props

### Blocking errors

These errors prevent you from uploading your infrastructure data.

| Error message | Error explanation |
| --- | --- |
| Import job `JOB_NAME` contains no files | You didn't upload any files. |
| Import job `JOB_NAME` has mixed format files. | You uploaded mixed files formats. |
| File `FILE_NAME` with format `FORMAT` size `SIZE` is over the allowed limit: `LIMIT_VALUE` | You uploaded a file that is too large. |
| Missing required file "vmInfo" | You didn't upload the required vmInfo file. |

### vmInfo file

| Column | Error case | Error message | Import behavior |
| --- | --- | --- | --- |
| Any column | Unexpected column | Unable to find column mapping for `COLUMN_NAME` | The cell is ignored. |
| MachineId | Missing column | Missing field(s) which can uniquely identify the Asset | Every row shows the error message, and the row is not parsed. |
| MachineId | Empty UUID | Missing field(s) which can uniquely identify the Asset | The row is not parsed. |
| PrimaryMACAddress | Not in the `AA-BB-CC-DD-EE-FF` or `AA:BB:CC:DD:EE:FF` format (does not match the pattern in the message) | Unexpected MAC address `INPUT_MAC`, want pattern "^([0-9A-Fa-f]{2}[:-]){5}([0-9A-Fa-f]{2})$" | The cell is ignored. |
| TotalDiskAllocatedGiB | Non float | Invalid syntax | The cell is ignored. |
| TotalDiskAllocatedGiB | Negative float | Unexpected negative value `INPUT_VALUE` | The cell is ignored. |
| TotalDiskUsedGiB | Non float | Invalid syntax | The cell is ignored. |
| TotalDiskUsedGiB | Negative float | Unexpected negative value `INPUT_VALUE` | The cell is ignored. |
| TotalDiskUsedGiB | Higher than Allocated | "TotalDiskUsedGiB" is higher than "TotalDiskAllocatedGiB" | The cell is ignored. |
| AllocatedProcessorCoreCount | Non int | Invalid syntax | The cell is ignored. |
| AllocatedProcessorCoreCount | Negative int | Unexpected negative value `INPUT_VALUE` | The cell is ignored. |
| MemoryGiB | Non float | Invalid syntax | The cell is ignored. |
| MemoryGiB | Negative float | Unexpected negative value `INPUT_VALUE` | The cell is ignored. |
| CreateDate | Empty string | Empty timestamp | The cell is ignored. |
| CreateDate | Wrong format | Unexpected timestamp format `INPUT_VALUE`, want "2006-01-02 15:04:05-07:00" | The cell is ignored. |
| IsPhysical | Not in {"","0","false","False","FALSE"} | Physical machines are not supported yet | The row is not parsed. |
| Source | AWS/Azure only (none for manual) |   | The row is not parsed. |

### diskInfo file

| Column | Error case | Error message | Import behavior |
| --- | --- | --- | --- |
| Any column | Unexpected column | unable to find column mapping for `COLUMN_NAME` | The cell is ignored. |
| MachineId | Missing column | Missing field(s) which can uniquely identify the Asset | Every row shows the error message, and the row is not parsed. |
| MachineId | Empty UUID | Missing field(s) which can uniquely identify the Asset | The row is not parsed. |
| SizeInGib | Non float | Invalid syntax | The cell is ignored. |
| SizeInGib | Negative float | Unexpected negative value `INPUT_VALUE` | The cell is ignored. |
| UsedInGib | Non float | Invalid syntax | The cell is ignored. |
| UsedInGib | Negative float | Unexpected negative value `INPUT_VALUE` | The cell is ignored. |
| UsedInGib | Higher than Size | "UsedInGib" is higher than "SizeInGib" | The cell is ignored. |

### perfInfo file

| Column | Error case | Error message | Import behavior |
| --- | --- | --- | --- |
| Any column | Unexpected column | unable to find column mapping for `COLUMN_NAME` | The cell is ignored. |
| MachineId | Missing column | Missing field(s) which can uniquely identify the Asset | Every row shows the error message, and the row is not parsed. |
| MachineId | Empty UUID | Missing field(s) which can uniquely identify the Asset | The row is not parsed. |
| TimeStamp | Empty string | empty timestamp | The row is not parsed. |
| TimeStamp | Wrong format | Unexpected timestamp format `INPUT_VALUE`, want "2006-01-02 15:04:05-07:00" | The row is not parsed. |
| CpuUtilizationPercentage | Non float | Invalid syntax | The cell is ignored. |
| CpuUtilizationPercentage | X < 0 \|\| X > 100 | Invalid percentage `INPUT_VALUE` | The cell is ignored. |
| MemoryUtilizationPercentage | Non float | Invalid syntax | The cell is ignored. |
| MemoryUtilizationPercentage | X < 0 \|\| X > 100 | Invalid percentage `INPUT_VALUE` | The cell is ignored. |
| UtilizedMemoryBytes | Non float | Invalid syntax | The cell is ignored. |
| UtilizedMemoryBytes | Negative float | Unexpected negative value `INPUT_VALUE` | The cell is ignored. |
| DiskReadOperationsPerSec | Non float | Invalid syntax | The cell is ignored. |
| DiskReadOperationsPerSec | Negative float | Unexpected negative value `INPUT_VALUE` | The cell is ignored. |
| DiskWriteOperationsPerSec | Non float | Invalid syntax | The cell is ignored. |
| DiskWriteOperationsPerSec | Negative float | Unexpected negative value `INPUT_VALUE` | The cell is ignored. |
| NetworkBytesPerSecSent | Non float | Invalid syntax | The cell is ignored. |
| NetworkBytesPerSecSent | Negative float | Unexpected negative value `INPUT_VALUE` | The cell is ignored. |
| NetworkBytesPerSecReceived | Non float | Invalid syntax | The cell is ignored. |
| NetworkBytesPerSecReceived | Negative float | Unexpected negative value `INPUT_VALUE` | The cell is ignored. |

### tagInfo file

| Column | Error case | Error message | Import behavior |
| --- | --- | --- | --- |
| Any column | Unexpected column | Unable to find column mapping for `COLUMN_NAME` | The cell is ignored. |
| MachineId | Missing column | Missing field(s) which can uniquely identify the Asset | Every row shows the error message, and the row is not parsed. |
| MachineId | Empty UUID | Missing field(s) which can uniquely identify the Asset | The row is not parsed. |
| Key | Invalid according to GCP guidelines | Key `INPUT_VALUE` was converted to `OUTPUT_VALUE` according to GCP guidelines | The converted name is used for the key. |
| Key | Already exists | Key `INPUT_VALUE` already exists | The label is not parsed. |
| Value | Invalid according to GCP guidelines | Value `INPUT_VALUE` was converted to `OUTPUT_VALUE` according to GCP guidelines | The converted name is used for the value. |

## Notes

- Snippet taken from https://docs.cloud.google.com/migration-center/docs/import-data-tables (validate step of the REST import job flow, `v1alpha1`). In that guide, after validation you read the import job (`GET` on the same `importJobs/IMPORT_JOB_ID`): state `READY` lets you continue; otherwise fix the job or files (this might require deleting or uploading files). The REST API is also described by the `migrationcenter` `v1alpha1` Discovery document.
- Corrected from the official docs: the source's error cases read "Not higher than Allocated" (TotalDiskUsedGiB) and "Not higher than Size" (UsedInGib), while their error messages are `"TotalDiskUsedGiB" is higher than "TotalDiskAllocatedGiB"` and `"UsedInGib" is higher than "SizeInGib"`, and the template columns are the total capacity and the used space of the disk (https://docs.cloud.google.com/migration-center/docs/import-data-tables). The error case is the used value being higher than the capacity, as the messages say.
- Corrected from the official docs: the source's PrimaryMACAddress error case reads "None, `AA-BB-CC-DD-EE-FF` or `AA:BB:CC:DD:EE:FF` formats", which lists the formats that the message's pattern `^([0-9A-Fa-f]{2}[:-]){5}([0-9A-Fa-f]{2})$` accepts. The error case is a value that does not match that pattern. Not confirmed: whether an empty value (the source's "None") raises this error; the pattern does not match an empty string.
- Source: https://docs.cloud.google.com/migration-center/docs/troubleshooting/file-import-errors (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [target-assets-requirements.md](./target-assets-requirements.md)
- [troubleshoot-discovery-client.md](./troubleshoot-discovery-client.md)
