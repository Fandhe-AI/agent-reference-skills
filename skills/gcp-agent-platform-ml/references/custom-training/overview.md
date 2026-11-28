---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview
---

# Serverless Training Overview

Gemini Enterprise Agent Platform provides a managed training service that runs training applications based on any ML framework on Google Cloud infrastructure. It has integrated support for PyTorch, TensorFlow, scikit-learn and XGBoost. This page covers the benefits, the workflow and the training options.

## Signature / Usage

### Workflow

1. Load and prepare training data (Cloud Storage, BigQuery, or NFS shares such as Google Cloud NetApp Volumes or Filestore; or a managed dataset when using a training pipeline).
2. Prepare the training application: follow training code best practices, choose a container type, package the application.
3. Configure a training job: custom job, hyperparameter tuning job or training pipeline, plus compute and container settings.
4. Create the training job (Google Cloud console, Google Cloud CLI, Agent Platform SDK for Python or Agent Platform API).
5. (Optional) Import model artifacts into Model Registry on Gemini Enterprise Agent Platform to get inferences.

A job provisions one VM (single node) or more (distributed training), runs the containerized training application, and deletes the VMs after the job completes.

### Create a custom job (gcloud CLI, custom container image)

Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --worker-pool-spec=machine-type=MACHINE_TYPE,replica-count=REPLICA_COUNT,container-image-uri=CUSTOM_CONTAINER_IMAGE_URI
```

## Options / Props

### Prebuilt vs custom container images

| Specifications | Prebuilt container images | Custom container images |
|---|---|---|
| ML framework | Each container image is specific to an ML framework. | Use any ML framework or use none. |
| ML framework version | Each container image is specific to an ML framework version. | Use any ML framework version, including minor versions and nightly builds. |
| Application dependencies | Common dependencies for the ML framework are pre-installed. You can specify additional dependencies to install in your training application. | Pre-install the dependencies that your training application needs. |
| Application delivery format | Python source distribution; single Python file. | Pre-install the training application in the custom container image. |
| Effort to set up | Low | High |
| Recommended for | Python training applications based on an ML framework and framework version that has a prebuilt container image available. | Greater customization and control; non-Python training applications; private or custom dependencies; frameworks or versions with no prebuilt container image. |

## Notes

- Training job types:
  - Custom job: SDK class: `CustomJob`; Description: Runs your training application. Prebuilt images output model artifacts to the specified Cloud Storage bucket; custom images can also output elsewhere.
  - Hyperparameter tuning job: SDK class: `HyperparameterTuningJob`; Description: Runs multiple trials with different hyperparameter values; you specify the value ranges and the metrics to optimize.
  - Training pipeline: SDK class: `CustomTrainingJob`; Description: Runs a custom job or hyperparameter tuning job and optionally exports model artifacts to create a model resource; can use a managed dataset.
- Compute resources:
  - VM machine type: Different machine types offer different CPUs, memory size and bandwidth.
  - GPUs: One or more GPUs can be added to A2 or N1 type VMs.
  - TPUs: With a TPU VM you can specify only one worker pool, and that worker pool can have only one replica.
  - Boot disks: SSDs (default per this page) or HDDs; between 100 GiB (default) and 64,000 GiB; all VMs in a worker pool must use the same type and size.
- Container configuration:
  - Prebuilt: Prebuilt image URI; Cloud Storage URI of the Python source distribution (if packaged that way); entry point module; optional command-line arguments.
  - Custom: Image URI (Artifact Registry or Docker Hub); optional override of `ENTRYPOINT` or `CMD`.
- Training code best practices cover: access to Google Cloud services, loading input data, autologging for experiment tracking, exporting model artifacts, Agent Platform environment variables, and resilience to VM restarts.
- Reduction Server is an all-reduce algorithm that can increase throughput and reduce latency of multi-node distributed training on NVIDIA GPUs.
- Enterprise security features listed: VPC peering, VPC Service Controls, customer-managed encryption keys, IAM for service account access, data isolation with single-tenant project boundaries (see `gcp-security` for CMEK / VPC Service Controls and `gcp-networking` for VPC).
- Formerly called Vertex AI Training / Vertex AI Serverless Training; now Gemini Enterprise Agent Platform Managed Training / Serverless Training.
- The generative-AI side (Gemini models, tuning of generative models) is in `gcp-agent-platform`.
- The source also shows Console steps and links to a Hello serverless training tutorial.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job

## Related

- [custom-training-methods.md](./custom-training-methods.md)
- [code-requirements.md](./code-requirements.md)
- [create-python-pre-built-container.md](./create-python-pre-built-container.md)
- [create-custom-container.md](./create-custom-container.md)
- [create-custom-job.md](./create-custom-job.md)
- [understanding-training-service.md](./understanding-training-service.md)
