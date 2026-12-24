---
source: https://docs.cloud.google.com/composer/docs/composer-3/environment-scaling
---

# Managed Airflow (Gen 3) environment scaling

Describes how Managed Airflow (Gen 3) environments autoscale Airflow workers, which scale and performance parameters you can set, how multiple schedulers and DAG processors work, and how Airflow database disk space grows.

## Signature / Usage

### Set scale and performance parameters at creation

The source page has no code block. This is the source's environment creation command that sets the environment size, the CPU, memory and disk limits of each component, the number of schedulers, triggerers and DAG processors, and the minimum and maximum number of workers (all upper-case values are placeholders).

```bash
gcloud composer environments create ENVIRONMENT_NAME \
    --location LOCATION \
    --image-version composer-3-airflow-3.3.1-build.16 \
    --service-account "SERVICE_ACCOUNT" \
    --environment-size ENVIRONMENT_SIZE \
    --scheduler-count SCHEDULER_COUNT \
    --scheduler-cpu SCHEDULER_CPU \
    --scheduler-memory SCHEDULER_MEMORY \
    --scheduler-storage SCHEDULER_STORAGE \
    --triggerer-count TRIGGERER_COUNT \
    --triggerer-cpu TRIGGERER_CPU \
    --triggerer-memory TRIGGERER_MEMORY \
    --dag-processor-count DAG_PROCESSOR_COUNT \
    --dag-processor-cpu DAG_PROCESSOR_CPU \
    --dag-processor-memory DAG_PROCESSOR_MEMORY \
    --dag-processor-storage DAG_PROCESSOR_STORAGE \
    --web-server-cpu WEB_SERVER_CPU \
    --web-server-memory WEB_SERVER_MEMORY \
    --web-server-storage WEB_SERVER_STORAGE \
    --worker-cpu WORKER_CPU \
    --worker-memory WORKER_MEMORY \
    --worker-storage WORKER_STORAGE \
    --min-workers WORKERS_MIN \
    --max-workers WORKERS_MAX
```

## Options / Props

### Worker autoscaling

| Item | Behavior |
|------|----------|
| Heavy load | Managed Airflow automatically increases the number of workers. |
| Unused workers | Removed to save resources and costs. |
| Limits | You can set the minimum and maximum number of workers and adjust them at any time. |
| Scaling metric | Number of workers is adjusted based on the Scaling Factor Target metric. |
| Metric inputs | Current number of workers; number of Celery tasks in the Celery queue that are not assigned to a worker; number of idle workers; `celery.worker_concurrency` Airflow configuration option. |

### GKE autoscalers used

| Autoscaler | Description |
|------------|-------------|
| Horizontal Pod Autoscaler (HPA) | Configured by Managed Airflow in the environment's cluster. |
| Cluster Autoscaler (CA) | Configured by Managed Airflow in the environment's cluster. |
| Node auto-provisioning (NAP) | Configured by Managed Airflow in the environment's cluster. |

### Scale and performance parameters

| Parameter | Description |
|-----------|-------------|
| CPU, memory, disk limits | Adjustable for workers, schedulers, DAG processors, triggerers, and the web server (vertical scaling), at any time. |
| Environment size | Controls performance parameters of the managed Managed Airflow infrastructure, including the Airflow database; a larger size helps with many DAGs and tasks and increases the amount of Airflow task log entries processed with minimal delay. |
| Environment presets | Selected in Google Cloud console on creation; set the initial limits, scale and performance parameters, including environment size. |
| Number of schedulers and DAG processors | Set and adjust at any time; Managed Airflow doesn't automatically scale them. |
| Database disk space | Increases automatically to accommodate demand. |

## Notes

- Source: https://docs.cloud.google.com/composer/docs/composer-3/environment-scaling (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/composer/docs/composer-3/create-environments (the source page has no code block). `--environment-size` accepts `small`, `medium`, `large`, `extra-large`; gcloud 593.0.0 rejects the placeholders until they are replaced.
- Managed Airflow configures the three GKE autoscalers in the environment's cluster, which automatically scales the number of nodes, the machine type and the number of workers.
- Environment size is different from environment presets: the size determines only the performance parameters of the managed infrastructure of the environment.
- The source links to separate pages for selecting optimal parameters (Optimize environment performance and costs) and for changing them (Scale environments). Pricing is on https://docs.cloud.google.com/composer/pricing.
- Naming: Managed Service for Apache Airflow was formerly Cloud Composer.
- Source: https://docs.cloud.google.com/composer/docs/composer-3/create-environments (retrieved 2026-12-24): image version of the borrowed create command.

## Related

- [update-environments.md](./update-environments.md)
- [environment-architecture.md](./environment-architecture.md)
- [composer-overview.md](./composer-overview.md)
