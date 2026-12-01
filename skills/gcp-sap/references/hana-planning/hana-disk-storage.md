---
source: https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide
---

# SAP HANA persistent disk storage: types, layouts, sizing and Hyperdisk performance

Planning guidance for the Hyperdisk and Persistent Disk volumes that host SAP HANA on Compute Engine: supported disk types, disk layouts, minimum sizes, size formulas, Hyperdisk performance settings, the disks that Terraform deploys by default, and optional backup disks.

## Signature / Usage

### Supported disk types

SAP HANA `/hana/data` and `/hana/log` require SSD-based persistent disks. SAP-certified SSD-based types:

- Hyperdisk types: Hyperdisk Extreme (`hyperdisk-extreme`) and Hyperdisk Balanced (`hyperdisk-balanced`). Hyperdisk Extreme provides higher maximum IOPS and throughput than SSD-based Persistent Disk and can be used for `/hana/data` and `/hana/log` when you need the highest performance. For Hyperdisk Extreme you provision IOPS, which also determines throughput; for Hyperdisk Balanced you provision IOPS and throughput.
- On Compute Engine bare metal instances such as X4, use Hyperdisk Balanced for the boot volume, `/usr/sap`, `/hana/shared` (if on its own disk) and `/hanabackup` (if backups are on a disk).
- Persistent Disk types (legacy machine types): Balanced (`pd-balanced`), Performance or SSD (`pd-ssd`) and Extreme (`pd-extreme`). Google Cloud recommends the latest machine types and Hyperdisk for performant workloads. Use Balanced Persistent Disk for the boot volume, `/usr/sap`, `/hana/shared` (own disk) and `/hanabackup`; for lower backup cost you can use Standard HDD Persistent Disk (`pd-standard`), but Balanced is faster. Balanced and SSD Persistent Disk support PD Async Replication for cross-region active-passive disaster recovery. `pd-extreme` is certified, but Hyperdisk Extreme is recommended instead; if you use it, provision it per the minimum-size guidance.

### Supported disk layouts

The suggested architecture hosts `/hana/data`, `/hana/log`, `/hana/shared` and `/usr/sap` each on Hyperdisk volumes; `/hana/data` and `/hana/log` can be hosted on more than one disk. Hyperdisk volumes are located independently from compute instances, so you can detach or move them to keep your data after you delete instances.

### Disk size formulas

Calculate disk storage from the memory of the machine type. These are the minimum sizes Google Cloud recommends (they exceed SAP minimums); you can increase sizes up to the limit of the disk type.

Scale-up systems:

- `/hana/data`: 1 x memory (the legacy-type tables below use the older formula 1.2 x memory)
- `/hana/log`: either 0.5 x memory or 512 GB, whichever is smaller
- `/hana/shared`: either 1 x memory or 1,024 GB, whichever is smaller
- `/usr/sap`: 32 GB
- `/hanabackup`: 2 x memory, optional allocation

Scale-out systems use the same formulas for `/hana/data`, `/hana/log` and `/usr/sap`. For `/hana/shared`, increase the size by 1 x memory (or 1 TB, whichever is smaller) for each four worker hosts: 1-4 workers: 1 x memory or 1 TB; 5-8: 2 x memory or 2 TB; 9-12: 3 x memory or 3 TB; 13-16: 4 x memory or 4 TB (whichever is smaller). For storage quota, total the disk sizes per disk type across all hosts (separate totals for `pd-ssd` and `pd-balanced`). For scale-out with host auto-failover, exclude only the `/hana/data` and `/hana/log` disks of the standby hosts from the capacity and quota totals: standby hosts have no `/hana/data` or `/hana/log` volumes of their own before a takeover (failover unmounts them from the failed host and mounts them on a standby), but each standby host still has its own boot disk and `/usr/sap` disk, which you include (see the Notes), and `/hana/shared` and `/hanabackup` are on a separately deployed NFS solution.

Apply any additional disk storage to the `/hana/data` volume. With SSD or Balanced Persistent Disk the minimum size can be determined by performance, not storage: an `n2-highmem-32` (256 GB memory) needs 723 GB on SSD Persistent Disk but 943 GB on Balanced Persistent Disk, with the extra 220 GB applied to the `/hana/data` disk. A 550 GB SSD or a 943 GB Balanced Persistent Disk volume provides a sustained throughput of 400 MB per second for reads and writes, the minimum.

### Hyperdisk Balanced storage configurations (interactive widget)

The performance of Hyperdisk is determined by provisioned IOPS or throughput, not size. The source presents the Hyperdisk Balanced configurations (**Simple**, **Advanced**, **Performance**) for scale-up systems in an interactive widget: **Simple** and **Advanced** cost nearly the same, with **Advanced** offering better performance through striped disks hosting `/hana/data` (added deployment and maintenance complexity); **Performance** provisions high IOPS and throughput without striped disks and is usually the costliest. For scale-out, all calculations stay the same except `/hana/shared`, which depends on the number of worker nodes (for every four worker hosts, increase by 1 x memory, or 1 TB, whichever is smaller). The configurations are initial recommendations: size and validate your workload.

### Hyperdisk performance settings

Hyperdisk provides higher maximum IOPS and throughput for `/hana/log` and `/hana/data` than other SSD-based disks, and with Hyperdisk you size only for SAP HANA storage requirements. For best performance, update the SAP HANA system properties:

- `global.ini`, `fileio` section: `num_completion_queues = 12` and `num_submit_queues = 12`
- `indexserver.ini`, `parallel` section: `tables_preloaded_in_parallel = 32`
- `indexserver.ini`, `global` section: `load_table_numa_aware = true`

Hyperdisk Extreme: the provisioned IOPS determine maximum throughput. Starting-point formula (minimum of 2500 MiB/s throughput = 256 KB per IOPS * 10,000 IOPS):

- Default deployment with separate `/hana/log` and `/hana/data` disks: data disk IOPS `maximum(10,000, size of data disk in GB * 2)`; log disk IOPS `maximum(10,000, size of log disk in GB * 2)`.
- Single disk for `/hana/data`, `/hana/log`, `/hana/shared` and `/usr/sap`: `maximum(10,000, size of data disk GB * 2) + maximum(10,000, size of log disk in GB * 2)`.

Hyperdisk Balanced: provision IOPS and throughput per the IOPS and throughput provisioning rules; for SAP HANA the minimum supported aggregate provisioned IOPS is 3000 and throughput is 400 MiB/s. The maximum IOPS depends on the machine type (see "Machine type support" in the Hyperdisk documentation).

Snippet taken from https://docs.cloud.google.com/sap/docs/sap-hana-operations-guide (operations guide, "Changing the disk settings"): the command that creates a disk from a snapshot with provisioned IOPS and throughput.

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

### Disks deployed by the Terraform automation

When you deploy with the Terraform configurations from Google Cloud, by default separate disks are deployed for `/hana/data`, `/hana/log`, `/hana/shared` and `/usr/sap` (for scale-out, `/hana/shared` is hosted by an NFS solution), and optionally a disk for `/hanabackup`. The volumes are logical volumes; the sizes can differ slightly for the same machine type. See `hana-architectures-automation.md` for the default disk types and an `lvs` example.

### Optional persistent disk storage for backups

Use Balanced Persistent Disk (`pd-balanced`) for SAP HANA backups on a disk; `pd-standard` reduces cost but Balanced gives higher throughput or concurrency. The backup volume is designed for baseline and burst throughput and to hold several backup sets. To make backups available as a regional resource for disaster recovery, use scheduled Compute Engine disk snapshots. With the Backint feature of Google Cloud's Agent for SAP you can back up directly to a Cloud Storage bucket, which makes a Persistent Disk backup volume optional.

## Options / Props

### Balanced Persistent Disk: minimum sizes (legacy machine and disk types)

If you use more than one volume for `/hana/data`, divide the `/hana/data` size equally among the volumes. The sizes assume a separate disk for each volume and use the older 1.2 x memory formula.

| Compute Engine machine type | `/hana/data` size (GB) | `/hana/log` size (GB) | `/hana/shared` size (GB) | `/usr/sap` size (GB) | Total size (GB) |
| --- | --- | --- | --- | --- | --- |
| `n1-highmem-32` | 599 | 104 | 208 | 32 | 943 |
| `n1-highmem-64` | 499 | 208 | 416 | 32 | 1,155 |
| `n1-highmem-96` | 748 | 312 | 624 | 32 | 1,716 |
| `n2-highmem-32` | 527 | 128 | 256 | 32 | 943 |
| `n2-highmem-48` | 460 | 192 | 384 | 32 | 1,068 |
| `n2-highmem-64` | 614 | 256 | 512 | 32 | 1,414 |
| `n2-highmem-80` | 768 | 320 | 640 | 32 | 1,760 |
| `n2-highmem-96` | 921 | 384 | 768 | 32 | 2,105 |
| `n2-highmem-128` | 1,036 | 432 | 864 | 32 | 2,364 |

### SSD Persistent Disk: minimum sizes (legacy machine and disk types)

| Compute Engine machine type | `/hana/data` size (GB) | `/hana/log` size (GB) | `/hana/shared` size (GB) | `/usr/sap` size (GB) | Total size (GB) |
| --- | --- | --- | --- | --- | --- |
| `n1-highmem-32` | 249 | 104 | 208 | 32 | 593 |
| `n1-highmem-64` | 499 | 208 | 416 | 32 | 1,155 |
| `n1-highmem-96` | 748 | 312 | 624 | 32 | 1,716 |
| `n2-highmem-32` | 307 | 128 | 256 | 32 | 723 |
| `n2-highmem-48` | 460 | 192 | 384 | 32 | 1,068 |
| `n2-highmem-64` | 614 | 256 | 512 | 32 | 1,414 |
| `n2-highmem-80` | 768 | 320 | 640 | 32 | 1,760 |
| `n2-highmem-96` | 921 | 384 | 768 | 32 | 2,105 |
| `n2-highmem-128` | 1,036 | 432 | 864 | 32 | 2,364 |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/sap-hana-operations-guide (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0) for the borrowed `gcloud compute disks create` snippet.
- Source inconsistency: the planning guide says that for host auto-failover "you only need to calculate the disk size for master and worker hosts. The standby hosts don't have their own `/hana/data`, `/hana/log`, and `/usr/sap` volumes" and that failover "unmounts the `/hana/data`, `/hana/log`, and `/usr/sap` volumes from the failed host and mounts on them on a standby host". The manual scale-out guide (`https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-with-standby-nodes-manual-config-sles`, see `hana-scaleout-standby-manual-lvm-disks.md`) states "On every standby node only the `/usr/sap` disk is initialized and mounted", so a standby host does have its own `/usr/sap` disk; the text above therefore excludes only the data and log disks and keeps the standby hosts' `/usr/sap` and boot disks in the totals.
- The planning guide's storage sizing table is an interactive calculator (an embedded frame) that is not collected: see https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide for it.
- Excluded pages: the one-time migration from Persistent Disk to Hyperdisk is at https://docs.cloud.google.com/sap/docs/migrate-hana-pd-to-hyperdisk, and the migration from a unified to a split disk layout is at https://docs.cloud.google.com/sap/docs/migrate-hana-fs-to-individual-disks.
- The snippet changes disk provisioning on a production SAP system; follow the full procedure in `hana-operations-disk-settings.md` (stop SAP HANA, snapshot, detach, attach) and try it in a non-production environment first. Hyperdisk IOPS / throughput / size changes are limited to once every 4 hours.
- Compute Engine disk types, Hyperdisk limits and snapshots belong to the `gcp-compute` skill; Cloud Storage buckets for backups belong to `gcp-storage`.
- SAP's own sizing guidance: "Sizing SAP HANA" (`https://help.sap.com/viewer/eb3777d5495d46c5b2fa773206bbfb46/LATEST/en-US/d4a122a7bb57101493e3f5ca08e6b039.html`).

## Related

- [hana-planning-overview.md](./hana-planning-overview.md)
- [hana-architectures-automation.md](./hana-architectures-automation.md)
- [hana-fast-restart-planning.md](./hana-fast-restart-planning.md)
- [hana-netapp-volumes.md](./hana-netapp-volumes.md)
