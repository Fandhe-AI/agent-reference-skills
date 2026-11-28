---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/understanding-training-service
---

# Understand the Custom Training Service

How Agent Platform manages the worker VMs through the lifecycle of a training job, and how it handles training errors, so you can adapt your training code.

## Signature / Usage

### Job lifecycle

- Queue: a `CustomJob` or `HyperparameterTuningJob` may stay in `JOB_STATE_QUEUED` until enough custom training quota is available.
- Start: workers are scheduled in parallel; code starts on each worker as soon as it is available; when all workers are available the state becomes `JOB_STATE_RUNNING`.
- Restart: a worker can be restarted with the same hostname after VM maintenance or a non-zero exit.
- Success: the job completes when its primary replica exits with exit code 0; all other workers are then shut down.

### Example job with a second worker pool

Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --worker-pool-spec=machine-type=MACHINE_TYPE,replica-count=REPLICA_COUNT,container-image-uri=CUSTOM_CONTAINER_IMAGE_URI \
  --worker-pool-spec=machine-type=SECOND_POOL_MACHINE_TYPE,replica-count=SECOND_POOL_REPLICA_COUNT,container-image-uri=SECOND_POOL_CUSTOM_CONTAINER_IMAGE_URI
```

## Options / Props

### Common errors

| Error type | Error message / log | Note |
|---|---|---|
| User code exception | The replica `REPLICA_NAME` exited with a non-zero status of `EXIT_CODE`. Termination reason: `REASON`. | For potentially transient exit codes Agent Platform retries the job up to three times: `SIGABRT`, `ExitCode 6`, `ExitCode 134` (custom containers), `SIGSEGV`, `ExitCode 11`, `ExitCode 139` (custom containers). |
| Out-of-memory | The replica `REPLICA_NAME` ran out of memory and exited with a non-zero status of `EXIT_CODE`. | GKE reserves memory on Agent Platform nodes. On the smallest machine types (such as `n1-standard-4`), system agents can take up to 40% of total memory; the overhead is relatively small on larger VMs. |
| Insufficient capacity in your region (Compute Engine stockout) | Resources are insufficient in region: `REGION_NAME`. Try a different region or use a different accelerator. | A stockout is unrelated to project quota; Agent Platform attempts to restart the job up to three times. For jobs on A2 and A3 VMs, Dynamic Workload Scheduler can schedule jobs that run when GPU resources become available. |

## Notes

- Restart and retry behavior:
  - Non-permanent error (not in the common errors): The restarted worker continues, up to five restarts per worker. After five restarts, if a worker fails again, the entire job is retried up to three times before it fails.
  - Common error (permanent): Agent Platform shuts down the entire job. Containers that restart before the shutdown may produce logs in Cloud Logging.
  - Internal error: Agent Platform attempts to restart the job twice (three attempts in total), then returns `Internal error occurred for the current attempt`.
- About one minute after a job ends, Agent Platform sets the error code on the training job object, based on the exit code.
- Save checkpoints regularly so a restarted worker can restore from them; if training is expected to take more than four hours, save at least once every four hours.
- Workers start in parallel; a distribution strategy in your training code may need manual adjustment (TensorFlow and PyTorch distribution strategies are linked in the source).
- Stockouts and Dynamic Workload Scheduler: see https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/schedule-jobs-dws (Compute Engine capacity itself is in `gcp-compute`).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/understanding-training-service (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job

## Related

- [create-custom-job.md](./create-custom-job.md)
- [code-requirements.md](./code-requirements.md)
- [overview.md](./overview.md)
