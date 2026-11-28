---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-experiment
---

# Create and Delete an Experiment

Create or delete an experiment with the Agent Platform SDK for Python or the Google Cloud console. For the first experiment created in the console, a `default` Metadata Store must exist (check the project's Metadata page).

## Signature / Usage

### Create an experiment with a TensorBoard instance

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

### Create an experiment without a default TensorBoard instance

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

### Delete an experiment

```python
from google.cloud import aiplatform


def delete_experiment_sample(
    experiment_name: str,
    project: str,
    location: str,
    delete_backing_tensorboard_runs: bool = False,
):
    experiment = aiplatform.Experiment(
        experiment_name=experiment_name, project=project, location=location
    )

    experiment.delete(delete_backing_tensorboard_runs=delete_backing_tensorboard_runs)
```

## Options / Props

| Parameter | Description |
|---|---|
| `experiment_name` | Name for the experiment. |
| `experiment_description` | Description documenting the experiment's purpose. |
| `experiment_tensorboard` | Optional. Vertex TensorBoard instance used as backing TensorBoard. If not provided, a default TB instance is created and used. If CMEK needs to be associated with the TensorBoard instance, `experiment_tensorboard` is no longer optional. `False` creates the experiment without a default TensorBoard. |
| `project` | Project ID (shown on the console welcome page). |
| `location` | Location; use a region that supports TensorBoard if creating a TensorBoard instance. |
| `delete_backing_tensorboard_runs` | Default `False`. If `True`, also deletes the Vertex AI TensorBoard runs associated with the experiment runs under this experiment that store time series metrics. |

## Notes

- Deleting an experiment deletes the experiment and all its experiment runs. The associated Vertex AI TensorBoard experiment is not deleted (delete it separately). Pipeline runs, artifacts, and executions associated with the deleted experiment are not removed and remain visible in the console; artifacts and executions incur a monthly storage charge from the Vertex ML Metadata service (see pricing).
- Deleting an experiment is a destructive operation; try it in a disposable project first.
- In the console, the list of experiments is in the **Experiment tracking** view; an associated TensorBoard instance appears as "*your-experiment* Backing TensorBoard Experiment".
- The source also shows Google Cloud console steps for creating, deleting, and listing experiments (omitted), and a duplicate of the create sample with an `init` code form whose identifiers are mangled in the twin (none kept).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-experiment (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-manage-exp-run.md](./create-manage-exp-run.md)
- [setup.md](./setup.md)
- [tensorboard-setup.md](./tensorboard-setup.md)
