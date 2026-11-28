---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/create-pipeline-template
---

# Pipeline templates: registry client and Artifact Registry REST API

Use a Kubeflow Pipelines SDK registry client together with Artifact Registry to list and download pipeline templates, or manage them with HTTP requests to the Artifact Registry REST API (`https://us-central1-kfp.pkg.dev/PROJECT_ID/REPO_ID`).

## Signature / Usage

### List and download with the registry client

`client` is the `RegistryClient` and `versionName` the version returned by `client.upload_pipeline` (see create-pipeline-template). List the resources in the repository:

```python
templatePackages = client.list_packages()
templatePackage = client.get_package(package_name = "hello-world")

versions = client.list_versions(package_name="hello-world")
version = client.get_version(package_name="hello-world", version=versionName)

tags = client.list_tags(package_name = "hello-world")
tag = client.get_tag(package_name = "hello-world", tag="latest")
```

Download the template to your local file system:

```python
# Sample 1
filename = client.download_pipeline(
  package_name = "hello-world",
  version = versionName)
# Sample 2
filename = client.download_pipeline(
  package_name = "hello-world",
  tag = "v1")
# Sample 3
filename = client.download_pipeline(
  package_name = "hello-world",
  tag = "v1",
  file_name = "hello-world-template.yaml")
```

### Artifact Registry REST API

Upload (multipart request):

```bash
curl -X POST \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -F tags=v1,latest \
    -F content=@pipeline_spec.yaml \
    https://us-central1-kfp.pkg.dev/PROJECT_ID/REPO_ID
```

Download by version (replace `VERSION` with `TAG` to download the same template by tag):

```bash
curl -X GET \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    https://us-central1-kfp.pkg.dev/PROJECT_ID/REPO_ID/PACKAGE_ID/VERSION
```

## Notes

- Upload request: an HTTP or HTTPS multipart request with the authentication token in the header. The payload is the contents of `pipeline_spec.yaml` (or .zip package); "The recommended size limit is 10 MiB." The package name is taken from `pipeline_spec.pipeline_info.name`, is immutable across versions, can be between 4 and 128 characters long and must match `^[a-z0-9][a-z0-9-]{3,127}$`. `tags` is a list of up to eight comma-separated tags, each matching `^[a-zA-Z0-9\-._~:@+]{1,128}$`.
- Upload response: `HTTP OK` with the body `{packageName}/{versionName=sha256:abcdef123456...}`, "where `versionName` is the sha256 digest of `pipeline_spec.yaml` formatted as a hex string". In the download URL, `VERSION` is the template version in the format `sha256:abcdef123456...`.
- If a tag already points to an uploaded pipeline, uploading with that tag moves it to the new pipeline. Uploading a pipeline identical to a previous one succeeds and updates its metadata, including version tags.
- Download URLs: `https://us-central1-kfp.pkg.dev/PROJECT_ID/REPO_ID/PACKAGE_ID/VERSION` or `.../PACKAGE_ID/TAG`; the response body is the `pipeline_spec.yaml` contents.
- `PROJECT_ID` is the Google Cloud project that this pipeline runs in, `REPO_ID` the ID of your Artifact Registry repository, `PACKAGE_ID` the package ID of your uploaded template, `TAG` the version tag.
- For the complete list of registry client methods, the source points to the Artifact Registry `proto` files at https://github.com/googleapis/googleapis/tree/master/google/devtools/artifactregistry/v1.
- The source also links the Artifact Registry repository (`format` keyword "KFP"), package, version and tag REST API references. Artifact Registry itself is in `gcp-devops`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/create-pipeline-template (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-pipeline-template.md](./create-pipeline-template.md)
- [configure-project.md](./configure-project.md)
