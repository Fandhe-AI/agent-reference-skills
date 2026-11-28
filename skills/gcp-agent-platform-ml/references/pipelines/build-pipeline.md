---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-pipeline
---

# Build a pipeline

Describe an ML workflow as a pipeline with the Kubeflow Pipelines (KFP) SDK, compile it to YAML, submit a run with the Vertex AI SDK for Python, and optionally test components locally. Agent Platform Pipelines was formerly Vertex AI Pipelines.

## Signature / Usage

### Install the SDK

```bash
pip install --upgrade "kfp>=2,<3"
```

### Define the workflow with the `kfp.dsl` package

The sample uses Google Cloud Pipeline Components to create a dataset, train a model with AutoML, and deploy it. A component is a factory function that creates a pipeline step; steps run as the data they depend on becomes available.

```python
import kfp
from google.cloud import aiplatform
from google_cloud_pipeline_components.v1.dataset import ImageDatasetCreateOp
from google_cloud_pipeline_components.v1.automl.training_job import AutoMLImageTrainingJobRunOp
from google_cloud_pipeline_components.v1.endpoint import EndpointCreateOp, ModelDeployOp

project_id = PROJECT_ID
pipeline_root_path = PIPELINE_ROOT

# Define the workflow of the pipeline.
@kfp.dsl.pipeline(
    name="automl-image-training-v2",
    pipeline_root=pipeline_root_path)
def pipeline(project_id: str):
    # The first step of your workflow is a dataset generator.
    # This step takes a Google Cloud Pipeline Component, providing the necessary
    # input arguments, and uses the Python variable `ds_op` to define its
    # output. Note that here the `ds_op` only stores the definition of the
    # output but not the actual returned object from the execution. The value
    # of the object is not accessible at the dsl.pipeline level, and can only be
    # retrieved by providing it as the input to a downstream component.
    ds_op = ImageDatasetCreateOp(
        project=project_id,
        display_name="flowers",
        gcs_source="gs://cloud-samples-data/vision/automl_classification/flowers/all_data_v2.csv",
        import_schema_uri=aiplatform.schema.dataset.ioformat.image.single_label_classification,
    )

    # The second step is a model training component. It takes the dataset
    # outputted from the first step, supplies it as an input argument to the
    # component (see `dataset=ds_op.outputs["dataset"]`), and will put its
    # outputs into `training_job_run_op`.
    training_job_run_op = AutoMLImageTrainingJobRunOp(
        project=project_id,
        display_name="train-iris-automl-mbsdk-1",
        prediction_type="classification",
        model_type="CLOUD",
        dataset=ds_op.outputs["dataset"],
        model_display_name="iris-classification-model-mbsdk",
        training_fraction_split=0.6,
        validation_fraction_split=0.2,
        test_fraction_split=0.2,
        budget_milli_node_hours=8000,
    )

    # The third and fourth step are for deploying the model.
    create_endpoint_op = EndpointCreateOp(
        project=project_id,
        display_name = "create-endpoint",
    )

    model_deploy_op = ModelDeployOp(
        model=training_job_run_op.outputs["model"],
        endpoint=create_endpoint_op.outputs['endpoint'],
        automatic_resources_min_replica_count=1,
        automatic_resources_max_replica_count=1,
    )
```

### Compile to YAML

```python
from kfp import compiler

compiler.Compiler().compile(
    pipeline_func=pipeline,
    package_path='image_classif_pipeline.yaml'
)
```

### Submit the run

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

### Test a pipeline locally (optional)

Define a starter pipeline, then initialize a local session with a runner type. `DockerRunner` runs each task in a container (Docker optional to install; check with `docker --version`).

```python
from kfp import dsl

# Define a component to add two numbers.
@dsl.component
def add(a: int, b: int) -> int:
    return a + b

# Define a simple pipeline using the component.
@dsl.pipeline
def addition_pipeline(x: int, y: int, z: int) -> int:
    task1 = add(a=x, b=y)
    task2 = add(a=task1.output, b=z)
    return task2.output
```

```python
from kfp import local

local.init(runner=local.DockerRunner())

pipeline_task = addition_pipeline(x=1, y=2, z=3)
```

```python
print(f'Result: {pipeline_task.output}')
```

## Notes

- Supported pipeline SDKs: Kubeflow Pipelines SDK v2.0 or later, and TensorFlow Extended v0.30.0 or later. To use the Agent Platform Python client in your pipelines, install the Agent Platform client libraries v1.7 or later; to use Agent Platform services in your pipelines, install the Google Cloud SDK (Google Cloud Pipeline Components).
- Placeholders: `PROJECT_ID` is the Google Cloud project that this pipeline runs in; `PROJECT_REGION` the region that this pipeline runs in; `PIPELINE_ROOT_PATH` a Cloud Storage URI that your pipelines service account can access, where the artifacts of your pipeline runs are stored; it must start with `gs://`, and can be set as an argument of the `@kfp.dsl.pipeline` annotation or when you call `create_run_from_job_spec`.
- "If you use TensorFlow in an ML workflow that processes terabytes of structured data or text data, we recommend that you build your pipeline using TFX." For other use cases the source recommends the Kubeflow Pipelines SDK; install Kubeflow Pipelines SDK v2 to use the code samples in the documentation.
- Source inconsistency: the sample writes `pipeline_root_path = PIPELINE_ROOT` while the replacement list names `PIPELINE_ROOT_PATH`; kept verbatim.
- When you run a pipeline, you can override the pipeline name and the pipeline root path; pipeline runs can be grouped by pipeline name, so overriding it can help distinguish production and experimental runs.
- Component options: package code as a container image (any language), or implement a standalone Python function and package it with the KFP SDK. The source's build process: design the pipeline as a series of components, each with a single responsibility, reusing proven components such as Google Cloud Pipeline Components; build custom components; build the pipeline as a Python function; compile it with the KFP SDK compiler; run it.
- Local execution cannot test pipeline code if any component requires authentication to Google Cloud services, including Google Cloud Pipeline Components.
- If you don't specify a service account, the run uses the Compute Engine default service account, which has the Project Editor role (`roles/editor`) by default: "This may grant your pipelines excessive access to Google Cloud resources in your Google Cloud project." The source recommends creating a service account with granular permissions (see configure-project).
- Keep pipelines up to date: review the framework support policy and supported frameworks list, subscribe to release notes and PyPI feeds for KFP, Google Cloud Pipeline Components and TFX SDKs; if a template references a container with vulnerabilities, install the patched SDK, rebuild and recompile, and re-upload to Artifact Registry or Cloud Storage.
- The source also shows a key-file authentication walk-through in the Console (service account key JSON and `GOOGLE_APPLICATION_CREDENTIALS`); omitted. ADC is in `gcp-foundation`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-pipeline (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [introduction.md](./introduction.md)
- [configure-project.md](./configure-project.md)
- [run-pipeline.md](./run-pipeline.md)
- [use-components.md](./use-components.md)
