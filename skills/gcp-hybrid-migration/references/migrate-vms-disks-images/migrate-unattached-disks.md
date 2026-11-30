---
source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrate-unattached-disks
---

# Migrating unattached disks from AWS (Migrate to Virtual Machines 5.0, Preview)

Preview feature (Pre-GA Offerings Terms apply; "available as is" and might have limited support). Migrate to Virtual Machines (documentation version 5.0) migrates unattached disks, that is disks not connected to any VM, from an AWS source to Persistent Disk volumes. The gcloud and REST examples use the alpha `v1alpha1` surface.

## Signature / Usage

### gcloud

```bash
gcloud alpha compute migration disk-migrations create DISK_MIGRATION_JOB_NAME \
--source=AWS_SOURCE_NAME \
--source-volume-id=AWS_VOLUME_ID \
--location=REGION_ID \
--target-project=TARGET_PROJECT_RESOURCE_PATH
```

### REST: alias

```bash
alias gcurl='curl -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json"'
```

### REST: create a disk migration job

`labels` and `encryption` in the body are optional. Replace `CUSTOM_LABELS` with key-value pairs such as `"key1":"val1"` or delete the `labels` line; delete the `encryption` line unless the parent source has an encryption key, and then set the same key (see Notes). If you delete the last member of `target_details`, also remove the comma at the end of the line before it.

Adapted (not in the official docs): The slash before `?` is removed from the create URL and the URL is double-quoted.

```bash
gcurl "https://vmmigration.googleapis.com/v1alpha1/projects/HOST_PROJECT/locations/LOCATION/sources/M2VM_SOURCE/diskMigrationJobs?disk_migration_job_id=DISK_MIGRATION_JOB" -X POST --data '{
  "aws_source_disk_details":{"volume_id":"AWS_VOLUME_ID"},
  "target_details":{
    "target_disk":{
      "disk_id":"TARGET_DISK_ID",
      "zone":"TARGET_ZONE",
      "disk_type":"DISK_TYPE"
    },
    "target_project":"projects/HOST_PROJECT/locations/global/targetProjects/TARGET_PROJECT",
    "labels":{CUSTOM_LABELS},
    "encryption":{"kms_key":"KMS_KEY"}
  }
}'
```

### REST: update the target details

The same applies to `labels` and `encryption` here and in the batch create below.

```bash
gcurl https://vmmigration.googleapis.com/v1alpha1/projects/HOST_PROJECT/locations/LOCATION/sources/M2VM_SOURCE/diskMigrationJobs/DISK_MIGRATION_JOB\?update_mask\=target_details  -X PATCH --data '{
  "target_details":{
    "target_disk":{
      "disk_id":"TARGET_DISK_ID",
      "zone":"TARGET_ZONE",
      "disk_type":"DISK_TYPE"
    },
    "target_project":"projects/HOST_PROJECT/locations/global/targetProjects/TARGET_PROJECT",
    "labels":{CUSTOM_LABELS},
    "encryption":{"kms_key":"KMS_KEY"}
  }
}'
```

### REST: run, get, list, cancel, delete

```bash
gcurl https://vmmigration.googleapis.com/v1alpha1/projects/HOST_PROJECT/locations/LOCATION/sources/M2VM_SOURCE/diskMigrationJobs/DISK_MIGRATION_JOB:run -X POST
```

```bash
gcurl https://vmmigration.googleapis.com/v1alpha1/projects/HOST_PROJECT/locations/LOCATION/sources/M2VM_SOURCE/diskMigrationJobs/DISK_MIGRATION_JOB
```

```bash
gcurl https://vmmigration.googleapis.com/v1alpha1/projects/HOST_PROJECT/locations/LOCATION/sources/M2VM_SOURCE/diskMigrationJobs
```

```bash
gcurl https://vmmigration.googleapis.com/v1alpha1/projects/HOST_PROJECT/locations/LOCATION/sources/M2VM_SOURCE/diskMigrationJobs/DISK_MIGRATION_JOB:cancel -X POST
```

```bash
gcurl https://vmmigration.googleapis.com/v1alpha1/projects/HOST_PROJECT/locations/LOCATION/sources/M2VM_SOURCE/diskMigrationJobs/DISK_MIGRATION_JOB -X DELETE
```

### REST: batch create

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing; inside the quoted URL, `\?` and `\=` are written `?` and `=` (the shell removes those backslashes only outside quotes).

```bash
token=`gcloud auth print-access-token`
for PAIR in `echo "SRC_TARGET_PAIRS" |tr -d ' '|tr ',' ' '`;
do
  vol="${PAIR%:*}"
  disk="${PAIR#*:}"
  curl -H "Authorization: Bearer $token" -H "Content-Type: application/json" "https://vmmigration.googleapis.com/v1alpha1/projects/HOST_PROJECT/locations/LOCATION/sources/M2VM_SOURCE/diskMigrationJobs?disk_migration_job_id=dmj-${vol}"  -X POST -d '{
    "aws_source_disk_details":{"volume_id":"'"${vol}"'"},
    "target_details":{
      "target_disk":{
        "disk_id":"'"${disk}"'",
        "zone":"TARGET_ZONE",
        "disk_type":"DISK_TYPE"
      },
      "target_project":"projects/HOST_PROJECT/locations/global/targetProjects/TARGET_PROJECT",
      "labels":{CUSTOM_LABELS},
      "encryption":{"kms_key":"KMS_KEY"}
    }
  }'
done
```

### REST: batch run

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
token=`gcloud auth print-access-token`
for PAIR in `echo "SRC_TARGET_PAIRS" |tr -d ' '|tr ',' ' '`;
do
  vol="${PAIR%:*}"
  disk="${PAIR#*:}"
  curl -H "Authorization: Bearer $token" -H "Content-Type: application/json" "https://vmmigration.googleapis.com/v1alpha1/projects/HOST_PROJECT/locations/LOCATION/sources/M2VM_SOURCE/diskMigrationJobs/dmj-${vol}:run" -X POST;
done
```

## Options / Props

### Placeholders

| Placeholder | Meaning |
|---|---|
| `DISK_MIGRATION_JOB_NAME` / `DISK_MIGRATION_JOB` | Name / ID of the disk migration job (Compute Engine naming rules). |
| `AWS_SOURCE_NAME` / `M2VM_SOURCE` | AWS source; only AWS sources are supported. |
| `AWS_VOLUME_ID` | ID of the AWS volume to migrate. |
| `REGION_ID` / `LOCATION` | Region in which the process runs. |
| `HOST_PROJECT` | Host project that runs the disk migration process. |
| `TARGET_DISK_ID`, `TARGET_ZONE` | Target disk ID and zone. |
| `TARGET_PROJECT` | Target project (added as described in Add a target project). |
| `DISK_TYPE` | Persistent Disk type, see below. |
| `CUSTOM_LABELS` (optional) | Labels, for example `"key1":"val1", "key2":"val2"`. |
| `KMS_KEY` (optional) | Cloud KMS key for the migrated disk. |
| `SRC_TARGET_PAIRS` | Comma-separated `SOURCE:TARGET` pairs, for example `vol1:disk1, vol2:disk2`. |

### Disk types

| Value | Meaning |
|---|---|
| `COMPUTE_ENGINE_DISK_TYPE_STANDARD` | Standard Persistent Disk. |
| `COMPUTE_ENGINE_DISK_TYPE_SSD` | Performance (SSD) Persistent Disk. |
| `COMPUTE_ENGINE_DISK_TYPE_BALANCED` | Balanced Persistent Disk (balances performance and cost). |
| `COMPUTE_ENGINE_DISK_TYPE_HYPERDISK_BALANCED` | Listed only in the batch section of the source. |

The source's limitations say "Regional disks and hyperdisk disks are not supported.", while its batch section lists `COMPUTE_ENGINE_DISK_TYPE_HYPERDISK_BALANCED` and `gcloud alpha migration vms disk-migrations create` lists the target disk type `compute-engine-disk-type-hyperdisk-balanced` (gcloud 593.0.0 help). The source does not say whether the limitation covers source disks, target disks or both; test a Hyperdisk Balanced target in a disposable project before you rely on it.

### Console fields

| Field | Description |
|---|---|
| Disk name | Name of the migrated disk. |
| Target project | Project in which the migrated disk is created. |
| Zone | Zone of the migrated disk. |
| Disk type | Persistent Disk type. |
| Labels | Key-value labels. |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Adapted from the official docs: the batch create URL `https://vmmigration.googleapis.com/.../diskMigrationJobs\?disk_migration_job_id\=dmj-${vol}` is double-quoted and written with `?` and `=`, and the JSON break-outs `'"${vol}"'` / `'"${disk}"'` keep the expansions quoted.
- Applies to Migrate to Virtual Machines documentation version 5.0. Preview: the source quotes "Pre-GA products and features are available "as is" and might have limited support."
- Limitations: disks from AWS sources only; regional disks and hyperdisk disks are not supported. Before you begin: enable the Migrate to Virtual Machines services and create an AWS IAM policy that includes `ec2:CreateSnapshot`.
- Console: Sources tab > select the AWS source > Source disks > Migration. **Create** only onboards the disk (run it later from the Disk migrations tab with **Run**); **Create and run** starts immediately.
- Source inconsistency: the source says "Regional disks and hyperdisk disks are not supported", yet the batch section lists `COMPUTE_ENGINE_DISK_TYPE_HYPERDISK_BALANCED`; the `v1alpha1` Discovery document also lists hyperdisk enum values.
- Source inconsistency: the gcloud example uses `TARGET_PROJECT_RESOURCE_PATH`, but its "Replace the following" list describes `TARGET_PROJECT`; use the `projects/HOST_PROJECT/locations/global/targetProjects/TARGET_PROJECT` form shown in the REST body.
- Source inconsistency: the create URL has an unescaped `?` (`diskMigrationJobs/?disk_migration_job_id=`; double-quoted above) while the update and batch blocks escape it as `\?`; the source's snake_case names (`disk_migration_job_id`, `update_mask`, `aws_source_disk_details`) are the proto names, the Discovery names are `diskMigrationJobId`, `updateMask`, `awsSourceDiskDetails`. In the unquoted `bash` arguments the shell removes the backslashes (`x\?update_mask\=y` is passed as `x?update_mask=y`), so `\?` and `\=` do not reach the URL; inside double quotes the shell keeps them, so the batch create example, whose URL is now quoted, writes `?` and `=`.
- Corrected from the official docs: the create URL is written `diskMigrationJobs/?disk_migration_job_id=DISK_MIGRATION_JOB`, unquoted; the `diskMigrationJobs.create` path in the `vmmigration` `v1alpha1` Discovery document (as bundled with google-api-python-client 2.202.0) is `v1alpha1/projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/diskMigrationJobs` with no trailing slash (the batch create block also omits it), so the slash is removed, and the URL is double-quoted so the shell does not treat `?` as a glob character.
- The `encryption` field: if the parent Source has an encryption, the Discovery document says this field must be set to the same encryption key.
- Destructive: the DELETE request removes the disk migration job; the source also shows batch update / get / list / cancel / delete variants (batch delete loops over `dmj-${vol}` jobs). Not shown here: batch update, get, list, cancel and delete scripts, and the repeated "Supported REST API operations" copies of the single-job requests. Try these in a disposable project first; migrated disks are billed.
- Alpha command: `gcloud alpha compute migration disk-migrations create` is an alpha command (also listed in the gcloud help as `gcloud alpha migration vms disk-migrations create`).
- Distance: `gcp-compute` holds the `gcloud compute migration` machine-generated pages and Compute Engine disks; `gcp-security` holds Cloud KMS.
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrate-unattached-disks (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [migrating-disks.md](./migrating-disks.md)
- [migrating-disk-groups.md](./migrating-disk-groups.md)
- [cmek.md](./cmek.md)
