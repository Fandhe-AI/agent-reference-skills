---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/custom-training-methods
---

# Custom Training Methods

Compares the ways of running your own training code (instead of AutoML) as serverless training: custom jobs, hyperparameter tuning jobs and training pipelines, prebuilt vs custom containers, and distributed training with multiple worker pools.

## Signature / Usage

### Worker pools for distributed training

Use the first worker pool for the primary replica with replica count 1; add more pools for worker, parameter server or evaluator replicas if your framework supports them.

Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --worker-pool-spec=machine-type=MACHINE_TYPE,replica-count=REPLICA_COUNT,container-image-uri=CUSTOM_CONTAINER_IMAGE_URI \
  --worker-pool-spec=machine-type=SECOND_POOL_MACHINE_TYPE,replica-count=SECOND_POOL_REPLICA_COUNT,container-image-uri=SECOND_POOL_CUSTOM_CONTAINER_IMAGE_URI
```

## Notes

- Training resources:
  - Custom job: Settings Agent Platform needs to run your training code: one `WorkerPoolSpec` for single-node training or multiple worker pools for distributed training; optional `Scheduling`, environment variables, custom service account, VPC Network Peering.
  - Hyperparameter tuning job: A custom job with additional settings such as the metric.
  - Training pipeline: Orchestrates custom jobs or hyperparameter tuning jobs with extra steps, such as loading a dataset or uploading the model to Agent Platform after a successful job.
- Per worker pool settings:
  - Machine types and accelerators: Set per worker pool; available types: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute
  - Training code type: Either a Python training application (`PythonPackageSpec`) or a custom container (`ContainerSpec`).
- If you create a Python training application with TensorFlow, PyTorch, scikit-learn or XGBoost, you can use prebuilt containers to run it.
- The console **Training pipelines** page also shows AutoML training pipelines; use the **Model type** column to distinguish them.
- To run serverless training jobs on a persistent resource, see https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-create
- The source also shows Console links; no code of its own.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/custom-training-methods (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job

## Related

- [create-custom-job.md](./create-custom-job.md)
- [create-python-pre-built-container.md](./create-python-pre-built-container.md)
- [create-custom-container.md](./create-custom-container.md)
- [code-requirements.md](./code-requirements.md)
