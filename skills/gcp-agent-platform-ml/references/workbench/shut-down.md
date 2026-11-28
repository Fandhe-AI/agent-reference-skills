---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/shut-down
---

# Shut down a Workbench instance

To stop any processing for a Workbench instance, shut down the instance. You incur costs for running an instance, in addition to other potential costs; shutting it down stops the costs for running it, while the other potential costs continue.

## Signature / Usage

Command-line form. Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/stop (gcloud 593.0.0 help):

```bash
gcloud workbench instances stop example-instance \
  --location=us-central1-a
```

In the console, the source opens JupyterLab, clicks **Shutdown all** next to each running process on the **Running Terminals and Kernels** tab, closes the instance's browser tab, and then selects the instance on the **Instances** page and clicks **Stop**.

## Notes

- Stop all running processes first "in case there are operations that need to complete before you shut down your Agent Platform Workbench instance, for example, I/O processes that are writing to disk."
- Pricing: https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#notebooks
- The page has no code; the command above is from the gcloud help.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/shut-down (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/stop (gcloud 593.0.0 help)

## Related

- [idle-shutdown.md](./idle-shutdown.md)
- [create-console-quickstart.md](./create-console-quickstart.md)
