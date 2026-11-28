---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/images-overview
---

# Workbench images

Every Workbench instance runs on an image that Google builds and maintains; the image determines the operating system, the Python version, the preinstalled ML frameworks (such as TensorFlow and PyTorch), the GPU and CUDA stack, and the JupyterLab environment. Workbench provides two types of mutually exclusive images: VM images and custom containers.

## Signature / Usage

The page shows no code. Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/create (gcloud 593.0.0 help, create an instance from a VmImage family):

```bash
gcloud workbench instances create example-instance \
    --vm-image-project=cloud-notebooks-managed \
    --vm-image-family=workbench-instances \
    --machine-type=n1-standard-4 --location=us-central1-b
```

## Options / Props

### Choose an image type

| Option | VM images | Custom containers |
|---|---|---|
| What it is | A Google-built boot image that installs the operating system, frameworks, kernels, and JupyterLab directly on the instance host. | A Google-provided base container that runs on a Google-managed host. |
| Operating system | Debian | Host: Container-Optimized OS (COS), managed by Google Container: Ubuntu |
| How you customize | Add packages and micromamba environments to a running instance. The image itself is Google-managed and immutable. | Build a custom container image ahead of time and reuse it across many instances. |
| Host access | Full access to the instance host. | The COS host is Google-managed and not modifiable. |
| Best for | The default experience; workloads that need host access or custom system processes. | Customized environments that you can deploy at scale. |
| How to create | Create an instance with a specific version | Create an instance with a custom container |

## Notes

- VM images are private images, built by Google, that provision the required packages and kernels directly onto the host machine; Workbench supports Debian-based VM images.
- Custom containers: start from a Google-provided base container image, extend it, and provision instances from the container you build. Google publishes two variants of the base container image:
  - Standard: supports all Workbench features; includes pre-installed data science packages, CUDA libraries, Google Cloud JupyterLab integrations (BigQuery and Managed Service for Apache Spark), common system packages, and micromamba-based kernel management.
  - Slim: a minimal base image with JupyterLab, metadata-based JupyterLab configuration, and micromamba-based kernel management; you install any additional packages or extensions.
- A custom container runs on a Google-managed host based on Container-Optimized OS (COS) that provides features such as idle shutdown, the proxy agent, and service telemetry.
- Pre-installed packages: Workbench images can be configured to include specific ML frameworks (for example TensorFlow and PyTorch) and their supporting packages; Python with common data science packages such as numpy, scipy, matplotlib, pandas, nltk, pillow, scikit-image, opencv-python, and scikit-learn, among many others; JupyterLab notebook environments for quick prototyping; NVIDIA packages, including the NVIDIA driver, CUDA, cuDNN, and NCCL, for GPU-enabled instances.
- For base image URIs, sizes, supported Python versions and constraints see https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-custom-container.
- How to create: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-specific-version and https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-custom-container.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/images-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/create (gcloud 593.0.0 help)

## Related

- [image-versioning.md](./image-versioning.md)
- [support-policy.md](./support-policy.md)
- [create.md](./create.md)
