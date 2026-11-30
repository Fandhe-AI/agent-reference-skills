---
source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/resources/vm-adaptations
---

# OS adaptations for migrated VMs (Migrate to Virtual Machines 5.0)

Migrated VMs and imported images need configuration changes (OS adaptations) to work on Google Cloud. Migrate to Virtual Machines performs them automatically at the end of each replication cycle and during the image import process, for both Linux and Windows VMs: enable booting on Google Cloud, enable the serial console, configure network settings, and install packages required for Google Cloud features.

## Signature / Usage

The page shows no code. Each adaptation produces an adaptation report; an example report line:

Snippet taken from https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migration-progress-details

```text
"Adaptation report: root:{type:{value:\"linux\"} osinfo:{value:\"ubuntu14.04\"} distro:{value:\"ubuntu\"} product_name:{value:\"Ubuntu 14.04.5 LTS\"} major_version:{value:14} minor_version:{value:4}} boot_type:BIOS guest_os_features:\"VIRTIO_SCSI_MULTIQUEUE\" applied_license:{type:NONE default:true}"
```

## Options / Props

### Linux adaptations (end of each replication cycle)

| Adaptation | Condition |
|---|---|
| Configure the NIC to use DHCP; remove persistent network `udev` rules | If they exist. |
| Disable and try to uninstall VMware Tools/open-vm-tools | If already installed. Can be uninstalled manually after migration or left disabled. |
| Set the bootloader to print console logs to serial port 1 | |
| Validate virtio drivers | If missing from the default kernel, choose an existing compatible kernel; if missing from `initrd`, rebuild `initrd` with virtio drivers. |
| Add Google Cloud repositories | `https://packages.cloud.google.com/yum/` and `https://packages.cloud.google.com/apt/` |
| Install Google packages | `google-compute-engine`, `google-osconfig-agent`, `google-cloud-sdk` |
| Set `systemd.target` to multiuser; set `fstab` to use volume UUIDs | Where applicable for `fstab`. |
| Red Hat: install `google-rhui-client-rhel` for the Red Hat version; SLES: install Google's region service client packages | Only if the target instance license is PAYG. |
| Install `kernel-uek-modules-extra` for Google Virtual NIC (gVNIC) | Only if the OS is Oracle Linux with an Unbreakable Enterprise Kernel Release 7 (UEK7) kernel. |
| Free space required | Up to 640 MiB in `/root`, up to 256 MiB in `/boot`, up to 64 MiB in `/var`, up to 32 MiB in `/tmp`. |

### Windows adaptations (end of each replication cycle)

| Adaptation | Detail |
|---|---|
| Bootloader console logs | Printed to serial port 2. |
| Remote access | Enable RDP. |
| Power scheme | Disable hibernation mode; set power scheme to balanced; disable `display turn off`. |
| Startup | Disable startup animation; disable CTRL-ALT-DEL. |
| VMware Tools/open-vm-tools | If already installed, disable and try to uninstall; can be uninstalled manually afterwards or left disabled. |
| Time | Change timezone to UTC; configure NTP. |
| Instance metadata access | Add an allow rule for the metadata server IP address in Windows firewall; add the metadata server to the hosts file. |
| On first boot | If the target instance license is PAYG (default), register KMS and Windows activation; configure DHCP settings; install Google guest packages. |
| Free space required | Up to 1.25 GiB on drive `C`. |

## Notes

- Windows first boot might take a while. If Windows was not gracefully shut down, it may invoke a Check Disk (`chkdsk`) scan before starting; setting up network devices for the first time might take several minutes.
- Errors and warnings from adaptation are listed in os-adaptation-errors-warnings.md; the import-time flags for OS adaptation belong to `gcloud migration vms image-imports create` (https://docs.cloud.google.com/sdk/gcloud/reference/migration/vms/image-imports/create).
- The image import that the source refers to ("during the image import process") is the Migrate to Virtual Machines import, described in this skill by [image-import.md](../migrate-vms-disks-images/image-import.md) and [machine-image-import.md](../migrate-vms-disks-images/machine-image-import.md); this page covers only the adaptations. The Compute Engine `gcloud compute images import` is a separate command held by `gcp-compute`.
- Source inconsistency: the free-space table above allows up to 256 MiB in `/boot`, while the VM migration page (https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrating-vms) says "You need at least 128 MB of free space in the boot partition of a VM that you want to migrate to Google Cloud." Both figures are kept as the sources write them; see [migrating-vms.md](./migrating-vms.md).
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/resources/vm-adaptations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migration-progress-details (retrieved 2026-11-30)

## Related

- [os-adaptation-errors-warnings.md](./os-adaptation-errors-warnings.md)
- [migration-progress-details.md](./migration-progress-details.md)
