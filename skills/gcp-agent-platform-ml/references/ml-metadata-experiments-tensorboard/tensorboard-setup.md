---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup
---

# Set Up Vertex AI TensorBoard

Setup needs a service account with the required permissions, a regional Cloud Storage bucket for TensorBoard logs, and a Vertex AI TensorBoard instance (a regionalized resource storing TensorBoard experiments). Most users need a single instance per project and region, though multiple can be created.

## Signature / Usage

### 1. Create a service account with required permissions

Custom training integration requires attaching a service account. If you already use one for custom training, it needs the Storage Admin role (`roles/storage.admin`) and the Agent Platform User role (`roles/aiplatform.user`).

```bash
gcloud --project=PROJECT_ID iam service-accounts create USER_SA_NAME
```

Granting roles needs at least project-level setIamPolicy permission:

```bash
SA_EMAIL="USER_SA_NAME@PROJECT_ID.iam.gserviceaccount.com"

gcloud projects add-iam-policy-binding PROJECT_ID \
   --member="serviceAccount:${SA_EMAIL}" \
   --role="roles/storage.admin"

gcloud projects add-iam-policy-binding PROJECT_ID \
   --member="serviceAccount:${SA_EMAIL}" \
   --role="roles/aiplatform.user"
```

### 2. Create a Cloud Storage bucket for TensorBoard logs

The bucket must be regional (not multi-region or dual-region), and the bucket, the training job, and the TensorBoard instance must be in the same region.

```bash
UNIQUE_SUFFIX=$(python3 -c "import uuid; print(uuid.uuid4().hex[:8])")
GCS_BUCKET_NAME="PROJECT_ID-tb-logs-LOCATION_ID-${UNIQUE_SUFFIX}"
gcloud storage buckets create "gs://${GCS_BUCKET_NAME}" --location=LOCATION_ID
```

### 3. Create a TensorBoard instance

Default instance: created automatically when an Experiment is initialized, backing all later runs. Retrieve its resource name from the experiment:

```python
from google.cloud import aiplatform


def create_experiment_default_tensorboard_sample(
    experiment_name: str,
    experiment_description: str,
    project: str,
    location: str,
):
    aiplatform.init(
        experiment=experiment_name,
        experiment_description=experiment_description,
        project=project,
        location=location,
    )

    tensorboard = aiplatform.Experiment(experiment_name).get_backing_tensorboard_resource()
    print(f"Tensorboard resource name: {tensorboard.name}")
```

Manual instance (useful for CMEK-enabled TensorBoard or multiple TensorBoards), SDK:

Adapted (not in the official docs): added the `from typing import Optional` and `from google.cloud import aiplatform` imports that the sample uses.

```python
from typing import Optional

from google.cloud import aiplatform


def create_tensorboard_sample(
    project: str,
    location: str,
    display_name: Optional[str] = None,
):
    aiplatform.init(project=project, location=location)

    tensorboard = aiplatform.Tensorboard.create(
        display_name=display_name,
        project=project,
        location=location,
    )

    aiplatform.init(
        project=project,
        location=location,
        experiment_tensorboard=tensorboard
    )

    return tensorboard
```

Manual instance, gcloud (can take a few minutes the first time in a project; note the printed name, for example `projects/123/locations/us-central1/tensorboards/456`):

```bash
gcloud ai tensorboards create --display-name DISPLAY_NAME \
       --project PROJECT_NAME
```

### Delete a TensorBoard instance

Adapted (not in the official docs): added the `from google.cloud import aiplatform` import that the sample uses.

```python
from google.cloud import aiplatform


def delete_tensorboard_instance_sample(
    tensorboard_resource_name: str,
    project: str,
    location: str,
):
    aiplatform.init(project=project, location=location)

    tensorboard = aiplatform.Tensorboard(
        tensorboard_name=tensorboard_resource_name
    )

    tensorboard.delete()
```

## Options / Props

| Name | Description |
|---|---|
| `LOCATION_ID` | Location the TensorBoard instance was created in, for example `us-central1`. |
| TensorBoard resource name | `projects/PROJECT_ID_OR_NUMBER/locations/REGION/tensorboards/TENSORBOARD_INSTANCE_ID`; printed in log messages when created with gcloud or the SDK. |
| TensorBoard instance ID | Generated ID; find it on the Experiments page, **TensorBoard Instances** tab, or in the resource name. |
| `display_name` | Descriptive name for the instance. |
| `tensorboard_resource_name` | Full resource name used when deleting an instance. |
| gcloud `ai tensorboards` commands | `create`, `describe`, `list`, `update`, `delete`. |

## Notes

- Permissive roles: the source grants Storage Admin (`roles/storage.admin`) and Agent Platform User (`roles/aiplatform.user`) at the project level. The Storage Admin IAM role "Grants full control of objects and buckets. When applied to an individual bucket, control applies only to the specified bucket and objects within the bucket."; the source binds it on the project.
- The source notes that a unique bucket suffix "helps prevent bucket squatting, where an attacker pre-creates a bucket with a predictable name. Always verify that you own the bucket before writing data to it."
- Deleting a TensorBoard instance deletes that TensorBoard and all associated TensorBoard experiments and TensorBoard runs; the Experiments the instance is associated with aren't deleted. Try it in a disposable project first.
- To have Vertex AI TensorBoard data encrypted, enable the CMEK key when creating the instance (Google Cloud console, under **Encryption**). The create-experiment page adds: "If CMEK (encryption keys) need to be associated with the TensorBoard instance, then `experiment_tensorboard` is no longer optional."
- `gcloud ai tensorboards create` takes the region from `--region`, the `ai/region` property, or a prompt (gcloud 593.0.0 help); the source sets project and location defaults with `gcloud config set` if needed.
- The source's `get_experiment_backing_tensorboard_sample` (get the backing TensorBoard resource name of an experiment) is shown on the view page.
- The source also shows the Google Cloud console and Terraform (`google_vertex_ai_tensorboard`) forms, and `gcloud ai tensorboards --help` and `gcloud auth application-default login` setup steps (omitted).
- Adapted from the official docs: the manual-creation and deletion samples use `Optional` / `aiplatform` without importing them (undefined names); the imports are added, with `from google.cloud import aiplatform` as the default-instance sample writes it.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-experiment (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [tensorboard-training.md](./tensorboard-training.md)
- [tensorboard-view.md](./tensorboard-view.md)
- [create-experiment.md](./create-experiment.md)
