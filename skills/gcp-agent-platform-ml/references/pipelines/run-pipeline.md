---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/run-pipeline
---

# Run a pipeline

Run an ML pipeline built with the Kubeflow Pipelines SDK or TensorFlow Extended in a serverless manner, using the Google Cloud console or the Vertex AI SDK for Python (`PipelineJob` resource, then `submit`).

## Signature / Usage

### Python

Install the Vertex AI SDK for Python first. Creating a `PipelineJob` and invoking `submit` creates the run.

```python
from google.cloud import aiplatform
job = aiplatform.PipelineJob(display_name = DISPLAY_NAME,
                             template_path = COMPILED_PIPELINE_PATH,
                             job_id = JOB_ID,
                             pipeline_root = PIPELINE_ROOT_PATH,
                             parameter_values = PIPELINE_PARAMETERS,
                             enable_caching = ENABLE_CACHING,
                             encryption_spec_key_name = CMEK,
                             labels = LABELS,
                             credentials = CREDENTIALS,
                             project = PROJECT_ID,
                             location = LOCATION,
                             failure_policy = FAILURE_POLICY)
job.submit(service_account=SERVICE_ACCOUNT,
           network=NETWORK,
           reserved_ip_ranges=RESERVED_IP_RANGES)
```

## Notes

- Required placeholders: `DISPLAY_NAME` is the name of the pipeline, shown in the Google Cloud console. `COMPILED_PIPELINE_PATH` is the path to your compiled pipeline YAML file: a Cloud Storage URI, a HTTP/HTTPS URL, or a local path; to specify a version, use `COMPILED_PIPELINE_PATH:TAG` (version tag) or `COMPILED_PIPELINE_PATH@SHA256_TAG` (the `sha256` hash value of the pipeline version).
- Optional placeholders:
  - `JOB_ID`: a unique identifier for the run; if not specified, a job ID is created from the pipeline name and the timestamp of when the run was started.
  - `PIPELINE_ROOT_PATH`: overrides the pipeline root path in the pipeline definition, for example a Cloud Storage bucket URI that the job can access.
  - `PIPELINE_PARAMETERS`: the pipeline parameters for this run, for example a `dict()` of parameter names to values.
  - `ENABLE_CACHING`: whether the run uses execution caching, which "reduces costs by skipping pipeline tasks where the output is known for the current set of inputs"; if not specified, execution caching is used.
  - `CMEK`: the name of the customer-managed encryption key for this run.
  - `LABELS`: user-defined labels for the `PipelineJob`. Agent Platform Pipelines automatically attaches `vertex-ai-pipelines-run-billing-id: pipeline_run_id` (the unique ID of the run), which connects the run's resource usage in billing reports.
  - `CREDENTIALS`: custom credentials; overrides credentials set in `aiplatform.init`.
  - `PROJECT_ID` / `LOCATION`: the project and region to run in; if not set, the values from `aiplatform.init` are used. Regions are listed in the Agent Platform locations guide.
  - `FAILURE_POLICY`: `fast` fails the pipeline after one task fails; `slow` continues scheduling tasks after one task fails; the default is `slow`.
  - `SERVICE_ACCOUNT`: the service account for the run; if not specified, the default Compute Engine service account is used.
  - `NETWORK`: the name of the VPC peered network for the run. `RESERVED_IP_RANGES`: a list of names of reserved IP ranges in the VPC network used for the workload, for example `['vertex-ai-ip-range']`.
- KFP special input types that can be passed as inputs when creating a run: `{{$.pipeline_job_name_placeholder}}`, `{{$.pipeline_job_resource_name_placeholder}}`, `{{$.pipeline_job_id_placeholder}}`, `{{$.pipeline_task_name_placeholder}}`, `{{$.pipeline_task_id_placeholder}}`, `{{$.pipeline_job_create_time_utc_placeholder}}` and `{{$.pipeline_root_placeholder}}`.
- The source also shows the Console flow (run source: existing pipeline template, Template Gallery pipeline, uploaded file, or Cloud Storage import; optional recurring schedule with unix-cron frequency; failure policy default "Run all steps to completion"; caching configuration; Cloud Storage location) and a key-file based authentication walk-through with `GOOGLE_APPLICATION_CREDENTIALS`; both are omitted here. The walk-through grants the service account the Agent Platform User role (`roles/aiplatform.user`) and Service account user (`roles/iam.serviceAccountUser`) on the pipeline service account. ADC is in `gcp-foundation`.
- You can associate runs with Agent Platform Experiments to compare parameters, outputs and metrics.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/run-pipeline (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [build-pipeline.md](./build-pipeline.md)
- [configure-project.md](./configure-project.md)
- [configure-caching.md](./configure-caching.md)
- [create-pipeline-template.md](./create-pipeline-template.md)
