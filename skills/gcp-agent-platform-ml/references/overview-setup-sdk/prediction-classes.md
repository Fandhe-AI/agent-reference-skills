---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/prediction-classes
---

# Agent Platform SDK prediction classes

One SDK class for batch predictions (`BatchPredictionJob`), classes for online predictions (`Endpoint`, `PrivateEndpoint`, `ModelDeploymentMonitoringJob`) and Vector Search classes (`MatchingEngineIndex`, `MatchingEngineIndexEndpoint`).

## Signature / Usage

### Batch prediction from a model

Batch predictions are asynchronous requests made from the model resource without deploying the model to an endpoint.

```python
batch_prediction_job = model.batch_predict(
    instances_format="jsonl",
    predictions_format="jsonl",
    job_display_name="your_job_display_name_string",
    gcs_source=['gs://path/to/my/dataset.csv'],
    gcs_destination_prefix='gs://path/to/my/destination',
    model_parameters=None,
    starting_replica_count=1,
    max_replica_count=5,
    machine_type="n1-standard-4",
    sync=True
)
```

### Train, deploy to an endpoint and get online predictions

Adapted (not in the official docs): the DataFrame is converted with `df_my_test_data.to_dict(orient="records")`, which sends one instance per row as a JSON object keyed by column name; that shape must match the deployed model's instance schema (use `df_my_test_data.values.tolist()` for one list of values per row instead).

```python
# Create your custom training job

job = aiplatform.CustomTrainingJob(
    display_name="my_custom_training_job",
    script_path="task.py",
    container_uri="us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-8:latest",
    requirements=["google-cloud-bigquery>=2.20.0", "db-dtypes"],
    model_serving_container_image_uri="us-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-8:latest"
)

# Start the training and create your model
model = job.run(
    dataset=dataset,
    model_display_name="my_model_name",
    bigquery_destination=f"bq://{project_id}"
)

# Create an endpoint and deploy your model to that endpoint
endpoint = model.deploy(deployed_model_display_name="my_deployed_model")

# Get predictions using test data in a DataFrame named 'df_my_test_data'
predictions = endpoint.predict(instances=df_my_test_data.to_dict(orient="records"))
```

## Notes

- Batch prediction creation parameters:
  - `job_display_name`: `Model.batch_predict`: optional; `BatchPredictionJob.create`: required; Description: Name you assign to the job
  - `model_name`: `BatchPredictionJob.create`: required; Description: Fully-qualified name or ID of the trained `Model`
  - `instances_format`: `Model.batch_predict`: required; `BatchPredictionJob.create`: required; Description: Request file format: `jsonl`, `csv`, `bigquery`, `tf-record`, `tf-record-gzip`, or `file-list`
  - `predictions_format`: `Model.batch_predict`: required; `BatchPredictionJob.create`: required; Description: Response file format: `jsonl`, `csv`, `bigquery`, `tf-record`, `tf-record-gzip`, or `file-list`
  - `gcs_source`: `Model.batch_predict`: required; Description: List of one or more Cloud Storage paths to your batch prediction requests
  - `gcs_destination_prefix`: `Model.batch_predict`: required; Description: Cloud Storage path where predictions are written
- Classes:
  - `BatchPredictionJob`: Kind: Batch; Description: Group of asynchronous prediction requests; preferred creation is `Model.batch_predict`
  - `Endpoint`: Kind: Online; Description: Created and returned by `Model.deploy`; one endpoint can host several models and one model can be deployed to several endpoints
  - `PrivateEndpoint`: Kind: Online; Description: Like `Endpoint`, but predictions go across a secure network; requires Agent Platform peered with a Virtual Private Cloud (VPC)
  - `ModelDeploymentMonitoringJob`: Kind: Online; Description: Monitors a model for feature skew and drift and alerts
  - `MatchingEngineIndex`: Kind: Vector Search; Description: The index; `create_tree_ah_index` (`TreeAhConfig`, shallow tree with asymmetric hashing) or `create_brute_force_index` (`BruteForceConfig`, linear search)
  - `MatchingEngineIndexEndpoint`: Kind: Vector Search; Description: Creates and retrieves an index endpoint; after deployment you get an IP address for queries
- Source inconsistency: the source's parameter list for `Model.batch_predict` names `prediction_format`, while its code sample and the `BatchPredictionJob.create` list use `predictions_format`. The parameter list above follows the code sample.
- Skew and drift: "Skew occurs when the production feature data distribution deviates from the feature data used to train the model. Drift occurs when the production feature data changes significantly over time." The source does not state a Model Monitoring version for `ModelDeploymentMonitoringJob`; the Model Monitoring overview states "Model Monitoring v1 is Generally Available" and "Model Monitoring v2 is in Preview" (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview).
- Private endpoints need VPC network peering; see the official pages for set-up and use.
- Omitted: the two Vector Search index-creation samples (`aiplatform.Index.create_tree_ah_index` / `create_brute_force_index`) and the index-endpoint sample, because the source calls `aiplatform.Index.*` while describing `MatchingEngineIndex`. Vector Search is covered by the `gcp-agent-platform` skill, as is the online-inference basics side (choosing an endpoint type, deploying through the API).
- The `model.batch_predict` sample passes `gs://path/to/my/dataset.csv` with `instances_format="jsonl"`; kept verbatim from the source.
- Corrected from the official docs: the source calls `endpoint.predict(instances=df_my_test_data)` with a DataFrame. In google-cloud-aiplatform v2.10.0, `Endpoint.predict` takes `instances: List` ("Required. The instances that are the input to the prediction call.", https://github.com/googleapis/python-aiplatform/blob/v2.10.0/google/cloud/aiplatform/models.py, retrieved 2026-11-28) and passes it to `PredictionServiceClient.predict`, which runs `request.instances.extend(instances)` (`google/cloud/aiplatform_v1/services/prediction_service/client.py` lines 863-864 at the same tag). Iterating a DataFrame yields its column labels, so with that package installed locally a DataFrame with the columns `age` and `workclass` becomes the instances `["age", "workclass"]` (no error is raised); with `use_raw_predict=True` the SDK's `json.dumps({"instances": instances})` fails with "Object of type DataFrame is not JSON serializable". `to_dict(orient="records")` gives Python `int` / `float` / `str` values, which pass through both paths.
- The snippets are fragments as in the source: they assume `from google.cloud import aiplatform` (the import shown on the SDK introduction page, https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk) and names such as `dataset` defined elsewhere.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/prediction-classes (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [model-classes.md](./model-classes.md)
- [training-classes.md](./training-classes.md)
- Getting predictions: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions
- Considerations for deploying models: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment
