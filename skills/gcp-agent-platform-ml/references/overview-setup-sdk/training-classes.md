---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/training-classes
---

# Agent Platform SDK training classes

Training-related classes in the Agent Platform SDK for Python. Most create, train and return a model; `HyperparameterTuningJob` tunes hyperparameters and `PipelineJob` manages an ML workflow so you can automate and monitor ML systems.

## Signature / Usage

### AutoML tabular training

Adapted (not in the official docs): `location` changed to `locations` in the dataset resource name (the aiplatform v1 Discovery pattern is `projects/*/locations/*/datasets/*`).

```python
dataset = aiplatform.TabularDataset('projects/my-project/locations/us-central1/datasets/{DATASET_ID}')

job = aiplatform.AutoMLTabularTrainingJob(
  display_name="train-automl",
  optimization_prediction_type="regression",
  optimization_objective="minimize-rmse",
)

model = job.run(
    dataset=dataset,
    target_column="target_column_name",
    training_fraction_split=0.6,
    validation_fraction_split=0.2,
    test_fraction_split=0.2,
    budget_milli_node_hours=1000,
    model_display_name="my-automl-model",
    disable_early_stopping=False,
)
```

### CustomJob with worker pool specs

Adapted (not in the official docs): the fence is tagged `python` (the source tags it `json`) and the final call uses `your_custom_training_job`, the variable the sample defines.

```python
# Create a worker pool spec that specifies a TensorFlow cassava dataset and
# includes the machine type and Docker image. The Google Cloud project ID
# is 'project-id'.
worker_pool_specs=[
     {
        "replica_count": 1,
        "machine_spec": { "machine_type": "n1-standard-8",
                          "accelerator_type": "NVIDIA_TESLA_V100",
                          "accelerator_count": 1
        },
        "container_spec": {"image_uri": "gcr.io/{project-id}/multiworker:cassava"}
      },
      {
        "replica_count": 1,
        "machine_spec": { "machine_type": "n1-standard-8",
                          "accelerator_type": "NVIDIA_TESLA_V100",
                          "accelerator_count": 1
        },
        "container_spec": {"image_uri": "gcr.io/{project-id}/multiworker:cassava"}
      }
]

# Use the worker pool spec to create a custom training job. The custom training
# job artifacts are stored in the Cloud Storage bucket
# named 'artifact-bucket'.
your_custom_training_job = aiplatform.CustomJob(
                                      display_name='multiworker-cassava-sdk',
                                      worker_pool_specs=worker_pool_specs,
                                      staging_bucket='gs://{artifact-bucket}')

# Run the training job. This method doesn't return the trained model.
your_custom_training_job.run()
```

## Notes

- Training classes:
  - `AutoMLForecastingTrainingJob`: Kind: AutoML, structured; Use: `AutoML` training method for forecasting; a good choice for most forecasting use cases
  - `AutoMLTabularTrainingJob`: Kind: AutoML, structured; Use: Creates, trains and returns an `AutoML` tabular model
  - `SequenceToSequencePlusForecastingTrainingJob`: Kind: AutoML, structured; Use: `Seq2seq+` forecasting; good for experimentation, fast results, datasets smaller than 1 GB
  - `TemporalFusionTransformerForecastingTrainingJob`: Kind: AutoML, structured; Use: Temporal Fusion Transformer (attention-based DNN, multi-horizon forecasting)
  - `TimeSeriesDenseEncoderForecastingTrainingJob`: Kind: AutoML, structured; Use: Time-series Dense Encoder (TiDE), MLP-based forecasting
  - `AutoMLImageTrainingJob`: Kind: AutoML, unstructured; Use: Create, train and return an image model
  - `CustomTrainingJob`: Kind: Custom training pipeline; Use: Python script
  - `CustomContainerTrainingJob`: Kind: Custom training pipeline; Use: Custom container
  - `CustomPythonPackageTrainingJob`: Kind: Custom training pipeline; Use: Python package and a prebuilt container
  - `CustomJob`: Kind: Custom training job (not a pipeline); Use: Can use a dataset that is not an Agent Platform managed dataset; doesn't return the trained model, so your script must write the model artifact (for example to Cloud Storage)
  - `HyperparameterTuningJob`: Kind: Hyperparameter tuning; Use: Automates hyperparameter tuning on a training application
  - `PipelineJob`: Kind: Pipeline; Use: Represents an Agent Platform pipeline (KFP / pipeline components)
- Corrected from the official docs: the source sample ends with `my_multiworker_job.run()`, but defines `your_custom_training_job`; and its dataset path reads `projects/my-project/location/us-central1/datasets/{DATASET_ID}` (`location`, not `locations`).
- A custom training pipeline takes an Agent Platform managed dataset and returns the model after training. `CustomJob` is less automated and more flexible; its `from_local_script` method can run a script that loads a scikit-learn or TensorFlow dataset.
- `{project-id}` and `{artifact-bucket}` are placeholders in the source; replace them with your values.
- The source also lists tutorial notebooks on GitHub for each class and links to the full class reference.
- The snippets are fragments as in the source: they assume `from google.cloud import aiplatform` (the import shown on the SDK introduction page, https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk) and names such as `dataset` defined elsewhere.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/training-classes (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [python-sdk-class-overview.md](./python-sdk-class-overview.md)
- [model-classes.md](./model-classes.md)
- [data-classes.md](./data-classes.md)
- Custom training jobs: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job
