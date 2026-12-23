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

The source also manages an existing instance with the Python client library (`notebooks_v2`; authenticate with Application Default Credentials). The stop and delete samples are in [shut-down.md](./shut-down.md).

Start a stopped instance:

```python
import sys

from google.api_core import exceptions
from google.cloud import notebooks_v2


def start_instance(
    project_id: str,
    location_id: str = "us-central1-a",
    instance_id: str = "example-instance",
) -> None:
    """Starts a stopped Workbench instance.

    Args:
        project_id: The Google Cloud project ID.
        location_id: The Compute Engine zone where the instance resides.
        instance_id: The ID of the Workbench instance to start.
    """
    client = notebooks_v2.NotebookServiceClient()
    name = f"projects/{project_id}/locations/{location_id}/instances/{instance_id}"
    request = notebooks_v2.StartInstanceRequest(name=name)

    try:
        operation = client.start_instance(request=request)
        print(f"Waiting for operation to complete: {operation.operation.name}")
        # The operation completes before the VM finishes booting, so the
        # state is usually PROVISIONING here.
        response = operation.result(timeout=300)
        print(f"Resource ID: {response.name}")
        print(f"Proxy URI: {response.proxy_uri}")
        print(f"State: {response.state.name}")
        print(
            "The instance is still starting up; call get_instance until the "
            "state is ACTIVE before connecting to JupyterLab."
        )
    except exceptions.NotFound as err:
        print(
            f"error: Instance '{instance_id}' not found in location "
            f"'{location_id}' for project '{project_id}': {err.message}",
            file=sys.stderr,
        )

```

Reset an instance (wipes its memory contents):

```python
import sys

from google.api_core import exceptions
from google.cloud import notebooks_v2


def reset_instance(
    project_id: str,
    location_id: str = "us-central1-a",
    instance_id: str = "example-instance",
) -> None:
    """Resets a Workbench instance.

    Args:
        project_id: The Google Cloud project ID.
        location_id: The Compute Engine zone where the instance resides.
        instance_id: The ID of the Workbench instance to reset.
    """
    client = notebooks_v2.NotebookServiceClient()
    name = f"projects/{project_id}/locations/{location_id}/instances/{instance_id}"
    request = notebooks_v2.ResetInstanceRequest(name=name)

    try:
        operation = client.reset_instance(request=request)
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

Get one instance:

```python
import sys

from google.api_core import exceptions
from google.cloud import notebooks_v2


def get_instance(
    project_id: str,
    location_id: str = "us-central1-a",
    instance_id: str = "example-instance",
) -> None:
    """Gets details for a Workbench instance.

    Args:
        project_id: The Google Cloud project ID.
        location_id: The Compute Engine zone where the instance resides.
        instance_id: The ID of the Workbench instance to retrieve.
    """
    client = notebooks_v2.NotebookServiceClient()
    name = f"projects/{project_id}/locations/{location_id}/instances/{instance_id}"
    request = notebooks_v2.GetInstanceRequest(name=name)

    try:
        response = client.get_instance(request=request)
        print(f"Resource ID: {response.name}")
        print(f"Creation Date: {response.create_time}")
        print(f"Health State: {response.health_state.name}")
        print(f"Proxy URI: {response.proxy_uri}")
        print(f"State: {response.state.name}")
    except exceptions.NotFound as err:
        print(
            f"error: Instance '{instance_id}' not found in location "
            f"'{location_id}' for project '{project_id}': {err.message}",
            file=sys.stderr,
        )

```

List the instances in a zone:

```python
import sys

from google.api_core import exceptions
from google.cloud import notebooks_v2


def list_instances(
    project_id: str,
    location_id: str = "us-central1-a",
) -> None:
    """Lists Workbench instances in a zone.

    Args:
        project_id: The Google Cloud project ID.
        location_id: The Compute Engine zone to list instances from.
    """
    client = notebooks_v2.NotebookServiceClient()
    parent = f"projects/{project_id}/locations/{location_id}"
    request = notebooks_v2.ListInstancesRequest(parent=parent)

    try:
        response = client.list_instances(request=request)
        for instance in response:
            print(f"Resource ID: {instance.name}")
            print(f"Creation Date: {instance.create_time}")
            print(f"Instance ID: {instance.id}")
            print(f"Proxy URI: {instance.proxy_uri}")
            print(f"State: {instance.state.name}")
    except exceptions.NotFound as err:
        print(
            f"error: Could not list instances in location '{location_id}' "
            f"for project '{project_id}': {err.message}",
            file=sys.stderr,
        )

```

## Notes

- The **Open JupyterLab** link is disabled while the instance is provisioning; wait for the instance status to become active. In JupyterLab, **File > New > Notebook** with the **Python 3** kernel opens a new notebook file.
- Reset: "Resetting an instance forcibly wipes the memory contents of your instance and resets the instance to its initial state."
- Irreversible: deleting the instance, or the project, removes the resources; try these steps in a disposable project first. To avoid continued billing, the source deletes the project if it was created only for this quickstart, and otherwise deletes the instance.
- `roles/notebooks.admin` is described in the Notebooks IAM roles reference as "Full access to Notebooks, all resources."
- Name change: Vertex AI Workbench instances are now Gemini Enterprise Agent Platform Workbench instances.
- The gcloud command above is borrowed from the create page (its placeholders are explained in create.md); the Python samples are from the source page.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-console-quickstart (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create

## Related

- [create.md](./create.md)
- [shut-down.md](./shut-down.md)
- [introduction.md](./introduction.md)
