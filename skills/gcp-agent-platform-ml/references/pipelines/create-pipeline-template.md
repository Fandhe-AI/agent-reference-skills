---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/create-pipeline-template
---

# Create, upload, and use a pipeline template

A pipeline template publishes a workflow definition for reuse by one or many users. Store KFP templates in an Artifact Registry repository (format `KFP`), upload with the KFP SDK registry client, and create pipeline runs from them. Listing and downloading templates with the registry client, and the Artifact Registry REST API, are in create-pipeline-template-registry.

## Signature / Usage

### Prerequisites

```bash
pip install --upgrade "kfp>=2,<3"
```

Assign roles with:

```bash
gcloud projects add-iam-policy-binding PROJECT_ID \
    --member=PRINCIPAL \
    --role=ROLE
```

### Create a repository

```bash
gcloud artifacts repositories create quickstart-kfp-repo --location=LOCATION_ID --repository-format=KFP
```

### Create and compile a template

```python
from kfp import dsl
from kfp import compiler

@dsl.component()
def hello_world(text: str) -> str:
    print(text)
    return text

@dsl.pipeline(name='hello-world', description='A simple intro pipeline')
def pipeline_hello_world(text: str = 'hi there'):
    """Pipeline that passes small pipeline parameter string to consumer op."""

    consume_task = hello_world(
        text=text)  # Passing pipeline parameter as argument to consumer op

compiler.Compiler().compile(
    pipeline_func=pipeline_hello_world,
    package_path='hello_world_pipeline.yaml')
```

### Upload with the KFP SDK registry client

```python
from kfp.registry import RegistryClient

client = RegistryClient(host=f"https://us-central1-kfp.pkg.dev/PROJECT_ID/quickstart-kfp-repo")
```

```python
templateName, versionName = client.upload_pipeline(
  file_name="hello_world_pipeline.yaml",
  tags=["v1", "latest"],
  extra_headers={"description":"This is an example pipeline template."})
```

### Create a run from the template

```python
STAGING_BUCKET="gs://BUCKET_NAME"
```

Adapted (not in the official docs): the version-based `template_path` is `".../hello-world/" + versionName` instead of the source's `".../hello-world@SHA256_TAG" + versionName`, which puts the version in the URL twice; `versionName` already has the form `sha256:...`, and the version download URL is `.../PACKAGE_ID/VERSION` (see Notes).

```python
from google.cloud import aiplatform

# Initialize the aiplatform package
aiplatform.init(
    project="PROJECT_ID",
    location='us-central1',
    staging_bucket=STAGING_BUCKET)

# Create a pipeline job using a version ID.
job = aiplatform.PipelineJob(
    display_name="hello-world-latest",
    template_path="https://us-central1-kfp.pkg.dev/PROJECT_ID/quickstart-kfp-repo/hello-world/" + \
        versionName)

# Alternatively, create a pipeline job using a tag.
job = aiplatform.PipelineJob(
    display_name="hello-world-latest",
    template_path="https://us-central1-kfp.pkg.dev/PROJECT_ID/quickstart-kfp-repo/hello-world/TAG")

job.submit()
```

### List runs created from a template

```python
from google.cloud import aiplatform

# To filter all runs created from a specific version
filter = 'template_uri:"https://us-central1-kfp.pkg.dev/PROJECT_ID/quickstart-kfp-repo/hello-world/*" AND ' + \
         'template_metadata.version="%s"' % versionName
aiplatform.PipelineJob.list(filter=filter)

# To filter all runs created from a specific version tag
filter = 'template_uri="https://us-central1-kfp.pkg.dev/PROJECT_ID/quickstart-kfp-repo/hello-world/latest"'
aiplatform.PipelineJob.list(filter=filter)

# To filter all runs created from a package
filter = 'template_uri:"https://us-central1-kfp.pkg.dev/PROJECT_ID/quickstart-kfp-repo/hello-world/*"'
aiplatform.PipelineJob.list(filter=filter)

# To filter all runs created from a repo
filter = 'template_uri:"https://us-central1-kfp.pkg.dev/PROJECT_ID/quickstart-kfp-repo/*"'
aiplatform.PipelineJob.list(filter=filter)
```

## Notes

- Requirements: Kubeflow Pipelines SDK v2 or later, Agent Platform SDK for Python v1.15.0 or later, (optional) Google Cloud CLI 390.0.0 or later, and the Artifact Registry API enabled.
- Roles for Artifact Registry as the template registry: `roles/artifactregistry.admin` to create and manage a repository; `roles/artifactregistry.repoAdmin` or `roles/artifactregistry.writer` to manage templates inside a repository; `roles/artifactregistry.reader` to download templates from a repository, and on the service account associated with Agent Platform Pipelines to create a pipeline run from a template. `PRINCIPAL` is the principal you add permissions to and `ROLE` the IAM role to grant.
- Create a Cloud Storage staging bucket before running a template (see configure-project). The examples use `us-central1`, but any supported region works.
- Corrected from the official docs: the source's version-based run is `template_path="https://us-central1-kfp.pkg.dev/PROJECT_ID/quickstart-kfp-repo/hello-world@SHA256_TAG" + versionName`, with `SHA256_TAG` defined as "The sha256 hash value of the template version". `versionName` returned by `client.upload_pipeline` is already the version: the source's upload response is `{packageName}/{versionName=sha256:abcdef123456...}`, and its download URL is `https://us-central1-kfp.pkg.dev/PROJECT_ID/REPO_ID/PACKAGE_ID/VERSION` with `VERSION` "the template version in the format of `sha256:abcdef123456...`" (create-pipeline-template-registry). The KFP SDK 2.18.2 `RegistryClient` builds the same version URL (`"download_version_url":"{host}/{package_name}/{version}"` in `kfp/registry/context/kfp_pkg_dev.json`, https://github.com/kubeflow/pipelines/blob/sdk-2.18.2/sdk/python/kfp/registry/context/kfp_pkg_dev.json, retrieved 2026-11-28), and `upload_pipeline` returns the version from the response `{package_name}/{version}`. In the Vertex AI SDK for Python 2.10.0, `PipelineJob` fetches an `https://*-kfp.pkg.dev/` `template_path` as given (`google/cloud/aiplatform/utils/yaml_utils.py`, https://github.com/googleapis/python-aiplatform/blob/v2.10.0/google/cloud/aiplatform/utils/yaml_utils.py, retrieved 2026-11-28). The run was not executed. `TAG` is the version tag of the template.
- `gcloud artifacts repositories create quickstart-kfp-repo --location=LOCATION_ID --repository-format=KFP` and the `gcloud projects add-iam-policy-binding` example parse with the gcloud 593.0.0 parser; kept verbatim.
- The source also shows Console steps, PowerShell / cmd.exe variants of the repository command, and the repository / package / version / tag Artifact Registry API links. Artifact Registry itself is in `gcp-devops`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/create-pipeline-template (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-pipeline-template-registry.md](./create-pipeline-template-registry.md)
- [configure-project.md](./configure-project.md)
- [run-pipeline.md](./run-pipeline.md)
- [build-pipeline.md](./build-pipeline.md)
