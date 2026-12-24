---
source: https://docs.cloud.google.com/cluster-director/docs/cpu-machines
---

# Machine series supported in Cluster Director

CPU machine series (C4, C4A, E2, H4D, N2, N2D, N4, N4D) and GPU-accelerated machine series (A4X Max, A4X, A4, A3 Ultra, A3 Mega, G4) that you can use for compute nodes and Slurm login nodes in Cluster Director. This page combines two official pages, "Supported CPU machines for Cluster Director" and "Supported GPU machines for Cluster Director". TPU machine series are on a separate official page (`cluster-director/docs/tpu-machines`) not covered here.

CPU and GPU machine types are available in zones where both Cluster Director and the machine type are available, except for AI zones.

## Signature / Usage

### Create a cluster from a reference architecture

Snippets taken from https://docs.cloud.google.com/sdk/gcloud/reference/cluster-director/clusters/create. `quickstart` uses A3 Mega compute nodes:

```bash
gcloud cluster-director clusters create my-cluster \
    --location=us-central1 --reference-architecture=quickstart \
    --create-network=name=network0
```

`g4-flex-start` uses G4 compute nodes:

```bash
gcloud cluster-director clusters create my-cluster \
    --location=us-central1 --reference-architecture=g4-flex-start \
    --create-network=name=network0
```

## Options / Props

### CPU machine series by node role

| Series | Supported node roles | Architecture | Predefined machine types | Supported boot disks |
|---|---|---|---|---|
| C4 | Compute nodes and login nodes | x86 (Intel Xeon) | `c4-standard-*`, `c4-highmem-*`, `c4-highcpu-*` | Hyperdisk Balanced |
| C4A | Login nodes only (Arm clusters) | Arm (Google Axion) | `c4a-standard-*`, `c4a-highmem-*`, `c4a-highcpu-*` | Hyperdisk Balanced |
| E2 | Login nodes only | x86 (Intel or AMD EPYC) | `e2-standard-*`, `e2-highmem-*`, `e2-highcpu-*` | Persistent Disk |
| H4D (Preview) | Compute nodes only | x86 (AMD EPYC Turin) | `h4d-standard-192`, `h4d-highmem-192`, `h4d-highmem-192-lssd` | Hyperdisk Balanced |
| N2 | Compute nodes and login nodes | x86 (Intel Xeon) | `n2-standard-*`, `n2-highmem-*`, `n2-highcpu-*` | Persistent Disk |
| N2D | Login nodes only | x86 (AMD EPYC Milan) | `n2d-standard-*`, `n2d-highmem-*`, `n2d-highcpu-*` | Persistent Disk |
| N4 | Compute nodes and login nodes | x86 (Intel Xeon) | `n4-standard-*`, `n4-highmem-*`, `n4-highcpu-*` | Hyperdisk Balanced |
| N4D | Compute nodes and login nodes | x86 (AMD EPYC Turin) | `n4d-standard-*`, `n4d-highmem-*`, `n4d-highcpu-*` | Hyperdisk Balanced |

- Any cluster, including clusters with Arm-based A4X Max or A4X compute nodes, can use N4, N4D, C4, N2D, E2 or N2 login nodes. C4A login nodes can be paired only with A4X Max or A4X compute nodes, not with x86-based compute nodes.
- In Slurm clusters, Cluster Director provisions and manages the controller node. You can't select or modify its machine type or boot disk.
- C4, C4A, N4 and N4D don't support Persistent Disk boot disks. H4D requires a Hyperdisk Balanced boot disk. E2, N2 and N2D need a standalone Persistent Disk boot disk and don't support Hyperdisk boot disks or Hyperdisk storage pools.
- Custom machine types aren't supported (stated for C4, C4A, E2, N2, N2D, N4 and N4D).

In the tables below, a type name is `SERIES-MEMORY-N`, where N is the number of vCPUs (for example `c4-highmem-96`).

### C4

Sixth-generation Intel Xeon Granite Rapids processors for 144-vCPU and 288-vCPU sizes, or fifth-generation Intel Xeon Emerald Rapids processors, with Titanium. Memory per vCPU: `standard` 3.75 GB, `highmem` 7.75 GB, `highcpu` 2 GB (DDR5). Bare metal variants aren't supported.

| vCPUs | standard mem (GB) | highmem mem (GB) | highcpu mem (GB) | Default egress (Gbps) | Tier_1 egress (Gbps) |
|---|---|---|---|---|---|
| 2 | 7 | 15 | 4 | Up to 10 | N/A |
| 4 | 15 | 31 | 8 | Up to 23 | N/A |
| 8 | 30 | 62 | 16 | Up to 23 | N/A |
| 16 | 60 | 124 | 32 | Up to 23 | N/A |
| 24 | 90 | 186 | 48 | Up to 23 | N/A |
| 32 | 120 | 248 | 64 | Up to 23 | N/A |
| 48 | 180 | 372 | 96 | Up to 34 | Up to 50 |
| 96 | 360 | 744 | 192 | Up to 67 | Up to 100 |
| 144 | 540 | 1,116 | 288 | Up to 100 | Up to 150 |
| 192 | 720 | 1,488 | 384 | Up to 100 | Up to 200 |
| 288 | 1,080 | 2,232 | 576 | Up to 100 | Up to 200 |

With Titanium SSD (`c4-standard-N-lssd`, `c4-highmem-N-lssd`):

| vCPUs | standard mem (GB) | highmem mem (GB) | Titanium SSD | Default egress (Gbps) | Tier_1 egress (Gbps) |
|---|---|---|---|---|---|
| 4 | 15 | 31 | 375 GiB (1 × 375 GiB) | Up to 23 | N/A |
| 8 | 30 | 62 | 375 GiB (1 × 375 GiB) | Up to 23 | N/A |
| 16 | 60 | 124 | 750 GiB (2 × 375 GiB) | Up to 23 | N/A |
| 24 | 90 | 186 | 1,500 GiB (4 × 375 GiB) | Up to 23 | N/A |
| 32 | 120 | 248 | 1,875 GiB (5 × 375 GiB) | Up to 23 | N/A |
| 48 | 180 | 372 | 3,000 GiB (8 × 375 GiB) | Up to 34 | N/A |
| 96 | 360 | 744 | 6,000 GiB (16 × 375 GiB) | Up to 67 | N/A |
| 144 | 540 | 1,116 | 9,000 GiB (24 × 375 GiB) | Up to 100 | N/A |
| 192 | 720 | 1,488 | 12,000 GiB (32 × 375 GiB) | Up to 100 | N/A |
| 288 | 1,080 | 2,232 | 18,000 GiB (48 × 375 GiB) | Up to 100 | Up to 200 |

### C4A (login nodes only, with A4X Max or A4X compute nodes)

Arm-based Google Axion processors. Memory per vCPU: `standard` 4 GB, `highmem` 8 GB, `highcpu` 2 GB (DDR5). Machine types with Local SSD attached and bare metal variants aren't supported.

| vCPUs | standard mem (GB) | highmem mem (GB) | highcpu mem (GB) | Default egress (Gbps) | Tier_1 egress (Gbps) |
|---|---|---|---|---|---|
| 1 | 4 | 8 | 2 | Up to 10 | N/A |
| 2 | 8 | 16 | 4 | Up to 10 | N/A |
| 4 | 16 | 32 | 8 | Up to 23 | N/A |
| 8 | 32 | 64 | 16 | Up to 23 | N/A |
| 16 | 64 | 128 | 32 | Up to 23 | N/A |
| 32 | 128 | 256 | 64 | Up to 23 | Up to 50 |
| 48 | 192 | 384 | 96 | Up to 34 | Up to 50 |
| 64 | 256 | 512 | 128 | Up to 45 | Up to 75 |
| 72 | 288 | 576 | 144 | Up to 50 | Up to 100 |

### E2 (login nodes only)

Intel Xeon or third-generation AMD EPYC Milan processors, selected by Compute Engine when the VM starts. Memory per vCPU: `standard` 4 GB, `highmem` 8 GB, `highcpu` 1 GB. Shared-core types (`e2-micro`, `e2-small`, `e2-medium`) aren't supported.

| vCPUs | standard mem (GB) | highmem mem (GB) | highcpu mem (GB) | Default egress (Gbps) | Tier_1 egress (Gbps) |
|---|---|---|---|---|---|
| 2 | 8 | 16 | 2 | Up to 4 | Not supported |
| 4 | 16 | 32 | 4 | Up to 8 | Not supported |
| 8 | 32 | 64 | 8 | Up to 16 | Not supported |
| 16 | 64 | 128 | 16 | Up to 16 | Not supported |
| 32 | 128 | not offered | 32 | Up to 16 | Not supported |

### H4D (Preview, compute nodes only)

Fifth-generation AMD EPYC Turin processors with Titanium offload processors, for tightly coupled HPC simulations. H4D compute nodes must be paired with x86-based login nodes (N4, N4D, C4, N2D, E2 or N2). Each instance uses all 192 physical cores of a single host server, with SMT disabled. Host-side Cloud RDMA networking offers up to 200 Gbps; standard TCP networking runs over gVNIC. Outbound data transfer from an H4D instance to the internet is limited to 1 Gbps, so the 200 Gbps default egress in the table doesn't apply to internet traffic. H4D nodes run Rocky Linux 8 while login nodes always run Ubuntu LTS, so compile your applications directly on an H4D compute node (see [os-images.md](./os-images.md)).

| Machine type | vCPUs | Memory (GB) | Titanium SSD | Default egress (Gbps) |
|---|---|---|---|---|
| `h4d-standard-192` | 192 | 720 | Not supported | Up to 200 |
| `h4d-highmem-192` | 192 | 1,488 | Not supported | Up to 200 |
| `h4d-highmem-192-lssd` | 192 | 1,488 | 3,750 GiB (10 × 375 GiB) | Up to 200 |

### N2

Memory per vCPU: `standard` 4 GB, `highmem` 8 GB, `highcpu` 1 GB. For login nodes, Google recommends `standard` types with 32 or fewer vCPUs to avoid unnecessary charges. For Windows OS images, the maximum network bandwidth is limited to 50 Gbps.

| vCPUs | standard mem (GB) | highmem mem (GB) | highcpu mem (GB) | Default egress (Gbps) | Tier_1 egress (Gbps) |
|---|---|---|---|---|---|
| 2 | 8 | 16 | 2 | Up to 10 | N/A |
| 4 | 16 | 32 | 4 | Up to 10 | N/A |
| 8 | 32 | 64 | 8 | Up to 16 | N/A |
| 16 | 64 | 128 | 16 | Up to 32 | N/A |
| 32 | 128 | 256 | 32 | Up to 32 | Up to 50 |
| 48 | 192 | 384 | 48 | Up to 32 | Up to 50 |
| 64 | 256 | 512 | 64 | Up to 32 | Up to 75 |
| 80 | 320 | 640 | 80 | Up to 32 | Up to 100 |
| 96 | 384 | 768 | 96 | Up to 32 | Up to 100 |
| 128 | 512 | 864 | not offered | Up to 32 | Up to 100 |

### N2D (login nodes only)

Third-generation AMD EPYC Milan processors. Memory per vCPU: `standard` 4 GB, `highmem` 8 GB, `highcpu` 1 GB. For Windows OS images, the maximum network bandwidth is limited to 50 Gbps.

| vCPUs | standard mem (GB) | highmem mem (GB) | highcpu mem (GB) | Default egress (Gbps) | Tier_1 egress (Gbps) |
|---|---|---|---|---|---|
| 2 | 8 | 16 | 2 | Up to 10 | N/A |
| 4 | 16 | 32 | 4 | Up to 10 | N/A |
| 8 | 32 | 64 | 8 | Up to 16 | N/A |
| 16 | 64 | 128 | 16 | Up to 32 | N/A |
| 32 | 128 | 256 | 32 | Up to 32 | N/A |
| 48 | 192 | 384 | 48 | Up to 32 | Up to 50 |
| 64 | 256 | 512 | 64 | Up to 32 | Up to 50 |
| 80 | 320 | 640 | 80 | Up to 32 | Up to 50 |
| 96 | 384 | 768 | 96 | Up to 32 | Up to 100 |
| 128 | 512 | not offered | 128 | Up to 32 | Up to 100 |
| 224 | 896 | not offered | 224 | Up to 32 | Up to 100 |

### N4

Fifth-generation Intel Xeon Emerald Rapids processors and Titanium. Memory per vCPU: `standard` 4 GB, `highmem` 8 GB, `highcpu` 2 GB (DDR5). Local SSD disks aren't supported.

| vCPUs | standard mem (GB) | highmem mem (GB) | highcpu mem (GB) | Default egress (Gbps) | Tier_1 egress (Gbps) |
|---|---|---|---|---|---|
| 2 | 8 | 16 | 4 | Up to 10 | Not supported |
| 4 | 16 | 32 | 8 | Up to 10 | Not supported |
| 8 | 32 | 64 | 16 | Up to 16 | Not supported |
| 16 | 64 | 128 | 32 | Up to 32 | Not supported |
| 32 | 128 | 256 | 64 | Up to 32 | Not supported |
| 48 | 192 | 384 | 96 | Up to 32 | Not supported |
| 64 | 256 | 512 | 128 | Up to 45 | Not supported |
| 80 | 320 | 640 | 160 | Up to 50 | Not supported |

### N4D

Fifth-generation AMD EPYC Turin processors and Titanium. Memory per vCPU: `standard` 4 GB, `highmem` 8 GB, `highcpu` 2 GB (DDR5). Local SSD disks aren't supported.

| vCPUs | standard mem (GB) | highmem mem (GB) | highcpu mem (GB) | Default egress (Gbps) | Tier_1 egress (Gbps) |
|---|---|---|---|---|---|
| 2 | 8 | 16 | 4 | Up to 10 | Not supported |
| 4 | 16 | 32 | 8 | Up to 10 | Not supported |
| 8 | 32 | 64 | 16 | Up to 16 | Not supported |
| 16 | 64 | 128 | 32 | Up to 32 | Not supported |
| 32 | 128 | 256 | 64 | Up to 32 | Not supported |
| 48 | 192 | 384 | 96 | Up to 32 | Not supported |
| 64 | 256 | 512 | 128 | Up to 45 | Not supported |
| 80 | 320 | 640 | 160 | Up to 50 | Not supported |
| 96 | 384 | 768 | 192 | Up to 50 | Not supported |

### GPU machine types (compute nodes only)

| Series | Machine type | GPUs | vCPUs | Memory (GB) | Local SSD (GiB) | Physical NICs | Max network (Gbps) | GPU memory (GB) |
|---|---|---|---|---|---|---|---|---|
| A4X Max (bare metal) | `a4x-maxgpu-4g-metal` | 4 NVIDIA GB300 (`nvidia-gb300`) | 144 | 960 | 12,000 | 6 | 3,600 | 1,116 HBM3e |
| A4X | `a4x-highgpu-4g` | 4 NVIDIA GB200 (`nvidia-gb200`) | 140 | 884 | 12,000 | 6 | 2,000 | 744 HBM3e |
| A4 | `a4-highgpu-8g` | 8 NVIDIA B200 (`nvidia-b200`) | 224 | 3,968 | 12,000 | 10 | 3,600 | 1,440 HBM3e |
| A3 Ultra | `a3-ultragpu-8g` | 8 NVIDIA H200 (`nvidia-h200-141gb`) | 224 | 2,952 | 12,000 | 10 | 3,600 | 1128 HBM3e |
| A3 Mega | `a3-megagpu-8g` | 8 NVIDIA H100 | 208 | 1,872 | 6,000 | 9 | 1,800 | 640 HBM3 |
| G4 (Preview) | `g4-standard-48` | 1 NVIDIA RTX PRO 6000 (`nvidia-rtx-pro-6000`) | 48 | 180 | 1,500 | 1 | 50 | 96 GDDR7 |
| G4 (Preview) | `g4-standard-96` | 2 NVIDIA RTX PRO 6000 | 96 | 360 | 3,000 | 1 | 100 | 192 GDDR7 |
| G4 (Preview) | `g4-standard-192` | 4 NVIDIA RTX PRO 6000 | 192 | 720 | 6,000 | 1 | 200 | 384 GDDR7 |
| G4 (Preview) | `g4-standard-384` | 8 NVIDIA RTX PRO 6000 | 384 | 1,440 | 12,000 | 2 | 400 | 768 GDDR7 |

For G4, the SSD column is Titanium SSD: 4 NVMe disks per GPU are included automatically.

### Login nodes, boot disks and capacity per GPU series

| Series | Login node series | Boot disk | Ways to get capacity |
|---|---|---|---|
| A4X Max, A4X | C4A, N4, N4D, C4, N2D, E2, N2 | Hyperdisk Balanced (required) | Reserve capacity through your account team |
| A4 | N4, N4D, C4, N2D, E2, N2 | Hyperdisk Balanced (required) | Reserved capacity, Spot VMs or Flex-start VMs |
| A3 Ultra | N4, N4D, C4, N2D, E2, N2 | Hyperdisk Balanced (required) | Reserved capacity, Spot VMs or Flex-start VMs |
| A3 Mega | N4, N4D, C4, N2D, E2, N2 | Balanced or SSD (performance) Persistent Disk, or Hyperdisk Balanced, ML, Extreme or Throughput | Reserved capacity, Spot VMs or Flex-start VMs |
| G4 | N4, N4D, C4, N2D, E2, N2 | Hyperdisk Balanced (required) | Compute Engine on-demand reservations or standard future reservations, Spot VMs, Flex-start VMs, or on-demand capacity |

## Notes

- H4D and G4 are in Preview in Cluster Director (Pre-GA Offerings Terms apply).
- A4X Max and A4X are exascale platforms (NVIDIA GB300 NVL72 / GB200 NVL72) with two Grace CPU sockets (Arm Neoverse V2) linked to four Blackwell GPUs over NVLink-C2C; A4X Max is available only as bare metal instances (no hypervisor layer).
- vCPU: for C4A and H4D it is an entire physical core (no SMT); for C4, N2, N2D, N4 and N4D it is a single hardware thread; for GPU types it is a single hardware hyper-thread.
- Egress bandwidth can't exceed the number given; actual bandwidth depends on the destination IP address and other factors. Tier_1 egress is high-bandwidth networking for larger machine types.
- Limitations per GPU series are in the Compute Engine accelerator-optimized machines page (`https://docs.cloud.google.com/compute/docs/accelerator-optimized-machines`).
- The CPU tables condense the source's per-family tables (standard, highmem, highcpu) into one table per series; values are unchanged. "not offered" marks a size that the source doesn't list for that family.
- Neither source page shows commands; the snippets are borrowed from the `clusters create` help. Per the help, `quickstart` provisions "Compute: 2x a3-megagpu-8g nodes (Flex Start, max duration 7 days)", "Login Node: 1x n2-standard-16 node" and "Storage: 36TB Lustre storage (scratch disk)"; `g4-flex-start` provisions "Compute: 4x g4-standard-384 nodes (Flex Start, max duration 7 days)", the same login node, and "36TB Lustre storage (scratch disk) and 10.2TB Filestore storage". `h4d-highmem-flex-start` ("4x h4d-highmem-192 nodes") is also available. They create billable cluster resources; try them in a disposable project first and delete the cluster after testing.
- Source inconsistency: the GPU machines page says that A3 Mega needs reserved capacity, Spot VMs or Flex-start VMs, while the consumption options page also lists A3 Mega for On-demand ("Use this option to run workloads without a reservation on A3 Mega, C4, ..."). For the machines each option supports, see [choose-consumption-option.md](./choose-consumption-option.md). Default Slurm image families are in [os-images.md](./os-images.md).
- Compute Engine / Cluster Director VMs; GPUs and TPUs on GKE nodes are in `gcp-gke`; CUDA programming is in `nvidia-cuda`.
- Source (gcloud snippets): https://docs.cloud.google.com/sdk/gcloud/reference/cluster-director/clusters/create (retrieved 2026-12-24)
- Source (consumption options): https://docs.cloud.google.com/cluster-director/docs/choose-consumption-option (retrieved 2026-12-24)
- Source (OS of H4D and login nodes): https://docs.cloud.google.com/cluster-director/docs/os-images (retrieved 2026-12-24)
- Source (GPU machines): https://docs.cloud.google.com/cluster-director/docs/gpu-machines (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/cluster-director/docs/cpu-machines (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [os-images.md](./os-images.md)
- [choose-consumption-option.md](./choose-consumption-option.md)
- [process-overview.md](./process-overview.md)
- [orchestration.md](./orchestration.md)
