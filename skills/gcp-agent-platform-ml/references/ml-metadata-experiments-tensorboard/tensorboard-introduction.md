---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-introduction
---

# Vertex AI TensorBoard Introduction

Vertex AI TensorBoard is an enterprise-ready managed version of open source TensorBoard (TB), the Google open source project for ML experiment visualization. It lets you track, visualize, and compare ML experiments and share them with your team.

## Signature / Usage

Create a Vertex AI TensorBoard instance with the Agent Platform SDK for Python.

Adapted (not in the official docs): added the `from typing import Optional` and `from google.cloud import aiplatform` imports that the sample uses.

```python
from typing import Optional

from google.cloud import aiplatform


def create_tensorboard_sample(
    project: str,
    location: str,
    display_name: Optional[str] = None,
):
    aiplatform.init(project=project, location=location)

    tensorboard = aiplatform.Tensorboard.create(
        display_name=display_name,
        project=project,
        location=location,
    )

    aiplatform.init(
        project=project,
        location=location,
        experiment_tensorboard=tensorboard
    )

    return tensorboard
```

## Options / Props

### Visualizations provided

| Visualization |
|---|
| Tracking and visualizing metrics such as loss and accuracy over time |
| Visualizing model computational graphs (ops and layers) |
| Histograms of weights, biases, or other tensors as they change over time |
| Projecting embeddings to a lower dimensional space |
| Displaying image, text, and audio samples |

### Added by Vertex AI TensorBoard

| Capability |
|---|
| A persistent, shareable link to your experiment's Vertex AI TensorBoard experiment |
| Tight integrations with Agent Platform services for model training |
| Enterprise-grade security, privacy, and compliance |

### Integration with Experiments

| Capability |
|---|
| A searchable and comparable list of all experiments in a project |
| Viewing time series metrics in the Google Cloud console |
| Comparing scalars across experiments and experiment runs |
| Direct access to Vertex AI TensorBoard |

## Notes

- The Google Cloud console is used to create or delete TensorBoard instances, create Experiments, view instance storage size and associated costs, view associated Experiments, Custom Jobs, and Pipeline Runs, and visualize some time series metrics.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup
- Adapted from the official docs: the borrowed sample uses `Optional` and `aiplatform` without importing them (undefined names); the imports are added, as on the setup page.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-introduction (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [tensorboard-setup.md](./tensorboard-setup.md)
- [tensorboard-training.md](./tensorboard-training.md)
- [tensorboard-view.md](./tensorboard-view.md)
