---
source: https://docs.cloud.google.com/compute/docs/instances/about-flex-start-vms
---

# About Flex-start VMs

Flex-start VMs use the flex-start provisioning model, which draws on Dynamic Workload Scheduler (DWS) to provision GPUs or TPUs from a secure capacity pool. Compute Engine attempts to allocate the resources within a wait time; if it succeeds, the VMs run for a maximum of seven days.

## Signature / Usage

### View resource availability before creating Flex-start VMs (Preview)

```bash
gcloud alpha compute advice capacity \
    --provisioning-model=FLEX_START \
    --max-run-duration=MAX_RUN_DURATION \
    --instance-selection-machine-types=MACHINE_TYPES \
    --target-distribution-shape=TARGET_DISTRIBUTION_SHAPE \
    --size=SIZE \
    --region=REGION
```

The output is similar to the following:

```text
recommendations:
- scores:
    estimatedWaitDuration: 1800s
  shards:
  - instanceCount: 8
    machineType: a3-highgpu-8g
    provisioningModel: FLEX_START
    zone: https://compute.googleapis.com/compute/v1/projects/example-project/zones/us-central1-a
```

## Options / Props

### Key characteristics

| Characteristic | Detail |
|----------------|--------|
| Wait time | VMs start only if resources become available within the specified timeframe; otherwise the creation request fails. If quota is sufficient and resources are allocated by the end of the wait time, the VM starts within two minutes of capacity becoming available |
| Run duration | Up to seven days; afterwards Compute Engine stops or deletes the VM per the termination action. For longer needs or higher assurance, use a future reservation request in calendar mode |
| Allocation | Best-effort dense placement. Optional compact placement policy (standalone VMs only) or workload policy with a high throughput type (MIGs with a target size) |
| Provisioning model | `FLEX_START` |
| Pricing | Pay as you go (see DWS pricing) |

### Wait time

| Creation method | Wait time |
|-----------------|-----------|
| Standalone | `requestValidForDuration`: zero seconds, or 90 to 7,200 seconds (two hours). Strict zonal requirement: 90 seconds or higher (VM stays `PENDING`). No zonal requirement: zero seconds, then retry in another zone |
| MIG resize request | Retries until success or cancel; all VMs are added at once when all resources are available, and deleted at the same time unless you delete them earlier |
| MIG with a target size | Each VM is created individually as capacity becomes available; each is deleted relative to its own creation time |

To stop a pending request, delete the Flex-start VM.

### Resource availability (`advice.capacity` API, Preview)

| Item | Detail |
|------|--------|
| `estimatedWaitDuration` = `1800s` | Compute Engine expects to provision the capacity within 30 minutes (`30 min` in the console) |
| `estimatedWaitDuration` = `999999999s` | The wait is high or unknown (`>30 min` in the console); try another location or machine type |
| `MACHINE_TYPES` | Up to five machine types, comma-separated |
| `MAX_RUN_DURATION` | `10m` to `7d` |
| `TARGET_DISTRIBUTION_SHAPE` | `ANY` or `ANY_SINGLE_ZONE` (`BALANCED` isn't supported for Flex-start VMs) |
| `SIZE` | 1 to 1000 |
| `REGION` | To give zones instead of a region, replace `--region` with `--zones` |
| Supported machine types | Selected GPU machine types that Flex-start VMs support; not TPU, bare metal, H4D or A4X machine types |
| Quota | Not evaluated; verify your preemptible quota before you create VMs |
| Local SSD | You can't view availability when you attach Local SSD disks; machine types with Local SSD attached by default are supported |
| Console | **Capacity advisor** page |
| REST | `POST` `advice.capacity` (v1) with the query parameter `$apiVersion=2026-12-01-preview` |
| Permission | `compute.advice.capacity`, included in Compute Viewer (`roles/compute.viewer`) |

The result is a point-in-time estimate; it doesn't reserve capacity.

### Run duration and termination

- Specify the run duration and the termination action with the `instanceTerminationAction` and `maxRunDuration` fields.
- In a MIG you can only choose to delete VMs at the end of their run duration.
- Stopping a standalone VM that has Local SSDs requires `discardLocalSsd` set to `true` (the console sets it automatically), because preserving Local SSD data is not supported at the end of a run duration.

### Quota

Requires sufficient preemptible quota for vCPUs, memory, accelerators and Local SSDs. Creation requests stay pending until quota is available and fail when the wait time expires; restart requests fail immediately.

### Limitations for all Flex-start VMs

| Item | Detail |
|------|--------|
| Machine types | Any GPU machine types except A4X Max and A4X; TPU7x, TPU v6e, TPU v5p and TPU v5e; H4D |
| Host maintenance | Must stop VMs during host maintenance events |
| Placement | Compact placement policies only for standalone VMs; spread placement policies not allowed |
| Reservations | Cannot use reservations |

### Limitations for MIGs with Flex-start VMs

- Must delete VMs at the end of their run duration; must turn off repairs; must delete the autoscaling configuration.
- TPU machine types only if VMs are created in a MIG individually or by using bulk mode.
- Regional MIG target distribution shapes: `ANY` or `ANY_SINGLE_ZONE` for MIGs with a target size; only `ANY_SINGLE_ZONE` for MIG resize requests.
- Standby pool mode must stay `manual` (default).
- No instance flexibility; no second instance template for canary updates.
- MIG resize requests have additional limitations (see About MIG resize requests).

## Notes

- After a VM is stopped you keep paying for attached disks and IP addresses; delete or detach what you no longer need. Stopping or deleting VMs is destructive; try it on a disposable resource first.
- Snippets taken from https://docs.cloud.google.com/compute/docs/instances/view-vm-availability (retrieved 2026-12-24).
- Source inconsistency: `gcloud compute advice capacity --help` (gcloud 593.0.0) has an example "To check the availability of 10 ct5lp-hightpu-4t Flex-start VMs", while the resource availability page says "You can't view the availability of TPU machine types, bare metal instances, or H4D and A4X machine types." TPU v5e itself is supported for Flex-start VMs.
- Compute Engine; GPUs and TPUs on GKE nodes are in `gcp-gke`. DWS and Flex-start are not the same as Spot VMs.
- Source inconsistency: this page lists "Any GPU machine types, except A4X Max and A4X", while accelerator-optimized-a5x-a4-series.md says "A5X instances don't support the following features: Sole-tenancy, Spot VMs, Flex-start VMs". The A5X page also says A5X supports only "Future reservations for capacity blocks" and "Resource-based committed use discounts (CUDs)", so Flex-start VMs don't apply to A5X.
- Source (Accelerator-optimized machine family: A5X, A4X Max, A4X and A4 series, cited above as `accelerator-optimized-a5x-a4-series.md`): https://docs.cloud.google.com/compute/docs/accelerator-optimized-machines (retrieved 2026-11-17)
- Source (resource availability): https://docs.cloud.google.com/compute/docs/instances/view-vm-availability (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/compute/docs/instances/about-flex-start-vms (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [spot.md](./spot.md)
- [choose-reservation-type.md](./choose-reservation-type.md)
- [reservations-overview.md](./reservations-overview.md)
