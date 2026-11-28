---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning
---

# Manage hyperparameter tuning jobs

How to retrieve, cancel and delete a `HyperparameterTuningJob` with gcloud, REST and the Vertex AI SDK for Python. Creating a job is in [using-hyperparameter-tuning.md](./using-hyperparameter-tuning.md).

## Signature / Usage

### Describe a job

```bash
gcloud ai hp-tuning-jobs describe ID_OR_NAME \
    --region=LOCATION
```

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/NAME"
```

```python
from google.cloud import aiplatform


def get_hyperparameter_tuning_job_sample(
    project: str,
    hyperparameter_tuning_job_id: str,
    location: str = "us-central1",
):

    aiplatform.init(project=project, location=location)

    hpt_job = aiplatform.HyperparameterTuningJob.get(
        resource_name=hyperparameter_tuning_job_id,
    )

    return hpt_job
```

### Cancel a job

```bash
gcloud ai hp-tuning-jobs cancel ID_OR_NAME \
    --region=LOCATION
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://LOCATION-aiplatform.googleapis.com/v1/NAME:cancel"
```

```python
from google.cloud import aiplatform


def cancel_hyperparameter_tuning_job_sample(
    project: str,
    hyperparameter_tuning_job_id: str,
    location: str = "us-central1",
):

    aiplatform.init(project=project, location=location)

    hpt_job = aiplatform.HyperparameterTuningJob.get(
        resource_name=hyperparameter_tuning_job_id,
    )

    hpt_job.cancel()
```

### Delete a job

```bash
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/NAME"
```

```python
from google.cloud import aiplatform


def delete_hyperparameter_tuning_job_sample(
    project: str,
    hyperparameter_tuning_job_id: str,
    location: str = "us-central1",
):

    aiplatform.init(project=project, location=location)

    hpt_job = aiplatform.HyperparameterTuningJob.get(
        resource_name=hyperparameter_tuning_job_id,
    )

    hpt_job.delete()
```

## Notes

- `ID_OR_NAME` (gcloud) is either the name or the numerical ID of the `HyperparameterTuningJob` (the ID is the last part of the name); if you don't know it, run `gcloud ai hp-tuning-jobs list`. `LOCATION` is the region where the job was created. `NAME` (REST) is the name of the job.
- The source shows no gcloud command for deleting a job; it deletes with the REST API and the Vertex AI SDK for Python. A successful delete returns a 2xx status code and an empty response.
- Destructive operations: `cancel` stops a running tuning job and `delete` removes the job resource; try them in a disposable project first.
- The source's Python samples for get, cancel and delete default `location` to `us-central1`. The source also shows Java samples and PowerShell variants of every REST call; these are omitted.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [using-hyperparameter-tuning.md](./using-hyperparameter-tuning.md)
- [hyperparameter-tuning-overview.md](./hyperparameter-tuning-overview.md)
- gcloud: https://docs.cloud.google.com/sdk/gcloud/reference/ai/hp-tuning-jobs/describe
- gcloud: https://docs.cloud.google.com/sdk/gcloud/reference/ai/hp-tuning-jobs/cancel
- REST: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs
