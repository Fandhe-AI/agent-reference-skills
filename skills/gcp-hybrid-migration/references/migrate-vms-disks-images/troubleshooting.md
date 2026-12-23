---
source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/support/troubleshooting
---

# Troubleshooting Migrate to Virtual Machines (5.0)

Troubleshooting steps for problems with Migrate to Virtual Machines (documentation version 5.0): Shared VPC and service account permission errors, vCenter report generation limits, a migrated VM that does not boot, and `chkdsk` on the first boot of a Windows clone.

## Signature / Usage

### Instance not booting (boot disk is not the first disk)

When the source VM boot disk isn't the first disk in the VM's list of disks, the serial console can show:

```text
drive 0x000f2410: PCHS=0/0/0 translation=lba LCHS=1024/255/63 s=104857600
drive 0x000f23d0: PCHS=0/0/0 translation=lba LCHS=1024/255/63 s=167772160
drive 0x000f2390: PCHS=0/0/0 translation=lba LCHS=1024/255/63 s=83886080
Sending Seabios boot VM event.
Booting from Hard Disk 0...
```

Mitigation: clone your disks and connect the clones in the correct order to a new VM. Stop your replicated VM, then clone the original boot disk. The commands use the shell variables `PROJECT`, `ZONE` and `DISK` (the original boot disk); set them first:

Adapted (not in the official docs): the source uses `${PROJECT}`, `${ZONE}` and `${DISK}` without setting them.

```bash
PROJECT=PROJECT_ID
ZONE=ZONE
DISK=ORIGINAL_BOOT_DISK_NAME
```

Adapted (not in the official docs): `-project=` changed to `--project=`; the gcloud help lists `--project` as the flag. Also, shell variable expansions are double-quoted to prevent word splitting and globbing. The new disk is named `CLONED_DISK_NAME` instead of `new-disk-name`.

```bash
gcloud compute disks create --project="${PROJECT}" --zone="${ZONE}" --source-disk="${DISK}" CLONED_DISK_NAME
```

Reassign the license to the cloned boot disk and add the relevant tags (example with `windows2008-r2`):

Adapted (not in the official docs): the placeholder `disk created on step #2` (spaces and a `#` that the shell reads as a comment) changed to `CLONED_DISK_NAME`, the disk created by the previous command, and the new boot disk is named `NEW_BOOT_DISK_NAME` instead of `new-disk-name`. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute disks create --project="${PROJECT}" --zone="${ZONE}" --source-disk=CLONED_DISK_NAME --licenses=projects/windows-cloud/global/licenses/windows-server-2008-r2-dc --guest-os-features=VIRTIO_SCSI_MULTIQUEUE,MULTI_IP_SUBNET,WINDOWS NEW_BOOT_DISK_NAME
```

Then edit the VM: detach the current boot disk and attach it under **Additional disks**; remove the original boot disk from **Additional disks**; attach the disk created in step 3 as the **Boot Disk**; save. After confirming the boot process you can delete the original boot disk.

## Options / Props

### Errors and fixes

| Error | Cause | Fix |
|---|---|---|
| `Required 'compute.subnetworks.use' permission for 'projects/vpc-proj/regions/us-central1/subnetworks/shared-central1'` (instance creation failed) | The Migrate to Virtual Machines default service account lacks `compute.subnetworks.use` on the Shared VPC host project. | Assign the role on the Shared VPC host project as described in Configuring permissions for a Shared VPC. |
| `The user does not have access to service account 'target-service-account-email'` (test-clone, cut-over or machine image import failed) | The Migrate to Virtual Machines service agent (default service account) on the host project lacks `roles/iam.serviceAccountUser` on the target service account. | Grant the role to the service agent ([target-service-account-shared-vpc.md](../migrate-vms-overview-sources/target-service-account-shared-vpc.md)). |
| `PERMISSION_DENIED`: `the caller does not have permission iam.serviceAccounts.actAs on service account "TARGET_SERVICE_ACCOUNT_EMAIL", which is required to attach it to the target resource` | The calling principal can't act as the target service account, or the service account doesn't exist. | Check the email spelling; grant the caller `roles/iam.serviceAccountUser` on the service account, or leave the field empty; for a service account from another project, check `constraints/iam.disableCrossProjectServiceAccountUsage`. |
| `INVALID_ARGUMENT` for the `service_account` field | The value isn't a full service account email (`default` and full resource paths are rejected). | Specify the full email address or leave the field empty. |
| `PERMISSION_DENIED` on Migrate Connector registration or `CreateDatacenterConnector` (`... which is required to use it for the datacenter connector`) | The registering caller lacks `iam.serviceAccounts.actAs` on the connector service account. | Grant `roles/iam.serviceAccountUser` on that service account, or on the host project ([create-a-vmware-source.md](../migrate-vms-overview-sources/create-a-vmware-source.md)). |
| `INVALID_ARGUMENT`: `service account "SERVICE_ACCOUNT_EMAIL" must belong to project "PROJECT_ID"` or `... must be specified as an email address belonging to project "PROJECT_ID"` | The connector service account is from another project or is given as a numeric unique ID. | Specify the email address of a service account created in the host project. |
| `Report generation for source ... failed due to vCenter maximum query limit exceeded` | The vCenter quota limit was reached while generating a source VM utilization report. | Increase the vCenter quota limit (see the VMware article linked in the source). |
| Instance created in Migrate to Virtual Machines is not booting | Boot disk is not the first disk of the source VM. | Clone the disks and reattach them in order (above). |
| Windows VM runs `chkdsk` on the first boot of a clone | The test-clone is built from a snapshot taken while the source VM is running. | Shut the VM down between replication cycles so the snapshot is taken while it is off. |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Applies to Migrate to Virtual Machines documentation version 5.0. The error messages are kept as inline code in the table; they start, for example, `Create instance of VM "my-vm" from source "my-proj" to target project "target-proj" using Compute Engine instance name "instance-id" failed due to:`.
- `chkdsk` does not affect the VM at cut-over, because the source VM is shut down as part of cut-over before the final sync completes.
- Corrected from the official docs: the first command wrote `-project=$PROJECT`; the second wrote `--source-disk=disk created on step #2`.
- Corrected from the official docs: both commands create a disk named `new-disk-name`, although the second one reads the disk that the first one creates ("disk created on step #2"); the first disk is `CLONED_DISK_NAME` and the second `NEW_BOOT_DISK_NAME`.
- Distance: `gcp-compute` holds `gcloud compute disks create` and licenses; `gcp-networking` holds Shared VPC; `gcp-foundation` holds service accounts and IAM.
- Adapted from the official docs: the source's commands use `${PROJECT}`, `${ZONE}` and `${DISK}` without defining them; the example sets them first with placeholders.
- The two rows about Migrate Connector registration (`PERMISSION_DENIED` and `INVALID_ARGUMENT` for the connector service account) are taken from the HTML version of the source page; the `.md.txt` twin retrieved 2026-12-24 does not contain them.
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/support/troubleshooting (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [migrating-disks.md](./migrating-disks.md)
- [migrating-vms.md#bios-to-uefi-conversion](../migrate-vms-migrations/migrating-vms.md#bios-to-uefi-conversion)
