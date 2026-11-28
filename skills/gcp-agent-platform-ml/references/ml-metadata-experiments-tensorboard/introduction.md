---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/ml-metadata/introduction
---

# Agent Platform ML Metadata Introduction

Agent Platform ML Metadata records the metadata and artifacts produced by an ML system and lets you query them to analyze, debug, and audit the performance of the system or the artifacts it produces. It builds on the open source ML Metadata (MLMD) library from Google's TensorFlow Extended team.

## Signature / Usage

The metadata is captured as a graph: artifacts and executions are nodes, events are edges linking artifacts as inputs or outputs of executions, and contexts are subgraphs that group artifacts and executions. Key-value metadata can be applied to artifacts, executions, and contexts. The resource type definitions are expressed as YAML schemas, for example:

```yaml
title: system.Model
type: object
properties:
  framework:
    type: string
    description: "The framework type, for example 'TensorFlow' or 'Scikit-Learn'."
  framework_version:
    type: string
    description: "The framework version, for example '1.15' or '2.1'"
  payload_format:
    type: string
    description: "The format of the Model payload, for example 'SavedModel' or 'TFLite'"
```

### Questions lineage tracking can answer

- Which dataset was used to train a certain model?
- Which of my organization's models have been trained using a certain dataset?
- Which run produced the most accurate model, and what hyperparameters were used to train the model?
- Which deployment targets was a certain model deployed to and when was it deployed?
- Which version of your model was used to create a prediction at a given point in time?

## Options / Props

| Lineage of a model can include | Description |
|---|---|
| Data | The training, test, and evaluation data used to create the model |
| Hyperparameters | The hyperparameters used during model training |
| Code | The code that was used to train the model |
| Metadata | Metadata recorded from training and evaluation, such as accuracy |
| Descendants | Artifacts that descend from the model, such as the results of batch predictions |

## Notes

- Metadata supports: analyzing production ML runs to understand changes in prediction quality, comparing hyperparameter sets, tracking artifact lineage, rerunning a workflow with the same artifacts and parameters, and tracking downstream usage of artifacts for governance.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/ml-metadata/data-model (the `system.Model` schema).
- The source also links to the tracking and analyzing pages and a Pipelines metadata codelab; these are not in this category.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/ml-metadata/introduction (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [data-model.md](./data-model.md)
- [intro-vertex-ai-experiments.md](./intro-vertex-ai-experiments.md)
