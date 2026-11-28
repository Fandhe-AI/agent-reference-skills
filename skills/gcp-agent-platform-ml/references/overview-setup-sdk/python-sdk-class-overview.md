---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/python-sdk-class-overview
---

# Agent Platform SDK class overview

Data scientists and ML developers use the Agent Platform SDK for Python to build, train and deploy models in a custom ML workflow: create datasets and upload data, train a model, upload and store it, deploy it, run batch prediction jobs and manage models and endpoints. The SDK also has generative-AI classes (text, code, chat, text embedding). The classes are loosely grouped into five categories, each with its own page.

## Signature / Usage

```python
from google.cloud import aiplatform
```

Preinstalled ML frameworks (TensorFlow, PyTorch) are available in hosted JupyterLab notebooks in Agent Platform; Colab notebooks or any Python developer environment also work.

## Notes

- Class categories:
  - Data classes: Covers: Structured data, unstructured data, Feature Store; Page: [data-classes.md](./data-classes.md)
  - Training classes: Covers: AutoML training for structured and unstructured data, custom training, hyperparameter training, pipeline training; Page: [training-classes.md](./training-classes.md)
  - Model classes: Covers: Models and model evaluations; Page: [model-classes.md](./model-classes.md)
  - Prediction classes: Covers: Batch predictions, online predictions, Vector Search predictions; Page: [prediction-classes.md](./prediction-classes.md)
  - Tracking classes: Covers: ML Metadata, Experiments, TensorBoard; Page: [tracking-classes.md](./tracking-classes.md)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk
- Language-model classes live in the `vertexai` package reference: https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/vertexai . The generative-AI side is covered by the `gcp-agent-platform` skill; see sdk-migration for the deprecation of the generative modules.
- The SDK reference for classes and methods: https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/python-sdk-class-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [use-python-sdk.md](./use-python-sdk.md)
- [sdk-migration.md](./sdk-migration.md)
