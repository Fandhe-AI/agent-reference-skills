---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/notebook-solution
---

# Choose a notebook solution: Colab Enterprise or Workbench

Agent Platform provides two notebook environment solutions. Colab Enterprise is a collaborative, managed notebook environment with the security and compliance capabilities of Google Cloud, for projects whose priorities are to collaborate with others and to avoid managing infrastructure. Gemini Enterprise Agent Platform Workbench is a Jupyter notebook-based environment provided through VM instances, for projects whose priorities are control and customizability.

## Signature / Usage

The page shows no code. Workbench is provided through VM instances prepackaged with JupyterLab. Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/create (gcloud 593.0.0 help, create an instance from a VmImage family):

```bash
gcloud workbench instances create example-instance \
    --vm-image-project=cloud-notebooks-managed \
    --vm-image-family=workbench-instances \
    --machine-type=n1-standard-4 --location=us-central1-b
```

## Notes

- Colab Enterprise strengths listed in the source:
  - Share and collaborate: share a notebook with a single user, Google group, or Google Workspace domain; access is controlled through IAM.
  - Managed compute: Colab Enterprise provisions a runtime when you need it; runtimes can be configured for specific needs, and Colab Enterprise starts them and shuts them down when no longer needed.
  - Integrated into the Google Cloud console, with features built into both Agent Platform and BigQuery.
  - Write code with Gemini assistance: Gemini in Agent Platform code completion suggestions and the **Help me code** tool. Labeled Preview: "This feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms. Pre-GA features are available "as is" and might have limited support."
- Workbench strengths listed in the source:
  - All instances are prepackaged with JupyterLab, a preinstalled suite of deep learning packages (TensorFlow and PyTorch), support for GPU accelerators, the ability to sync with a GitHub repository, and Google Cloud authentication and authorization.
  - Kernels based on conda environments; an added conda environment appears as a kernel (for example R, Apache Beam, or earlier TensorFlow, PyTorch or Python versions).
  - Access to data from JupyterLab's navigation menu through the Cloud Storage and BigQuery integrations.
  - Notebook runs on a recurring schedule, which run even while the instance is shut down.
  - Automated shutdown for idle instances; custom containers based on a Google-provided base container image; third party credentials through Workforce Identity Federation; health status monitoring.
  - Editable Deep Learning VM instances: API methods for modifying the underlying VM through the Notebooks API. "You can't edit the underlying VM of an instance by using the Google Cloud console or the Compute Engine API."
- Colab Enterprise has its own docs (https://docs.cloud.google.com/colab/docs/introduction), covered in the colab-enterprise category of this skill.
- Name change: Vertex AI Colab Enterprise is now Gemini Enterprise Agent Platform Colab Enterprise.
- The `workbench-instances` family used in the example reached end of support on December 15, 2026; create new instances with `workbench-instances-2603` (see [image-versioning.md](./image-versioning.md)).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/release-notes (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/notebook-solution (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/create (gcloud 593.0.0 help)

## Related

- [introduction.md](./introduction.md)
- [idle-shutdown.md](./idle-shutdown.md)
- [create.md](./create.md)
