---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/versioning
---

# View model versions in Model Registry

List all versions of a model and view the details of one version. From a version's details page you can deploy and test the model, set up batch inference, evaluate (depending on the model type), and view the dataset used to train the version.

## Signature / Usage

### List the versions of a model (REST)

HTTP method and URL:

```text
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/models/MODEL_ID
```

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/models/MODEL_ID"
```

### List the versions of a model (Python)

```python
from google.cloud import aiplatform


def list_model_versions_sample(model_id: str, project: str, location: str):
    """
    List all model versions of a model.
    Args:
        model_id: The ID of the model to list. Parent resource name of the model is also accepted.
        project: The project ID.
        location: The region name.
    Returns:
        versions: List of model versions.
    """
    # Initialize the client.
    aiplatform.init(project=project, location=location)

    # Initialize the Model Registry resource with the ID 'model_id'.The parent_name of Model resource can be also
    # 'projects/<your-project-id>/locations/<your-region>/models/<your-model-id>'
    model_registry = aiplatform.models.ModelRegistry(model=model_id)

    # List all model versions of the model.
    versions = model_registry.list_versions()

    return versions
```

### Get model version details (Python)

```python
from google.cloud import aiplatform


def get_model_version_info_sample(
    model_id: str, version_id: str, project: str, location: str
):
    """
    Get model version info.
    Args:
        model_id: The ID of the model.
        version_id: The version ID of the model version.
        project: The project ID.
        location: The region name.
    Returns:
        VersionInfo resource.
    """

    # Initialize the client.
    aiplatform.init(project=project, location=location)

    # Initialize the Model Registry resource with the ID 'model_id'.The parent_name of Model resource can be also
    # 'projects/<your-project-id>/locations/<your-region>/models/<your-model-id>'
    model_registry = aiplatform.models.ModelRegistry(model=model_id)

    # Get model version info with the version 'version_id'.
    model_version_info = model_registry.get_version_info(version=version_id)

    return model_version_info
```

## Notes

- `MODEL_ID` is "The ID associated with a specific model"; `LOCATION` is the region where you are using Agent Platform.
- The source's REST example for listing versions calls `GET .../models/MODEL_ID`, which is `models.get` in the `aiplatform.v1` Discovery document; the Discovery document also has `models.listVersions` (`v1/projects/{projectsId}/locations/{locationsId}/models/{modelsId}:listVersions`), not shown in the source. The source says the request returns "a successful status code (2xx) and an empty response".
- Console: the version list shows the version ID, the model alias, status, description and labels. From the details page you can evaluate, deploy and test, use batch prediction, and compare model versions with Agent Platform Model Evaluation.
- The source also shows Console steps and PowerShell, and the Python `create_default_model_sample` (`aiplatform.Model(model_name=model_id)`), which are omitted.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/versioning (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [versioning.md](./versioning.md)
- [evaluation-introduction.md](./evaluation-introduction.md)
