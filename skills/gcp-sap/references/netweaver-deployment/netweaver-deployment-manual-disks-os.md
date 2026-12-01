---
source: https://docs.cloud.google.com/sap/docs/netweaver-deployment-linux-manual
---

# SAP NetWeaver manual VM deployment: format disks and prepare the operating system

After connecting to the VM, format and mount the SAP disks and the swap disk (Linux, with LVM and `xfs`) or format the disks in Server Manager and configure the pagefile (Windows), then prepare the operating system according to the relevant SAP notes. The Windows guide also describes a 3-tier scale-out system.

## Signature / Usage

### Linux: format and mount the SAP disk drives

The steps format and mount the `/usr/sap` disk. For other disks, such as `/sapmnt` or `/backup`, replace the `usrsap` and `/usr/sap` volume and mount point identifiers with those of the disk. Repeat for each additional disk.

1. Switch to super user:

   ```bash
   sudo su -
   ```

2. Create a physical volume for the disk:

   ```bash
   pvcreate /dev/disk/by-id/google-[DISK]
   ```

3. Create a volume group:

   ```bash
   vgcreate vg_usrsap /dev/disk/by-id/google-[DISK]
   ```

4. Create a logical volume:

   ```bash
   lvcreate -l 100%FREE -n vol vg_usrsap
   ```

5. Format the disk with a single `xfs` file system and no partition table:

   ```bash
   mkfs -t xfs /dev/vg_usrsap/vol
   ```

6. Update the file system table `fstab` (the `nofail` option lets the instance continue to boot even if the disk is not present, for example after a boot disk snapshot is used to create an instance without persistent disks):

   ```bash
   echo "/dev/vg_usrsap/vol /usr/sap xfs defaults,discard,nofail 0 2" >>/etc/fstab
   ```

7. Create a mount point, mount the disk and confirm it is mounted:

   ```bash
   mkdir -p /usr/sap
   ```

   ```bash
   mount -a
   ```

   ```bash
   df -h
   ```

### Linux: format and mount the swap disk

```bash
pvcreate /dev/disk/by-id/google-[DISK]
```

```bash
vgcreate vg_swap /dev/disk/by-id/google-[DISK]
```

```bash
lvcreate -l 100%FREE -n vol vg_swap
```

```bash
mkswap /dev/vg_swap/vol
```

```bash
echo "/dev/vg_swap/vol none swap defaults,nofail 0 2" >>/etc/fstab
```

```bash
swapon /dev/vg_swap/vol
```

### Linux: prepare the operating system

After creating the VM, consult the SAP notes on installation and make sure the system includes the software components they specify:

- [2578899 - SUSE Linux Enterprise Server 15: Installation Note](https://launchpad.support.sap.com/#/notes/2578899)
- [1984787 - SUSE LINUX Enterprise Server 12: Installation notes](https://launchpad.support.sap.com/#/notes/1984787)
- [3562909 - Red Hat Enterprise Linux 10.x: Installation and Configuration](https://me.sap.com/notes/3562909)
- [3108316 - Red Hat Enterprise Linux 9.x: Installation and Configuration](https://me.sap.com/notes/3108316)
- [2772999 - Red Hat Enterprise Linux 8.x: Installation and Configuration](https://me.sap.com/notes/2772999)
- [2002167 - Red Hat Enterprise Linux 7.x: Installation and Upgrade](https://me.sap.com/notes/2002167)

Before installing any SAP software on RHEL for SAP 9.x, additional packages must be installed, especially `chkconfig` and `compat-openssl11`. They are installed automatically if you use a Compute Engine-provided image.

### Windows: format the disks and configure the OS

In Server Manager select **File and Storage Services > Disks**, right-click the first disk and choose **New Volume** to open the **New Volume Wizard**. Optionally pick a drive letter (for example `S` for the SAP disk, `P` for the pagefile disk), enter a meaningful volume label (such as `SAP` or `Pagefile`) on the **File System Settings** panel, accept the other defaults and repeat for the additional disks. Then prepare the operating system:

- If your configuration calls for it, join the Windows Server OS to a domain.
- Configure the High Performance power plan.
- Add Windows firewall rules to enable access to SAP NetWeaver from a remote connection.
- Calculate the page file size with SAP note [1518419: Page file and virtual memory required by the SAP system](https://me.sap.com/notes/1518419) and Configure the Windows Pagefile (https://help.sap.com/saphelp_nw73ehp1/helpdata/EN/4d/0b7b6d277f5ca8e10000000a42189e/content.htm).

### Windows: 3-tier scale-out system

Deploying each VM of a 3-tier system is very similar to the example; deploy all VMs in the same zone: a primary VM running the SAP NetWeaver application server (AS) and ABAP central services (it also hosts a shared file system containing the shared profile, which must be accessible from every VM running SAP NetWeaver), additional VMs running the AS for scaling, and a VM dedicated to the central database.

1. Create the VM that hosts the database and install the database (already installed if you used a Compute Engine image that includes SQL Server).
2. Create the primary instance: run SWPM on the first NetWeaver VM, install central services, install the AS, and point to the existing database.
3. Create additional instances: run SWPM on each additional VM, install the AS, point to the existing database, and point to the network share that contains the profiles and is managed by the primary instance.

## Options / Props

| Item | Linux | Windows |
| --- | --- | --- |
| Swap / paging | Swap disk, minimum recommended 24 GB (`vg_swap`, `mkswap`, `swapon`) | Pagefile disk, minimum recommended 24 GB |
| File system | `xfs` on LVM (`pvcreate`, `vgcreate`, `lvcreate`, `mkfs -t xfs`) | Server Manager New Volume Wizard |
| Persistent mount | `/etc/fstab` with `nofail` | Drive letter chosen in the wizard |
| Platform notes | SAP notes 2578899, 1984787, 3562909, 3108316, 2772999, 2002167 | SAP note 1518419 |

## Notes

- Earlier versions of IBM Db2 do not support the `xfs` file system; for the Db2-supported file systems see SAP Note [405827 - Linux: Recommended file systems](https://launchpad.support.sap.com/#/notes/405827).
- Windows: Microsoft recommends that SQL Server data and log disks be formatted as 64 KB, but Google Cloud persistent disk technology aligns better with 32 KB; the 32 KB size also decreases the number of disk operations that count toward the persistent disk I/O limit.
- `pvcreate`, `mkfs` and `mkswap` destroy existing data on the disk they are run against; use them only on newly created blank disks. These commands run as root; test them on a non-production VM first.
- The source's example `df -h` output and the Console screenshots are omitted.
- Compute Engine persistent disks are covered by the `gcp-compute` skill.
- Source: https://docs.cloud.google.com/sap/docs/netweaver-deployment-linux-manual (Linux, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/netweaver-deployment-windows-manual (Windows, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [netweaver-deployment-manual-vm.md](./netweaver-deployment-manual-vm.md)
- [netweaver-deployment-manual-database.md](./netweaver-deployment-manual-database.md)
