---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/upgrade
---

# Upgrade a Workbench instance environment

Workbench instances are Deep Learning VM Images instances with JupyterLab enabled. You can upgrade the environment automatically (on a schedule you set at creation) or manually. Upgrades replace the boot disk image and preserve the data disk.

## Signature / Usage

Manual upgrade from the command line. Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/upgrade (gcloud 593.0.0 help):

```bash
gcloud workbench instances upgrade example-instance \
  --location=us-central1-a
```

Without `--image-family`, the instance is upgraded to the latest image in its current image family. To move to another image family (for example from `workbench-instances` to `workbench-instances-2603`) without recreating the instance, specify the target family. Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-image-versions:

```bash
gcloud workbench instances upgrade INSTANCE_NAME \
  --location=LOCATION \
  --image-family=projects/IMAGE_PROJECT/global/images/family/IMAGE_FAMILY
```

`IMAGE_PROJECT` is the project that hosts the image family (for example `cloud-notebooks-managed`), and `IMAGE_FAMILY` is the target family (for example `workbench-instances-2603`).

Console: **Instances** page, click the instance name, **Upgrade** on the **Instance details** page, confirm your data is backed up, then **Upgrade**. To roll back, use **Rollback** under **Upgrade history**; the instance is rolled back to the previous version.

Check whether an instance can be upgraded, using the Python client library (`notebooks_v2`; authenticate with Application Default Credentials).

```python
import sys

from google.api_core import exceptions
from google.cloud import notebooks_v2


def check_instance_upgradability(
    project_id: str,
    location_id: str = "us-central1-a",
    instance_id: str = "example-instance",
) -> None:
    """Checks whether a Workbench instance can be upgraded.

    Args:
        project_id: The Google Cloud project ID.
        location_id: The Compute Engine zone where the instance resides.
        instance_id: The ID of the Workbench instance to check.
    """
    client = notebooks_v2.NotebookServiceClient()
    name = f"projects/{project_id}/locations/{location_id}/instances/{instance_id}"
    request = notebooks_v2.CheckInstanceUpgradabilityRequest(
        notebook_instance=name,
    )

    try:
        response = client.check_instance_upgradability(request=request)
        print(f"Resource ID: {name}")
        print(f"Upgrade Image: {response.upgrade_image}")
        print(f"Upgrade Info: {response.upgrade_info}")
        print(f"Upgrade Version: {response.upgrade_version}")
        print(f"Upgradeable: {response.upgradeable}")
    except exceptions.NotFound as err:
        print(
            f"error: Instance '{instance_id}' not found in location "
            f"'{location_id}' for project '{project_id}': {err.message}",
            file=sys.stderr,
        )

```

Upgrade the instance:

```python
import sys

from google.api_core import exceptions
from google.cloud import notebooks_v2


def upgrade_instance(
    project_id: str,
    location_id: str = "us-central1-a",
    instance_id: str = "example-instance",
) -> None:
    """Upgrades a Workbench instance.

    Args:
        project_id: The Google Cloud project ID.
        location_id: The Compute Engine zone where the instance resides.
        instance_id: The ID of the Workbench instance to upgrade.
    """
    client = notebooks_v2.NotebookServiceClient()
    name = f"projects/{project_id}/locations/{location_id}/instances/{instance_id}"
    request = notebooks_v2.UpgradeInstanceRequest(name=name)

    try:
        operation = client.upgrade_instance(request=request)
        print(f"Waiting for operation to complete: {operation.operation.name}")
        response = operation.result(timeout=600)
        print(f"Resource ID: {response.name}")
        print(f"State: {response.state.name}")
    except exceptions.NotFound as err:
        print(
            f"error: Instance '{instance_id}' not found in location "
            f"'{location_id}' for project '{project_id}': {err.message}",
            file=sys.stderr,
        )

```

Roll back an upgrade to a snapshot:

```python
import sys

from google.api_core import exceptions
from google.cloud import notebooks_v2


def rollback_instance(
    project_id: str,
    location_id: str = "us-central1-a",
    instance_id: str = "example-instance",
    snapshot_id: str = "example-snapshot",
    revision_id: str = "1",
) -> None:
    """Rolls back a Workbench instance to a snapshot.

    Args:
        project_id: The Google Cloud project ID.
        location_id: The Compute Engine zone where the instance resides.
        instance_id: The ID of the Workbench instance to roll back.
        snapshot_id: The ID of the Compute Engine snapshot in the project.
        revision_id: The revision ID to roll back to.
    """
    client = notebooks_v2.NotebookServiceClient()
    name = f"projects/{project_id}/locations/{location_id}/instances/{instance_id}"
    target_snapshot = f"projects/{project_id}/global/snapshots/{snapshot_id}"
    request = notebooks_v2.RollbackInstanceRequest(
        name=name,
        target_snapshot=target_snapshot,
        revision_id=revision_id,
    )

    try:
        operation = client.rollback_instance(request=request)
        print(f"Waiting for operation to complete: {operation.operation.name}")
        response = operation.result(timeout=600)
        print(f"Resource ID: {response.name}")
        print(f"State: {response.state.name}")
    except exceptions.NotFound as err:
        print(
            f"error: Instance '{instance_id}' not found in location "
            f"'{location_id}' for project '{project_id}': {err.message}",
            file=sys.stderr,
        )

```

## Options / Props

### Components after an upgrade

| Component | Upgrade result |
|---|---|
| Machine learning frameworks | Upgraded |
| Machine learning data | Preserved |
| Preinstalled dependencies | Upgraded |
| User-installed libraries | By default, must be reinstalled |
| Local files in the `/home/jupyter` directory | Preserved |
| Local files in any other `/home/` directory | Not preserved |
| Preinstalled operating system packages | Upgraded |
| User-installed operating system packages | Not preserved |
| GPU drivers | Upgraded |
| Notebooks | Preserved |
| User configurations | Preserved |

## Notes

- Upgrade methods: automatic, by enabling **Environment auto-upgrade** when you create the instance with a **Weekly** or **Monthly** schedule, **Weekday** and **Hour** (only a running instance is upgraded; a stopped instance isn't upgraded even if auto upgrade is enabled); or manual, for an existing instance that meets the requirements (the instance must be running).
- Requirements: the Notebooks API must be enabled in the instance's Google Cloud project; upgradable instances are dual-disk, with one boot disk and one data disk; for container-based instances Workbench upgrades the OS, and the image version depends on the image pulled by your Dockerfile (consider the `latest` tag).
- The auto upgrade schedule is stored in the `notebook-upgrade-schedule` metadata entry in unix-cron format, Greenwich Mean Time (GMT). To check whether an instance can be upgraded, Workbench uses the API method `checkUpgradability`, which checks for a newer version of the image on the instance's boot disk.
- Backward compatibility isn't guaranteed: make a copy of your data before upgrading, and check the release notes first. Upgrades can affect user operations that are running.
- An upgrade replaces the boot disk (the data disk is kept); try upgrade and rollback in a disposable project first. If upgrading isn't an option, migrate your data to a new instance.
- pip libraries installed with the `--user` flag go to `/home/jupyter/` and are preserved. In a kernel created from a custom container, pip or Conda libraries persist only while the kernel runs; add installations to your Dockerfile for persistent libraries, or use `--user` to persist them until instance restart.
- Upgrading across image families with Terraform isn't supported; use the gcloud CLI. A new family can change the OS, Python version and frameworks, so back up your data and test first.
- Within the current image family, Workbench only upgrades an instance if there is a newer environment version for the VM image it is based on; the version is shown in the **Version** column.
- To check for a newer version in the Console, open **VM details > View in Compute Engine**; the message "This instance needs to be upgraded" appears if one is available.
- The first gcloud command above is from the gcloud help, and the `--image-family` one from the manage-image-versions page; the Python samples are from the source page.
- Instances that have Secure Boot enabled and use a custom container that runs on Container-Optimized OS (COS) can be upgraded and rolled back (November 16, 2026). Workbench replaces the VM during these operations: the instance keeps its name, data disk and reserved IP addresses, and gets a new Compute Engine VM ID and new ephemeral IP addresses. If the replacement VM can't be created, the instance enters the `ORPHANED` state; retry the upgrade or roll back.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/release-notes (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/upgrade (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-image-versions (upgrade across image families; retrieved 2026-12-24)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/upgrade (gcloud 593.0.0 help)

## Related

- [migrate.md](./migrate.md)
- [image-versioning.md](./image-versioning.md)
- [create.md](./create.md)
