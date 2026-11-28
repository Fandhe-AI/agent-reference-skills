---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/ml-metadata/data-model
---

# Vertex ML Metadata Data Model

Vertex ML Metadata organizes resources hierarchically: every resource belongs to a MetadataStore, which must exist before Metadata resources can be created. The resources closely mirror the open source ML Metadata (MLMD) implementation.

## Signature / Usage

### MetadataSchema example

Type schemas are OpenAPI Schema Objects described in YAML. The predefined `Model` system type:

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

## Options / Props

| Term | Definition |
|---|---|
| MetadataStore | Top-level container for metadata resources. Regionalized and associated with a specific Google Cloud project. Typically an organization uses one shared MetadataStore per project. |
| artifact | A discrete entity or piece of data produced and consumed by an ML workflow, for example datasets, models, input files, and training logs. |
| context | Groups artifacts and executions under a single, queryable, typed category, for example a run of an ML pipeline. |
| event | Describes the relationship between artifacts and executions; chains artifacts and executions to determine provenance. |
| execution | A record of an individual ML workflow step, typically annotated with its runtime parameters, for example data ingestion, validation, training, evaluation, deployment. |
| MetadataSchema | Describes the schema for particular types of artifacts, executions, or contexts; used to validate key-value pairs when Metadata resources are created. |

## Notes

- A context can represent a Gemini Enterprise Agent Platform Pipelines pipeline run (each execution is a step), or an experiment run from a notebook (each execution is a notebook cell).
- Schema validation is only performed on matching fields between the resource and the MetadataSchema. Resources need not include all fields of the schema and can include additional fields.
- The schema title must use the format `<namespace>.<type name>`. System-defined schemas live under the namespace `system`, are accessible as MetadataSchema resources in the API, and are always versioned. User-defined custom schemas can also be created.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/ml-metadata/data-model (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [introduction.md](./introduction.md)
- [intro-vertex-ai-experiments.md](./intro-vertex-ai-experiments.md)
