---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/versioning
---

# Model versioning in Model Registry

Model versioning lets you create multiple versions of the same model, so you can see which changes had what effect on the models. Model Registry shows a model and all its versions in a single view. You can import a model as a new version of an existing model, or train a new version. Listing versions and viewing version details are on a separate page.

## Signature / Usage

### Import a new model version (REST)

HTTP method and URL:

```text
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/models:upload
```

Request JSON body (`PARENT_MODEL` is the resource name of the model into which to upload the version):

```json
{

  "model": {
    "displayName": "MODEL_DISPLAY_NAME",
    "artifactUri": "ARTIFACT_URI",
    "containerSpec": {
       "imageUri": "IMAGE_URI"
    }
   },
 "parentModel": "PARENT_MODEL"
}
```

Save the body as `request.json` and send it:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/models:upload"
```

### Train a new model version (Python)

```python
from typing import List

from google.cloud import aiplatform


def upload_new_model_version_using_custom_training_pipeline(
    display_name: str,
    script_path: str,
    container_uri,
    model_serving_container_image_uri: str,
    dataset_id: str,
    replica_count: int,
    machine_type: str,
    accelerator_type: str,
    accelerator_count: int,
    parent_model: str,
    args: List[str],
    model_version_aliases: List[str],
    model_version_description: str,
    is_default_version: bool,
    project: str,
    location: str,
):
    """
    Uploads a new model version using a custom training pipeline.
    Args:
        display_name: The display name of the model version.
        script_path: The path to the Python script that trains the model.
        container_uri: The URI of the container to use for training.
        model_serving_container_image_uri: The URI of the serving container image to use.
        dataset_id: The ID of the dataset to use for training.
        replica_count: The number of replicas to use for training.
        machine_type: The machine type to use for training.
        accelerator_type: The accelerator type to use for training.
        accelerator_count: The number of accelerators to use for training.
        parent_model: The parent resource name of an existing model.
        args: A list of arguments to pass to the training script.
        model_version_aliases: The aliases of the model version to create.
        model_version_description: The description of the model version.
        is_default_version: Whether the model version is the default version.
        project: The project ID.
        location: The region name.
    Returns:
        The new version of the model.
    """
    # Initialize the client.
    aiplatform.init(project=project, location=location)

    # Create the training job.
    # This job will upload a new, non-default version of the my-training-job model
    job = aiplatform.CustomTrainingJob(
        display_name=display_name,
        script_path=script_path,
        container_uri=container_uri,
        model_serving_container_image_uri=model_serving_container_image_uri,
    )

    # Create dataset
    # This examples uses a TabularDataset, but you can use any dataset type.
    dataset = aiplatform.TabularDataset(dataset_id) if dataset_id else None

    # Run the training job.
    model = job.run(
        dataset=dataset,
        args=args,
        replica_count=replica_count,
        machine_type=machine_type,
        accelerator_type=accelerator_type,
        accelerator_count=accelerator_count,
        parent_model=parent_model,
        model_version_aliases=model_version_aliases,
        model_version_description=model_version_description,
        is_default_version=is_default_version,
    )

    return model
```

## Notes

- Placeholders: `MODEL_DISPLAY_NAME` is the model name; `ARTIFACT_URI` is "The path to the directory containing the model artifact and any of its supporting files"; `IMAGE_URI` is the "Docker image to be used as the custom container for serving predictions".
- Console: on import, "The default version is preselected whenever the model is used for prediction (although you can still select other versions)." To train a new version in the console, select **Create**, then **Train new version** under Model details.
- In the Python sample, `parent_model`, `model_version_aliases`, `model_version_description` and `is_default_version` are passed to `CustomTrainingJob.run`.
- Omitted: the source's REST form of "Train a new model version" (`POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/trainingPipelines` with `trainingTaskDefinition`, `trainingTaskInputs`, `modelToUpload` and `parentModel`). Its body is not valid JSON as written (a stray `},` after `"trainingTaskInputs":"TRAINING_TASK_INPUT"`, trailing commas and no closing `}`), and its `curl` command has no `Authorization` header.
- Source inconsistency: the source says the `models:upload` request returns "a successful status code (2xx) and an empty response", but in the `aiplatform.v1` Discovery document `models.upload` returns a `GoogleLongrunningOperation`.
- The source also shows Console steps and PowerShell, which are omitted.
- Creating a `TrainingPipeline` with model upload: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline. The generative-AI side of Model Registry basics is in `gcp-agent-platform`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/versioning (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [versioning-view.md](./versioning-view.md)
- [import-model.md](./import-model.md)
- [evaluation-introduction.md](./evaluation-introduction.md)
