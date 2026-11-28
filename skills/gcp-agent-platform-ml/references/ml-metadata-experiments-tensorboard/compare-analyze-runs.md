---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/compare-analyze-runs
---

# Compare and Analyze Experiment Runs

Use the Agent Platform SDK for Python to get run data (metrics, parameters, time series metrics, artifacts, classification metrics) and compare runs as a DataFrame. The Google Cloud console visualizes the same data.

## Signature / Usage

### Get summary metrics

```python
from typing import Dict, Union

from google.cloud import aiplatform


def get_experiment_run_metrics_sample(
    run_name: str,
    experiment: Union[str, aiplatform.Experiment],
    project: str,
    location: str,
) -> Dict[str, Union[float, int]]:
    experiment_run = aiplatform.ExperimentRun(
        run_name=run_name, experiment=experiment, project=project, location=location
    )

    return experiment_run.get_metrics()
```

### Get parameters

```python
from typing import Dict, Union

from google.cloud import aiplatform


def get_experiment_run_params_sample(
    run_name: str,
    experiment: Union[str, aiplatform.Experiment],
    project: str,
    location: str,
) -> Dict[str, Union[float, int, str]]:
    experiment_run = aiplatform.ExperimentRun(
        run_name=run_name, experiment=experiment, project=project, location=location
    )

    return experiment_run.get_params()
```

### Get time series metrics

```python
from typing import Union

from google.cloud import aiplatform


def get_experiment_run_time_series_metric_data_frame_sample(
    run_name: str,
    experiment: Union[str, aiplatform.Experiment],
    project: str,
    location: str,
) -> "pd.DataFrame":  # noqa: F821
    experiment_run = aiplatform.ExperimentRun(
        run_name=run_name, experiment=experiment, project=project, location=location
    )

    return experiment_run.get_time_series_data_frame()
```

### Get artifacts

```python
from typing import List, Union

from google.cloud import aiplatform
from google.cloud.aiplatform.metadata import artifact


def get_experiment_run_artifacts_sample(
    run_name: str,
    experiment: Union[str, aiplatform.Experiment],
    project: str,
    location: str,
) -> List[artifact.Artifact]:
    experiment_run = aiplatform.ExperimentRun(
        run_name=run_name,
        experiment=experiment,
        project=project,
        location=location,
    )

    return experiment_run.get_artifacts()
```

### Get classification metrics

```python
from typing import Dict, List, Union

from google.cloud import aiplatform


def get_experiment_run_classification_metrics_sample(
    run_name: str,
    experiment: Union[str, aiplatform.Experiment],
    project: str,
    location: str,
) -> List[Dict[str, Union[str, List]]]:
    experiment_run = aiplatform.ExperimentRun(
        run_name=run_name, experiment=experiment, project=project, location=location
    )

    return experiment_run.get_classification_metrics()
```

### Compare runs (DataFrame)

The data for the experiment runs is returned in a DataFrame.

```python
from google.cloud import aiplatform


def get_experiments_data_frame_sample(
    experiment: str,
    project: str,
    location: str,
):
    aiplatform.init(experiment=experiment, project=project, location=location)

    experiments_df = aiplatform.get_experiment_df()

    return experiments_df
```

## Options / Props

| Parameter | Description |
|---|---|
| `run_name` | Run name for this session. |
| `experiment` | Name or instance of the experiment. |
| `project` | Project ID. |
| `location` | Location. |

## Notes

- Console: the experiment page shows a list of runs, time series charts, and a metrics and parameters table. A run's details page has Metrics, Parameters, Artifacts, and Details; **Open artifact in Metadata Store** shows the artifact lineage graph. Select runs and click **Compare** to compare within and across experiments (default view compares time series metrics; **Add run** adds runs from any experiment in the project). View URLs can be shared. Runs without time series data show no line in the charts.
- To update the status of a run see the create-and-manage-runs page.
- Screenshots and click-by-click console steps are omitted.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/compare-analyze-runs (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-manage-exp-run.md](./create-manage-exp-run.md)
- [log-data.md](./log-data.md)
- [track-executions-artifacts.md](./track-executions-artifacts.md)
