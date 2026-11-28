---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-console-quickstart
---

# Quickstart: create a Workbench instance in the Google Cloud console

Create a Gemini Enterprise Agent Platform Workbench instance and open JupyterLab by using the Google Cloud console, then stop, start, reset, or delete the instance. The Notebooks API manages Workbench resources; the Agent Platform API manages Agent Platform resources. Requires Notebooks Admin (`roles/notebooks.admin`) on the project, or the permissions through custom or other predefined roles.

## Signature / Usage

In the console, the source creates an instance named `my-instance` from **Instances > Create new**, opens it with **Open JupyterLab** once the instance is active, and stops, starts, resets or deletes it from the same **Instances** page (https://console.cloud.google.com/agent-platform/workbench/instances).

The creation step from the command line (Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create):

```bash
gcloud workbench instances create INSTANCE_NAME \
    --project=PROJECT_ID \
    --location=LOCATION \
    --vm-image-project=VM_IMAGE_PROJECT \
    --vm-image-name=VM_IMAGE_NAME \
    --machine-type=MACHINE_TYPE \
    --metadata=METADATA
```

## Notes

- The **Open JupyterLab** link is disabled while the instance is provisioning; wait for the instance status to become active. In JupyterLab, **File > New > Notebook** with the **Python 3** kernel opens a new notebook file.
- Reset: "Resetting an instance forcibly wipes the memory contents of your instance and resets the instance to its initial state."
- Irreversible: deleting the instance, or the project, removes the resources; try these steps in a disposable project first. To avoid continued billing, the source deletes the project if it was created only for this quickstart, and otherwise deletes the instance.
- `roles/notebooks.admin` is described in the Notebooks IAM roles reference as "Full access to Notebooks, all resources."
- Name change: Vertex AI Workbench instances are now Gemini Enterprise Agent Platform Workbench instances.
- The source page has no code; the command above is borrowed from the create page (its placeholders are explained in create.md).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-console-quickstart (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create

## Related

- [create.md](./create.md)
- [shut-down.md](./shut-down.md)
- [introduction.md](./introduction.md)
