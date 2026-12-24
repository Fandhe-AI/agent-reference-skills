---
source: https://docs.cloud.google.com/sap/docs/sap-hana-with-gcnv
---

# SAP HANA file server options and Google Cloud NetApp Volumes

File server options for SAP HANA on Google Cloud (Filestore and Google Cloud NetApp Volumes), the planning guidance for NetApp Volumes (certified service levels, regions, protocols, sizing) and the procedure that replaces the block storage of `/hana/data` and `/hana/log` of a scale-up workload with NetApp Volumes. For a scale-out workload, repeat the procedure for all nodes.

## Signature / Usage

### Before you begin

- Review the Compute Engine machine types and the SAP HANA workload types for which SAP has certified NetApp Volumes (the table in "Certified Compute Engine machine types for SAP HANA", `https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide#certified-vms`).
- Deploy an SAP HANA workload on Linux on SAP-certified machine types, with Hyperdisk or Persistent Disk volumes for `/hana/data` and `/hana/log`. You can use the Terraform configurations from Google Cloud (`https://docs.cloud.google.com/sap/docs/tf-for-sap#supported_sap_solutions`).
- Review the planning guidance below.

### Planning guidance for NetApp Volumes

- File server options for SAP HANA are Filestore and Google Cloud NetApp Volumes (see "File sharing solutions for SAP on Google Cloud", `https://docs.cloud.google.com/sap/docs/filers-for-sap`).
- Filestore: for `/hana/shared` in a single-zone scale-out configuration, use the Filestore Basic service tier (designed for zonal resources). Where more resilience is required, use Filestore Regional (formerly Enterprise).
- NetApp Volumes can create an NFS file system for SAP HANA scale-up systems.
- To host `/hana/data` and `/hana/log` you must use the Premium or Extreme service level of NetApp Volumes with an SAP-certified machine type. To find the certified machine types: in "Certified solutions and machine types" select **SAP HANA**, click **Expand all**, and look for machine types where NetApp Volumes is listed in the **Certified block storage** column.
- Deploy the NetApp Volumes volumes in the region where your SAP HANA workload runs.
- You can use the Premium service level to host `/hana/shared` only when a separate NetApp Volumes volume hosts `/hana/data` and `/hana/log`.
- NFSv3 and NFSv4.1 are supported with SAP HANA. For volumes that need to support multiple TCP connections, use NFSv3.
- For best performance with systems that need more than 1 TB of storage, deploy `/hana/data` and `/hana/log` on separate volumes. Size `/hana/data` to the greater of 1.5 times the memory of the instance or 4 TB; provisioning more space can increase SAP HANA start time. Adjust volume sizes to your throughput requirements ("Volume performance sizing").

### Deploy NetApp Volumes

1. Create volumes of NetApp Volumes to host `/hana/data` and `/hana/log` ("Create a volume").
2. Mount the volumes to a temporary mount point with the following settings:

   ```bash
   mount -t nfs -o rw,bg,hard,timeo=600,vers=NFS_VERSION,rsize=262144,wsize=262144,tcp,nconnect=16,noatime,nodiratime,sec=sys server:path mountpoint
   ```

   Replace `NFS_VERSION` with the NFS version: Google Cloud recommends NFSv4.1 (`4.1`); NFSv3 (`3`) is also possible. For database persistence set `rsize=262144` and `wsize=262144` to optimize random I/O latency and prevent head-of-line blocking. For directories such as `/hana/shared` and `/sapmnt`, the standard mount defaults are sufficient.
3. On the compute instance, stop the SAP HANA database and related services that use the Hyperdisk or Persistent Disk volumes that host `/hana/data` and `/hana/log`.
4. Copy the contents of those disk volumes to the NetApp Volumes volumes.
5. As root, unmount the old `/hana/data` and `/hana/log` file systems and the temporary mount points of step 2 (`umount`; if the old volumes are LVM volumes, also deactivate their volume groups with `vgchange -an VG_NAME`), remove the old disks' entries from `/etc/fstab`, then detach the Hyperdisk or Persistent Disk volumes from the instance ("Detach a non-boot disk from an instance").
6. Remount the volumes to the permanent mount points by updating `/etc/fstab`:

   ```bash
   server:path   /mountpoint   nfs   vers=NFS_VERSION,hard,tcp,timeo=600,rsize=262144,wsize=262144,nconnect=16,noatime,nodiratime,sec=sys,_netdev   0 0
   ```

   Replace `NFS_VERSION` with the NFS version (`4.1` recommended, or `3`). Then, as root, mount the entries with `mount -a` and confirm with `df -h /hana/data /hana/log` that the NetApp Volumes volumes are mounted at the permanent mount points before you restart SAP HANA.
7. To optimize performance, update the `fileio` category in the SAP HANA `global.ini` with the parameters in the table below.
8. Save your changes.
9. Restart the SAP HANA database.
10. After confirming that everything works as expected, delete the detached Hyperdisk or Persistent Disk volumes to avoid charges for them.

## Options / Props

### Minimum NetApp Volumes volume sizes

| SAP HANA directory | Minimum size |
| --- | --- |
| `/hana/data` | 1 TB |
| `/hana/log` | 2.5 TB |
| `/hana/shared` | 4 TB |
| `/hanabackup` | The minimum size is determined by your backup strategy. |

### `global.ini` `fileio` parameters for NetApp Volumes

| Parameter | Value |
| --- | --- |
| `async_read_submit` | `on` |
| `async_write_submit_active` | `on` |
| `async_write_submit_blocks` | `all` |
| `max_parallel_io_requests` | `128` |
| `max_parallel_io_requests[data]` | `128` |
| `max_parallel_io_requests[log]` | `128` |
| `num_completion_queues` | `4` |
| `num_completion_queues[data]` | `4` |
| `num_completion_queues[log]` | `4` |
| `num_submit_queues` | `8` |
| `num_submit_queues[data]` | `8` |
| `num_submit_queues[log]` | `8` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-with-gcnv (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0) for the file server options and sizing guidance.
- Source inconsistency: the planning guide recommends NFSv3 for volumes that need to support multiple TCP connections, while the NetApp Volumes guide recommends NFSv4.1 and sets `nconnect=16` in its mount options. Both are kept as written.
- This procedure stops SAP HANA, copies data and detaches and deletes disks on a production SAP system (step 10 deletes the old disks): try it in a non-production environment first and delete the detached disks only after you have confirmed that the system works as expected.
- Hyperdisk and Persistent Disk usage here are covered in `hana-disk-storage.md`; NetApp Volumes itself (service levels, regions, volume creation) belongs to the `gcp-storage` skill; Filestore also belongs to `gcp-storage`.
- The source also links the NetApp Volumes "Supported regions" page for regional availability.
- The next step the source links is the SAP HANA operations guide (`https://docs.cloud.google.com/sap/docs/sap-hana-operations-guide`).
- Adapted from the official docs: the source goes from copying the data to detaching the disks, and from editing `/etc/fstab` to restarting SAP HANA. The unmount (and `vgchange -an` for LVM volumes), the removal of the old fstab entries, `mount -a` and the `df -h` check are added so that no mounted file system is detached and SAP HANA starts on the NFS volumes.

## Related

- [hana-disk-storage.md](./hana-disk-storage.md)
- [hana-architectures-automation.md](./hana-architectures-automation.md)
