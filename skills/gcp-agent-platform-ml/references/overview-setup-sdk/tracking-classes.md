---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/tracking-classes
---

# Agent Platform SDK tracking classes

Classes for visualization, measurement and tracking: ML Metadata (`Artifact`, `Execution`), Experiments on Agent Platform (`Experiment`, `ExperimentRun`) and Vertex AI TensorBoard (`Tensorboard`, `TensorboardExperiment`, `TensorboardRun`, `TensorboardTimeSeries`).

## Signature / Usage

### Artifact

Each artifact type has a unique schema, for example `system.Dataset` for a dataset and `system.Metrics` for evaluation metrics.

```python
model_artifact = aiplatform.Artifact.create(
        schema_title="system.Model",
        display_name=PREPROCESSED_DATASET_NAME,
        uri=PREPROCESSED_DATASET_URI,
)
```

### Execution

Create with `aiplatform.start_execution`; call it again with `resume=True` to resume.

```python
with aiplatform.start_execution(schema_title='system.ContainerExecution',
                                display_name='trainer') as execution:
    execution.assign_input_artifacts([my_artifact])
    model = aiplatform.Artifact.create(uri='gs://my-uri', schema_title='system.Model')
    execution.assign_output_artifacts([model])
```

### Experiment

Preferred: pass the experiment name to `aiplatform.init`.

```python
# In a real world scenario it's likely you would specify more parameters
# when you call aiplatform.init. This sample shows only how to use the
# parameter used to create an Experiment.

# Specify a name for the experiment
EXPERIMENT_NAME = "your-experiment-name"

# Create the experiment
aiplatform.init(experiment=EXPERIMENT_NAME)
```

`aiplatform.Experiment.create` creates the resource but doesn't set it in the global environment, so you can't run it with `aiplatform.start_run`.

```python
# Specify a name for the experiment
EXPERIMENT_NAME = "your-experiment-name"
EXPERIMENT_RUN_NAME = "your-run"

# Create the experiment
experiment = aiplatform.Experiment.create(experiment_name=EXPERIMENT_NAME)
experiment_run = aiplatform.ExperimentRun.create(EXPERIMENT_RUN_NAME, experiment=EXPERIMENT_NAME)
```

### ExperimentRun

```python
# Specify your project name, location, experiment name, and run name
PROJECT_NAME = "my-project"
LOCATION = "us-central1"
EXPERIMENT_NAME = "experiment-1"
RUN_NAME = "run-1"

# Create the experiment to run
aiplatform.init(experiment=EXPERIMENT_NAME,
                project=PROJECT_NAME,
                location=LOCATION)

# Create and run an ExperimentRun resource. Next, you can use it to get
# information about your experiment. For example, you can log parameters and
# metrics with specified key-value pairs.
with aiplatform.start_run(RUN_NAME):
     aiplatform.log_params({'learning_rate': 0.1, 'dropout_rate': 0.2})
     aiplatform.log_metrics({'accuracy': 0.9, 'recall': 0.8})

# Get a reference to the ExperimentRun resource, get the parameters logged to
# the run, get the summary metrics logged to the run, then delete it.
with aiplatform.start_run(RUN_NAME, resume=True) as run:
     run.get_params()
     run.get_metrics()
     run.delete()
```

### Tensorboard

```python
# Specify your project name, location, and the name of your Tensorboard
PROJECT_NAME = "my-project"
LOCATION = "us-central1"
TENSORBOARD_NAME = "my-tensorboard"

aiplatform.init(project=PROJECT_NAME, location=LOCATION)

tensorboard = aiplatform.Tensorboard.create(
    display_name=TENSORBOARD_NAME,
    project=PROJECT_NAME,
    location=LOCATION,
)
```

## Notes

- Tracking classes:
  - `Artifact`: Group: ML Metadata; Description: Discrete entity or piece of data produced by an ML workflow (a dataset or a model); needs a schema
  - `Execution`: Group: ML Metadata; Description: A step in an ML workflow (data processing, training, evaluation); consumes and produces artifacts
  - `Experiment`: Group: Experiments; Description: Analyze experiment runs and pipeline runs with different configurations (input artifacts, hyperparameters)
  - `ExperimentRun`: Group: Experiments; Description: A run of an experiment
  - `Tensorboard`: Group: TensorBoard; Description: Managed resource that stores Vertex AI TensorBoard experiments; create it before experiments can be visualized; several per project allowed
  - `TensorboardExperiment`: Group: TensorBoard; Description: Group of `TensorboardRun` objects
  - `TensorboardRun`: Group: TensorBoard; Description: A training job run in a Tensorboard with a set of hyperparameters, a model definition, a dataset and more
  - `TensorboardTimeSeries`: Group: TensorBoard; Description: A series produced in training runs
- Irreversible: the ExperimentRun sample ends with `run.delete()`, which deletes the experiment run; try it in a disposable project first.
- The sample names `PREPROCESSED_DATASET_NAME` / `PREPROCESSED_DATASET_URI` for a `system.Model` artifact; kept verbatim from the source.
- The source also lists tutorial notebooks for Experiments and TensorBoard on GitHub.
- The source uses the names "Vertex AI Experiments" and "Vertex AI TensorBoard"; the current name of the former is Experiments on Gemini Enterprise Agent Platform. The current page calls the TensorBoard product "TensorBoard in Gemini", although the name-changes table doesn't list it and other pages still write "Vertex AI TensorBoard". ML Metadata has no new name in that table.
- The snippets are fragments as in the source: they assume `from google.cloud import aiplatform` (the import shown on the SDK introduction page, https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk) and names such as `dataset` defined elsewhere.
- Replace the uppercase placeholders with your values (string values need quotes in Python).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/tracking-classes (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [python-sdk-class-overview.md](./python-sdk-class-overview.md)
- [introduction-mlops.md](./introduction-mlops.md)
- ML Metadata: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/ml-metadata/introduction
- Experiments: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/intro-vertex-ai-experiments
