---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/introduction
---

# Introduction to Agent Platform Workbench instances

Gemini Enterprise Agent Platform Workbench instances are Jupyter notebook-based development environments for the entire data science workflow. They are prepackaged with JupyterLab and a preinstalled suite of deep learning packages (TensorFlow and PyTorch), can be CPU-only or GPU-enabled, sync with a GitHub repository, and are protected by Google Cloud authentication and authorization.

## Signature / Usage

The introduction page shows no code. It says the underlying VM is edited through the Notebooks API `projects.locations.instances.patch` method or `gcloud workbench instances update`. Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/update (gcloud 593.0.0 help):

```bash
gcloud workbench instances update example-instance \
  --machine-type=n1-standard-8 --location=us-central1-a
```

## Notes

- Capabilities described in the source:
  - Access to data: the Cloud Storage integration (browse data and files) and the BigQuery integration (browse tables, write queries, preview results, load data into your notebook) in JupyterLab's navigation menu.
  - Executor: run a notebook file once or on a schedule, on the environment and hardware you choose; the code runs on Agent Platform custom training. Scheduled runs execute even while the instance is shut down; executed runs are stored in a Cloud Storage bucket.
  - VPC: the default Google-managed network (default VPC network and subnet) or a VPC network you specify; use within a service perimeter is supported.
  - CMEK instead of Google-managed encryption keys; Confidential Computing (enable the Confidential VM service when you create the instance).
  - Idle shutdown is on by default; the time can be changed or the feature turned off.
  - Conda environments: kernels are based on conda environments; an added environment appears as a kernel (for example R, Apache Beam, or earlier TensorFlow, PyTorch or Python versions).
  - Custom containers: start from a Google-provided base container image, modify it, and create an instance from it.
  - Managed Service for Apache Spark integration: run a notebook file on a cluster from JupyterLab.
  - Reservations: Compute Engine reservations help make sure VM resources (memory and vCPUs, optional GPUs and Local SSD disks) are available.
  - Third party credentials: Workforce Identity Federation grants a group of users access through a proxy; access is granted by assigning a workforce pool principal to the instance's service account.
- Limitations from the source:
  - Third party JupyterLab extensions aren't supported.
  - With Access Context Manager and Chrome Enterprise Premium context-aware access controls, access is evaluated each time the user authenticates to the instance (for example the first time the user accesses JupyterLab, and whenever they access it thereafter if their web browser's cookie has expired).
  - A custom container that isn't derived from the Google-provided base container (`gcr.io/deeplearning-platform-release/workbench-container:latest`) increases the risks of compatibility issues and isn't supported.
  - Instances expect images from the `cloud-notebooks-managed` project; custom VM images or Deep Learning VM images can be possible, but Workbench doesn't provide any support for unexpected behaviors or malfunctions with them.
  - The underlying VM can't be edited through the Google Cloud console or the Compute Engine API.
  - In instances that use VPC Service Controls, use of the executor isn't supported.
  - The accelerator type must be available in the instance's zone.
- Resource tags: when you create an instance, Workbench attaches the Compute Engine resource tag `vertex-workbench-instances:prod=READ_ONLY`, used only for internal purposes; other tags are managed through the underlying Compute Engine VM.
- Name change: Vertex AI Workbench is now "Gemini Enterprise Agent Platform Workbench" (also written "Agent Platform Workbench" in the source). Colab Enterprise is the other notebook option (see notebook-solution.md).
- The source page has no code or Console steps; it links to the Cloud Storage, BigQuery, executor, CMEK, Confidential Computing, conda environment, custom container, Spark, reservation and third party credential pages.
- The base container named above (`gcr.io/deeplearning-platform-release/workbench-container:latest`) belongs to the `workbench-container` family (Python 3.10), which reached end of support on December 15, 2026. The release notes name `workbench-container-2606` as an actively supported family to upgrade to; the custom container page lists its Python 3.12 image as `us-docker.pkg.dev/workbench-images/gcr.io/workbench-container-2606:latest` (see [image-versioning.md](./image-versioning.md)).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/release-notes (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-custom-container (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/introduction (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/update (gcloud 593.0.0 help)

## Related

- [notebook-solution.md](./notebook-solution.md)
- [create.md](./create.md)
- [idle-shutdown.md](./idle-shutdown.md)
- [iam.md](./iam.md)
