---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-with-standby-nodes-manual-config-sles
---

# SAP HANA scale-out with standby hosts on SLES (manual): disks and LVM for the storage manager

In a scale-out system with host auto-failover, `/usr/sap` stays permanently mounted locally on each host, while the production paths `/hana/data` and `/hana/log` are managed dynamically by the storage manager for SAP HANA (`gceStorageClient`). It requires the volume groups (VG) and logical volumes (LV) of `/hana/data` and `/hana/log` to be formatted and initialized first, then unmounted and deactivated, so its scripts can attach, activate and mount the block volumes on whichever node holds the partition during database initialization or a failover.

## Signature / Usage

### Master node and worker nodes

On the master node:

1. Identify the disk device names of the Google Cloud storage volumes (symlinks such as `google-hana-scaleout-w-failover-data00001`) and note those for `/hana/data`, `/hana/log` and `/usr/sap`:

```bash
sudo ls -l /dev/disk/by-id/google-*
```

2. Define environment variables for the disk paths. Replace `USR_SAP_DISK_NAME`, `HANA_DATA_DISK_NAME` and `HANA_LOG_DISK_NAME` with the names of the disks created for `/usr/sap`, `/hana/data` and `/hana/log` on the master node, and `SID` with the SID of the scale-out system:

```bash
DISK_USRSAP="/dev/disk/by-id/google-USR_SAP_DISK_NAME"
DISK_DATA="/dev/disk/by-id/google-HANA_DATA_DISK_NAME"
DISK_LOG="/dev/disk/by-id/google-HANA_LOG_DISK_NAME"
SAPHANA_SID="SID"
```

3. Create and format the logical volume for `/hana/data`:

Adapted (not in the official docs): the shell variables are quoted (`"${...}"`) to prevent word splitting and pathname expansion.

```bash
sudo pvcreate "${DISK_DATA}"
sudo vgcreate vg_hana_data "${DISK_DATA}"
sudo lvcreate -l 100%FREE -n data vg_hana_data
sudo mkfs.xfs /dev/vg_hana_data/data
```

4. Create and format the logical volume for `/hana/log`:

Adapted (not in the official docs): the shell variables are quoted (`"${...}"`) to prevent word splitting and pathname expansion.

```bash
sudo pvcreate "${DISK_LOG}"
sudo vgcreate vg_hana_log "${DISK_LOG}"
sudo lvcreate -l 100%FREE -n log vg_hana_log
sudo mkfs.xfs /dev/vg_hana_log/log
```

5. Mount the logical volumes and update their ownership:

```bash
sudo mkdir -p /hana/data /hana/log
sudo mount -t xfs -o logbsize=256k /dev/vg_hana_data/data /hana/data
sudo mount -t xfs -o logbsize=256k /dev/vg_hana_log/log /hana/log
sudo chown -R 900:79 /hana/data /hana/log
sudo chmod -R 755 /hana/data /hana/log
```

6. Format and mount the `/usr/sap` directory (run these in order; the source lists them as seven sub-steps). Initialize the raw disk as an LVM physical volume (PV):

Adapted (not in the official docs): the shell variables are quoted (`"${...}"`) to prevent word splitting and pathname expansion.

```bash
sudo pvcreate "${DISK_USRSAP}"
```

Combine the PV into a dedicated volume group (VG) for `/usr/sap`:

Adapted (not in the official docs): the shell variables are quoted (`"${...}"`) to prevent word splitting and pathname expansion.

```bash
sudo vgcreate vg_hana_usrsap "${DISK_USRSAP}"
```

Allocate 100% of the space to a logical volume (LV) named `usrsap`:

```bash
sudo lvcreate -l 100%FREE -n usrsap vg_hana_usrsap
```

Format the volume with the XFS file system:

```bash
sudo mkfs.xfs /dev/vg_hana_usrsap/usrsap
```

Create the local anchor directory if it does not exist:

```bash
sudo mkdir -p /usr/sap
```

Append a permanent entry to `/etc/fstab`:

```bash
echo "/dev/vg_hana_usrsap/usrsap /usr/sap xfs defaults,nofail,logbsize=256k 0 2" | sudo tee -a /etc/fstab
```

Refresh the system mount engine and mount the disk immediately:

```bash
sudo systemctl daemon-reload && sudo mount -a
```

7. Unmount and deactivate the logical volumes so that the storage manager can control them. Flush pending data, unmount, and take the volume groups offline:

```bash
sudo sync
```

```bash
sudo umount /hana/log
sudo umount /hana/data
```

```bash
sudo vgchange -a n vg_hana_data
sudo vgchange -a n vg_hana_log
```

8. Because the logical volumes were unmounted, the paths `/hana/data/SID` and `/hana/log/SID` vanished from the root partition view. Recreate them as empty baseline folders to avoid problems during the SAP HANA installation:

Adapted (not in the official docs): the shell variables are quoted (`"${...}"`) to prevent word splitting and pathname expansion.

```bash
sudo mkdir -p "/hana/data/${SAPHANA_SID}" "/hana/log/${SAPHANA_SID}"
```

Repeat the previous steps (format and mount `/hana/data`, `/hana/log` and `/usr/sap`) on all worker nodes of the scale-out system.

### Standby nodes

On every standby node only the `/usr/sap` disk is initialized and mounted. Identify the disk name (the standby node's `/usr/sap` disk, for example `...-w4-usrsap00001`):

```bash
sudo ls -l /dev/disk/by-id/google-*
```

```text
~ # ls -l /dev/disk/by-id/google-*
lrwxrwxrwx 1 root root  9 Jun  5 20:53 /dev/disk/by-id/google-hana-scaleout-w-failoverw4-usrsap00001 -> ../../sdd
```

Define the variables (replace `USR_SAP_DISK_NAME_ON_STANDBY_NODE` with the disk name noted above):

```bash
DISK_USRSAP="/dev/disk/by-id/google-USR_SAP_DISK_NAME_ON_STANDBY_NODE"
SAPHANA_SID="SID"
```

Format and mount `/usr/sap`:

```bash
sudo pvcreate /dev/disk/by-id/google-USR_SAP_DISK_NAME_ON_STANDBY_NODE
sudo vgcreate vg_hana_usrsap /dev/disk/by-id/google-USR_SAP_DISK_NAME_ON_STANDBY_NODE
sudo lvcreate -l 100%FREE -n usrsap vg_hana_usrsap
sudo mkfs.xfs /dev/vg_hana_usrsap/usrsap
sudo mkdir -p /usr/sap
echo "/dev/vg_hana_usrsap/usrsap /usr/sap xfs defaults,nofail,logbsize=256k 0 2" | sudo tee -a /etc/fstab
sudo systemctl daemon-reload && sudo mount -a
```

Recreate the empty mount points for the SAP HANA installation, as on the other nodes:

Adapted (not in the official docs): the shell variables are quoted (`"${...}"`) to prevent word splitting and pathname expansion.

```bash
sudo mkdir -p "/hana/data/${SAPHANA_SID}" "/hana/log/${SAPHANA_SID}"
```

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-with-standby-nodes-manual-config-sles (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- `pvcreate`, `vgcreate`, `lvcreate`, `mkfs.xfs` write to the disks named by `DISK_DATA`, `DISK_LOG`, `DISK_USRSAP` and destroy existing data on them; check the variable values (`SID`, disk names) before you run the block on each node. `vgchange -a n`, `umount` and `chown -R 900:79` change the storage of a production SAP system; test in a non-production cluster first.
- The `chown -R 900:79` values are the default `SID_LCadm` user ID (900) and `sapsys` group ID (79) of the Terraform module.
- The source's variable block for the standby node writes the placeholder as `USR_SAP_DISK_NAME_ON_STANDBY_NODE` and its text says "the disk that noted in the previous step".
- Compute Engine disks belong to the gcp-compute skill.
- Adapted from the official docs: `${DISK_DATA}`, `${DISK_LOG}`, `${DISK_USRSAP}` and `${SAPHANA_SID}` are quoted in the commands.

## Related

- [hana-scaleout-standby-manual-os-nfs.md](./hana-scaleout-standby-manual-os-nfs.md)
- [hana-scaleout-standby-manual-storage-manager.md](./hana-scaleout-standby-manual-storage-manager.md)
- [hana-scaleout-standby-manual-hana-install.md](./hana-scaleout-standby-manual-hana-install.md)
