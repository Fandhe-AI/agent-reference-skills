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

Stop an instance with the Python client library (`notebooks_v2`; authenticate with Application Default Credentials).

```python
import sys

from google.api_core import exceptions
from google.cloud import notebooks_v2


def stop_instance(
    project_id: str,
    location_id: str = "us-central1-a",
    instance_id: str = "example-instance",
) -> None:
    """Stops a running Workbench instance.

    Args:
        project_id: The Google Cloud project ID.
        location_id: The Compute Engine zone where the instance resides.
        instance_id: The ID of the Workbench instance to stop.
    """
    client = notebooks_v2.NotebookServiceClient()
    name = f"projects/{project_id}/locations/{location_id}/instances/{instance_id}"
    request = notebooks_v2.StopInstanceRequest(name=name)

    try:
        operation = client.stop_instance(request=request)
        print(f"Waiting for operation to complete: {operation.operation.name}")
        response = operation.result(timeout=300)
        print(f"Resource ID: {response.name}")
        print(f"State: {response.state.name}")
    except exceptions.NotFound as err:
        print(
            f"error: Instance '{instance_id}' not found in location "
            f"'{location_id}' for project '{project_id}': {err.message}",
            file=sys.stderr,
        )

```

Delete an instance (irreversible):

```python
import sys

from google.api_core import exceptions
from google.cloud import notebooks_v2


def delete_instance(
    project_id: str,
    location_id: str = "us-central1-a",
    instance_id: str = "example-instance",
) -> None:
    """Deletes a Workbench instance.

    Args:
        project_id: The Google Cloud project ID.
        location_id: The Compute Engine zone where the instance resides.
        instance_id: The ID of the Workbench instance to delete.
    """
    client = notebooks_v2.NotebookServiceClient()
    name = f"projects/{project_id}/locations/{location_id}/instances/{instance_id}"
    request = notebooks_v2.DeleteInstanceRequest(name=name)

    try:
        operation = client.delete_instance(request=request)
        print(f"Waiting for operation to complete: {operation.operation.name}")
        operation.result(timeout=300)
        print(f"Resource ID: {name}")
        print(f"Location: {location_id}")
        print(f"Operation Done: {operation.done()}")
    except exceptions.NotFound as err:
        print(
            f"error: Instance '{instance_id}' not found in location "
            f"'{location_id}' for project '{project_id}': {err.message}",
            file=sys.stderr,
        )

```

## Notes

- Stop all running processes first "in case there are operations that need to complete before you shut down your Agent Platform Workbench instance, for example, I/O processes that are writing to disk."
- Pricing: https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#notebooks
- The gcloud command above is from the gcloud help; the Python samples are from the source page.
- Deleting an instance can't be undone; back up the data you need first and check the project, location and instance ID.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/shut-down (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/stop (gcloud 593.0.0 help)

## Related

- [idle-shutdown.md](./idle-shutdown.md)
- [create-console-quickstart.md](./create-console-quickstart.md)
