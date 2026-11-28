---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-manage-exp-run
---

# Create and Manage Experiment Runs

Use the Agent Platform SDK for Python to create, resume, end, delete, and update the status of experiment runs. The Google Cloud console can also delete runs.

## Signature / Usage

### Create and start a run

```python
from typing import Optional, Union

from google.cloud import aiplatform


def create_experiment_run_sample(
    experiment_name: str,
    run_name: str,
    experiment_run_tensorboard: Optional[Union[str, aiplatform.Tensorboard]],
    project: str,
    location: str,
):
    aiplatform.init(experiment=experiment_name, project=project, location=location)

    aiplatform.start_run(run=run_name, tensorboard=experiment_run_tensorboard)
```

### End a run

```python
from google.cloud import aiplatform


def end_experiment_run_sample(
    experiment_name: str,
    run_name: str,
    project: str,
    location: str,
):
    aiplatform.init(experiment=experiment_name, project=project, location=location)

    aiplatform.start_run(run=run_name, resume=True)

    aiplatform.end_run()
```

### Resume a run

```python
from google.cloud import aiplatform


def resume_experiment_run_sample(
    experiment_name: str,
    run_name: str,
    project: str,
    location: str,
):
    aiplatform.init(experiment=experiment_name, project=project, location=location)

    aiplatform.start_run(run=run_name, resume=True)
```

### Delete a run

```python
from typing import Union

from google.cloud import aiplatform


def delete_experiment_run_sample(
    run_name: str,
    experiment: Union[str, aiplatform.Experiment],
    project: str,
    location: str,
    delete_backing_tensorboard_run: bool = False,
):
    experiment_run = aiplatform.ExperimentRun(
        run_name=run_name, experiment=experiment, project=project, location=location
    )

    experiment_run.delete(delete_backing_tensorboard_run=delete_backing_tensorboard_run)
```

### Manage status

```python
from typing import Union

from google.cloud import aiplatform


def update_experiment_run_state_sample(
    run_name: str,
    experiment: Union[str, aiplatform.Experiment],
    project: str,
    location: str,
    state: aiplatform.gapic.Execution.State,
) -> None:
    experiment_run = aiplatform.ExperimentRun(
        run_name=run_name,
        experiment=experiment,
        project=project,
        location=location,
    )

    experiment_run.update_state(state)
```

## Options / Props

| Parameter | Description |
|---|---|
| `experiment_name` / `experiment` | Name (or instance) of the experiment. |
| `run_name` | Name of the run to create, resume, end, delete, or update. |
| `experiment_run_tensorboard` | Optional. Backing TensorBoard resource that stores time series metrics logged with `log_time_series_metrics`. |
| `delete_backing_tensorboard_run` | Default `False`. Whether to delete the backing Vertex AI TensorBoard run that stores time series metrics for this run. |
| `state` | Run state, shown as "status" in the console. |

### `state` values

| Value |
|---|
| `aiplatform.gapic.Execution.State.CACHED` |
| `aiplatform.gapic.Execution.State.CANCELLED` |
| `aiplatform.gapic.Execution.State.COMPLETE` |
| `aiplatform.gapic.Execution.State.FAILED` |
| `aiplatform.gapic.Execution.State.NEW` |
| `aiplatform.gapic.Execution.State.RUNNING` |

## Notes

- Deleting a run (and with `delete_backing_tensorboard_run=True` its TensorBoard run) is a destructive operation; try it in a disposable project first.
- The source also shows Google Cloud console steps for deleting runs (omitted).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-manage-exp-run (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [log-data.md](./log-data.md)
- [compare-analyze-runs.md](./compare-analyze-runs.md)
- [create-experiment.md](./create-experiment.md)
