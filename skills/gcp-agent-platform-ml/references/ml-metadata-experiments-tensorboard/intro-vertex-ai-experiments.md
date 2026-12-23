---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/intro-vertex-ai-experiments
---

# Agent Platform Experiments Introduction

Agent Platform Experiments tracks and analyzes model architectures, hyperparameters, and training environments, recording the steps, inputs, and outputs of an experiment run and evaluating model performance in aggregate, against test datasets, and during training. Experiment runs do not incur additional charges; you pay only for the resources used during the experiment (see the pricing page).

## Signature / Usage

Experiments are created and populated through the Agent Platform SDK for Python:

```python
from typing import Optional, Union

from google.cloud import aiplatform


def create_experiment_sample(
    experiment_name: str,
    experiment_description: str,
    experiment_tensorboard: Optional[Union[str, aiplatform.Tensorboard]],
    project: str,
    location: str,
):
    aiplatform.init(
        experiment=experiment_name,
        experiment_description=experiment_description,
        experiment_tensorboard=experiment_tensorboard,
        project=project,
        location=location,
    )
```

## Options / Props

### Terms

| Term | Definition |
|---|---|
| experiment | A context that can contain a set of n experiment runs in addition to pipeline runs, to investigate different configurations (input artifacts, hyperparameters) as a group. |
| experiment run | A specific, trackable execution within an experiment that logs inputs (algorithm, parameters, datasets) and outputs (models, checkpoints, metrics). |
| pipeline run | An execution instance of an ML pipeline, represented by a `PipelineJob` resource, associated with Experiments in one of two ways. Directly with an experiment (one-to-one per run): each `PipelineJob` appears as its own run, and parameters (from the `PipelineJob` parameters), metrics (from `system.Metric` artifacts) and artifacts are inferred automatically. With an existing `ExperimentRun` (many-to-one within a run): parameters, metrics and artifacts aren't inferred automatically; log them with the logging APIs. |
| parameter | A keyed input value that configures a run, regulates its behavior and affects its results, for example learning rate, dropout rate or number of training steps. |
| summary metrics | A single value for each metric key in an experiment run, for example test accuracy computed at the end of training. |
| time series metrics | Longitudinal metric values, one per step of the training routine; stored in Vertex AI TensorBoard, and Experiments stores a reference to the TensorBoard resource. |
| pipeline job | A pipeline job or a pipeline run corresponds to the `PipelineJob` resource in the Vertex AI API: an execution instance of an ML pipeline definition (ML tasks interconnected by input-output dependencies). |
| artifact | A discrete entity or piece of data produced and consumed by an ML workflow. Typed by schema, for example `system.Dataset`, `system.Model`, `system.Artifact`. |

### Notebook samples by goal

| Goal | Sample |
|---|---|
| Track metrics and parameters | Compare models |
| Track experiment lineage | Model training |
| Track pipeline runs | Compare pipeline runs |

## Notes

- Scope of support: development of models using Agent Platform custom training, Agent Platform Workbench notebooks, and Python ML frameworks. For some frameworks, such as TensorFlow, Experiments provides deep integrations; for others it provides the framework-neutral Agent Platform SDK for Python (prebuilt containers exist for TensorFlow, scikit-learn, PyTorch, XGBoost).
- Experiments is a context in Agent Platform ML Metadata; an experiment can contain n experiment runs in addition to n pipeline runs. A run consists of parameters, summary metrics, time series metrics, and `PipelineJob`, `Artifact`, and `Execution` resources. Executions and artifacts of a pipeline run are viewable in the Google Cloud console.
- The source calls this product "Vertex AI Experiments" in places; its current name is Experiments on Gemini Enterprise Agent Platform.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-experiment
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/intro-vertex-ai-experiments (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [setup.md](./setup.md)
- [create-experiment.md](./create-experiment.md)
- [create-manage-exp-run.md](./create-manage-exp-run.md)
- [tensorboard-introduction.md](./tensorboard-introduction.md)
- [introduction.md](./introduction.md)
