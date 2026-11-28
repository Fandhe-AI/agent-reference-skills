---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-batch-predictions
---

# Get batch inferences from custom trained models

Request batch inferences from custom trained models with the Google Cloud console or the Agent Platform API. You specify an input source and an output location, either Cloud Storage or BigQuery, where Agent Platform stores the results. Agent Platform transforms input to JSON instances before sending them to the inference container, so the container must accept instances as described in the custom container requirements.

## Signature / Usage

### Create a `BatchPredictionJob` (REST)

HTTP method and URL:

```text
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs
```

Adapted (not in the official docs): removed the trailing commas and quoted `MACHINE_TYPE` (invalid JSON in the source); `STARTING_REPLICA_COUNT` and `BATCH_SIZE` stand for numbers and stay unquoted, so the body is in a `text` fence.

```text
{
  "displayName": "BATCH_JOB_NAME",
  "model": "projects/PROJECT_ID/locations/LOCATION_ID/models/MODEL_ID",
  "inputConfig": {
    "instancesFormat": "INPUT_FORMAT",
    "gcsSource": {
      "uris": ["INPUT_URI"]
    }
  },
  "outputConfig": {
    "predictionsFormat": "jsonl",
    "gcsDestination": {
      "outputUriPrefix": "OUTPUT_DIRECTORY"
    }
  },
  "dedicatedResources" : {
    "machineSpec" : {
      "machineType": "MACHINE_TYPE"
    },
    "startingReplicaCount": STARTING_REPLICA_COUNT
  },
  "manualBatchTuningParameters": {
    "batch_size": BATCH_SIZE
  }
}
```

Save the body as `request.json` and send it:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs"
```

### BigQuery input and output

To use BigQuery instead of Cloud Storage, change the `inputConfig` and `outputConfig` fields of the REST body to the following.

```text
"inputConfig": {
   "instancesFormat": "bigquery",
   "bigquerySource": {
      "inputUri": "bq://SOURCE_PROJECT_ID.SOURCE_DATASET_NAME.SOURCE_TABLE_NAME"
   }
}
```

```text
"outputConfig": {
   "predictionsFormat":"bigquery",
   "bigqueryDestination":{
      "outputUri": "bq://DESTINATION_PROJECT_ID.DESTINATION_DATASET_NAME.DESTINATION_TABLE_NAME"
   }
 }
```

### Python (Vertex AI SDK)

Adapted (not in the official docs): added the imports the source sample uses but does not show (`Union`, `Sequence`, `aiplatform`, `aiplatform_v1`); without them the function definition raises `NameError`.

```python
from typing import Sequence, Union

from google.cloud import aiplatform
from google.cloud import aiplatform_v1


def create_batch_prediction_job_dedicated_resources_sample(
    project: str,
    location: str,
    model_resource_name: str,
    job_display_name: str,
    gcs_source: Union[str, Sequence[str]],
    gcs_destination: str,
    instances_format: str = "jsonl",
    machine_type: str = "n1-standard-2",
    accelerator_count: int = 1,
    accelerator_type: Union[str, aiplatform_v1.AcceleratorType] = "NVIDIA_TESLA_K80",
    starting_replica_count: int = 1,
    sync: bool = True,
):
    aiplatform.init(project=project, location=location)

    my_model = aiplatform.Model(model_resource_name)

    batch_prediction_job = my_model.batch_predict(
        job_display_name=job_display_name,
        gcs_source=gcs_source,
        gcs_destination_prefix=gcs_destination,
        instances_format=instances_format,
        machine_type=machine_type,
        accelerator_count=accelerator_count,
        accelerator_type=accelerator_type,
        starting_replica_count=starting_replica_count,
        sync=sync,
    )

    batch_prediction_job.wait()

    print(batch_prediction_job.display_name)
    print(batch_prediction_job.resource_name)
    print(batch_prediction_job.state)
    return batch_prediction_job
```

### Input examples (JSON Lines)

A JSON Lines file where each line contains an object:

```text
{ "values": [1, 2, 3, 4], "key": 1 }
{ "values": [5, 6, 7, 8], "key": 2 }
```

What is sent to the container in the HTTP request body (the same body for all containers):

```json
{"instances": [
  { "values": [1, 2, 3, 4], "key": 1 },
  { "values": [5, 6, 7, 8], "key": 2 }
]}
```

For PyTorch prebuilt containers, "make sure that you wrap each instance in a `data` field as required by TorchServe's default handler":

```text
{ "data": { "values": [1, 2, 3, 4], "key": 1 } }
{ "data": { "values": [5, 6, 7, 8], "key": 2 } }
```

### Filter and transform input

With an input table that has the columns `customerId`, `col1` and `col2`, this `instanceConfig` excludes `customerId` and sends each instance as a JSON object (the source's fragment; see Notes):

```text
{
  "name": "batchJob1",
  ...
  "instanceConfig": {
    "excludedFields":["customerId"]
    "instanceType":"object"
  }
}
```

The instances are then sent as `{"col1":1,"col2":2}` and `{"col1":5,"col2":6}`. Specifying `"includedFields": ["col1","col2"]` with `"instanceType":"object"` yields the same result.

### Output example

Output files are JSON Lines named `{gcs_path}/prediction.results-{file_number}-of-{number_of_files_generated}`; the number of files is nondeterministic. Each line has `prediction` (the value returned by the container) and `instance` (for a file list, the Cloud Storage URI; otherwise the value sent to the container).

```text
{ "instance": [1, 2, 3, 4], "prediction": [0.1,0.9]}
{ "instance": [5, 6, 7, 8], "prediction": [0.7,0.3]}
```

## Options / Props

### BigQuery to JSON type conversion

| BigQuery Type | JSON Type | Example value |
|---|---|---|
| String | String | "abc" |
| Integer | Integer | 1 |
| Float | Float | 1.2 |
| Numeric | Float | 4925.000000000 |
| Boolean | Boolean | true |
| TimeStamp | String | "2019-01-01 23:59:59.999999+00:00" |
| Date | String | "2018-12-31" |
| Time | String | "23:59:59.999999" |
| DateTime | String | "2019-01-01T00:00:00" |
| Record | Object | { "A": 1,"B": 2} |
| Repeated Type | Array\[Type\] | \[1, 2\] |
| Nested Record | Object | {"A": {"a": 0}, "B": 1} |

## Notes

- Limitations and requirements: input and output locations must be in the same region or multi-region ("if your input is in `us-central1`, your output can be in `us-central1` or `US`, but not `europe-west4`"), and in the same region or multi-region as the model.
- Batch inference jobs don't autoscale: the data is partitioned to each replica when the job starts using `starting_replica_count`; `max_replica_count` is ignored.
- BigQuery ML models aren't custom trained models, but can be used when registered with Model Registry; to use a BigQuery table as input, set `InstanceConfig.instanceType` to `"object"` using the Agent Platform API.
- Loading a batch inference model times out after approximately 40 minutes. On `Error: model server never became ready. Please validate that your model file or container configuration are valid.`, use a smaller model.
- Custom service accounts are only supported for the model server, not for the batch inference client that reads and writes Cloud Storage and BigQuery. The inference container runs as the user-provided custom service account; reads and writes use the Agent Platform service agent, which by default has access to BigQuery and Cloud Storage.
- Input formats: JSON Lines (in Cloud Storage); TFRecord, optionally Gzip-compressed (each instance is read as binary and base64-encoded as a JSON object with a single key `b64`); CSV (one instance per row, the first row is a header, strings in double quotation marks, no cell values with newlines, non-quoted values are read as floating point numbers); file list (a text file with one Cloud Storage URI per row; contents are read as binary and sent as `b64`; paste it into the console or save it in Cloud Storage); BigQuery (`projectId.datasetId.tableId`, each row becomes a JSON instance). The container must accept instances as described in the custom container requirements.
- Partitioning: BigQuery, file list and JSON Lines input are partitioned automatically. CSV is not, and the source recommends against CSV for throughput-sensitive applications. For TFRecord, split the instances into smaller files and pass them with a wildcard (for example `gs://my-bucket/*.tfrecord`); the number of files should be at least the number of replicas.
- REST placeholders: `LOCATION_ID` is the region where the Model is stored and the job runs (for example `us-central1`); `INPUT_FORMAT` is `jsonl`, `csv`, `tf-record`, `tf-record-gzip`, or `file-list`; `INPUT_URI` may contain wildcards; `MACHINE_TYPE` is the machine resources (accelerators can be set in `machineSpec`, not shown); `BATCH_SIZE` is the number of instances in each prediction request, "the default is 64. Increasing the batch size can lead to higher throughput, but it can also cause request timeouts"; `STARTING_REPLICA_COUNT` is the number of nodes.
- Console: BigQuery input requires BigQuery output and a Google-managed encryption key; "Customer-managed encryption keys (CMEK) isn't supported with BigQuery as input/output."
- Feature importance: set `generateExplanation` to `true`; allowed only if the `Model` is configured for explanations or the job sets `explanationSpec`. Forecasting models don't support feature importance. Feature-based explanations on a large amount of data are not recommended (each input can fan out to thousands of requests); batch inference does not support example-based explanations.
- Vertex Explainable AI is deprecated: "Vertex Explainable AI is deprecated. Beginning on March 16, 2026, no new features will be added. On March 16, 2027, the capability will be fully sunset and APIs will no longer be available." (https://docs.cloud.google.com/vertex-ai/docs/deprecations, retrieved 2026-11-28).
- Machine type and replica count: specify the smallest machine type possible and increase the number of replicas (horizontal scaling is more linear and predictable). Choose a replica count so the job runs for at least 10 minutes; you are billed per replica node hour, which includes the approximately 5 minutes each replica takes to start. For thousands of instances, a `starting_replica_count` in the tens; for millions, in the hundreds. Estimate: `N / (T * (60 / Tb))` (N batches, T expected minutes, Tb seconds per batch); "10,000 batches / (10 minutes \* (60 / 1s)) rounds up to 17 replicas." GPU machine types take about 10 minutes to start, so target at least 20 minutes; you might need more CPUs and GPUs.
- Try large replica counts and GPU / TPU jobs first in a disposable project.
- Preview ("Pre-GA Offerings Terms"): user-facing endpoints for batch inference. Configuring shared reservations, Spot VMs or Flex-start VMs deploys the model to a user-facing Agent Platform endpoint.
- Model Monitoring analysis for batch inferences is available in Preview (skew detection; the source shows it in the console only).
- Source inconsistency: the input section says "For PyTorch prebuilt containers, Gemini Enterprise Agent Platform wraps each instance in a `data` field before sending it to the container", while the JSON Lines Example 3 says "Gemini Enterprise Agent Platform doesn't wrap your instances for you". Both are kept as written.
- Corrected from the official docs: the REST body had trailing commas (`"uris": ["INPUT_URI"],`, `"outputUriPrefix": "OUTPUT_DIRECTORY",`, `"batch_size": BATCH_SIZE,`) and an unquoted `"machineType": MACHINE_TYPE`.
- Corrected from the official docs: the Python sample (`def create_batch_prediction_job_dedicated_resources_sample(` with `Union[str, Sequence[str]]` and `aiplatform_v1.AcceleratorType`) had no imports; `from typing import Sequence, Union`, `from google.cloud import aiplatform` and `from google.cloud import aiplatform_v1` were added.
- The `instanceConfig` block is the source's fragment, kept as written in a `text` fence: it elides the rest of the `BatchPredictionJob` body with `...`, and the source has no comma between `"excludedFields":["customerId"]` and `"instanceType":"object"` (also in the `includedFields` variant), so add one when you use it.
- JSON Lines examples and the `inputConfig` / `outputConfig` replacements are in `text` fences because they are not single JSON documents.
- Omitted: the REST response example (invalid JSON in the source, trailing comma), the PowerShell, Java and console click-path forms, the array, TFRecord, CSV, file list and BigQuery request-body examples, and the second output example.
- The source also links reservation use for batch inference (use-reservations-batch) and compute configuration (configure-compute). BigQuery and BigQuery ML are in `gcp-bigquery`; Cloud Storage is in `gcp-storage`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-batch-predictions (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [custom-container-requirements.md](./custom-container-requirements.md)
- [use-custom-container.md](./use-custom-container.md)
- REST `batchPredictionJobs`: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs
