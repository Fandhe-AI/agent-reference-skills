---
source: https://docs.cloud.google.com/sap/docs/sap-hana-operations-guide
---

# SAP HANA operations: changing Hyperdisk settings in an emergency

You can change the provisioned IOPS or throughput, or increase the size of Hyperdisk volumes once every 4 hours. This procedure replaces a disk with a new one created from a snapshot or image and is only for emergencies, when you cannot wait for the 4 hours to pass. It requires downtime.

## Signature / Usage

The rate-limited error looks like `Cannot update provisioned throughput due to being rate limited`; wait 4 hours since your last modification to retry (`https://docs.cloud.google.com/compute/docs/troubleshooting/troubleshooting-disk-full-resize#rate_limited_error_when_modifying_a_disk`). Downtime depends on the time needed to create a snapshot or image of the disk: for disks between 50 GB and 100 GB it is typically 3-4 minutes, while for disks around 500 GB it is around 10 minutes.

### 1. Stop SAP HANA

Run one of `HDB stop` or `sapcontrol -nr INSTANCE_NUMBER -function StopSystem HDB`, replacing `INSTANCE_NUMBER` with the instance number of your SAP HANA system ("Starting and Stopping SAP HANA Systems", `https://help.sap.com/docs/SAP_HANA_PLATFORM/6b94445c94ae495c83a19646e7c3fd56/19d7e465008045afb996c61a804e76f0.html?q=stop+hana&locale=en-US`).

After SAP HANA has stopped, as root unmount the filesystems on the disk you are replacing and deactivate its volume group, so that the snapshot or image is taken from an idle disk and the disk is not detached while in use. Replace `MOUNT_POINT` with the mount point shown by `lsblk` (for example `/hana/data`) and `VG_NAME` with its volume group (for example `vg_hana_data`):

Adapted (not in the official docs): the source goes straight from stopping SAP HANA to detaching the disk; the unmount and volume group deactivation are added so that mounted LVM filesystems are not detached.

```bash
sudo umount MOUNT_POINT
sudo vgchange -an VG_NAME
```

### 2. Create a snapshot or image of the existing disk

Snapshot-based backup:

```bash
gcloud compute snapshots create SNAPSHOT_NAME \
    --project=PROJECT_NAME \
    --source-disk=SOURCE_DISK_NAME \
    --source-disk-zone=ZONE \
    --storage-location=LOCATION
```

Image-based backup:

```bash
gcloud compute images create IMAGE_NAME \
    --project=PROJECT_NAME \
    --source-disk=SOURCE_DISK_NAME \
    --source-disk-zone=ZONE \
    --storage-location=LOCATION
```

### 3. Create a new disk from the snapshot or image

For Hyperdisk, specify the disk size, IOPS and throughput to meet your workload requirements ("About provisioned performance for Hyperdisk", `https://docs.cloud.google.com/compute/docs/disks/hyperdisk-performance#about-prov-perf`).

From a snapshot:

```bash
gcloud compute disks create NEW_DISK_NAME \
    --project=PROJECT_NAME \
    --type=DISK_TYPE \
    --size=DISK_SIZE \
    --zone=ZONE \
    --source-snapshot=SOURCE_SNAPSHOT_NAME \
    --provisioned-iops=IOPS \
    --provisioned-throughput=THROUGHPUT
```

From an image:

```bash
gcloud compute disks create NEW_DISK_NAME \
    --project=PROJECT_NAME \
    --type=DISK_TYPE \
    --size=DISK_SIZE \
    --zone=ZONE \
    --image=SOURCE_IMAGE_NAME \
    --image-project=IMAGE_PROJECT_NAME \
    --provisioned-iops=IOPS \
    --provisioned-throughput=THROUGHPUT
```

### 4. Detach the existing disk

```bash
gcloud compute instances detach-disk INSTANCE_NAME \
    --disk OLD_DISK_NAME \
    --zone ZONE \
    --project PROJECT_NAME
```

### 5. Attach the new disk

```bash
gcloud compute instances attach-disk INSTANCE_NAME \
    --disk NEW_DISK_NAME \
    --zone ZONE \
    --project PROJECT_NAME
```

### 6. Validate the mount points

Adapted (not in the official docs): the source only runs `lsblk` after attaching the new disk; the volume group is rescanned and activated and the filesystems are mounted (entries from `/etc/fstab`) before the check.

```bash
sudo pvscan
sudo vgscan
sudo vgchange -ay VG_NAME
sudo mount -a
lsblk
```

If the new disk is larger than the old one, the physical volume, logical volume and file system keep the old size; extend them as root (`DEVICE` is the new disk's device, `LV_NAME` the logical volume; `-r` also resizes the file system):

Adapted (not in the official docs): the source does not cover extending LVM and the file system after a size increase.

```bash
sudo pvresize /dev/DEVICE
sudo lvextend -r -l +100%FREE /dev/VG_NAME/LV_NAME
```

The output is similar to the following:

```text
NAME                    MAJ:MIN RM  SIZE RO TYPE MOUNTPOINT
...
sdd                       8:48   0    1T  0 disk
└─vg_hana_shared-shared 254:0    0 1024G  0 lvm  /hana/shared
sde                       8:64   0   32G  0 disk
└─vg_hana_usrsap-usrsap 254:3    0   32G  0 lvm  /usr/sap
sdf                       8:80   0 13.8T  0 disk
└─vg_hana_data-data     254:1    0 13.8T  0 lvm  /hana/data
sdg                       8:96   0  512G  0 disk
└─vg_hana_log-log       254:2    0  512G  0 lvm  /hana/log
```

Adapted (not in the official docs): the source has no size check on the mounted filesystems; `df -h` is added so you confirm the expected size before starting SAP HANA.

```bash
df -h MOUNT_POINT
```

### 7. Start SAP HANA

Run one of `HDB start` or `sapcontrol -nr INSTANCE_NUMBER -function StartSystem HDB`.

### 8. Validate the new disk size, IOPS and throughput

```bash
gcloud compute disks describe DISK_NAME \
    --zone ZONE \
    --project PROJECT_NAME
```

## Options / Props

### Placeholders

| Placeholder | Meaning |
| --- | --- |
| `SNAPSHOT_NAME` / `IMAGE_NAME` | Name of the snapshot or disk image that you want to create. |
| `PROJECT_NAME` | The name of your Google Cloud project. |
| `SOURCE_DISK_NAME` | The source disk used to create the snapshot or image. |
| `ZONE` | Zone of the source disk, new disk or instance to operate on. |
| `LOCATION` | Cloud Storage location, regional or multi-regional, where snapshot or image content is stored. |
| `NEW_DISK_NAME` | Name of the disk that you want to create. |
| `DISK_TYPE` | The type of disk to create. |
| `DISK_SIZE` | Size of the disk. |
| `SOURCE_SNAPSHOT` / `SOURCE_SNAPSHOT_NAME` | Source snapshot used to create the disks. |
| `SOURCE_IMAGE_NAME` | The source image to apply to the disks being created. |
| `IMAGE_PROJECT_NAME` | The project against which all image and image family references are resolved. |
| `IOPS` | Provisioned IOPS of disk to create. |
| `THROUGHPUT` | Provisioned throughput of disk to create. |
| `INSTANCE_NAME` | Name of the instance to operate on. |
| `OLD_DISK_NAME` | The disk to detach by its resource name. |
| `DISK_NAME` | Name of the disk to describe. |
| `MOUNT_POINT` / `VG_NAME` | Mount point and LVM volume group of the disk being replaced, as shown by `lsblk` (not in the source; added with the unmount and activation steps). |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-operations-guide (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the "From a snapshot" command uses `--source-snapshot=SOURCE_SNAPSHOT_NAME` but its placeholder list names `SOURCE_SNAPSHOT`; and the "From an image" placeholder list names `SOURE_IMAGE_NAME` while the command uses `SOURCE_IMAGE_NAME`. The commands are copied verbatim.
- This procedure stops SAP HANA, detaches and attaches disks and needs downtime; it runs against a production SAP system. Try it in a non-production environment first. The source keeps the old disk until you validate; it does not tell you to delete it.
- Adapted from the official docs: the source stops SAP HANA, creates the snapshot, detaches and attaches the disk, only runs `lsblk` and starts SAP HANA again, even though its `lsblk` output shows the disks as LVM volumes mounted at `/hana/data`, `/hana/log`, `/hana/shared` and `/usr/sap`. Standard Linux LVM usage is added: `umount` and `vgchange -an` before the snapshot and detach, and `pvscan` / `vgscan`, `vgchange -ay`, `mount -a` and `df -h` after the attach, before SAP HANA is started. The source does not state these commands; they assume the filesystems have `/etc/fstab` entries (for `mount -a`) and that the replaced disk holds the volume group `VG_NAME`. If a disk is not LVM-based, skip the `vgchange` commands. If `umount` reports the filesystem is busy, stop and find what uses it before continuing; do not detach a mounted disk.
- Use this procedure only in emergencies when you cannot wait 4 hours between Hyperdisk modifications.
- Compute Engine disks, snapshots, images and Hyperdisk provisioning belong to the `gcp-compute` skill.
- The source also links the gcloud reference pages for `gcloud compute disks create`, `instances detach-disk`, `instances attach-disk` and `disks describe`.
- Adapted from the official docs: the LVM and mount commands run as root (`sudo`), not as the SAP HANA administrator used to stop SAP HANA. When the new disk is larger, `pvresize` and `lvextend -r` extend the physical volume, the logical volume and the file system (lvextend(8): `-r` / `--resizefs` resizes the file system with fsadm); the source does not cover this.

## Related

- [hana-operations-admin.md](./hana-operations-admin.md)
- [hana-operations-backup-recovery.md](./hana-operations-backup-recovery.md)
