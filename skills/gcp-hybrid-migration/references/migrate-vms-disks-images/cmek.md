---
source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/cmek
---

# Customer-managed encryption keys (CMEK) in Migrate to Virtual Machines 5.0

By default Migrate to Virtual Machines (documentation version 5.0) encrypts customer content at rest with Google default encryption. You can instead control the key encryption keys with customer-managed encryption keys (CMEKs) in Cloud KMS, which gives you control over protection level, location, rotation, usage and access permissions, and lets you track key usage and view audit logs.

## Signature / Usage

### Set a Cloud KMS key in the target details

For a disk migration job the key is given in `encryption` of the target details:

Snippet taken from https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrate-unattached-disks (Preview, AWS sources, `v1alpha1`; the `gcurl` alias is defined on that page):

`labels` is optional: replace `CUSTOM_LABELS` with key-value pairs such as `"key1":"val1"` or delete the line. Set `encryption` only when the source has an encryption key, and then to the same key; if none is set for the source, delete the `encryption` line and the comma at the end of the line before it.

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

## Options / Props

### What CMEK encrypts and where to set the key

| Data | Where you provide the Cloud KMS key |
|---|---|
| Data stored internally during a migration | When creating the migration source (AWS, Azure, VMware connector registration) or the import resource (virtual disk image import, machine image import). |
| Data on target VM instances and VM disks | In the target details (VM instance target details; VM disk target details). |
| Data on target disks and machine images | In the target details of the virtual disk image import and the machine image import. |

## Notes

- Instead of creating keys manually you can use Cloud KMS Autokey, which creates keys for migration sources and migrating VMs (not for virtual disk or machine image imports, which need a manually created key). Autokey creates each key in the region of the migration source and grants Cloud KMS CryptoKey Encrypter/Decrypter on it to the Migrate to Virtual Machines, Compute Engine, Cloud Storage and Secret Manager service agents; enable Autokey for the folder or project first.
- Applies to Migrate to Virtual Machines documentation version 5.0. After setup, accessing resources is similar to Google default encryption.
- For disk migration, if a key is set for the source, the same key is used for the target disk; if none is set for the source, no encryption type can be selected. The CMEK needs the Cloud KMS CryptoKey Encrypter/Decrypter role granted to the Compute Engine Service Agent account in use. For image and machine image imports, the roles `roles/vmmigration.serviceAgent` and `roles/compute.serviceAgent` are listed on those pages.
- The twin has no code of its own; the snippet shows the `encryption` field only.
- The snippet writes the query parameter as `disk_migration_job_id`; the `v1alpha1` Discovery document names it `diskMigrationJobId`.
- Corrected from the official docs: the create URL is written `diskMigrationJobs/?disk_migration_job_id=DISK_MIGRATION_JOB`, unquoted; the `diskMigrationJobs.create` path in the `vmmigration` `v1alpha1` Discovery document (as bundled with google-api-python-client 2.202.0) is `v1alpha1/projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/diskMigrationJobs` with no trailing slash, so the slash is removed, and the URL is double-quoted so the shell does not treat `?` as a glob character.
- Distance: `gcp-security` holds Cloud KMS / CMEK; `gcp-compute` holds Compute Engine disk encryption.
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/cmek (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrate-unattached-disks

## Related

- [migrate-unattached-disks.md](./migrate-unattached-disks.md)
- [image-import.md](./image-import.md)
- [machine-image-import.md](./machine-image-import.md)
- [migrating-disks.md](./migrating-disks.md)
