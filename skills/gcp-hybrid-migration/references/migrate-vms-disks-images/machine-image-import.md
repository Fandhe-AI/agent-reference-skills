---
source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/machine-image-import
---

# Importing machine images from OVF / OVA (Migrate to Virtual Machines 5.0)

Migrate to Virtual Machines (documentation version 5.0) imports a machine image (configuration, metadata, permissions and data of one or more disks of a VM) from a virtual appliance file in Cloud Storage into a Compute Engine machine image. During the import it creates temporary resources such as VMs or disks in the target project and deletes them when the import completes.

## Signature / Usage

### gcloud

Adapted (not in the official docs): `--project=HOST_PROJECT_ID` is added so the resource is created in the host project named by `--target-project`.

```bash
gcloud compute migration machine-image-imports create IMAGE_NAME \
--source-file=SOURCE_FILE \
--location=REGION_ID \
--target-project=projects/HOST_PROJECT_ID/locations/global/targetProjects/TARGET_PROJECT \
--project=HOST_PROJECT_ID
```

### REST: create the machine image import resource

Adapted (not in the official docs): `imageName` changed to `machineImageName`, the field name in the source's own field table (`machine_image_name`) and in the `MachineImageTargetDetails` Discovery schema.

```text
POST https://vmmigration.googleapis.com/v1/projects/HOST_PROJECT_ID/locations/REGION_ID/imageImports?imageImportId=IMPORT_NAME
{
"cloudStorageUri": "SOURCE_FILE",
"machineImageTargetDefaults": {
"machineImageName": "IMAGE_NAME",
"targetProject": "projects/HOST_PROJECT_ID/locations/global/targetProjects/TARGET_PROJECT",
...
}
}
```

### REST: poll the operation

```text
GET https://vmmigration.googleapis.com/v1/projects/HOST_PROJECT_ID/locations/REGION_ID/operations/OPERATION_ID
```

### REST: monitor the import job

```text
GET https://vmmigration.googleapis.com/v1/projects/HOST_PROJECT_ID/locations/REGION_ID/imageImports/IMPORT_NAME/imageImportJobs/image-import-job
```

### Additional license URL format

```text
https://www.googleapis.com/compute/beta/projects/windows-sql-cloud/global/licenses/sql-server-2012-enterprise
```

## Options / Props

### Supported file formats

| Format | Detail |
|---|---|
| Open Virtualization Format (OVF) | One OVF file and VMDK files in the same bucket; only VMDK disk files are supported in OVF format (convert other disk types to an OVA first). |
| Open Virtual Appliance (OVA) | One OVA containing an OVF file and disk files in VMDK, QCOW, QCOW2, QED, VPC, VDI or VHDX. |

### Limitations

| Limitation |
|---|
| Only regions that support N2 instance families. |
| No import to 4th generation machine series. |
| Arm architecture-based machine images cannot be imported. |
| No machine images from source VMs with attached disks greater than 200 TB, or with A4, A3, C3D, H3 or Z3 machine types. |

### Required roles

| Role | Grant | Description |
|---|---|---|
| `roles/storage.objectViewer` | Default Migrate to Virtual Machines service account in the host project (`service-HOST_PROJECT_NUMBER@gcp-sa-vmmigration.iam.gserviceaccount.com`), on the bucket | Access the source image. |
| `roles/vmmigration.admin` | User account that imports the image, in the host project | Run the import. |
| `roles/iam.serviceAccountUser` | Both the calling principal and the Migrate to Virtual Machines service agent, on the target service account | Only if you attach a service account to the machine image. |
| `roles/vmmigration.serviceAgent` | The same default service account, on the target project | Create the image in the target project. |
| `roles/vmmigration.serviceAgent` and `roles/compute.serviceAgent` | When you add a CMEK, as listed in the source | Encrypt the data during and after the import (the source's description column pairs them with the Compute Engine service account and the Migrate to Virtual Machines service agent). |

The two service-agent roles in the CMEK row carry no `cloudkms.*` permission. To encrypt with a CMEK, the key also needs Cloud KMS CryptoKey Encrypter/Decrypter (`roles/cloudkms.cryptoKeyEncrypterDecrypter`) granted to the Compute Engine Service Agent in use ([cmek.md](./cmek.md)), whose email has the form `service-PROJECT_NUMBER@compute-system.iam.gserviceaccount.com` (`gcp-compute`). The source does not say which project's Compute Engine Service Agent is used; the machine image is created in the target project. Not confirmed: whether the Migrate to Virtual Machines service agent (`service-HOST_PROJECT_NUMBER@gcp-sa-vmmigration.iam.gserviceaccount.com`) also needs the role on the key. Do not grant service agent roles to any principal except service agents: the source's description column pairs `roles/vmmigration.serviceAgent` with the Compute Engine service account, which is not a service agent.

Adapted (not in the official docs): this binding is not in the source; the command form is taken from `gcp-devops` (Artifact Registry CMEK) with the Compute Engine Service Agent as the member.

```bash
gcloud kms keys add-iam-policy-binding KEY \
       --project=KMS_PROJECT_ID \
       --location LOCATION --keyring=KEYRING \
       --member serviceAccount:service-PROJECT_NUMBER@compute-system.iam.gserviceaccount.com \
       --role roles/cloudkms.cryptoKeyEncrypterDecrypter
```

### REST fields (`machineImageTargetDefaults`)

| Field | Description |
|---|---|
| `targetProject` | `projects/HOST_PROJECT_ID/locations/global/targetProjects/TARGET_PROJECT`. |
| `machine_image_name` | Name of the machine image. |
| `description` | Optional. |
| `machineImageParametersOverrides.machineType` | Optional; if unset, a machine type is chosen from the source image. |
| `labels` | Labels. |
| `tags` | Tags to attach. |
| `additionalLicenses` | Up to 10 additional licenses (URL format above). |
| `service_account` | Service account on the target project; by default none. To attach one, both the calling principal and the Migrate to Virtual Machines service agent need `roles/iam.serviceAccountUser` on it. |
| `shielded_instance_config` | Optional Shielded VM. |
| `singleRegionStorage` | `true`: `storageLocations` is a region; `false`: closest multi-region. |
| `skipOsAdaptation` | Set it (an empty `SkipOsAdaptation` object) to skip OS adaptation. |
| `osAdaptationParameters.licenseType` | PAYG or BYOL; default assigned by the migrated OS. |
| `networkInterfaces` | Multiple NICs, each on a different VPC network. |
| `osAdaptationParameters.generalize` | Generalize the image. |
| `encryption` | CMEK; the key is also used for the output image. |

## Notes

- Applies to Migrate to Virtual Machines documentation version 5.0. Before you begin: enable the VM Migration API and verify the boot disk has a supported operating system. Upload the file to a Cloud Storage bucket in the same location as the machine image for better performance.
- Multiple NICs: attaching multiple network interfaces to the same VPC network is not supported (the configuration might save but instantiation fails); after the instance is created you cannot add or remove a network interface. Licenses: some OS types support no license or only one type; an unsupported license type causes an error on import.
- Console: **Machine Image Imports** tab > **Create a machine image**; **Auto-select Compute Engine machine type** is on by default; the path from another project is `bucket/folder/file` without `gs://`. Only `.ova` and `.ovf` files can be imported. The source also shows the Console steps and sample JSON responses (omitted here).
- Corrected from the official docs: the REST create request wrote `"imageName": "IMAGE_NAME"` inside `machineImageTargetDefaults`.
- Corrected from the official docs: the source's field table writes `machineImageTargetDefaults.machine_type`, `skip_os_adaptation` ("Set to true") and `osAdaptationParameters.network_interfaces`, but the `v1` Discovery document has `machineImageParametersOverrides.machineType` and a top-level `networkInterfaces` under `MachineImageTargetDetails`; `skipOsAdaptation` and `encryption` are objects there (`SkipOsAdaptation` has no fields: "Mentions that the machine image import is not using OS adaptation process."). The table uses the Discovery paths (https://vmmigration.googleapis.com/$discovery/rest?version=v1, bundled with google-api-python-client v2.202.0); the other snake_case names in the table (`machine_image_name`, `service_account`, `shielded_instance_config`) are proto names of fields that exist at that level and are kept.
- Source inconsistency: the CMEK table writes the role pairing with swapped descriptions (the Cloud VM Migration Service Account row says to grant it to the Compute Engine service account); kept as written in the source.
- Corrected from the official docs: the source's CMEK table gives `roles/vmmigration.serviceAgent` and `roles/compute.serviceAgent` "to encrypt" the data (https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/machine-image-import), but VM Migration Service Agent "Grants VM Migration Service Account access to create migrated VMs, disks and images in the user project." and neither it nor Compute Engine Service Agent (`roles/compute.serviceAgent`) carries a `cloudkms.*` permission; both carry the warning "Do not grant service agent roles to any principals except service agents." The role that encrypts is Cloud KMS CryptoKey Encrypter/Decrypter (`roles/cloudkms.cryptoKeyEncrypterDecrypter`, "Provides ability to use Cloud KMS resources for encrypt and decrypt operations only.") (https://docs.cloud.google.com/iam/docs/roles-permissions/vmmigration, https://docs.cloud.google.com/iam/docs/roles-permissions/compute and https://docs.cloud.google.com/iam/docs/roles-permissions/cloudkms, retrieved 2026-11-14), and the Migrate to Virtual Machines disk migration page says "When you add a CMEK, you must also assign the Cloud KMS CryptoKey Encrypter/Decrypter role permissions to the Compute Engine Service Agent account you are using." (https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrating-disks, see [cmek.md](./cmek.md)). The table keeps the source's roles and the text adds the key binding.
- Source inconsistency: the multiple-NIC rule above says "Attaching multiple network interfaces to the same VPC network is not supported", while the VM migration page (https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrating-vms) says "Attaching multiple network interfaces to the same VPC network is supported only if the additional network interfaces are attached to the same VPC network as the `nic0` interface." Both are kept as written.
- gcloud command: the source writes `gcloud compute migration machine-image-imports create` and links the `gcloud migration vms machine-image-imports` reference. `gcp-compute` holds the machine-generated `gcloud compute migration` pages, Compute Engine machine images and `gcloud compute images import` (not part of Migrate to Virtual Machines); `gcp-networking` holds VPC networks.
- Adapted from the official docs: the source's command has no `--project`, so the import resource would be created in the gcloud default project. The command passes `--project=HOST_PROJECT_ID`, as the gcloud 593.0.0 help example for `gcloud migration vms machine-image-imports create` passes `--project=my-project` with `--target-project=projects/my-project/locations/global/targetProjects/my-target-project`.
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/machine-image-import (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [image-import.md](./image-import.md)
- [cmek.md](./cmek.md)
- [migrating-vms.md#bios-to-uefi-conversion](../migrate-vms-migrations/migrating-vms.md#bios-to-uefi-conversion)
