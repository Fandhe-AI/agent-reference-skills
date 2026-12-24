---
source: https://docs.cloud.google.com/run/docs/configuring/workerpools/manual-scaling
---

# Manually scale worker pools

Manual scaling sets a specific instance count without redeploying. Use it for a fixed number of instances, or to control the count from your own system. To scale on CPU utilization instead, see [cpu-autoscaling.md](./cpu-autoscaling.md). Changing the scaling mode or manual instance count does not create a new revision.

## Signature / Usage

### gcloud

```bash
gcloud beta run worker-pools deploy WORKER_POOL \
    --scaling=INSTANCE_COUNT \
    --image IMAGE_URL
```

```bash
gcloud beta run worker-pools update WORKER_POOL \
    --scaling=INSTANCE_COUNT
```

The GA commands `gcloud run worker-pools deploy` / `update` have no `--scaling` flag; use `--instances=INSTANCE_COUNT` there (see Notes).

### YAML

```bash
gcloud run worker-pools describe WORKER_POOL --format export > worker-pool.yaml
```

Adapted (not in the official docs): indented `name` and `annotations` under `metadata`; the source shows them at the top level.

```yaml
apiVersion: run.googleapis.com/v1
kind: WorkerPool
metadata:
  name: WORKER_POOL
  annotations:
    run.googleapis.com/scalingMode: manual
    run.googleapis.com/manualInstanceCount: "INSTANCE_COUNT"
```

```bash
gcloud run worker-pools replace worker-pool.yaml
```

### REST

Adapted (not in the official docs): quoted the URL (the `?` is otherwise subject to shell globbing) and removed the stray leading indentation.

```bash
curl -H "Content-Type: application/json" \
-H "Authorization: Bearer ACCESS_TOKEN" \
-X PATCH \
-d '{"scaling":{"scalingMode":"MANUAL","manualInstanceCount":INSTANCE_COUNT}}' \
"https://run.googleapis.com/v2/projects/PROJECT_ID/locations/REGION/workerPools/WORKER_POOL?update_mask=scaling.scalingMode,scaling.manualInstanceCount"
```

### Disable a worker pool

```bash
gcloud beta run worker-pools update WORKER_POOL --scaling=0
```

## Options / Props

| Name | Description |
| --- | --- |
| `--scaling` (beta) | Instance count; an integer sets manual scaling, `0` disables the pool, `auto` turns on CPU autoscaling |
| `--instances` | Number of instances as a fixed count (manual scaling) |
| `run.googleapis.com/scalingMode: manual`, `run.googleapis.com/manualInstanceCount` | YAML annotations for the mode and the instance count |
| `scaling.scalingMode` = `MANUAL`, `scaling.manualInstanceCount` | REST fields (list both in `update_mask`) |
| `scaling_mode = "MANUAL"` / `manual_instance_count` | Terraform fields |

| Role | Scope |
| --- | --- |
| Cloud Run Developer (`roles/run.developer`) | the worker pool |
| Service Account User (`roles/iam.serviceAccountUser`) | the service identity |

## Notes

- Billing: with manual scaling every requested instance is billed as an active instance, even if idle. Pricing: https://cloud.google.com/run/pricing
- Setting 0 shuts down all instances; the console shows the setting as "Scaling: Manual (Instances: )".
- Source inconsistency: this page now uses `gcloud beta ... --scaling` (on 2026-11-15 it used `gcloud run ... --instances`), while https://docs.cloud.google.com/run/docs/managing/workerpools still disables a pool with `--instances=0`. The gcloud help for both flags asks for a positive integer, although both pages use `0`.
- Corrected from the official docs: the YAML has `name` and `annotations` at the same level as `metadata`; they are indented under it here. The `update_mask` URL is quoted.
- The source also shows Console and Terraform forms, omitted here.
- If the exported file has `spec.template.metadata.name` (a revision name), delete it or set a new revision name before applying; revision names are immutable, so reusing the existing name with a changed configuration is rejected.
- Source: https://docs.cloud.google.com/run/docs/configuring/workerpools/manual-scaling (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/run/worker-pools/update (`--scaling`, `--instances`; retrieved 2026-12-24)

## Related

- [cpu-autoscaling.md](./cpu-autoscaling.md)
- [deploy-worker-pools.md](./deploy-worker-pools.md)
- [managing-workerpools.md](./managing-workerpools.md)
