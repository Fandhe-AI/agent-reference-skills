---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model
---

# Import models into Model Registry

Import a model into the Model on Gemini Enterprise Agent Platform Model Registry (Model Registry). Once imported, the model is visible in the Model Registry, where you can deploy it to an endpoint and run inferences. Each imported model is associated with a serving container: a prebuilt container provided by Agent Platform, or a custom container you push to Artifact Registry.

## Signature / Usage

### gcloud

Uses [`gcloud ai models upload`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/models/upload):

```bash
gcloud ai models upload \
  --region=LOCATION \
  --display-name=MODEL_NAME \
  --container-image-uri=IMAGE_URI \
  --artifact-uri=PATH_TO_MODEL_ARTIFACT_DIRECTORY
```

If you are not using a prebuilt container for inference, you likely need additional optional flags that begin with `--container-`; they correspond to fields of the `Model`'s `containerSpec`.

### REST

`POST` to the `upload` method of the `models` resource (API version `v1`):

```text
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/models:upload
```

Request JSON body:

```json
{
  "model": {
    "displayName": "MODEL_NAME",
    "predictSchemata": {},
    "containerSpec": {
      "imageUri": "IMAGE_URI"
    },
    "artifactUri": "PATH_TO_MODEL_ARTIFACT_DIRECTORY",
    "labels": {
      "LABEL_NAME_1": "LABEL_VALUE_1",
      "LABEL_NAME_2": "LABEL_VALUE_2"
    }
  }
}
```

Save the body in `request.json` and run:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/models:upload"
```

### Python

```python
from typing import Dict, Optional, Sequence

from google.cloud import aiplatform
from google.cloud.aiplatform import explain


def upload_model_sample(
    project: str,
    location: str,
    display_name: str,
    serving_container_image_uri: str,
    artifact_uri: Optional[str] = None,
    serving_container_predict_route: Optional[str] = None,
    serving_container_health_route: Optional[str] = None,
    description: Optional[str] = None,
    serving_container_command: Optional[Sequence[str]] = None,
    serving_container_args: Optional[Sequence[str]] = None,
    serving_container_environment_variables: Optional[Dict[str, str]] = None,
    serving_container_ports: Optional[Sequence[int]] = None,
    instance_schema_uri: Optional[str] = None,
    parameters_schema_uri: Optional[str] = None,
    prediction_schema_uri: Optional[str] = None,
    explanation_metadata: Optional[explain.ExplanationMetadata] = None,
    explanation_parameters: Optional[explain.ExplanationParameters] = None,
    sync: bool = True,
):

    aiplatform.init(project=project, location=location)

    model = aiplatform.Model.upload(
        display_name=display_name,
        artifact_uri=artifact_uri,
        serving_container_image_uri=serving_container_image_uri,
        serving_container_predict_route=serving_container_predict_route,
        serving_container_health_route=serving_container_health_route,
        instance_schema_uri=instance_schema_uri,
        parameters_schema_uri=parameters_schema_uri,
        prediction_schema_uri=prediction_schema_uri,
        description=description,
        serving_container_command=serving_container_command,
        serving_container_args=serving_container_args,
        serving_container_environment_variables=serving_container_environment_variables,
        serving_container_ports=serving_container_ports,
        explanation_metadata=explanation_metadata,
        explanation_parameters=explanation_parameters,
        sync=sync,
    )

    model.wait()

    print(model.display_name)
    print(model.resource_name)
    return model
```

## Notes

- Required role: ask your administrator to grant you the Agent Platform User (`roles/aiplatform.user`) IAM role on the project.
- Prebuilt containers can be used if the model was trained in Python 3.7 or later, trained using TensorFlow, PyTorch, scikit-learn or XGBoost, and exported to meet the framework-specific requirements of a prebuilt inference container. A previously exported tabular AutoML model needs a specific custom container provided by Agent Platform; otherwise use a new or existing custom container in Artifact Registry.
- With a prebuilt container, the artifact filenames must exactly match: TensorFlow SavedModel `saved_model.pb`, PyTorch `model.mar`, scikit-learn `model.joblib`, XGBoost `model.bst` or `model.joblib`.
- Placeholders: `LOCATION_ID` is the region where you are using Agent Platform (the gcloud example writes `--region=LOCATION`); `MODEL_NAME` is a display name for the `Model`; `IMAGE_URI` is the serving container image, for example `us-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-1:latest`; `PATH_TO_MODEL_ARTIFACT_DIRECTORY` is the `gs://` URI of the directory with the model artifacts (it and `artifactUri` are optional with a custom container); `labels` are optional key-value pairs to organize your models (for example "env": "prod").
- Console containers: for a prebuilt container select **Import model artifacts into a new prebuilt container**, the **Model framework** and **Model framework version**, set **Accelerator type** to **GPUs** for GPU serving (the GPU type is chosen when you deploy), and leave **Predict schemata** blank. For a custom container select **Import an existing custom container** and set the image URI. For a previously exported AutoML tabular model, select **Import an existing custom container** with `MULTI_REGION-docker.pkg.dev/vertex-ai/automl-tabular/prediction-server-v1:latest` (`MULTI_REGION` is `us`, `europe`, or `asia`) and a **Package location** like `gs://BUCKET_NAME/models-MODEL_ID/tf-saved-model/TIMESTAMP/`.
- Artifacts must be in a Cloud Storage bucket whose region matches the locational endpoint you're using ("To avoid increased latency, ensure the artifacts bucket is located in the same region as the endpoint you are using."). For a bucket in a different project, grant Agent Platform access to read the artifacts.
- "Don't invoke UploadModel or DeployModel more than once every 2 seconds."
- Limitation: the maximum model size supported by Model Registry is 1 TB.
- Imported AutoML tabular models don't support Vertex Explainable AI. Vertex Explainable AI is deprecated: "Vertex Explainable AI is deprecated. Beginning on March 16, 2026, no new features will be added. On March 16, 2027, the capability will be fully sunset and APIs will no longer be available." (https://docs.cloud.google.com/vertex-ai/docs/deprecations, retrieved 2026-11-28).
- `models:upload` returns a long-running operation (the source's response shows an operation `name` and `UploadModelOperationMetadata`); the Python sample waits with `model.wait()`. The REST response block, PowerShell, Java and Node.js samples and the Console steps (including CMEK under Advanced options) are omitted here; the source shows them.
- Importing as a new version of an existing model is covered in [versioning.md](./versioning.md). CMEK is in `gcp-security`; Cloud Storage is in `gcp-storage`.
- Online inference basics (deploying through the API, getting online predictions) are in `gcp-agent-platform`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [versioning.md](./versioning.md)
- [evaluation-introduction.md](./evaluation-introduction.md)
- [explainable-ai-overview.md](./explainable-ai-overview.md)
