---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/autolog-data
---

# Autolog Data to Experiments

Autologging in the Vertex AI SDK automatically logs parameters and metrics from model-training runs to Experiments. It only supports parameter and metric logging. Either let the SDK auto-create `ExperimentRun` resources, or specify the run to write to.

## Signature / Usage

### Auto-created runs

Auto-created runs are named `{ml-framework-name}-{timestamp}-{uid}`, for example "tensorflow-2023-01-04-16-09-20-86a88".

```python
from typing import Optional, Union

from google.cloud import aiplatform


def autologging_with_auto_run_creation_sample(
    experiment_name: str,
    project: str,
    location: str,
    experiment_tensorboard: Optional[Union[str, aiplatform.Tensorboard]] = None,
):
    aiplatform.init(
        experiment=experiment_name,
        project=project,
        location=location,
        experiment_tensorboard=experiment_tensorboard,
    )

    aiplatform.autolog()

    # Your model training code goes here

    aiplatform.autolog(disable=True)
```

### User-specified runs

Provide your own run names and have metrics and parameters from multiple model-training runs logged to the same run, from `aiplatform.start_run("your-run-name")` until `aiplatform.end_run()` is called.

```python
from typing import Optional, Union

from google.cloud import aiplatform


def autologging_with_manual_run_creation_sample(
    experiment_name: str,
    run_name: str,
    project: str,
    location: str,
    experiment_tensorboard: Optional[Union[str, aiplatform.Tensorboard]] = None,
):
    aiplatform.init(
        experiment=experiment_name,
        project=project,
        location=location,
        experiment_tensorboard=experiment_tensorboard,
    )

    aiplatform.autolog()

    aiplatform.start_run(run=run_name)

    # Your model training code goes here

    aiplatform.end_run()

    aiplatform.autolog(disable=True)
```

## Options / Props

| Parameter | Description |
|---|---|
| `experiment_name` | Name of the experiment. |
| `run_name` | Name of the experiment run. |
| `experiment_tensorboard` | Optional. Name of the Vertex AI TensorBoard instance. |
| `project` | Project ID. |
| `location` | Location. |

### Frameworks logged when autologging is enabled

| Framework |
|---|
| Fastai |
| Gluon |
| Keras |
| LightGBM |
| Pytorch Lightning |
| Scikit-learn |
| Spark |
| Statsmodels |
| XGBoost |

## Notes

- Vertex AI SDK autologging uses MLFlow's autologging in its implementation.
- View autologged parameters and metrics by comparing runs with the SDK or in the Google Cloud console.
- The source links a notebook sample (Autolog data) and a blog post.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/autolog-data (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [log-data.md](./log-data.md)
- [compare-analyze-runs.md](./compare-analyze-runs.md)
- [run-training-job-experiments.md](./run-training-job-experiments.md)
