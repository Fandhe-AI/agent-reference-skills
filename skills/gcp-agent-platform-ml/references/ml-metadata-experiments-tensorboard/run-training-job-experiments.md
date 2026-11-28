---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/run-training-job-experiments
---

# Run a Training Job with Experiment Tracking

Enable experiment tracking with the Agent Platform SDK for Python when submitting a custom training job, to capture parameters and performance metrics. Both prebuilt training containers and custom containers are supported.

## Signature / Usage

### Autologging in a custom job

Set `enable_autolog=True` in `CustomJob.from_local_script`. The source says: "If an experiment name isn't specified, one is created for you."

Adapted (not in the official docs): added the `from typing import Optional` and `from google.cloud import aiplatform` imports that the sample uses.

```python
from typing import Optional

from google.cloud import aiplatform


def create_custom_job_with_experiment_autologging_sample(
    project: str,
    location: str,
    staging_bucket: str,
    display_name: str,
    script_path: str,
    container_uri: str,
    service_account: str,
    experiment: str,
    experiment_run: Optional[str] = None,
) -> None:
    aiplatform.init(project=project, location=location, staging_bucket=staging_bucket, experiment=experiment)

    job = aiplatform.CustomJob.from_local_script(
        display_name=display_name,
        script_path=script_path,
        container_uri=container_uri,
        enable_autolog=True,
    )

    job.run(
        service_account=service_account,
        experiment=experiment,
        experiment_run=experiment_run,
    )
```

### Manual logging: changes to the training script

Adapted (not in the official docs): removed the second, mis-indented copy of `f = open(os.path.join(model_gcs, model_name), 'wb')` / `pickle.dump(model, f)` that follows the first `pickle.dump` line, and dropped the `None` values (`n_jobs=None`) from `model.get_params()` before `aiplatform.log_params`, which accepts only `float`, `int` and `str` values.

```python
import os
import pickle
import pandas as pd
from sklearn.linear_model import LinearRegression
# To use manual logging APIs, import aiplatform
from google.cloud import aiplatform

# Create Dataset
data = {'A': [1.1,2.2,4.1,5.2],
        'B': [200, 212.12, 22, 123],
        'Y': [1,0,1,0]}
df = pd.DataFrame(data)
X = df[['A', 'B']]
Y = df['Y']

# Train model
model = LinearRegression().fit(X, Y)

# Save the model to gcs
model_dir = os.getenv('AIP_MODEL_DIR')
model_gcs = model_dir.replace('gs://', '/gcs/')
model_name = 'model.joblib'
os.mkdir(model_gcs)
f = open(os.path.join(model_gcs, model_name), 'wb')
pickle.dump(model, f)

# Call aiplatform's logging APIs to save data to Vertex AI Experiments.
params = {k: v for k, v in model.get_params().items() if v is not None}
aiplatform.log_params(params)
metrics = {"training_accuracy": model.score(X,Y)}
aiplatform.log_metrics(metrics)
```

### Manual logging: submit the job

Adapted (not in the official docs): added the `from typing import Optional` and `from google.cloud import aiplatform` imports that the sample uses.

```python
from typing import Optional

from google.cloud import aiplatform


def create_custom_job_with_experiment_sample(
    project: str,
    location: str,
    staging_bucket: str,
    display_name: str,
    script_path: str,
    container_uri: str,
    service_account: str,
    experiment: str,
    experiment_run: Optional[str] = None,
) -> None:
    aiplatform.init(
        project=project,
        location=location,
        staging_bucket=staging_bucket,
        experiment=experiment
    )

    job = aiplatform.CustomJob.from_local_script(
        display_name=display_name,
        script_path=script_path,
        container_uri=container_uri,
    )

    job.run(
        service_account=service_account,
        experiment=experiment,
        experiment_run=experiment_run,
    )
```

## Options / Props

| Parameter | Description |
|---|---|
| `project` | Project ID. |
| `location` | Location. |
| `staging_bucket` | Name of your bucket, for example `my_bucket`. |
| `display_name` | User-defined name of the `CustomJob`. |
| `script_path` | Path, relative to the working directory on your local file system, to the entry-point script of your training code. |
| `container_uri` | URI of the training container image: a prebuilt training container or a custom container. For a custom container, `google-cloud-aiplatform>=1.24.0` must be installed. |
| `service_account` | Service account with the required permissions (see the TensorBoard training page). |
| `experiment` | Experiment name. For autologging the experiment must have a TensorBoard instance. |
| `experiment_run` | Optional. Run name; if not specified, a run is auto-created. |

## Notes

- Autologging is recommended for the supported frameworks; for other frameworks or custom metrics, adapt the training script to log parameters, metrics, and artifacts manually.
- Not available when you submit a training job through the Google Cloud console or Google Cloud CLI, use TPU in the training job, or use distributed training in the training job.
- Required: a version of the Agent Platform SDK for Python higher than 1.24.1 for `google-cloud-aiplatform`. If you are training with TensorFlow, ensure the protobuf version less than 4.0 is installed to avoid conflicts.
- Autologging frameworks: Fastai, Gluon, Keras, LightGBM, Pytorch Lightning, Scikit-learn, Spark, Statsmodels, XGBoost.
- Corrected from the official docs: the training script repeats `f = open(os.path.join(model_gcs, model_name), 'wb')` followed by `    pickle.dump(model, f)` (indented one level deeper) after the first `pickle.dump(model, f)`; the deeper indentation is an `IndentationError` in Python, so the duplicated two lines are removed.
- Corrected from the official docs: the training script passes `params = model.get_params()` straight to `aiplatform.log_params(params)`. `LinearRegression().get_params()` includes `'n_jobs': None` (scikit-learn 1.9.1: `{'copy_X': True, 'fit_intercept': True, 'n_jobs': None, 'positive': False, 'tol': 1e-06}`), and in google-cloud-aiplatform v2.10.0 `ExperimentRun.log_params` raises `TypeError` for any value that is not a `float`, `int` or `str` (https://github.com/googleapis/python-aiplatform/blob/v2.10.0/google/cloud/aiplatform/metadata/experiment_run_resource.py, retrieved 2026-11-28). When that validation is run offline with a stub metadata node, the source's dictionary fails with "Value for key n_jobs is of type NoneType but must be one of float, int, str", and the filtered dictionary (the `bool` values count as `int`) passes. Use `str(v)` instead of dropping the key if the run should record `n_jobs`.
- Adapted from the official docs: both job-submission samples use `Optional` and `aiplatform` without importing them (undefined names); the imports are added, with `from google.cloud import aiplatform` as the source's training script writes it.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/run-training-job-experiments (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [autolog-data.md](./autolog-data.md)
- [log-data.md](./log-data.md)
- [tensorboard-training.md](./tensorboard-training.md)
