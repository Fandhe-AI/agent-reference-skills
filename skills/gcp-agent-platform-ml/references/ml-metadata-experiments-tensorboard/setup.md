---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/setup
---

# Set Up Agent Platform Experiments

Experiments is supported by the Agent Platform SDK for Python and the Google Cloud console. It requires and depends on Vertex ML Metadata, so the `default` Metadata Store must exist in the project.

## Signature / Usage

### Setup steps

1. Create a service account (see the TensorBoard training page for the required permissions).
2. Install the Agent Platform SDK for Python.
3. Check that the `default` Metadata Store exists in your project (required): open the `Metadata` page in the Google Cloud console. If it doesn't exist, it is created when you run the first pipeline or create your first experiment in the Agent Platform SDK for Python. Optional: configure it with CMEK.

The first experiment can then be created with:

```python
from google.cloud import aiplatform


def create_experiment_without_default_tensorboard_sample(
    experiment_name: str,
    experiment_description: str,
    project: str,
    location: str,
):
    aiplatform.init(
        experiment=experiment_name,
        experiment_description=experiment_description,
        experiment_tensorboard=False,
        project=project,
        location=location,
    )
```

## Notes

- Supported locations are listed in the Feature availability table of the locations page. When using Agent Platform Pipelines or Vertex AI TensorBoard, they must be in the same location as your experiment.
- The step that runs the first pipeline is worded incompletely in the source ("you run the first ,"); the rest of the sentence was not reproduced.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-experiment
- Relevant notebook tutorials listed in the source: compare trained and evaluated models; model training with prebuilt data pre-processing code; compare pipeline runs; autologging.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/setup (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-experiment.md](./create-experiment.md)
- [tensorboard-training.md](./tensorboard-training.md)
- [intro-vertex-ai-experiments.md](./intro-vertex-ai-experiments.md)
