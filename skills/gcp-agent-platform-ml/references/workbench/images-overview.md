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
- Antigravity CLI (GA, November 30, 2026): a terminal AI coding agent available on instances that use a Debian 12 (`workbench-instances-2603`) or later image; it isn't installed on Debian 11 (`workbench-instances`) images. New instances have it turned on by default. To turn it off, set the `enable-antigravity` metadata key to `false`, then stop and start the instance; the `agy` command stays installed, so block model calls by withholding `aiplatform.endpoints.predict` or with an organization policy on models.
- Antigravity CLI security: it runs with the credentials active on the instance (by default the instance's service account) and asks for approval before it takes an action such as editing a file, running a shell command or fetching a URL; skipping approval prompts is disabled. Both the user and the instance's service account need `roles/aiplatform.user` (or equivalent permissions).
- Removed tools: the legacy Gemini CLI and its JupyterLab launcher extension are removed from new VM and custom container images (December 3, 2026). OpenCode is removed in `workbench-instances-2603` image `20261130-2130-rc0`; after an upgrade the launcher tiles are removed at the next start, and OpenCode data in the home directory isn't deleted.
- The `workbench-instances` family used in the example reached end of support on December 15, 2026; create new instances with `workbench-instances-2603` (see [image-versioning.md](./image-versioning.md)).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/antigravity-cli (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/release-notes (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/release-notes-image/workbench-instances-2603 (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/images-overview (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/create (gcloud 593.0.0 help)

## Related

- [image-versioning.md](./image-versioning.md)
- [support-policy.md](./support-policy.md)
- [create.md](./create.md)
