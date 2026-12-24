---
source: https://docs.cloud.google.com/cluster-director/docs/choose-consumption-option
---

# Choose a consumption option

When creating a cluster you select the consumption option used to obtain resources (vCPUs, memory, GPUs, TPUs, Local SSD) for Compute Engine instances. Each option defines availability, lifespan and cost. Support for G4, H4D and TPU VMs in Cluster Director is in Preview.

## Signature / Usage

### Compute Advisor prompt for choosing per partition

Reproduced verbatim from the source.

```text
Act as a cloud architect. Help me select the optimal consumption option and provisioning model for each partition in my Cluster Director cluster based on my project's quotas, active reservations, and available regions.

Provide the following:

1. Compare the seven consumption options (future reservations for capacity blocks, future reservations in calendar mode, future reservations, on-demand reservations, Flex-start, Spot, and On-demand) across supported machine series, lifespan, capacity assurance, quota type (standard or preemptible), pricing discounts, billing model, and resource allocation.

2. Evaluate regional and zonal availability for GPU machine series (A4X Max, A4X, A4, A3 Ultra, A3 Mega, and G4) and TPU (TPU7x, TPU v6e, and TPU v5p) machine series. Also evaluate CPU machine series (C4, H4D, N2, N4, or N4D for compute nodes, and C4, C4A, E2, N2, N2D, N4, or N4D for login nodes).

3. Recommend a consumption option and provisioning model (reservation-bound, flex-start, spot, or standard) for each cluster partition based on whether my workload needs high assurance, capacity for more than 90 days, reserved capacity for up to 90 days, flexible reservation duration, a run duration of up to 7 days, or fault-tolerant Spot capacity.

Format the recommendations as a Markdown comparison table for my Slurm partitions and nodesets, provide the gcloud CLI commands or console steps to reserve capacity and create the cluster, and end with 2-3 questions about my workload duration and fault tolerance to refine the plan.
```

## Options / Props

| Option | Supported machines | Lifespan | Capacity assurance | Provisioning model |
|---|---|---|---|---|
| Future reservations for capacity blocks | A4X Max, A4X, A4, A3 Ultra, A3 Mega, H4D, TPU7x\*, TPU v6e, TPU v5p | Unlimited | Very high | Reservation-bound |
| Future reservations in calendar mode | A4, A3 Ultra, A3 Mega, H4D, TPU v6e, TPU v5p | 90 days maximum | Very high | Reservation-bound |
| Future reservations | A3 Mega, G4, H4D, N2 | Unlimited | Very high | Standard |
| On-demand reservations | A3 Mega, G4, H4D, N2 | Unlimited | Very high | Standard |
| Flex-start | A4, A3 Ultra, A3 Mega, G4, H4D, TPU7x\*, TPU v6e, TPU v5p | 7 days maximum | Best-effort | Flex-start |
| Spot | A4, A3 Ultra, A3 Mega, G4, H4D, N2, TPU7x\*, TPU v6e, TPU v5p | Unlimited, subject to preemption | Best-effort | Spot |
| On-demand | A3 Mega, C4, C4A, E2, G4, H4D, N2, N2D, N4, N4D, TPU7x, TPU v6e, TPU v5p | Unlimited | Best-effort | Standard |

\* To obtain TPU7x VMs with any supported consumption option except On-demand, contact your account team or the sales team to request access.

### Quota, pricing and allocation

| Option | Quota | Pricing | Billing | Resource allocation |
|---|---|---|---|---|
| Future reservations for capacity blocks | Google increases quota on your behalf | Discounted up to 53% | Reservation period | Dense for GPU, H4D, TPU7x and TPU v6e VMs; best-effort for TPU v5p VMs |
| Future reservations in calendar mode | None charged for GPU or TPU VMs; standard CPU quota for H4D VMs | Discounted up to 53% | Reservation period | Dense for GPU and H4D VMs; best-effort for TPU VMs |
| Future reservations | Standard | Standard (discounted with commitments) | Reservation period | Best-effort |
| On-demand reservations | Standard | Standard (discounted with commitments) | Reservation period | Best-effort (compact placement policies optional) |
| Flex-start | Preemptible | Discounted up to 53% | PAYG | Best-effort (workload policies for TPU VMs) |
| Spot | Preemptible | Discounted up to 91% | PAYG | Best-effort (workload policies for TPU VMs; compact placement policies for GPU, H4D and N2 VMs in Slurm clusters) |
| On-demand | Standard | Standard | PAYG | Best-effort (workload policies for TPU VMs) |

### Decision flow

1. Need reserved capacity for a high assurance of obtaining instances? Yes: go to 2; No: go to 5.
2. Does the GPU, H4D or TPU workload require densely allocated resources? Yes: go to 3; No: go to 4.
3. Need the reserved capacity for more than 90 days? Yes: future reservations for capacity blocks; No: future reservations in calendar mode.
4. Reserve for a future date instead of immediately? Yes: future reservations; No: on-demand reservations.
5. Fault-tolerant and able to handle preemption? Yes: Spot; No: go to 6.
6. Does the GPU, H4D or TPU workload run for 7 days or less? Yes: Flex-start; No: On-demand.

### Per option

| Option | Key behavior |
|---|---|
| Capacity blocks | Contact your account team; Google creates a draft request that you accept and submit, and compute and storage requests made together must be accepted as a bundle. Approved within a few minutes. Reservations of a year or longer need a resource-based commitment; Hyperdisk pools are discounted only at 365 days or longer. For A4X, H4D, TPU7x and TPU v6e you can select specific blocks or sub-blocks. At the end, Compute Engine deletes the reservation, any associated empty Hyperdisk pool, and the cluster's instances that use the reservation. |
| Calendar mode | View future availability, then request a future date and time for up to 90 days; approved within one minute. At the end, Compute Engine deletes the reservation and the VMs that use it. |
| Future reservations | Request at least 24 hours of capacity, starting up to one year ahead, with reservation affinity `SPECIFIC_RESERVATION`. For A3 Mega, G4 or H4D contact your account team first, otherwise Google Cloud is likely to decline. Needs sufficient standard quota both at submission and at the start time. Compute Engine auto-creates on-demand reservations, which you can modify or delete after the period ends; VMs keep running until you stop or delete them. |
| On-demand reservations | Created within a few minutes if capacity is available, and held until you delete them. Up to 1,000 VMs per reservation; only specifically targeted reservations are supported. Quota is charged when the reservation is created. A compact placement policy can be applied to a single-project, specifically targeted reservation that isn't attached to a commitment. |
| Flex-start | Up to seven days, then Compute Engine deletes the VMs. In Slurm clusters Cluster Director requests new resources with the same run duration and retries for up to eight hours, after which Slurm sets the node to `down`; the request stays active until it is fulfilled or canceled (by modifying a compute resource configuration or the number of nodes in a nodeset, or deleting the cluster). In managed compute clusters, deleted Flex-start VMs aren't replaced. |
| Spot | Compute Engine can preempt at any time. GPU, H4D and N2 VMs run until stopped or deleted, TPU VMs until deleted. In a managed compute cluster, GPU, H4D or N2 Spot VMs can only be configured to stop (`TERMINATE`) on preemption. |
| On-demand | Default (standard) provisioning model, without advance reservations. C4A, E2 and N2D VMs are only for login nodes in Slurm clusters. GPU and CPU VMs run until stopped or deleted, TPU VMs until deleted. |

Use future reservations or on-demand reservations for A3 Mega or H4D VMs only if you can't use other options; for GPU or H4D VMs the source recommends calendar mode or capacity blocks instead. Use On-demand only if you can't use other options; for GPU or TPU VMs the source recommends Flex-start, Spot, calendar mode, or capacity blocks instead.

For G4 VMs, a future or on-demand reservation must include 4 Local SSD disks per GPU that use the NVMe disk interface.

## Notes

- Destructive: when a reservation for capacity blocks or in calendar mode reaches its end time, Compute Engine deletes the instances that use it, regardless of their termination action. Back up data first (see Compute Engine data protection options for disks and instances) and try on a disposable cluster first.
- Prices are not copied; see the Compute Engine VM pricing, TPU pricing, DWS pricing and Spot pricing pages linked in the source.
- Reserving capacity through your account team: https://docs.cloud.google.com/cluster-director/docs/reserve-capacity ; cluster creation: https://docs.cloud.google.com/cluster-director/docs/create/cluster-from-template and https://docs.cloud.google.com/cluster-director/docs/create/custom-cluster .
- Source: https://docs.cloud.google.com/cluster-director/docs/choose-consumption-option (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [compute.md](./compute.md)
- [process-overview.md](./process-overview.md)
- [quotas.md](./quotas.md)
- [orchestration.md](./orchestration.md)
