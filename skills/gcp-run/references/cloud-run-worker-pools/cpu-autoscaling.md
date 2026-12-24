---
source: https://docs.cloud.google.com/run/docs/configuring/workerpools/cpu-autoscaling
---

# CPU autoscaling for worker pools (Preview)

Scale worker pool instances on average CPU utilization, with the default target or a custom target and instance limits. Without it, a worker pool uses manual scaling with 1 instance by default. Changing the scaling mode, CPU target or instance limits doesn't create a new revision.

## Signature / Usage

### Default CPU target

```bash
gcloud beta run worker-pools deploy WORKER_POOL \
  --image=IMAGE_URL \
  --scaling=auto
```

```bash
gcloud beta run worker-pools update WORKER_POOL \
  --scaling=auto \
  --min=MIN_INSTANCES \
  --max=MAX_INSTANCES
```

### Custom CPU target

```bash
gcloud beta run worker-pools update WORKER_POOL \
  --scaling-cpu-target=CPU_TARGET \
  --min=MIN_INSTANCES \
  --max=MAX_INSTANCES
```

### YAML

Export the configuration with `gcloud run worker-pools describe WORKER_POOL --format export > worker-pool.yaml`, remove the `run.googleapis.com/manualInstanceCount` annotation if present, and apply the file with `gcloud run worker-pools replace worker-pool.yaml`.

```yaml
apiVersion: run.googleapis.com/v1
kind: WorkerPool
metadata:
 name: WORKER_POOL
 annotations:
   run.googleapis.com/launch-stage: BETA
   run.googleapis.com/scalingMode: automatic
   run.googleapis.com/scaling-cpu-target: 'CPU_TARGET'
   run.googleapis.com/minScale: 'MIN_INSTANCES'
   run.googleapis.com/maxScale: 'MAX_INSTANCES'
```

### REST

Adapted (not in the official docs): quoted the URL so `?` is not globbed by the shell.

```bash
curl -H "Content-Type: application/json" \
    -H "Authorization: Bearer ACCESS_TOKEN" \
    -X PATCH \
    -d '{"launchStage":"BETA","scaling":{"scalingMode":"AUTOMATIC","cpuScaling":{"cpuUtilization":CPU_TARGET},"minInstanceCount":MIN_INSTANCES,"maxInstanceCount":MAX_INSTANCES}}' \
    "https://run.googleapis.com/v2/projects/PROJECT_ID/locations/REGION/workerPools/WORKER_POOL?update_mask=launchStage,scaling.scalingMode,scaling.manualInstanceCount,scaling.cpuScaling.cpuUtilization,scaling.minInstanceCount,scaling.maxInstanceCount"
```

### Restore the defaults or disable

```bash
gcloud beta run worker-pools update WORKER_POOL \
  --scaling-cpu-target=default
```

```bash
gcloud beta run worker-pools update WORKER_POOL \
  --min=default \
  --max=default
```

To go back to manual scaling, set a fixed instance count:

```bash
gcloud beta run worker-pools update WORKER_POOL \
    --scaling=INSTANCE_COUNT
```

## Options / Props

| Setting | gcloud flag | YAML annotation (`run.googleapis.com/`) | REST field (`scaling.`) | Default | Valid values |
| --- | --- | --- | --- | --- | --- |
| Mode | `--scaling=auto` | `scalingMode: automatic` | `scalingMode` = `AUTOMATIC` | manual, 1 instance | `auto`, or an instance count for manual scaling |
| CPU target | `--scaling-cpu-target` | `scaling-cpu-target` | `cpuScaling.cpuUtilization` | 60% | `0.1` to `0.90` |
| Minimum instances | `--min` | `minScale` | `minInstanceCount` | 1 | 1 or greater |
| Maximum instances | `--max` | `maxScale` | `maxInstanceCount` | 100 | — |

| Role | Scope |
| --- | --- |
| Cloud Run Developer (`roles/run.developer`) | the worker pool |
| Service Account User (`roles/iam.serviceAccountUser`) | the service identity |

### How the instance count is calculated

- Total CPU usage per second of all running instances, averaged over the past minute, is divided by the CPUs per instance and then by the CPU target. The result is rounded up, so the pool can scale up while utilization is still below the target.
- The count is for the whole worker pool and is distributed across active revisions according to the instance splits.
- Scale-down uses a 5-minute (300-second) stabilization window: the count stays at the highest recommendation of the preceding 5 minutes.

### Choosing a target

| Target | Workload |
| --- | --- |
| 80% to 90% | Steady, predictable background or batch work that isn't latency-sensitive. Lower cost, less headroom for bursts |
| 20% to 40% | Spiky or unpredictable CPU demand, strict latency requirements, or long container startup. Higher cost |

Start with the default target, monitor `run.googleapis.com/container/instance_count`, and adjust based on load testing.

## Notes

- If you use Cloud Run External Metrics Autoscaling (CREMA), switch the worker pool to manual scaling (https://docs.cloud.google.com/run/docs/configuring/workerpools/crema-autoscaling).
- To monitor the CPU usage that autoscaling uses, use `run.googleapis.com/container/cpu/usage`. Don't choose the target from `run.googleapis.com/container/cpu/utilizations`; it can differ from the utilization that autoscaling uses.
- Source inconsistency: the container runtime contract (https://docs.cloud.google.com/run/docs/container-contract) and the overview page (https://docs.cloud.google.com/run/docs/overview/what-is-cloud-run) still say "Worker pools don't automatically scale", and https://docs.cloud.google.com/run/docs/deploy-worker-pools still says that worker pools "do not support autoscaling" (checked 2026-12-24).
- If the exported file has `spec.template.metadata.name` (a revision name), delete it or set a new revision name before applying; revision names are immutable, so reusing the existing name with a changed configuration is rejected.
- Source: https://docs.cloud.google.com/run/docs/configuring/workerpools/cpu-autoscaling (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/run/docs/release-notes (November 18, 2026 entry; retrieved 2026-12-24)

## Related

- [manual-scaling.md](./manual-scaling.md)
- [deploy-worker-pools.md](./deploy-worker-pools.md)
- [managing-workerpools.md](./managing-workerpools.md)
