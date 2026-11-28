---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning
---

# Using hyperparameter tuning

How to prepare a training application for hyperparameter tuning (accept hyperparameters as command-line arguments, report metrics) and how to create a `HyperparameterTuningJob` with gcloud, REST and the Vertex AI SDK for Python. Describing, cancelling and deleting a job are in [using-hyperparameter-tuning-manage.md](./using-hyperparameter-tuning-manage.md).

## Signature / Usage

### Prepare the training application

Agent Platform starts each trial by passing hyperparameters as command-line arguments. For a Python module `my_trainer` tuning `learning_rate`, each trial starts like this (the value is chosen by Agent Platform):

```text
python3 -m my_trainer --learning_rate learning-rate-in-this-trial
```

Parse each argument with any parser (for example `argparse`), use the same argument names in the job configuration, and report metrics with the `cloudml-hypertune` Python package.

### Create a job: gcloud

Create `config.yaml`:

```yaml
studySpec:
  metrics:
  - metricId: METRIC_ID
    goal: METRIC_GOAL
  parameters:
  - parameterId: HYPERPARAMETER_ID
    doubleValueSpec:
      minValue: DOUBLE_MIN_VALUE
      maxValue: DOUBLE_MAX_VALUE
trialJobSpec:
  workerPoolSpecs:
    - machineSpec:
        machineType: MACHINE_TYPE
      replicaCount: 1
      containerSpec:
        imageUri: CUSTOM_CONTAINER_IMAGE_URI
```

Then, in the same directory:

```bash
gcloud ai hp-tuning-jobs create \
    --region=LOCATION \
    --display-name=DISPLAY_NAME \
    --max-trial-count=MAX_TRIAL_COUNT \
    --parallel-trial-count=PARALLEL_TRIAL_COUNT \
    --config=config.yaml
```

### Create a job: REST

Adapted (not in the official docs): the official request body is a template with comments, missing commas and unquoted placeholders; this body keeps one member of each union the source lists (`doubleValueSpec`, `containerSpec`), removes the comments, adds the missing commas, quotes the placeholders whose aiplatform v1 Discovery type is a string (enum, name, URI, `int64` `replicaCount`), leaves the number placeholders unquoted (so the fence is `text` until you replace them), renames the key `"ALGORITHM"` to the `StudySpec` field `algorithm`, and leaves out the optional `acceleratorType`, `acceleratorCount`, `command`, `args`, `conditionalParameterSpecs`, `scheduling`, `serviceAccount` and the second label.

```text
{
  "displayName": "DISPLAY_NAME",
  "studySpec": {
    "metrics": [
      {
        "metricId": "METRIC_ID",
        "goal": "METRIC_GOAL"
      }
    ],
    "parameters": [
      {
        "parameterId": "PARAMETER_ID",
        "scaleType": "PARAMETER_SCALE",
        "doubleValueSpec": {
          "minValue": DOUBLE_MIN_VALUE,
          "maxValue": DOUBLE_MAX_VALUE
        }
      }
    ],
    "algorithm": "ALGORITHM"
  },
  "maxTrialCount": MAX_TRIAL_COUNT,
  "parallelTrialCount": PARALLEL_TRIAL_COUNT,
  "maxFailedTrialCount": MAX_FAILED_TRIAL_COUNT,
  "trialJobSpec": {
    "workerPoolSpecs": [
      {
        "machineSpec": {
          "machineType": "MACHINE_TYPE"
        },
        "replicaCount": "REPLICA_COUNT",
        "containerSpec": {
          "imageUri": "CUSTOM_CONTAINER_IMAGE_URI"
        }
      }
    ]
  },
  "labels": {
    "LABEL_NAME_1": "LABEL_VALUE_1"
  }
}
```

Save the body as `request.json`, then:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/hyperparameterTuningJobs"
```

### Create a job: Python

```python
from google.cloud import aiplatform

from google.cloud.aiplatform import hyperparameter_tuning as hpt


def create_hyperparameter_tuning_job_sample(
    project: str,
    location: str,
    staging_bucket: str,
    display_name: str,
    container_uri: str,
):
    aiplatform.init(project=project, location=location, staging_bucket=staging_bucket)

    worker_pool_specs = [
        {
            "machine_spec": {
                "machine_type": "n1-standard-4",
                "accelerator_type": "NVIDIA_TESLA_K80",
                "accelerator_count": 1,
            },
            "replica_count": 1,
            "container_spec": {
                "image_uri": container_uri,
                "command": [],
                "args": [],
            },
        }
    ]

    custom_job = aiplatform.CustomJob(
        display_name='custom_job',
        worker_pool_specs=worker_pool_specs,
    )

    hpt_job = aiplatform.HyperparameterTuningJob(
        display_name=display_name,
        custom_job=custom_job,
        metric_spec={
            'loss': 'minimize',
        },
        parameter_spec={
            'lr': hpt.DoubleParameterSpec(min=0.001, max=0.1, scale='log'),
            'units': hpt.IntegerParameterSpec(min=4, max=128, scale='linear'),
            'activation': hpt.CategoricalParameterSpec(values=['relu', 'selu']),
            'batch_size': hpt.DiscreteParameterSpec(values=[128, 256], scale='linear')
        },
        max_trial_count=128,
        parallel_trial_count=8,
        labels={'my_key': 'my_value'},
    )

    hpt_job.run()

    print(hpt_job.resource_name)
    return hpt_job
```

## Notes

- Corrected from the official docs: the official request body is not valid JSON: it has `//` comments (`// Union field parameter_value_spec can be only one of the following:`), unquoted placeholders (`"displayName": DISPLAY_NAME,`), missing commas between union members, a `"conditionalParameterSpecs": [` list of bare members, label keys with one quote (`LABEL_NAME_1": LABEL_VALUE_1,`), `"TIMEOUT": TIMEOUT` under `scheduling`, and `"ALGORITHM": ALGORITHM`. The aiplatform v1 Discovery document names the fields `StudySpec.algorithm` and `Scheduling.timeout`. The source's example response also shows `"ALGORITHM": "RANDOM_SEARCH"`.
- Request body fields (from the source's replacement list): `METRIC_GOAL` is `MAXIMIZE` or `MINIMIZE`; `PARAMETER_SCALE` (optional) is `UNIT_LINEAR_SCALE`, `UNIT_LOG_SCALE`, `UNIT_REVERSE_LOG_SCALE` or `SCALE_TYPE_UNSPECIFIED`, left unset for CATEGORICAL parameters; the value spec is one of `doubleValueSpec` / `integerValueSpec` (`minValue`, `maxValue`), `categoricalValueSpec` (array of strings) or `discreteValueSpec` (array of numbers); `ALGORITHM` (optional) is `ALGORITHM_UNSPECIFIED`, `GRID_SEARCH` or `RANDOM_SEARCH`.
- Conditional hyperparameters (`conditionalParameterSpecs`): `parameterSpec` is the `ParameterSpec` of the conditional parameter; it is added to a trial when the parent's value matches `parentIntValues` (INTEGER parent), `parentCategoricalValues` (CATEGORICAL parent) or `parentDiscreteValues` (DISCRETE parent).
- Trial job (`trialJobSpec`): `machineSpec` (`machineType`, optional `acceleratorType` and `acceleratorCount`), `replicaCount`, and either `containerSpec` (`imageUri`, optional `command` and `args`) or `pythonPackageSpec` (`executorImageUri`, `packageUris` with a maximum of 100 package URIs, `pythonModule`, optional `args`); optional `serviceAccount` and a per-trial timeout. Use a region that supports serverless training for `LOCATION`.
- `MAX_FAILED_TRIAL_COUNT` is the number of jobs that can fail before the hyperparameter tuning job fails; it must be less than or equal to `maxTrialCount`.
- The gcloud example uses a custom container; `HyperparameterTuningJob` resources also support training code in a Python source distribution. The source's wording `HyerparameterTuningJob` above `config.yaml` is a typo for `HyperparameterTuningJob`. The gcloud 593.0.0 help for `gcloud ai hp-tuning-jobs create` also lists `--algorithm`, `--labels`, `--network`, `--service-account`, `--enable-web-access`, `--enable-dashboard-access` and the `--kms-*` flags.
- The Console cannot create a `HyperparameterTuningJob` directly; it creates a `TrainingPipeline` that creates one (Training pipelines > Create > Custom training (advanced), then the Hyperparameter tuning step). In that flow the maximum length for all arguments combined is 100,000 characters, and the source says to ignore the Enable early stopping toggle, which has no effect. The source also shows Console steps, Java samples and PowerShell variants of the REST call; these are omitted.
- Trials count: the two competing interests are time (and therefore cost) and accuracy. You shouldn't set the maximum lower than ten times the number of hyperparameters you use. Before a job with a large number of trials, you may want to start with a small number; there is usually a point of diminishing returns.
- Parallel trials reduce the real time a job takes (the total processing time is not typically changed) but can reduce the effectiveness of the tuning job, because some trials start without the results of trials still running. The service provisions multiple training processing clusters (or multiple machines for a single-process trainer); the worker pool spec is used for each.
- Failed trials: if `maxFailedTrialCount` is unset or `0`, the job ends immediately if the first trial fails; if the first trial succeeds, it might end after later failures when the number of failed trials, or the ratio of failed to successful trials, has grown too high. These rules are subject to change; set `maxFailedTrialCount` to ensure a specific behavior.
- Gemini Enterprise Agent Platform doesn't support hyperparameter tuning jobs that require TPUs.
- Tuning of generative models is in `gcp-agent-platform`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [using-hyperparameter-tuning-manage.md](./using-hyperparameter-tuning-manage.md)
- [hyperparameter-tuning-overview.md](./hyperparameter-tuning-overview.md)
- [vizier-overview.md](./vizier-overview.md)
- gcloud: https://docs.cloud.google.com/sdk/gcloud/reference/ai/hp-tuning-jobs/create
- REST: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs
