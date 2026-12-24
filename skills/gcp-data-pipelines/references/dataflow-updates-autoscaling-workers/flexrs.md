---
source: https://docs.cloud.google.com/dataflow/docs/guides/flexrs
---

# Flexible Resource Scheduling (FlexRS)

FlexRS reduces batch processing costs for autoscaled batch pipelines by using delayed scheduling, Dataflow Shuffle, and a combination of preemptible VMs and regular VMs. Jobs are queued and submitted for execution within six hours of job creation.

## Signature / Usage

Add FlexRS parameters to the regular pipeline parameters. Python:

```text
--flexrs_goal=COST_OPTIMIZED \
--region=europe-west1 \
--max_num_workers=10 \
--machine_type=n1-highmem-16
```

Java:

```text
--flexRSGoal=COST_OPTIMIZED \
--region=europe-west1 \
--maxNumWorkers=10 \
--workerMachineType=n1-highmem-16
```

If you omit `region`, `max_num_workers` / `maxNumWorkers` and `machine_type` / `workerMachineType`, the Dataflow service determines the default value.

For Dataflow templates that don't support the FlexRS pipeline option:

```text
--additional-experiments=flexible_resource_scheduling,shuffle_mode=service,delayed_launch
```

## Notes

- `--flexRSGoal` (Java) / `--flexrs_goal` (Python, Go): `COST_OPTIMIZED` (Dataflow chooses any available discounted resources) or `SPEED_OPTIMIZED` (optimizes for lower execution time; the default when unspecified, same as omitting the flag)
- Support and limitations:
  - Pipelines: Batch pipelines
  - SDKs: Apache Beam SDK for Java 2.12.0 or later, SDK for Python 2.12.0 or later, or SDK for Go
  - Shuffle: Uses Dataflow Shuffle; turning on FlexRS automatically enables it
  - GPUs: Not supported
  - Compute Engine reservations: Not supported
  - Scheduling: Scheduling delay; best for non-time-critical workloads
- Execution parameter effects:
  - `numWorkers` / `num_workers`: Only sets the initial number of workers; `maxNumWorkers` / `max_num_workers` can be set for cost control
  - `autoscalingAlgorithm`: Cannot be used
  - `zone`: Cannot be specified; the service selects the zone in the `region`
  - `region`: Must be a Dataflow location
  - Machine series: M2, M3, H3 and Arm machine types cannot be used (FlexRS doesn't support Arm VMs) for `workerMachineType` (Java), `machine_type` (Python) or `worker_machine_type` (Go)
- Billed resources:
  - Regular and preemptible CPUs
  - Memory
  - Dataflow Shuffle
  - 25 GB per worker of Persistent Disk
- FlexRS submission steps: returns a job ID immediately, runs early validation, then on success queues the job (status `Queued`); otherwise the job fails (status `Failed`). Early validation checks execution parameters and environment settings (IAM roles, network configuration), isn't billed, and doesn't execute user code; verify code with the Apache Beam Direct Runner or non-FlexRS jobs. Environment changes between creation and delayed launch can still fail the job at launch.
- A concurrent job quota is taken even while the job is `Queued`; early validation doesn't verify or reserve other quotas. Check quotas for preemptible CPUs, regular CPUs and IP addresses (unless the Public IP parameter is off). Dataflow selects preemptible VMs for 90% of workers in the worker pool by default; request preemptible VM quota explicitly or the job might lack resources.
- FlexRS jobs don't use Persistent Disk for temporary results, but each worker still needs a small 25 GB Persistent Disk for the machine image and temporary logs.
- Billing is a uniform discounted rate regardless of worker type; Dataflow Shuffle and Persistent Disk are not discounted. Prices are not copied; see the Dataflow pricing page.
- Monitor in the console **Jobs** page (jobs not started show **Queued**) or the job's **Monitoring interface** page (**Job graph** shows "Graph will appear after a job starts"). Dataflow Prime doesn't support FlexRS.
- The source shows Java, Python and Go option lists separately; the Go list matches Python except the machine option is `worker_machine_type`.
- Source: https://docs.cloud.google.com/dataflow/docs/guides/flexrs (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [enable-dataflow-prime.md](./enable-dataflow-prime.md)
- [horizontal-autoscaling.md](./horizontal-autoscaling.md)
- [configure-worker-vm.md](./configure-worker-vm.md)
