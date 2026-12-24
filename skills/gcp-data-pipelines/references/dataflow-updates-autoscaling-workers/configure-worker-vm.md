---
source: https://docs.cloud.google.com/dataflow/docs/guides/configure-worker-vm
---

# Configure Dataflow worker VMs

Customize the machine type, disk type, disk size, provisioned IOPS and throughput, and minimum CPU platform of Dataflow worker VMs through pipeline options set when you create the job. By default Dataflow selects the machine type and the size and type of Persistent Disk.

## Signature / Usage

Custom machine type format: `FAMILY-vCPU-MEMORY` (memory in MB). Append `-ext` for extended memory. Examples: `n2-custom-6-3072`, `n2-custom-2-32768-ext`.

Disk type format: `compute.googleapis.com/projects/PROJECT_ID/zones/ZONE/diskTypes/DISK_TYPE`.

Boot disk size for streaming jobs not using Streaming Engine (experiment flag): for example `--experiments=streaming_boot_disk_size_gb=80` creates 80 GB boot disks.

Minimum CPU platform (experimental option; the value must be the exact platform name, such as `AMD Milan` or `Intel Ice Lake`): for example `--experiments=min_cpu_platform='AMD Milan'`.

Cloud Logging filter to verify the minimum CPU platform on the worker VMs (replace the example CPU platform and job ID):

```text
resource.type="gce_instance"
protoPayload.request.minCpuPlatform="AMD Milan"
"dataflow_job_id"
```

Hyperdisk Balanced incompatible machine type error:

```text
hyperdisk-balanced disk type cannot be used by MACHINE_TYPE machine type
```

### Auto VM Selection

Auto VM Selection chooses worker machine types from a pool of compatible and available types. It is enabled when you set `min_ram` or `cpu_count` resource hints for pipeline steps that don't require accelerators; don't set a worker machine type. To restrict the machine families and set their priority, use the `auto_vm_selection_machine_families` service option (setting it without enabling Auto VM Selection causes job creation to fail):

- Supported families: 4th generation `c4`, `c4d`, `n4`, `n4d`; 2nd generation `e2`, `n2`, `n2d`, `t2d`.
- `;` separates priority ranks and `|` separates equally preferred families (`FAMILY_A|FAMILY_B|FAMILY_C;FAMILY_D`). Don't use a comma: the SDKs and gcloud split the value at commas, so only the first family is received. Quote the value on a command line.
- The list is closed: default candidates and the automatic 2nd generation fallback don't apply.
- Auto VM Selection is turned off with Dataflow Prime, the `min_cpu_platform` option, Confidential VM, accelerators, or jobs that don't use Dataflow Shuffle or Streaming Engine. It is also turned off with Hyperdisk Balanced disks or custom provisioned performance, and jobs started with those disk settings fail.
- Streaming Engine jobs also need `--experiments=enable_streaming_rightfitting` with Horizontal Autoscaling enabled, and can list families from only one generation.

Snippet taken from https://docs.cloud.google.com/dataflow/docs/guides/auto-vm-selection (Java):

```text
--dataflowServiceOptions="auto_vm_selection_machine_families=MACHINE_FAMILIES"
```

Snippet taken from https://docs.cloud.google.com/dataflow/docs/guides/auto-vm-selection (Python):

```text
--dataflow_service_options="auto_vm_selection_machine_families=MACHINE_FAMILIES"
```

Snippet taken from https://docs.cloud.google.com/dataflow/docs/guides/auto-vm-selection (gcloud, classic and Flex Templates):

```text
--additional-experiments="auto_vm_selection_machine_families=MACHINE_FAMILIES"
```

Cross-generation Auto VM Selection (Preview, batch only) lets 4th and 2nd generation workers share a worker pool; enable it with the `enable_cross_gen_auto_vm` service option and don't set a worker disk type. Dataflow might enable it for some batch jobs even if you don't set the option; to prevent that:

Snippet taken from https://docs.cloud.google.com/dataflow/docs/guides/auto-vm-selection (gcloud):

```text
--additional-experiments=enable_cross_gen_auto_vm=false
```

## Options / Props

### Custom machine type families

| Machine series | Value |
|---|---|
| N1 | `custom` |
| N2 | `n2-custom` |
| N2D | `n2d-custom` |
| E2 | `e2-custom` |

## Notes

- Pipeline option per setting (Java / Python / Go):
  - Machine type: `workerMachineType` / `machine_type` / `worker_machine_type`
  - Disk type: `workerDiskType` / `worker_disk_type` / `disk_type`
  - Provisioned IOPS: `diskProvisionedIOPS` / `disk_provisioned_iops` / `disk_provisioned_iops`
  - Provisioned throughput in MiB/s: `diskProvisionedThroughput` / `disk_provisioned_throughput_mibps` / `disk_provisioned_throughput_mibps`
  - Disk size: `diskSizeGb` / `disk_size_gb` / `disk_size_gb`
- Source inconsistency: this page names the Java throughput option `diskProvisionedThroughput`, while the pipeline options reference (https://docs.cloud.google.com/dataflow/docs/reference/pipeline-options, retrieved 2026-11-28) lists `diskProvisionedThroughputMibps`.
- Disk placeholders:
  - `PROJECT_ID`: Your project ID
  - `ZONE`: Zone for the Persistent Disk, for example `us-central1-b`
  - `DISK_TYPE`: For example `pd-ssd`, `pd-standard`, or `hyperdisk-balanced`
- Default disk sizes:
  - Batch with Dataflow Shuffle: 25 GB
  - Batch without Dataflow Shuffle: 250 GB
  - Streaming with Streaming Engine: 30 GB
  - Streaming without Streaming Engine: 400 GB
- Machine type: x86 or Arm (including custom) types can be used; for Arm, the Tau T2A, C4A and N4A series are supported; x86 is automatically supported. Dataflow Prime doesn't support designating specific VM types or a minimum CPU platform. To consume Compute Engine reservations, the machine type must match the reservation.
- Shared-core machine types (`f1-micro`, `g1-small`, `e2-micro`, `e2-small`, `e2-medium`) are not recommended and not supported under the Dataflow SLA. Dataflow bills `f1-micro` and `g1-small` as 1 vCPU and `e2-micro`, `e2-small`, `e2-medium` as 2 vCPUs. Billing is independent of the machine type family.
- Hyperdisk Balanced: the job can fail with the error above when the machine type is incompatible, when no machine type is specified, or with autoVM. Without the IOPS / throughput options, `hyperdisk-balanced` jobs default to a baseline of 3,000 IOPS and 140 MiB/s. Provisioning IOPS and throughput is supported in Apache Beam SDK 2.74.0 or later.
- Don't specify a Persistent Disk when using Streaming Engine or the N4 machine type.
- Disk size: if set, specify at least 30 GB (boot image and local logs). Lowering it reduces shuffle I/O; shuffle-bound jobs not using Dataflow Shuffle or Streaming Engine may see longer runtime and cost. For batch with Dataflow Shuffle the option sets the boot disk size; without it, the size of shuffle disks (boot disk unaffected). For streaming with Streaming Engine it sets the boot disk size; without it, the size of each additional Persistent Disk (boot disk unaffected).
- Cloud Storage FUSE can mount Cloud Storage buckets onto Dataflow VMs (see the ML data processing page).
- Source: https://docs.cloud.google.com/dataflow/docs/guides/configure-worker-vm (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dataflow/docs/guides/auto-vm-selection (retrieved 2026-12-24)

## Related

- Auto VM Selection: https://docs.cloud.google.com/dataflow/docs/guides/auto-vm-selection
- [enable-dataflow-prime.md](./enable-dataflow-prime.md)
- [flexrs.md](./flexrs.md)
- Pipeline options: https://docs.cloud.google.com/dataflow/docs/reference/pipeline-options#worker-level_options
- Arm VMs: https://docs.cloud.google.com/dataflow/docs/guides/use-arm-vms
