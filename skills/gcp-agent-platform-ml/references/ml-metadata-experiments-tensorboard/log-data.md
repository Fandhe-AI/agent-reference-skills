---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/log-data
---

# Log Data to an Experiment Run

Use the Agent Platform SDK for Python to log summary metrics, time series metrics, parameters, and classification metrics to an experiment run. When the optional `resume` parameter of `start_run` is `TRUE` the previously started run resumes; when not specified it defaults to `FALSE` and a new run is created.

## Signature / Usage

### Summary metrics

Single value scalar metrics stored next to time series metrics, representing a final summary of a run. Example use case: early stopping, where the candidate model is restored from an earlier step and its metrics are a summary metric because the latest time series metric is not representative.

```python
from typing import Dict

from google.cloud import aiplatform


def log_metrics_sample(
    experiment_name: str,
    run_name: str,
    metrics: Dict[str, float],
    project: str,
    location: str,
):
    aiplatform.init(experiment=experiment_name, project=project, location=location)

    aiplatform.start_run(run=run_name)

    aiplatform.log_metrics(metrics)
```

### Time series metrics

Logging time series metrics requires a backing Vertex AI TensorBoard instance. `experiment_tensorboard` can be set at the experiment level (`init`) and at the run level (`start_run`, parameter `tensorboard`); the run-level setting overrides the experiment-level one, and once set in a run it can't be changed.

```python
from typing import Dict, Optional

from google.cloud import aiplatform
from google.protobuf import timestamp_pb2


def log_time_series_metrics_sample(
    experiment_name: str,
    run_name: str,
    metrics: Dict[str, float],
    step: Optional[int],
    wall_time: Optional[timestamp_pb2.Timestamp],
    project: str,
    location: str,
):
    aiplatform.init(experiment=experiment_name, project=project, location=location)

    aiplatform.start_run(run=run_name, resume=True)

    aiplatform.log_time_series_metrics(metrics=metrics, step=step, wall_time=wall_time)
```

Calls with and without an explicit step:

```python
aiplatform.log_time_series_metrics({"mse": 2500.00, "rmse": 50.00})
```

```python
aiplatform.log_time_series_metrics({"mse": 2500.00, "rmse": 50.00}, step=8)
```

### Parameters

Keyed input values that configure a run, regulate its behavior, and affect its results (learning rate, dropout rate, number of training steps).

```python
from typing import Dict, Union

from google.cloud import aiplatform


def log_params_sample(
    experiment_name: str,
    run_name: str,
    params: Dict[str, Union[float, int, str]],
    project: str,
    location: str,
):
    aiplatform.init(experiment=experiment_name, project=project, location=location)

    aiplatform.start_run(run=run_name, resume=True)

    aiplatform.log_params(params)
```

```python
aiplatform.log_params({"learning_rate": 0.01, "n_estimators": 10})
```

### Classification metrics

Confusion matrices and ROC curves, logged with `log_classification_metrics`.

```python
from typing import List, Optional

from google.cloud import aiplatform


def log_classification_metrics_sample(
    experiment_name: str,
    run_name: str,
    project: str,
    location: str,
    labels: Optional[List[str]] = None,
    matrix: Optional[List[List[int]]] = None,
    fpr: Optional[List[float]] = None,
    tpr: Optional[List[float]] = None,
    threshold: Optional[List[float]] = None,
    display_name: Optional[str] = None,
) -> None:
    aiplatform.init(experiment=experiment_name, project=project, location=location)

    aiplatform.start_run(run=run_name, resume=True)

    aiplatform.log_classification_metrics(
        labels=labels,
        matrix=matrix,
        fpr=fpr,
        tpr=tpr,
        threshold=threshold,
        display_name=display_name,
    )
```

## Options / Props

| Parameter | Description |
|---|---|
| `metrics` (`log_metrics`) | Metrics key-value pairs, for example `{'learning_rate': 0.1}`. |
| `metrics` (`log_time_series_metrics`) | Dictionary where keys are metric names and values are metric values. |
| `step` | Optional. Step index of the data point within the run. If not provided, an increment over the latest step among all time series metrics already logged is used. If the step exists for any of the provided metric keys, the step is overwritten. |
| `wall_time` | Optional. Wall clock timestamp when the data point is generated. If not provided, generated from Python's `time.time()`. |
| `params` | Parameter key-value pairs. |
| `labels` | List of label names for the confusion matrix. Must be set if `matrix` is set. |
| `matrix` | Values for the confusion matrix. Must be set if `labels` is set. |
| `fpr` | False positive rates for the ROC curve. Must be set if `tpr` or `threshold` is set. |
| `tpr` | True positive rates for the ROC curve. Must be set if `fpr` or `threshold` is set. |
| `threshold` | Thresholds for the ROC curve. Must be set if `fpr` or `tpr` is set. |
| `display_name` | User-defined name for the classification metric artifact. |

## Notes

- Time series metrics are stored as Vertex AI TensorBoard time series; TensorBoard is the backing time series metric store.
- The source's backtick-mangled `init` / `start_run` snippets for setting `experiment_tensorboard` at experiment and run level are not reproduced (identifiers are wrapped in stray backticks in the source and the blocks use `...`).
- The source's third example (step=10) is described as "Include `wall_time`" but does not pass `wall_time`; it was left out.
- The source's `log_params` prose says the `params` example is `{'accuracy': 0.9}`; the code example logs `{"learning_rate": 0.01, "n_estimators": 10}`.
- The source also shows how to view the runs list in the console.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/log-data (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-manage-exp-run.md](./create-manage-exp-run.md)
- [autolog-data.md](./autolog-data.md)
- [compare-analyze-runs.md](./compare-analyze-runs.md)
- [tensorboard-setup.md](./tensorboard-setup.md)
