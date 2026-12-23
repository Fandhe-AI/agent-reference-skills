---
source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/discover/supported-os-versions
---

# Supported operating systems (Migrate to Virtual Machines 5.0)

To migrate a VM from any migration source (VMware, AWS, Azure) the VM must run an operating system that Migrate to Virtual Machines 5.0 supports for that source. The source's general note says only 64-bit x86 VMs running Linux (all flavours) and Windows Server are supported for migration, while the AWS, Azure and image import tables have an Arm column with "Yes" for some operating systems, and the image import page says "Arm is supported in regions where Arm machines are available." ([image-import.md](../migrate-vms-disks-images/image-import.md)); check the Arm column of your source's table. This page also covers image import, partner-supported and migration-only operating systems, licensing, encrypted disks and Compute Engine machine series.

## Signature / Usage

### Import a virtual disk image

Image import takes a virtual disk (for example a VMDK) from a Cloud Storage file into a Compute Engine image; the OS must be in the "Image import" table below.

Adapted (not in the official docs): the wrapped `--target-project` value from the help example is joined on one line and the `$` prompt is removed.

```bash
gcloud migration vms image-imports create my-image-import \
    --source-file=gs://my-images-bucket/my-ubuntu22.04.vmdk \
    --image-name=my-ubuntu-image --location=us-central1 \
    --target-project=projects/my-project/locations/global/targetProjects/my-target-project --project=my-project
```

## Options / Props

### VMware source

| OS | Version | Default license | License option | BIOS to UEFI |
|---|---|---|---|---|
| AlmaLinux | 8.3 - 8.10 | N/A | N/A | Yes |
| AlmaLinux | 9.0 - 9.8 | N/A | N/A | Yes |
| AlmaLinux | 10.0 - 10.2 | N/A | N/A | No |
| CentOS | Stream 9 | N/A | N/A | Yes |
| CentOS | Stream 10 | N/A | N/A | Yes |
| Debian | 11.0 - 11.7 | N/A | N/A | Yes |
| Debian | 12.0 - 12.10 | N/A | N/A | Yes |
| Debian | 13.0 - 13.2 | N/A | N/A | Yes |
| RHEL | 7.9 | BYOL | PAYG with ELS | Yes |
| RHEL | 7.9 SAP | BYOL | PAYG with ELS | No |
| RHEL | 8.0 - 8.10 | BYOL | PAYG | Yes |
| RHEL | 8.0 - 8.10 SAP | BYOL | PAYG | No |
| RHEL | 9.0 - 9.7 | BYOL | PAYG | Yes |
| RHEL | 9.0 - 9.7 SAP | BYOL | PAYG | No |
| RHEL | 10.0 - 10.2 | BYOL | PAYG | Yes |
| RHEL | 10.0 - 10.2 SAP | BYOL | PAYG | No |
| Rocky Linux | 8.4 - 8.10 | N/A | N/A | No |
| Rocky Linux | 9.0 - 9.7 | N/A | N/A | No |
| Rocky Linux | 10.0 - 10.1 | N/A | N/A | No |
| SLES | 12 SP5 | BYOL | PAYG | Yes |
| SLES | 12 SP5 SAP | BYOL | PAYG | No |
| SLES | 15 SP5 - 15 SP7 | BYOL | PAYG | Yes |
| SLES | 15 SP5 - 15 SP7 SAP | BYOL | PAYG | No |
| SLES | 16 | BYOL | PAYG | Yes |
| SLES | 16 SAP | BYOL | PAYG | No |
| Ubuntu | 22.04 | N/A | N/A | Yes |
| Ubuntu | 24.04 | N/A | N/A | Yes |
| Ubuntu | 26.04 | N/A | N/A | Yes |
| Windows Server (Essentials, Standard, and Datacenter) | 2016 | PAYG | BYOL (footnote 1) | Yes |
| Windows Server (Essentials, Standard, and Datacenter) | 2019 | PAYG | BYOL (footnote 1) | Yes |
| Windows Server (Essentials, Standard, and Datacenter) | 2022 | PAYG | N/A | Yes |
| Windows Server (Essentials, Standard, and Datacenter) | 2025 | PAYG | N/A | No |

### AWS source

| OS | Version | Default license | License option | BIOS to UEFI | Arm |
|---|---|---|---|---|---|
| AlmaLinux | 8.3 - 8.10 | N/A | N/A | Yes | Yes |
| AlmaLinux | 9.0 - 9.8 | N/A | N/A | Yes | Yes |
| AlmaLinux | 10.0 - 10.2 | N/A | N/A | No | Yes |
| Amazon Linux | 2 | Not applicable (N/A) | N/A | No | No |
| CentOS | Stream 9 | N/A | N/A | Yes | No |
| CentOS | Stream 10 | N/A | N/A | Yes | No |
| Debian | 11.0 - 11.7 | N/A | N/A | Yes | Yes |
| Debian | 12.0 - 12.10 | N/A | N/A | Yes | Yes |
| Debian | 13.0 - 13.2 | N/A | N/A | Yes | Yes |
| RHEL | 7.9 | PAYG | PAYG with ELS | Yes | No |
| RHEL | 7.9 SAP | PAYG | PAYG with ELS | No | No |
| RHEL | 8.0 - 8.10 | PAYG | PAYG | Yes | Yes |
| RHEL | 8.0 - 8.10 SAP | PAYG | PAYG | No | No |
| RHEL | 9.0 - 9.7 | PAYG | PAYG | Yes | Yes |
| RHEL | 9.0 - 9.7 SAP | PAYG | PAYG | No | No |
| RHEL | 10.0 - 10.2 | PAYG | PAYG | Yes | Yes |
| RHEL | 10.0 - 10.2 SAP | PAYG | PAYG | No | No |
| Rocky Linux | 8.4 - 8.10 | N/A | N/A | No | Yes |
| Rocky Linux | 9.0 - 9.7 | N/A | N/A | No | Yes |
| Rocky Linux | 10.0 - 10.1 | N/A | N/A | No | Yes |
| SLES | 12 SP5 | BYOL | PAYG | Yes | No |
| SLES | 12 SP5 SAP | BYOL | PAYG | No | No |
| SLES | 15 SP5 - 15 SP7 | BYOL | PAYG | Yes | Yes |
| SLES | 15 SP5 - 15 SP7 SAP | BYOL | PAYG | No | No |
| SLES | 16 | BYOL | PAYG | Yes | Yes |
| SLES | 16 SAP | BYOL | PAYG | No | No |
| Ubuntu | 22.04 | N/A | N/A | Yes | Yes |
| Ubuntu | 24.04 | N/A | N/A | Yes | Yes |
| Ubuntu | 26.04 | N/A | N/A | Yes | Yes |
| Windows Server (Essentials, Standard, and Datacenter) | 2016 | PAYG | BYOL (footnote 1) | Yes | N/A |
| Windows Server (Essentials, Standard, and Datacenter) | 2019 | PAYG | BYOL (footnote 1) | Yes | N/A |
| Windows Server (Essentials, Standard, and Datacenter) | 2022 | PAYG | N/A | Yes | N/A |
| Windows Server (Essentials, Standard, and Datacenter) | 2025 | PAYG | N/A | No | N/A |

### Azure source

| OS | Version | Default license | License option | BIOS to UEFI | Arm |
|---|---|---|---|---|---|
| AlmaLinux | 8.3 - 8.10 | N/A | N/A | Yes | Yes |
| AlmaLinux | 9.0 - 9.8 | N/A | N/A | Yes | Yes |
| AlmaLinux | 10.0 - 10.2 | N/A | N/A | No | Yes |
| CentOS | Stream 9 | N/A | N/A | Yes | No |
| CentOS | Stream 10 | N/A | N/A | Yes | No |
| Debian | 11.0 - 11.7 | N/A | N/A | Yes | Yes |
| Debian | 12.0 - 12.10 | N/A | N/A | Yes | Yes |
| Debian | 13.0 - 13.2 | N/A | N/A | Yes | Yes |
| RHEL | 7.9 | PAYG | PAYG with ELS | Yes | No |
| RHEL | 7.9 SAP | PAYG | PAYG with ELS | No | No |
| RHEL | 8.0 - 8.10 | PAYG | PAYG | Yes | Yes |
| RHEL | 8.0 - 8.10 SAP | PAYG | PAYG | No | No |
| RHEL | 9.0 - 9.7 | PAYG | PAYG | Yes | Yes |
| RHEL | 9.0 - 9.7 SAP | PAYG | PAYG | No | No |
| RHEL | 10.0 - 10.2 | PAYG | PAYG | Yes | Yes |
| RHEL | 10.0 - 10.2 SAP | PAYG | PAYG | No | No |
| Rocky Linux | 8.4 - 8.10 | N/A | N/A | No | Yes |
| Rocky Linux | 9.0 - 9.7 | N/A | N/A | No | Yes |
| Rocky Linux | 10.0 - 10.1 | N/A | N/A | No | Yes |
| SLES | 12 SP5 | BYOL | PAYG | Yes | No |
| SLES | 12 SP5 SAP | BYOL | PAYG | No | No |
| SLES | 15 SP5 - 15 SP7 | BYOL | PAYG | Yes | Yes |
| SLES | 15 SP5 - 15 SP7 SAP | BYOL | PAYG | No | No |
| SLES | 16 | BYOL | PAYG | Yes | Yes |
| SLES | 16 SAP | BYOL | PAYG | No | No |
| Ubuntu | 22.04 | N/A | N/A | Yes | Yes |
| Ubuntu | 24.04 | N/A | N/A | Yes | Yes |
| Ubuntu | 26.04 | N/A | N/A | Yes | Yes |
| Windows Server (Essentials, Standard, and Datacenter) | 2016 | PAYG | BYOL (footnote 1) | Yes | N/A |
| Windows Server (Essentials, Standard, and Datacenter) | 2019 | PAYG | BYOL (footnote 1) | Yes | N/A |
| Windows Server (Essentials, Standard, and Datacenter) | 2022 | PAYG | N/A | Yes | N/A |
| Windows Server (Essentials, Standard, and Datacenter) | 2025 | PAYG | N/A | No | N/A |

### Image import

| OS | Version | Default license | License option | BIOS to UEFI | Arm |
|---|---|---|---|---|---|
| AlmaLinux | 8.3 - 8.10 | N/A | N/A | Yes | Yes |
| AlmaLinux | 9.0 - 9.8 | N/A | N/A | Yes | Yes |
| AlmaLinux | 10.0 - 10.2 | N/A | N/A | No | Yes |
| CentOS | Stream 9 | N/A | N/A | Yes | No |
| CentOS | Stream 10 | N/A | N/A | Yes | No |
| Debian | 11.0 - 11.7 | N/A | N/A | Yes | Yes |
| Debian | 12.0 - 12.10 | N/A | N/A | Yes | Yes |
| Debian | 13.0 - 13.2 | N/A | N/A | Yes | Yes |
| RHEL | 7.9 | BYOL | PAYG with ELS | Yes | No |
| RHEL | 7.9 SAP | BYOL | PAYG with ELS | No | No |
| RHEL | 8.0 - 8.10 | BYOL | PAYG | Yes | Yes |
| RHEL | 8.0 - 8.10 SAP | BYOL | PAYG | No | No |
| RHEL | 9.0 - 9.7 | BYOL | PAYG | Yes | Yes |
| RHEL | 9.0 - 9.7 SAP | BYOL | PAYG | No | No |
| RHEL | 10.0 - 10.2 | BYOL | PAYG | Yes | Yes |
| RHEL | 10.0 - 10.2 SAP | BYOL | PAYG | No | No |
| Rocky Linux | 8.4 - 8.10 | N/A | N/A | No | Yes |
| Rocky Linux | 9.0 - 9.7 | N/A | N/A | No | Yes |
| Rocky Linux | 10.0 - 10.1 | N/A | N/A | No | Yes |
| SLES | 12 SP5 | BYOL | PAYG | Yes | No |
| SLES | 12 SP5 SAP | BYOL | PAYG | No | No |
| SLES | 15 SP5 - 15 SP7 | BYOL | PAYG | Yes | Yes |
| SLES | 15 SP5 - 15 SP7 SAP | BYOL | PAYG | No | No |
| SLES | 16 | BYOL | PAYG | Yes | Yes |
| SLES | 16 SAP | BYOL | PAYG | No | No |
| Ubuntu | 22.04 | N/A | N/A | Yes | Yes |
| Ubuntu | 24.04 | N/A | N/A | Yes | Yes |
| Ubuntu | 26.04 | N/A | N/A | Yes | Yes |
| Windows Server (Essentials, Standard, and Datacenter) | 2016 | PAYG | BYOL (footnote 1) | Yes | N/A |
| Windows Server (Essentials, Standard, and Datacenter) | 2019 | PAYG | BYOL (footnote 1) | Yes | N/A |
| Windows Server (Essentials, Standard, and Datacenter) | 2022 | PAYG | N/A | Yes | N/A |
| Windows Server (Essentials, Standard, and Datacenter) | 2025 | PAYG | N/A | No | N/A |

### Operating systems supported by partners

| OS | Version | Default license | License option | BIOS to UEFI | Arm | Comments |
|---|---|---|---|---|---|---|
| Oracle Linux | 6.0 - 6.7 | BYOL | N/A | No | No | Requires kernel-uek version of at least 4.1.12-37.4.1 |
| Oracle Linux | 6.8 - 6.10 | BYOL | N/A | No | No | |
| Oracle Linux | 7.0 - 7.9 | BYOL | N/A | No | No | |
| Oracle Linux | 8.0 - 8.10 | BYOL | N/A | No | Yes | |
| Oracle Linux | 9.0 - 9.7 | BYOL | N/A | No | Yes | |
| Oracle Linux | 10.0 - 10.1 | BYOL | N/A | No | Yes | |

### Operating systems with migration support only

| OS | Version | Default license | License option | BIOS to UEFI | Arm | Comments |
|---|---|---|---|---|---|---|
| CentOS | 6.0 - 6.10 | N/A | N/A | No | No | |
| CentOS | 7.0 - 7.9 | N/A | N/A | Yes | No | |
| CentOS | 8.0 - 8.5 | N/A | N/A | Yes | No | |
| CentOS | Stream 8 | N/A | N/A | Yes | No | |
| Debian | 8.0 - 8.11 | N/A | N/A | No | No | |
| Debian | 9.0 - 9.13 | N/A | N/A | No | No | |
| Debian | 10.0 - 10.13 | N/A | N/A | No | No | |
| RHEL | 6.0 - 6.10 | BYOL | N/A | No | No | |
| RHEL | 7.0 - 7.8 | BYOL | N/A | No | No | |
| RHEL | 7.0 - 7.8 SAP | BYOL | N/A | No | No | |
| SLES | 11 SP3 - SP4 | BYOL | N/A | No | No | |
| SLES | 12 SP2 - 12 SP4 | BYOL | N/A | No | No | |
| SLES | 12 SP2 - 12 SP4 SAP | BYOL | N/A | No | No | |
| SLES | 15 - 15 SP4 | BYOL | N/A | Yes | No | |
| SLES | 15 - 15 SP4 SAP | BYOL | N/A | No | No | |
| Ubuntu | 14.04 | N/A | N/A | No | No | |
| Ubuntu | 16.04 | N/A | N/A | No | No | |
| Ubuntu | 18.04 | N/A | N/A | No | Yes | |
| Ubuntu | 20.04 | N/A | N/A | No | Yes | |
| Windows Client | 7 SP1 (x86 and x64) | BYOL | N/A | No | N/A | |
| Windows Client | 8 (x86 and x64) | BYOL | N/A | No | N/A | |
| Windows Client | 8.1 (x86 and x64) | BYOL | N/A | No | N/A | |
| Windows Client | 10 (x86 and x64) | BYOL | N/A | No | N/A | |
| Windows Client | 11 (x86 and x64) | BYOL | N/A | No | N/A | |
| Windows Server (Essentials, Standard, and Datacenter) | 2008 R2 | PAYG | BYOL | No | N/A | EoL; see Notes |
| Windows Server (Essentials, Standard, and Datacenter) | 2012 | PAYG | BYOL | Yes | N/A | EoL; see Notes |
| Windows Server (Essentials, Standard, and Datacenter) | 2012 R2 | PAYG | BYOL | Yes | N/A | EoL; see Notes |

## Notes

- Applies to Migrate to Virtual Machines documentation version 5.0. Only 64-bit x86 VMs for Linux (all flavours) and Windows Server are supported ("supports the migration of 64-bit x86 VMs for Linux (all flavours) and Windows Server operating systems only").
- Table columns: default license, license option, BIOS to UEFI conversion supported (see the migrating-vms page, `#convert-bios-to-uefi`), and Arm supported where the source has the column (not for the VMware source). PAYG = pay as you go; BYOL = bring your own license; N/A as in the source. The image import table differs from the Azure table only in the default license of RHEL (BYOL instead of PAYG), and the AWS table adds Amazon Linux 2.
- Partner-supported operating systems (Oracle Linux): importing images and migrating VMs are supported; contact the Migrate to Virtual Machines support team for assistance (the BIOS to UEFI column links to the 17 January 2024 release note). Migration-support-only operating systems have reached end of life or are not officially supported on Google Cloud: you can migrate them, but not all Compute Engine features might be supported; contact the support team for assistance (Compute Engine operating system details: https://docs.cloud.google.com/compute/docs/images/os-details).
- AWS: to migrate a VM running Amazon Linux 2, Migrate to Virtual Machines first converts Amazon Linux 2 to Rocky Linux 8 and then completes the migration (available as an experimental feature, https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrate-aws-linux2). To request support for any operating system, contact m2vm-os-support-request@google.com.
- RHEL 7.9 license option "PAYG with ELS": see Append RHEL ELS licenses (https://docs.cloud.google.com/compute/docs/images/premium/rhel/appending-els-licenses). Footnote 1 for Windows Server 2016 / 2019 BYOL: see Bring Your Own License (BYOL) for Microsoft Licensing (https://docs.cloud.google.com/compute/docs/instances/windows/ms-licensing#byol).
- Windows Server 2008 R2, 2012 and 2012 R2 comment (source): "The Windows 2008 R2, 2012, and 2012 R2 servers have reached end-of-life (EoL). Google Cloud provides limited support for these operating systems. You can upgrade these servers post-migration." In-place upgrade: https://docs.cloud.google.com/compute/docs/tutorials/performing-in-place-upgrade-windows-server.
- Licensing: Compute Engine supports PAYG and BYOL; the default license type for migrated VMs is assigned by Migrate to Virtual Machines based on the migrated OS; if the OS supports several types you can change it when you configure the target Compute Engine instance. Some OS types (CentOS, Debian) do not support a license; others (Windows Client) only support one.
- Encrypted disks: software encrypted disks are not supported because they cannot be read without a key; specifically Windows 10 and later systems that use BitLocker drive encryption cannot be migrated.
- Machine series: migrating to Compute Engine 1st, 2nd, 3rd and 4th generation machine series is supported; bare metal instances and machine types are not. 3rd generation series such as C3, H3 and M3 require NVMe and gVNIC drivers that some older operating systems lack; if a migrating VM's OS does not support gVNIC or NVMe, Migrate to Virtual Machines blocks you from selecting an incompatible 3rd generation machine series.
- Guest environment: security features such as SELinux, anti-viruses and firewalls may interfere with the agents and services installed during migration; follow "Loaded services for the guest environment" if needed.
- Oracle Linux (image import, no extra cost): Google Cloud supports Oracle Linux VMs on Compute Engine as part of support packages (Compute Engine capabilities and generic Linux support); for Oracle-specific issues consult community resources or Oracle. Import the Oracle Linux Cloud Images published by Oracle or images mimicking their configuration.
  - gVNIC: supported but not configured on UEK7 kernel images (Oracle Linux 8 and 9); Migrate to Virtual Machines installs `kernel-uek-modules-extra` during OS adaptation, so do not enable Skip OS adaptations on image import if you need gVNIC. Not supported on UEK6 (Oracle Linux 7 and 8), UEK5 (Oracle Linux 7 only) and UEK4 (Oracle Linux 6, extended support only); switch to Oracle Linux 8 or 9 with UEK7 or RHCK.
  - IDPF: needed for certain Compute Engine bare metal machine series; not supported on UEK kernels or Oracle Linux 6 or 7 RHCK images; introduced in Oracle Linux 8.10.1.\* and 9.4.\* (use RHCK). Image import does not set the IDPF value in `guestOsFeatures`; create a new image with `gcloud compute images create` from the imported image and add the IDPF value with the `--guest-os-features` flag.
  - UEFI boot is required for features such as Shielded VMs; if the UEFI bootloader is configured incorrectly the boot falls back to BIOS. Test applications that depend on guest environment features: alias IP ranges, startup script order, Persistent Disk device names or symlinks, automatic root partition expansion.
- Adapted from the official docs: the gcloud 593.0.0 help example for `image-imports create` wraps the value as `--target-project=projects/my-project/locations/global/\` followed by a line starting `targetProjects/my-target-project`; it is joined on one line above.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/migration/vms/image-imports/create (gcloud 593.0.0 help)
- Corrected from the official docs: the source writes "`gcloud compute image create`" and "`guest-os-feautres`" (Oracle Linux IDPF item). The gcloud 593.0.0 command is `gcloud compute images create IMAGE_NAME` with the flag `--guest-os-features=[GUEST_OS_FEATURE,...]`, whose values include `IDPF` (`gcp-compute`, `gcloud compute images create`).
- Distance: Compute Engine OS details and machine series in `gcp-compute`.
- Source inconsistency: the source says "Migrate to Virtual Machines supports the migration of 64-bit x86 VMs for Linux (all flavours) and Windows Server operating systems only.", while its AWS, Azure and image import tables have an Arm column (for example AlmaLinux 8.3 - 8.10: Arm "Yes" for AWS) and the image import page (https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/image_import) says "Arm is supported in regions where Arm machines are available." The text states both.
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/discover/supported-os-versions (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrate-aws-linux2 (Amazon Linux 2 conversion; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-a-vmware-source.md](./create-a-vmware-source.md)
- [create-an-azure-source.md](./create-an-azure-source.md)
- [migration-strategy.md](./migration-strategy.md)
