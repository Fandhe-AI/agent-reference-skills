---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/model-classes
---

# Agent Platform SDK model classes

`Model` represents a trained model registered in the Model Registry on Gemini Enterprise Agent Platform; `ModelEvaluation` returns evaluation metrics (such as precision and recall) for trained AutoML models.

## Signature / Usage

### Get a reference to a model

More than one model in a project can share a name, so specify a model by its model ID.

```python
MODEL_ID="my-sample-model-ID"
model = aiplatform.Model(model_name=MODEL_ID)
```

### Create a registered model

The `run` method of a training job class creates a model, trains it, registers it in the Model Registry and returns a reference.

```python
# Create a custom training job using a script
job = aiplatform.CustomTrainingJob(
    display_name="my-training-job",
    script_path="task.py",
    container_uri="us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-8:latest",
    requirements=["google-cloud-bigquery>=2.20.0", "db-dtypes", "protobuf<3.20.0"],
    model_serving_container_image_uri="us-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-8:latest",
)

# Create and train your model using a BigQuery dataset. The method
# returns a reference to the trained model.
model = job.run(
    dataset=dataset,
    model_display_name="my-model-name",
    bigquery_destination=f"bq://{project_id}",
    args=CMDARGS,
)
```

### List and get model evaluations

```python
model = aiplatform.Model('projects/my-project/locations/us-central1/models/{model-id}')

evaluations = model.list_model_evaluations()
```

```python
model = aiplatform.Model('projects/my-project/locations/us-central1/models/{model-id}')

# Return the first evaluation with no arguments. You can also specify a model
# using its model ID.
evaluation = model.get_model_evaluation()

eval_metrics = evaluation.metrics
```

Adapted (not in the official docs): the `ModelEvaluation` resource name was split across two lines inside a single-quoted string (a syntax error); it is joined on one line.

```python
evaluation = aiplatform.ModelEvaluation(
  evaluation_name='projects/my-project/locations/us-central1/models/{model-id}/evaluations/{evaluation-id}')

eval_metrics = evaluation.metrics
```

## Notes

- Training `run` methods that register a model:
  - `AutoMLForecastingTrainingJob.run`
  - `AutoMLImageTrainingJob.run`
  - `AutoMLTabularTrainingJob.run`
  - `AutoMLTextTrainingJob.run`
  - `AutoMLVideoTrainingJob.run`
  - `CustomContainerTrainingJob.run`
  - `CustomPythonPackageTrainingJob.run`
  - `CustomTrainingJob.run`
- Import an existing model into the Model Registry:
  - `Model.upload`
  - `Model.upload_scikit_learn_model_file`
  - `Model.upload_tensorflow_saved_model`
  - `Model.upload_xgboost_model_file`
- Unregistered model: `CustomJob.run` trains a model but doesn't register it and doesn't return a reference; your script must write the model to a location such as a Cloud Storage bucket.
- Deploy a registered model to an endpoint with `Model.deploy` before using it for predictions.
- Corrected from the official docs: the source writes the `ModelEvaluation` resource name over two lines (`evaluation_name='projects/my-project/locations/us-central1/` followed by a line break and `models/{model-id}/evaluations/{evaluation-id}')`).
- Omitted: the source's last `ModelEvaluation(evaluation_name={evaluation-id}, model_id={model-id})` sample (unquoted placeholders, assigned to `evaluation.metrics` before `evaluation` exists). The twin text says you can also reference an evaluation with the model ID and the evaluation ID.
- Model Registry, model evaluation and deployment basics also appear on the `gcp-agent-platform` skill; the generative-AI side is there.
- The snippets are fragments as in the source: they assume `from google.cloud import aiplatform` (the import shown on the SDK introduction page, https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk) and names such as `dataset` defined elsewhere.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/model-classes (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [training-classes.md](./training-classes.md)
- [prediction-classes.md](./prediction-classes.md)
- Model Registry: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/introduction
- Model evaluation: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/introduction
