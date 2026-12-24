---
source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/image_import
---

# Importing virtual disk images to Compute Engine (Migrate to Virtual Machines 5.0)

Migrate to Virtual Machines (documentation version 5.0) imports a virtual disk image file from Cloud Storage into a Compute Engine image that you can use to create VM instances or persistent disks. The flow is: prepare the file, choose a target project, import (Console, gcloud or REST).

## Signature / Usage

### gcloud

Adapted (not in the official docs): `--project=HOST_PROJECT_ID` is added so the resource is created in the host project named by `--target-project`.

```bash
gcloud compute migration image-imports create IMAGE_NAME \
--source-file=SOURCE_FILE \
--location=REGION_ID \
--target-project=projects/HOST_PROJECT_ID/locations/global/targetProjects/TARGET_PROJECT \
--project=HOST_PROJECT_ID
```

### REST: create the image import resource

```text
POST https://vmmigration.googleapis.com/v1/projects/HOST_PROJECT_ID/locations/REGION_ID/imageImports?imageImportId=IMPORT_NAME
{
"cloudStorageUri": "SOURCE_FILE",
"diskImageTargetDefaults": {
"imageName": "IMAGE_NAME",
"targetProject": "projects/HOST_PROJECT_ID/locations/global/targetProjects/TARGET_PROJECT",
...
}
}
```

### REST: poll the operation

```text
GET https://vmmigration.googleapis.com/v1/projects/HOST_PROJECT_ID/locations/REGION_ID/operations/OPERATION_ID
```

### REST: monitor the image import job

```text
GET https://vmmigration.googleapis.com/v1/projects/HOST_PROJECT_ID/locations/REGION_ID/imageImports/IMPORT_NAME/imageImportJobs/image-import-job
```

### Additional license URL format

```text
https://www.googleapis.com/compute/beta/projects/windows-sql-cloud/global/licenses/sql-server-2012-enterprise
```

## Options / Props

### Supported formats

| Format | Note |
|---|---|
| Single virtual machine disk (VMDK) | Recommended, imported faster; only monolithic VMDK files are supported (for a `-flat.vmdk` plus descriptor `.vmdk`, rename the `-flat.vmdk` file to `disk.raw` and compress it as `.tar.gz`). |
| QCOW, QCOW2, QED, VPC, VDI, VHDX, VHD | QEMU copy-on-write, copy-on-write 2, enhanced disk format, VPC, virtual disk image, virtual hard disk v2 / v1. |
| RAW (`.raw`) or compressed tar (`.tar.gz`) | A `.tar.gz` must contain a single file named `disk.raw`. |

### Arm limitation

Arm is supported in regions where Arm machines are available. Importing disk images with Arm architecture is not supported in:

| Region description | Region name |
|---|---|
| Berlin, Germany | `europe-west10` |
| Turin, Italy | `europe-west12` |
| Warsaw, Poland | `europe-central2` |

### Required roles

| Role | Grant | Description |
|---|---|---|
| `roles/storage.objectViewer` | Default Migrate to Virtual Machines service account in the host project (`service-HOST_PROJECT_NUMBER@gcp-sa-vmmigration.iam.gserviceaccount.com`), on the bucket | Lets Migrate to Virtual Machines access the source image. |
| `roles/vmmigration.admin` | User account that imports the image, in the host project | Run the import. |
| `roles/vmmigration.serviceAgent` | The same default service account, on the target project | Create the image in the target project. |

### CMEK roles (when you add a CMEK)

| Role | Description (as written in the source) |
|---|---|
| `roles/vmmigration.serviceAgent` (Cloud VM Migration Service Account) | Grant to the Compute Engine service account to encrypt data of the image created during the import. |
| `roles/compute.serviceAgent` (Compute Engine Service Agent) | Grant to the Migrate to Virtual Machines service agent to encrypt the data during the import. |

The two service-agent roles in this table carry no `cloudkms.*` permission. To encrypt with a CMEK, the key also needs Cloud KMS CryptoKey Encrypter/Decrypter (`roles/cloudkms.cryptoKeyEncrypterDecrypter`) granted to the Compute Engine Service Agent in use ([cmek.md](./cmek.md)), whose email has the form `service-PROJECT_NUMBER@compute-system.iam.gserviceaccount.com` (`gcp-compute`). The source does not say which project's Compute Engine Service Agent is used; the image is created in the target project. Not confirmed: whether the Migrate to Virtual Machines service agent (`service-HOST_PROJECT_NUMBER@gcp-sa-vmmigration.iam.gserviceaccount.com`) also needs the role on the key. Do not grant service agent roles to any principal except service agents: the source's description column pairs `roles/vmmigration.serviceAgent` with the Compute Engine service account, which is not a service agent.

Adapted (not in the official docs): this binding is not in the source; the command form is taken from `gcp-devops` (Artifact Registry CMEK) with the Compute Engine Service Agent as the member.

```bash
gcloud kms keys add-iam-policy-binding KEY \
       --project=KMS_PROJECT_ID \
       --location LOCATION --keyring=KEYRING \
       --member serviceAccount:service-PROJECT_NUMBER@compute-system.iam.gserviceaccount.com \
       --role roles/cloudkms.cryptoKeyEncrypterDecrypter
```

### REST fields

| Field | Type | Description |
|---|---|---|
| `cloudStorageUri` | string | `gs://bucket/folder/file`. |
| `diskImageTargetDefaults.targetProject` | string | `projects/HOST_PROJECT_ID/locations/global/targetProjects/TARGET_PROJECT`. |
| `diskImageTargetDefaults.imageName` | string | Name of the image to create. |
| `diskImageTargetDefaults.description` | string | Optional. |
| `diskImageTargetDefaults.familyName` | string | Optional image family. |
| `diskImageTargetDefaults.labels` | map (key: string, value: string) | Labels. |
| `diskImageTargetDefaults.additionalLicenses` | string[] | Up to 10 additional licenses (URL format above). |
| `diskImageTargetDefaults.singleRegionStorage` | boolean | `true`: image `storageLocations` is a region; `false`: closest multi-region. |
| `diskImageTargetDefaults.dataDiskImageImport` | object (`DataDiskImageImport`) | Set it to skip OS adaptation. |
| `diskImageTargetDefaults.dataDiskImageImport.guestOsFeatures` | string[] | Marks the image with guest OS features; does not affect the OS. |
| `diskImageTargetDefaults.osAdaptationParameters.licenseType` | string | PAYG or BYOL; default assigned by the migrated OS. |
| `diskImageTargetDefaults.osAdaptationParameters.generalize` | boolean | Generalize the image (Windows removes unique information). |
| `diskImageTargetDefaults.encryption` | object (`Encryption`, with `kmsKey`) | Encryption (Cloud KMS key `kmsKey`) applied to the created image. |
| `encryption` | object (`Encryption`, with `kmsKey`) | Encryption (Cloud KMS key `kmsKey`) used by the import process during the image adaptation for Compute Engine. |

## Notes

- Caution (source): when you prepare a Windows image for import, don't run `sysprep` without an unattended answer file (`unattend.xml`); instances created from such an image stay at the Out-of-Box Experience (OOBE) screen and are unreachable. Either leave the source disk ungeneralized and enable **Generalize** (`--generalize`), or run `sysprep` with an answer file and leave Generalize disabled.
- Applies to Migrate to Virtual Machines documentation version 5.0. Before you begin: enable the VM Migration API, verify the OS is supported, and verify the file format. Upload the file to a Cloud Storage bucket in the same region where you create the image for better performance.
- Limits: up to 10 additional licenses; some OS types such as CentOS and Debian don't support a license and others support only one type; setting an unsupported license type causes an error on import.
- Console: **Image imports** tab > **Import image**; the Cloud Storage path from another project is entered as `bucket/folder/file` without `gs://`. Skip OS adaptation, Generalize, Licenses, Encryption (Google-managed or CMEK) are Console options. The source also shows the Console steps and sample JSON responses (omitted here).
- The image is created in the closest multi-region; to create it in a region, `singleRegionStorage` must be true (for gcloud the help's flag is `--single-region-storage`).
- Source inconsistency: the supported-formats list names many formats, but the Console, gcloud and REST text say "you can only import images from `.vmdk` and `.tar.gz` files".
- Corrected from the official docs: the source's CMEK table gives `roles/vmmigration.serviceAgent` and `roles/compute.serviceAgent` "to encrypt" the data (https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/image_import), but VM Migration Service Agent "Grants VM Migration Service Account access to create migrated VMs, disks and images in the user project." and neither it nor Compute Engine Service Agent (`roles/compute.serviceAgent`) carries a `cloudkms.*` permission; both carry the warning "Do not grant service agent roles to any principals except service agents." The role that encrypts is Cloud KMS CryptoKey Encrypter/Decrypter (`roles/cloudkms.cryptoKeyEncrypterDecrypter`, "Provides ability to use Cloud KMS resources for encrypt and decrypt operations only.") (https://docs.cloud.google.com/iam/docs/roles-permissions/vmmigration, https://docs.cloud.google.com/iam/docs/roles-permissions/compute and https://docs.cloud.google.com/iam/docs/roles-permissions/cloudkms, retrieved 2026-11-14), and the Migrate to Virtual Machines disk migration page says "When you add a CMEK, you must also assign the Cloud KMS CryptoKey Encrypter/Decrypter role permissions to the Compute Engine Service Agent account you are using." (https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrating-disks, see [cmek.md](./cmek.md)). The table keeps the source's roles and the text adds the key binding.
- Corrected from the official docs: the REST field table describes `diskImageTargetDefaults.encryption` as "The Google-owned and Google-managed encryption key that you want to use to encrypt your data during the import process." and `encryption` as "Choose this option to use customer-managed encryption keys (CMEK) to encrypt your data during the import process, and the data of the image created during the import process." — https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/image_import. Both fields are `Encryption` objects with a Cloud KMS `kmsKey`; the `vmmigration` v1 Discovery document describes `DiskImageTargetDetails.encryption` as "Immutable. The encryption to apply to the image." and `ImageImport.encryption` as "Immutable. The encryption details used by the image import process during the image adaptation for Compute Engine." The table uses the Discovery descriptions.
- Source inconsistency: the Console CMEK table writes `roles/vmmigration.serviceAgen` (truncated); the REST table writes `roles/vmmigration.serviceAgent`, used above.
- Corrected from the official docs: the source's REST field table types `dataDiskImageImport` as boolean ("Set to true to skip OS adaptation") and both `encryption` fields as string. The `vmmigration` v1 Discovery document (https://vmmigration.googleapis.com/$discovery/rest?version=v1, bundled with google-api-python-client v2.202.0) defines `DiskImageTargetDetails.dataDiskImageImport` as `DataDiskImageImport` ("Used when the image import is not using OS adaptation process.", with `guestOsFeatures`) and `DiskImageTargetDetails.encryption` / `ImageImport.encryption` as `Encryption` (with the required string `kmsKey`). The table uses those object types.
- gcloud command: the source writes `gcloud compute migration image-imports create` and links the `gcloud migration vms image-imports` reference. `gcp-compute` holds the machine-generated `gcloud compute migration` pages and the Compute Engine `gcloud compute images import` (not part of Migrate to Virtual Machines).
- Distance: `gcp-storage` holds Cloud Storage uploads; `gcp-security` holds Cloud KMS / CMEK.
- Adapted from the official docs: the source's command has no `--project`, so the import resource would be created in the gcloud default project. The command passes `--project=HOST_PROJECT_ID`, as the gcloud 593.0.0 help example for `gcloud migration vms image-imports create` passes `--project=my-project` with `--target-project=projects/my-project/locations/global/targetProjects/my-target-project`.
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/image_import (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [machine-image-import.md](./machine-image-import.md)
- [cmek.md](./cmek.md)
- [migrating-vms.md#bios-to-uefi-conversion](../migrate-vms-migrations/migrating-vms.md#bios-to-uefi-conversion)
