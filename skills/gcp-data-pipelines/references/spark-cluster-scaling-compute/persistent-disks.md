---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/compute/persistent-disks
---

# Persistent Boot Disks and Hyperdisk Settings

You select standard, SSD or balanced Persistent Disk, or Google Cloud Hyperdisk balanced, as the boot disk for Managed Service for Apache Spark (formerly Dataproc) cluster nodes. The type is chosen at cluster creation with the console, gcloud CLI or the Dataproc API.

## Signature / Usage

### Select boot disk types (gcloud)

Use `--master-boot-disk-type`, `--worker-boot-disk-type` and `--secondary-worker-boot-disk-type`. Sizes are set with `--master-boot-disk-size`, `--worker-boot-disk-size` and `--secondary-worker-boot-disk-size`.

```text
gcloud dataproc clusters create CLUSTER_NAME \
    --region=REGION \
    --master-boot-disk-type=pd-ssd \
    --worker-boot-disk-type=hyperdisk-balanced \
    other args ...
```

### Select boot disk types (REST)

Set `pd-standard`, `pd-ssd`, `pd-balanced` or `hyperdisk-balanced` in `InstanceGroupConfig.DiskConfig.bootDiskType` in `masterConfig`, `workerConfig` and `secondaryWorkerConfig` of a `clusters.create` request. Set the per-node boot disk size with `InstanceGroupConfig.DiskConfig.bootDiskSizeGb`.

### Hyperdisk provisioned IOPS and throughput

With hyperdisk-balanced boot disks you can set provisioned IOPS and provisioned throughput for master and primary worker nodes:

```text
gcloud dataproc clusters create CLUSTER_NAME \
    --region=REGION \
    --master-boot-disk-type=hyperdisk-balanced \
    --master-boot-disk-provisioned-iops=MASTER_BOOT_DISK_IOPS  \
    --master-boot-disk-provisioned-throughput=MASTER_BOOT_DISK_THROUGHPUT \
    --worker-boot-disk-type=hyperdisk-balanced \
    --worker-boot-disk-provisioned-iops=WORKER_BOOT_DISK_IOPS \
    --worker-boot-disk-provisioned-throughput=WORKER_BOOT_DISK_THROUGHPUT \
    other args ...
```

In REST use `InstanceGroupConfig.DiskConfig.bootDiskProvisionedIops` and `InstanceGroupConfig.DiskConfig.bootDiskProvisionedThroughput` in the master and worker configs.

## Notes

- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/compute/persistent-disks (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Managed Service for Apache Spark was formerly Dataproc; the gcloud group stays `dataproc`.
- The source's gcloud examples contain a literal `other args ...` line; they are kept verbatim in `text` fences; replace `other args ...` with your other flags (or remove it) before use.
- Boot disk types: standard, SSD or balanced Persistent Disk for master, primary worker and secondary worker nodes; hyperdisk balanced for master and primary worker nodes. The secondary worker boot disk type is set automatically to hyperdisk balanced when the primary worker boot disk type is hyperdisk balanced.
- Defaults: master and primary worker nodes use standard (`pd-standard`), or hyperdisk balanced (`hyperdisk-balanced`) if the machine type supports only hyperdisk balanced as the boot disk; secondary worker nodes use the primary worker node boot disk type.
- The gcloud 593.0.0 help of `gcloud dataproc clusters create` has provisioned IOPS and throughput flags only for master and primary worker nodes (`--master-boot-disk-provisioned-iops`, `--master-boot-disk-provisioned-throughput`, `--worker-boot-disk-provisioned-iops`, `--worker-boot-disk-provisioned-throughput`).
- Managed Service for Apache Spark selects `hyperdisk-balanced` as the boot-disk type if the machine type is C4, N4 or N4D (from https://docs.cloud.google.com/managed-spark/docs/concepts/compute/supported-machine-types, retrieved 2026-11-28).
- The source also shows Console steps (Additional configuration, Primary workers, Driver node); omitted.

## Related

- [supported-machine-types.md](./supported-machine-types.md)
- [secondary-vms.md](./secondary-vms.md)
