---
source: https://docs.cloud.google.com/tpu/docs/plan-tpus
---

# Plan your Cloud TPU resources

How to plan TPU usage: choose a consumption option, a capacity mode and a TPU version, and request TPU quota.

## Signature / Usage

Snippet taken from https://docs.cloud.google.com/compute/docs/tpus/create-tpu-vm-instance (TPU Spot VM; see [create-tpu-vm-instance.md](./create-tpu-vm-instance.md)):

```bash
gcloud compute instances create TPU_NAME \
  --machine-type=MACHINE_TYPE \
  --image-family=IMAGE_FAMILY \
  --image-project=IMAGE_PROJECT \
  --zone=ZONE \
  --provisioning-model=SPOT \
  --instance-termination-action=DELETE \
  --maintenance-policy=TERMINATE
```

## Options / Props

### Consumption options

| Consumption option | How it works | Best used for | Supported TPU versions |
|---|---|---|---|
| Future reservations for one year or longer | Request TPU resources for one year or longer in advance, reserved for your exclusive use. Highest capacity assurance and a lower price than on-demand; includes a committed use discount (CUD). | Long-running training jobs and inference workloads | All TPU versions |
| Future reservations for up to 90 days (calendar mode) | Check future availability up to 120 days in advance and reserve resources for a specific start time and duration between 1 and 90 days. Highest capacity assurance and a lower price than on-demand. | Training and experimentation needing precise start times and a defined duration | TPU7x, TPU v6e, TPU v5p, and TPU v5e |
| On-demand | Request resources for immediate use, for as long as you need. Not preempted, but no guarantee enough resources are available. Default option when you create TPU resources. | Only workloads that can't use reservations, Flex-start VMs, or Spot VMs, and can tolerate delays if capacity isn't immediately available | All TPU versions |
| Flex-start | Request resources for up to seven days without reserving capacity in advance. Delivered from a dedicated capacity pool, so they are easier to obtain than unreserved on-demand TPUs. | Experimentation, small-scale testing, dynamic provisioning for inference, fine-tuning, runs of seven days or less | TPU7x, TPU v6e, TPU v5p, and TPU v5e |
| Spot | Preemptible resources at a significantly lower price; often easier to obtain than on-demand but can be shut down at any time. No limit on runtime duration. | Lower-priority workloads (pre-training, fine-tuning, simulation) tolerant of availability disruptions | All TPU versions |

### Capacity mode

By default TPU capacity operates on Google-managed infrastructure. With a reservation you can choose All Capacity mode for TPU v6e (Trillium) and TPU7x (Ironwood): access to 100% of reserved capacity and full topology visibility, but you manage hardware maintenance and failure recovery.

### TPU quota

To use TPU VMs you need either on-demand or preemptible quota for Cloud TPU resources, specific to each TPU version, size and zone; quotas differ for on-demand versus preemptible use. Some versions have default quotas; for others you must request quota.

## Notes

- Condition: [tpu-machines.md](./tpu-machines.md) states that TPU7x Spot, Flex-start and capacity-block reservations are allowlist-restricted.
- Source inconsistency: this page lists TPU7x for future reservations in calendar mode, while [tpu-machines.md](./tpu-machines.md) says "No" for that combination.
- Condition: the Spot command above uses `--instance-termination-action=DELETE`, which deletes the instance on termination; try it on a disposable project first.
- Pricing is not copied; see the Cloud TPU pricing page.
- Distance line: Compute Engine / Cloud TPU VMs; GPUs and TPUs on GKE nodes are in `gcp-gke`.
- The source has no code block; the snippet above is borrowed.
- Source (TPU machines, cited above as `tpu-machines.md`): https://docs.cloud.google.com/compute/docs/tpus/tpu-machines (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/tpu/docs/plan-tpus (retrieved 2026-11-17, consumption options 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/compute/docs/tpus/create-tpu-vm-instance (retrieved 2026-11-17).

## Related

- [tpu-machines.md](./tpu-machines.md)
- [create-tpu-vm-instance.md](./create-tpu-vm-instance.md)
- [regions-zones.md](./regions-zones.md)
