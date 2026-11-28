---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-training
---

# Use Vertex AI TensorBoard with Custom Training

With custom training, the job can automatically upload Vertex AI TensorBoard logs. TensorBoard streams the logs in near real time as they are written to Cloud Storage. Initial setup is described on the TensorBoard setup page.

## Signature / Usage

### Change the training script

The training script must write TensorBoard logs to the Cloud Storage location that the Agent Platform Training Service makes available through the predefined environment variable `AIP_TENSORBOARD_LOG_DIR` (typically set from the `staging_bucket` variable). In TensorFlow 2.x, create a TensorBoard callback with `log_dir` set to `os.environ['AIP_TENSORBOARD_LOG_DIR']` and include it in the `model.fit` callbacks:

```python
tensorboard_callback = tf.keras.callbacks.TensorBoard(
     log_dir=os.environ['AIP_TENSORBOARD_LOG_DIR'],
     histogram_freq=1
)

model.fit(
     x=x_train,
     y=y_train,
     epochs=epochs,
     validation_data=(x_test, y_test),
     callbacks=[tensorboard_callback],
)
```

### Create a custom training job: Python

Adapted (not in the official docs): added the `from typing import List, Optional, Union` and `from google.cloud import aiplatform` imports that the sample uses, and changed the `replica_count` default from `0` to `1` (with `0` the SDK builds no worker pool).

```python
from typing import List, Optional, Union

from google.cloud import aiplatform


def create_training_pipeline_custom_job_sample(
    project: str,
    location: str,
    staging_bucket: str,
    display_name: str,
    script_path: str,
    container_uri: str,
    model_serving_container_image_uri: str,
    dataset_id: Optional[str] = None,
    model_display_name: Optional[str] = None,
    args: Optional[List[Union[str, float, int]]] = None,
    replica_count: int = 1,
    machine_type: str = "n1-standard-4",
    accelerator_type: str = "ACCELERATOR_TYPE_UNSPECIFIED",
    accelerator_count: int = 0,
    training_fraction_split: float = 0.8,
    validation_fraction_split: float = 0.1,
    test_fraction_split: float = 0.1,
    sync: bool = True,
    tensorboard_resource_name: Optional[str] = None,
    service_account: Optional[str] = None,
):
    aiplatform.init(project=project, location=location, staging_bucket=staging_bucket)

    job = aiplatform.CustomTrainingJob(
        display_name=display_name,
        script_path=script_path,
        container_uri=container_uri,
        model_serving_container_image_uri=model_serving_container_image_uri,
    )

    # This example uses an ImageDataset, but you can use another type
    dataset = aiplatform.ImageDataset(dataset_id) if dataset_id else None

    model = job.run(
        dataset=dataset,
        model_display_name=model_display_name,
        args=args,
        replica_count=replica_count,
        machine_type=machine_type,
        accelerator_type=accelerator_type,
        accelerator_count=accelerator_count,
        training_fraction_split=training_fraction_split,
        validation_fraction_split=validation_fraction_split,
        test_fraction_split=test_fraction_split,
        sync=sync,
        tensorboard=tensorboard_resource_name,
        service_account=service_account,
    )

    model.wait()

    print(model.display_name)
    print(model.resource_name)
    print(model.uri)
    return model
```

### Create a custom training job: REST

Request URL: `POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/customJobs`. Save the request body as `request.json`.

Adapted (not in the official docs): made the body valid JSON (quoted the placeholder values, removed the trailing commas, and evened out the indentation); the source's snake_case field names are kept as written.

```json
{
  "displayName": "JOB_NAME",
  "jobSpec": {
    "workerPoolSpecs": [
      {
        "replicaCount": "1",
        "machineSpec": {
          "machineType": "n1-standard-8"
        },
        "containerSpec": {
          "imageUri": "TRAINING_CONTAINER"
        }
      }
    ],
    "base_output_directory": {
      "output_uri_prefix": "BASE_OUTPUT_DIR"
    },
    "serviceAccount": "USER_SA_EMAIL",
    "tensorboard": "TENSORBOARD_INSTANCE_NAME"
  }
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/customJobs"
```

## Options / Props

### Python parameters

| Parameter | Description |
|---|---|
| `project` | Project ID. |
| `location` | Location to run the CustomJob in; must be the same location as the TensorBoard instance. |
| `staging_bucket` | Cloud Storage bucket to stage artifacts during API calls, including TensorBoard logs. |
| `display_name` | Display name of the custom training job. |
| `script_path` | Path, relative to the local working directory, to the entry-point script. |
| `container_uri` | URI of the training container image: a prebuilt training container or a custom container. |
| `model_serving_container_image_uri` | URI of the model serving container suitable for serving the model produced by the training script. |
| `dataset_id` | ID number of the dataset to use for training. |
| `model_display_name` | Display name of the trained model. |
| `args` | Command line arguments passed to the Python script. |
| `replica_count` | Number of worker replicas; in most cases set to 1 for your first worker pool. |
| `machine_type` | VM type; see the training compute page for supported machine types. |
| `accelerator_type` | GPU type attached to each VM in the resource pool. |
| `accelerator_count` | Number of GPUs attached to each VM in the resource pool. The default is `0` in the sample signature and in `CustomTrainingJob.run` (see Notes). |
| `training_fraction_split` / `validation_fraction_split` / `test_fraction_split` | Fractions of the dataset used to train, validate, and evaluate the model. |
| `sync` | Whether to execute the method synchronously. |
| `tensorboard_resource_name` | Resource name of the Vertex TensorBoard instance to which the CustomJob uploads logs. |
| `service_account` | Required when running with TensorBoard. |

### REST replacements

| Placeholder | Description |
|---|---|
| `LOCATION_ID` | Location to run the `CustomJob` in, for example us-central1; same location as the TensorBoard instance. |
| `PROJECT_ID` | Project ID. |
| `TENSORBOARD_INSTANCE_NAME` | Obligatory. Full name of the existing TensorBoard instance: `projects/PROJECT_ID/locations/LOCATION_ID/tensorboards/TENSORBOARD_INSTANCE_ID`. If the instance doesn't exist, `customJobs` creation throws a 404. |
| `GCS_BUCKET_NAME` | Bucket created during setup; use a unique, non-predictable name. |
| `USER_SA_EMAIL` | Obligatory. Service account created during setup, or your own: `"USER_SA_NAME@${PROJECT_ID}.iam.gserviceaccount.com"`. |
| `TRAINING_CONTAINER` | Training container image URI. |
| `INVOCATION_TIMESTAMP` | `"$(date +'%Y%m%d-%H%M%S')"` |
| `JOB_NAME` | The source suggests `"tensorboard-example-job-${INVOCATION_TIMESTAMP}"`. |
| `BASE_OUTPUT_DIR` | Obligatory. Google Cloud path for training output, the source suggests `"gs://$GCS_BUCKET_NAME/$JOB_NAME"`. |

## Notes

- The source also shows PowerShell, a sample JSON response, and links to notebooks for prebuilt and custom containers (omitted). Next steps in the source: view TensorBoard, and optimize training with Cloud Profiler.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-training (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the original request body used unquoted placeholders (`"displayName": JOB_NAME`, `"imageUri": TRAINING_CONTAINER,`, `"output_uri_prefix": BASE_OUTPUT_DIR,`, `"serviceAccount": USER_SA_EMAIL,`, `"tensorboard": TENSORBOARD_INSTANCE_NAME,`) and trailing commas before closing braces (`"machineType": "n1-standard-8",`).
- Corrected from the official docs: the sample signature has `replica_count: int = 0,`, while the source describes `replica_count` as "In most cases, set this to 1 for your first worker pool". In the Vertex AI SDK for Python 2.10.0, `CustomTrainingJob.run` defaults to `replica_count: int = 1`, and `_DistributedTrainingSpec.chief_worker_pool` says "If replica_count <= 0 then an empty spec is returned." (`google/cloud/aiplatform/training_jobs.py`, `google/cloud/aiplatform/utils/worker_spec_utils.py`, https://github.com/googleapis/python-aiplatform/tree/v2.10.0/google/cloud/aiplatform, retrieved 2026-11-28), so the default is `1` here.
- Corrected from the official docs: the source says "`accelerator_count` The number of GPUs to attach to each VM in the resource pool. The default the value is `1`."; its own sample signature uses `accelerator_count: int = 0,`, and `CustomTrainingJob.run` in the Vertex AI SDK for Python 2.10.0 defaults to `accelerator_count: int = 0`.
- Adapted from the official docs: the Python sample uses `Optional`, `List`, `Union` and `aiplatform` without importing them (undefined names); the imports are added.

## Related

- [tensorboard-setup.md](./tensorboard-setup.md)
- [tensorboard-view.md](./tensorboard-view.md)
- [run-training-job-experiments.md](./run-training-job-experiments.md)
