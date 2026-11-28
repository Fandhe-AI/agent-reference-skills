---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/interfaces
---

# Interfaces to define and run pipelines

Lists the interfaces for defining ML pipelines (KFP SDK, TFX SDK) and running them (REST API, SDK clients, Google Cloud console) on Agent Platform Pipelines.

## Signature / Usage

### Create a run with the Vertex AI SDK for Python

The Vertex AI SDK for Python (`aiplatform`) is the recommended SDK for the `Pipelines` service API.

```python
import google.cloud.aiplatform as aip

# Before initializing, make sure to set the GOOGLE_APPLICATION_CREDENTIALS
# environment variable to the path of your service account.
aip.init(
    project=project_id,
    location=PROJECT_REGION,
)

# Prepare the pipeline job
job = aip.PipelineJob(
    display_name="automl-image-training-v2",
    template_path="image_classif_pipeline.yaml",
    pipeline_root=pipeline_root_path,
    parameter_values={
        'project_id': project_id
    }
)

job.submit()
```

## Notes

- Define: Agent Platform Pipelines supports pipelines defined with the Kubeflow Pipelines (KFP) SDK or the TensorFlow Extended (TFX) SDK. "Use KFP for all use cases where you don't need to use TensorFlow Extended to process huge amounts of structured or text data." Supported versions: KFP SDK v2.0 or later, Google Cloud Pipeline Components SDK v2 or later. "Use TFX if you use TensorFlow Extended in your ML workflow to process terabytes of structured or text data." Supported version: TFX SDK v0.30.0 or later.
- Run: create a pipeline run with the REST API (the `Pipelines` service API, REST resource `projects.locations.pipelineJobs`), SDK clients (the Vertex AI SDK for Python, documented as `google.cloud.aiplatform.PipelineJob`, or client libraries), or the Google Cloud console. The console "is the recommended way for reviewing and monitoring your pipeline runs"; it can also create, delete and clone runs, access the Template Gallery and retrieve the billing label for a run.
- Client libraries (Generated API Clients, GAPIC): Python (`aiplatform` `v1` and `v1beta1`), Java, Node.js and Go (`cloud.google.com/go/aiplatform/apiv1` `PipelineClient`).
- Agent Platform Pipelines doesn't support the gcloud CLI interface.
- Breaking changes to the `Pipelines` service API are communicated as preview launches. You can test announced changes with the `v1beta1` `projects.locations.pipelineJobs` reference.
- REST reference: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.pipelineJobs (machine-generated REST for `aiplatform` lives in `gcp-agent-platform`).
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-pipeline (the source page has no code). `project_id`, `PROJECT_REGION` and `pipeline_root_path` are defined earlier on that page (see build-pipeline), and `image_classif_pipeline.yaml` is the pipeline compiled there.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/interfaces (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [introduction.md](./introduction.md)
- [build-pipeline.md](./build-pipeline.md)
- [run-pipeline.md](./run-pipeline.md)
